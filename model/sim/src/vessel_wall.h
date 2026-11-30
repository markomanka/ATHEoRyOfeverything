// Vessel wall cross-section on BioDynaMo: builds a stage geometry, places
// cells, keeps them in the slab, labels regions and distance to the cap, and
// writes per-cell tables in the format of docs/data-format.md.
//
// No biology yet: this is the scaffold that the behaviour catalogue will fill.
#ifndef VESSEL_WALL_VESSEL_WALL_H_
#define VESSEL_WALL_VESSEL_WALL_H_

#include <algorithm>
#include <cstdio>
#include <fstream>
#include <map>
#include <sstream>
#include <string>
#include <vector>

#include "biodynamo.h"
#include "placement.h"
#include "wall_cell.h"
#include "wall_geometry.h"

namespace bdm {
namespace vessel_wall {

// ------------------------------------------------------------ configuration
struct Config {
  std::string stage = "S4";
  double slab_um = 20;
  double density_per_mm3 = 20000;
  unsigned seed = 1;
  uint64_t steps = 10;
  uint64_t export_interval = 5;
  double band_um = 50;
  double cell_diameter_um = 10;
};

inline Config ReadConfig(const std::string& path) {
  Config c;
  std::ifstream in(path);
  if (!in) {
    Log::Warning("ReadConfig", "no ", path, " in the working directory; using defaults");
    return c;
  }
  std::map<std::string, std::string> kv;
  std::string line;
  while (std::getline(in, line)) {
    auto hash = line.find('#');
    if (hash != std::string::npos) line = line.substr(0, hash);
    auto eq = line.find('=');
    if (eq == std::string::npos) continue;
    auto trim = [](std::string s) {
      s.erase(0, s.find_first_not_of(" \t"));
      s.erase(s.find_last_not_of(" \t\r") + 1);
      return s;
    };
    kv[trim(line.substr(0, eq))] = trim(line.substr(eq + 1));
  }
  if (kv.count("stage")) c.stage = kv["stage"];
  if (kv.count("slab_um")) c.slab_um = std::stod(kv["slab_um"]);
  if (kv.count("density_per_mm3")) c.density_per_mm3 = std::stod(kv["density_per_mm3"]);
  if (kv.count("seed")) c.seed = static_cast<unsigned>(std::stoul(kv["seed"]));
  if (kv.count("steps")) c.steps = std::stoull(kv["steps"]);
  if (kv.count("export_interval")) c.export_interval = std::stoull(kv["export_interval"]);
  if (kv.count("band_um")) c.band_um = std::stod(kv["band_um"]);
  if (kv.count("cell_diameter_um")) c.cell_diameter_um = std::stod(kv["cell_diameter_um"]);
  return c;
}

// Shared state of the run (one simulation per process).
struct RunState {
  Config config;
  atheory::Geometry geometry;
};
inline RunState& State() {
  static RunState s;
  return s;
}

// --------------------------------------------------------------- operations
// Keeps cells inside the slab by reflection at z = 0 and z = slab.
// Not periodic: the fork's simulation space is cubic, see docs/model-notes.md.
struct ConfineSlabOp : public StandaloneOperationImpl {
  BDM_OP_HEADER(ConfineSlabOp);
  void operator()() override {
    const double h = State().config.slab_um;
    Simulation::GetActive()->GetResourceManager()->ForEachAgent([h](Agent* a) {
      Real3 p = a->GetPosition();
      bool moved = false;
      if (p[2] < 0) { p[2] = -p[2]; moved = true; }
      if (p[2] > h) { p[2] = 2 * h - p[2]; moved = true; }
      if (moved) a->SetPosition(p);
    });
  }
};

// Prescribed geometry: region and distance to cap from the stage formulas.
inline void LabelAll() {
  const auto& g = State().geometry;
  Simulation::GetActive()->GetResourceManager()->ForEachAgent([&g](Agent* a) {
    auto* c = dynamic_cast<WallCell*>(a);
    if (!c) return;
    const auto& p = c->GetPosition();
    c->SetRegion(static_cast<int>(g.Label(p[0], p[1])));
    c->SetDistanceToCap(g.DistanceToCap(p[0], p[1]));
  });
}

struct LabelOp : public StandaloneOperationImpl {
  BDM_OP_HEADER(LabelOp);
  void operator()() override { LabelAll(); }
};

// Writes the per-cell table and appends the geometry measured from the cells
// (lumen from endothelium, IEL from the inner envelope of the media).
inline void ExportAll(uint64_t step) {
  auto* sim = Simulation::GetActive();
  std::string dir = sim->GetOutputDir();
  char name[64];
  std::snprintf(name, sizeof(name), "/cells_step_%06llu.csv",
                static_cast<unsigned long long>(step));
  std::ofstream out(dir + name);
  out << "cell_id,cell_type,x_um,y_um,z_um,region,distance_to_cap_um\n";
  std::vector<std::array<double, 2>> endo, media;
  sim->GetResourceManager()->ForEachAgent([&](Agent* a) {
    auto* c = dynamic_cast<WallCell*>(a);
    if (!c) return;
    const auto& p = c->GetPosition();
    auto type = static_cast<atheory::CellType>(c->GetCellType());
    auto region = static_cast<atheory::Region>(c->GetRegion());
    out << static_cast<uint64_t>(c->GetUid()) << ',' << atheory::CellTypeName(type) << ',' << p[0] << ',' << p[1]
        << ',' << p[2] << ',' << atheory::RegionName(region) << ',' << c->GetDistanceToCap()
        << '\n';
    if (type == atheory::CellType::kEndothelial) endo.push_back({p[0], p[1]});
    if (region == atheory::Region::kMedia) media.push_back({p[0], p[1]});
  });
  auto m = atheory::MeasureGeometry(endo, media);
  std::string mpath = dir + "/measured_geometry.csv";
  bool fresh = !std::ifstream(mpath).good();
  std::ofstream mo(mpath, std::ios::app);
  if (fresh) mo << "step,ok,lumen_radius_um,iel_radius_um,lumen_offset_um,rpa\n";
  mo << step << ',' << m.ok << ',' << m.r_l << ',' << m.r_iel << ',' << m.d << ',' << m.rpa << '\n';
}

inline void WriteBandAreas(const std::string& dir) {
  const auto& g = State().geometry;
  const double bin = State().config.band_um;
  std::vector<double> edges;
  for (double e = 0; e <= 2 * g.r_iel + bin; e += bin) edges.push_back(e);
  auto area = atheory::BandAreas(g, edges);
  std::ofstream out(dir + "/bands.csv");
  out << "band_start_um,band_end_um,plaque_area_um2\n";
  for (size_t b = 0; b < area.size(); b++)
    if (area[b] > 0) out << edges[b] << ',' << edges[b + 1] << ',' << area[b] << '\n';
}

// ----------------------------------------------------------------- simulate
inline int Simulate(int argc, const char** argv) {
  auto& st = State();
  st.config = ReadConfig("wall.cfg");
  bool found = false;
  for (auto& s : atheory::DefaultStages())
    if (s.name == st.config.stage) { st.geometry = atheory::BuildStage(s); found = true; }
  if (!found) {
    Log::Fatal("Simulate", "unknown stage ", st.config.stage, " (use S0 .. S4)");
  }

  auto set_param = [](Param* param) {
    param->bound_space = Param::BoundSpaceMode::kOpen;  // environment follows the cells
    param->remove_output_dir_contents = true;
  };
  Simulation simulation(argc, argv, set_param);
  auto* rm = simulation.GetResourceManager();

  atheory::PlacementParams pp;
  pp.density_per_mm3 = st.config.density_per_mm3;
  pp.slab_um = st.config.slab_um;
  pp.seed = st.config.seed;
  for (const auto& c : atheory::PlaceCells(st.geometry, pp)) {
    auto* cell = new WallCell({c.x, c.y, c.z});
    cell->SetDiameter(st.config.cell_diameter_um);
    cell->SetCellType(static_cast<int>(c.type));
    rm->AddAgent(cell);
  }
  std::cout << "stage " << st.geometry.stage << ": " << rm->GetNumAgents() << " cells, RPA "
            << st.geometry.rpa() << ", lumen radius " << st.geometry.r_l << " um" << std::endl;

  LabelAll();
  WriteBandAreas(simulation.GetOutputDir());
  ExportAll(0);

  auto* reg = OperationRegistry::GetInstance();
  reg->AddOperationImpl("ConfineSlabOp", OpComputeTarget::kCpu, new ConfineSlabOp());
  reg->AddOperationImpl("LabelOp", OpComputeTarget::kCpu, new LabelOp());
  auto* scheduler = simulation.GetScheduler();
  scheduler->ScheduleOp(NewOperation("ConfineSlabOp"), OpType::kPostSchedule);
  scheduler->ScheduleOp(NewOperation("LabelOp"), OpType::kPostSchedule);

  // Simulate in chunks so that exports fall exactly on multiples of
  // export_interval, including the last step.
  const uint64_t every = std::max<uint64_t>(1, st.config.export_interval);
  uint64_t done = 0;
  while (done < st.config.steps) {
    uint64_t chunk = std::min(every, st.config.steps - done);
    scheduler->Simulate(chunk);
    done += chunk;
    ExportAll(done);
  }
  std::cout << "done; tables in " << simulation.GetOutputDir() << std::endl;
  return 0;
}

}  // namespace vessel_wall
}  // namespace bdm

#endif  // VESSEL_WALL_VESSEL_WALL_H_

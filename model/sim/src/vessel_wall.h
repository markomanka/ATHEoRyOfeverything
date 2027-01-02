// Vessel wall on BioDynaMo: places cells in a geometry, keeps them inside it,
// labels regions and distance to the cap, and writes per-cell tables in the
// format of docs/data-format.md. Two geometries:
//   - a 3D label volume (model/volume), when wall.cfg sets "volume";
//   - otherwise a thin slab through a cross-section stage (test harness).
//
// No biology yet: this is the scaffold that the behaviour catalogue will fill.
#ifndef VESSEL_WALL_VESSEL_WALL_H_
#define VESSEL_WALL_VESSEL_WALL_H_

#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <fstream>
#include <map>
#include <sstream>
#include <string>
#include <vector>

#include "biodynamo.h"
#include "label_volume.h"
#include "placement.h"
#include "wall_cell.h"
#include "wall_geometry.h"

namespace bdm {
namespace vessel_wall {

// ------------------------------------------------------------ configuration
struct Config {
  std::string volume;          // folder of a 3D label volume; empty = slab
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
  if (kv.count("volume")) c.volume = kv["volume"];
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
  atheory::Geometry geometry;       // slab mode
  atheory::LabelVolume volume;      // volume mode
  bool use_volume = false;
  double zmin = 0, zmax = 0;        // axial extent cells are kept in
};
inline RunState& State() {
  static RunState s;
  return s;
}

// --------------------------------------------------------------- operations
// Keeps cells inside the geometry along z by reflection at its two ends
// (the slab faces, or the ends of the volume). Not periodic.
struct ConfineSlabOp : public StandaloneOperationImpl {
  BDM_OP_HEADER(ConfineSlabOp);
  void operator()() override {
    const double lo = State().zmin, hi = State().zmax;
    Simulation::GetActive()->GetResourceManager()->ForEachAgent([lo, hi](Agent* a) {
      Real3 p = a->GetPosition();
      bool moved = false;
      if (p[2] < lo) { p[2] = 2 * lo - p[2]; moved = true; }
      if (p[2] > hi) { p[2] = 2 * hi - p[2]; moved = true; }
      if (moved) a->SetPosition(p);
    });
  }
};

// Prescribed geometry: region and distance to cap from the label volume, or
// from the stage formulas in slab mode.
inline void LabelAll() {
  auto& st = State();
  Simulation::GetActive()->GetResourceManager()->ForEachAgent([&st](Agent* a) {
    auto* c = dynamic_cast<WallCell*>(a);
    if (!c) return;
    const auto& p = c->GetPosition();
    if (st.use_volume) {
      c->SetRegion(st.volume.Label(p[0], p[1], p[2]));
      c->SetDistanceToCap(st.volume.DistanceToCap(p[0], p[1], p[2]));
    } else {
      c->SetRegion(static_cast<int>(st.geometry.Label(p[0], p[1])));
      c->SetDistanceToCap(st.geometry.DistanceToCap(p[0], p[1]));
    }
  });
}

inline const std::string& RegionNameOf(int region) {
  static std::string names[atheory::kNumRegions];
  auto& st = State();
  if (st.use_volume) return st.volume.Regions()[region];
  auto& n = names[region];
  if (n.empty()) n = atheory::RegionName(static_cast<atheory::Region>(region));
  return n;
}

// Initial cells in a label volume: uniform positions, kept where the region
// holds tissue, typed by the region's mix, and an endothelial sheet on the lumen. Same mix as
// model/volume/sample_cells.py; densities and mix are ASSUMPTIONS.
inline std::vector<atheory::PlacedCell> PlaceCellsInVolume(const atheory::LabelVolume& v,
                                                           double density_per_mm3,
                                                           unsigned seed) {
  using atheory::CellType;
  const std::vector<std::pair<CellType, double>> plaque = {
      {CellType::kSmoothMuscle, 0.50}, {CellType::kMacrophage, 0.205}, {CellType::kTCell, 0.295}};
  std::map<std::string, std::vector<std::pair<CellType, double>>> mix = {
      {"cap", plaque}, {"shoulder_left", plaque}, {"shoulder_right", plaque},
      {"shoulder_upstream", plaque}, {"shoulder_downstream", plaque},
      {"plaque_base", plaque}, {"plaque_fibrous", plaque},
      {"media", {{CellType::kSmoothMuscle, 1.0}}},
      {"adventitia", {{CellType::kFibroblast, 0.9}, {CellType::kMacrophage, 0.1}}}};
  std::vector<std::vector<std::pair<CellType, double>>> by_index(v.Regions().size());
  for (size_t i = 0; i < v.Regions().size(); i++) {
    auto it = mix.find(v.Regions()[i]);
    if (it != mix.end()) by_index[i] = it->second;
  }
  // Endothelium: a sheet on the lumen surface, not a share of a volume thinner than a voxel (repaired 2 January 2027).
  std::vector<atheory::PlacedCell> out;
  for (const auto& p : v.LumenSurface()) out.push_back({CellType::kEndothelial, p.x, p.y, p.z});
  double x0, x1, y0, y1, z0, z1;
  v.Bounds(&x0, &x1, &y0, &y1, &z0, &z1);
  std::mt19937_64 rng(seed);
  std::uniform_real_distribution<double> ux(x0, x1), uy(y0, y1), uz(z0, z1), u01(0, 1);
  std::poisson_distribution<long> npois(density_per_mm3 * (x1 - x0) * (y1 - y0) * (z1 - z0) * 1e-9);
  long n = npois(rng);
  for (long i = 0; i < n; i++) {
    double x = ux(rng), y = uy(rng), z = uz(rng);
    const auto& m = by_index[v.Label(x, y, z)];
    if (m.empty()) continue;
    double q = u01(rng), acc = 0;
    for (const auto& t : m) {
      acc += t.second;
      if (q <= acc) { out.push_back({t.first, x, y, z}); break; }
    }
  }
  return out;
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
  std::map<std::string, long> counts;
  sim->GetResourceManager()->ForEachAgent([&](Agent* a) {
    auto* c = dynamic_cast<WallCell*>(a);
    if (!c) return;
    const auto& p = c->GetPosition();
    auto type = static_cast<atheory::CellType>(c->GetCellType());
    out << static_cast<uint64_t>(c->GetUid()) << ',' << atheory::CellTypeName(type) << ',' << p[0] << ',' << p[1]
        << ',' << p[2] << ',' << RegionNameOf(c->GetRegion()) << ',' << c->GetDistanceToCap()
        << '\n';
    counts[RegionNameOf(c->GetRegion()) + "," + atheory::CellTypeName(type)]++;
    if (State().use_volume) return;
    auto region = static_cast<atheory::Region>(c->GetRegion());
    if (type == atheory::CellType::kEndothelial) endo.push_back({p[0], p[1]});
    if (region == atheory::Region::kMedia) media.push_back({p[0], p[1]});
  });
  {
    std::string cpath = dir + "/region_counts.csv";
    bool fresh_counts = !std::ifstream(cpath).good();
    std::ofstream co(cpath, std::ios::app);
    if (fresh_counts) co << "step,region,cell_type,count\n";
    for (const auto& kv : counts) co << step << ',' << kv.first << ',' << kv.second << '\n';
  }
  if (State().use_volume) return;  // lumen and IEL fitting applies to cross-sections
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
  const char* cfg = std::getenv("ATHEORY_CONFIG");
  st.config = ReadConfig(cfg ? cfg : "wall.cfg");
  st.use_volume = !st.config.volume.empty();
  if (st.use_volume) {
    std::string err;
    if (!st.volume.Load(st.config.volume, &err)) {
      Log::Fatal("Simulate", "cannot load volume ", st.config.volume, ": ", err);
    }
    double x0, x1, y0, y1;
    st.volume.Bounds(&x0, &x1, &y0, &y1, &st.zmin, &st.zmax);
  } else {
    bool found = false;
    for (auto& s : atheory::DefaultStages())
      if (s.name == st.config.stage) { st.geometry = atheory::BuildStage(s); found = true; }
    if (!found) {
      Log::Fatal("Simulate", "unknown stage ", st.config.stage, " (use S0 .. S4)");
    }
    st.zmin = 0;
    st.zmax = st.config.slab_um;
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
  auto placed = st.use_volume
                    ? PlaceCellsInVolume(st.volume, st.config.density_per_mm3, st.config.seed)
                    : atheory::PlaceCells(st.geometry, pp);
  for (const auto& c : placed) {
    auto* cell = new WallCell({c.x, c.y, c.z});
    cell->SetDiameter(st.config.cell_diameter_um);
    cell->SetCellType(static_cast<int>(c.type));
    rm->AddAgent(cell);
  }
  if (st.use_volume) {
    std::cout << "volume " << st.config.volume << ": " << rm->GetNumAgents() << " cells, z "
              << st.zmin << " to " << st.zmax << " um" << std::endl;
  } else {
    std::cout << "stage " << st.geometry.stage << ": " << rm->GetNumAgents() << " cells, RPA "
              << st.geometry.rpa() << ", lumen radius " << st.geometry.r_l << " um" << std::endl;
  }

  LabelAll();
  if (!st.use_volume) WriteBandAreas(simulation.GetOutputDir());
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

// Places cells in a stage geometry without running any biology, and writes
// them in the per-cell table format of docs/data-format.md, together with the
// plaque area in each band of distance to the cap.
//
// Build:  c++ -std=c++17 -O2 -o section_sample section_sample.cc
// Run:    ./section_sample --stage S4 --density 90000 --slab 20 --seed 1
//                          --cells cells.csv --bands bands.csv --bin 50
#include <cstdio>
#include <cstdlib>
#include <map>
#include <string>
#include "placement.h"
#include "wall_geometry.h"

using namespace atheory;

int main(int argc, char** argv) {
  std::string stage = "S4", cells_path = "cells.csv", bands_path = "bands.csv";
  PlacementParams p;
  double bin = 50;
  for (int i = 1; i + 1 < argc; i += 2) {
    std::string k = argv[i], v = argv[i + 1];
    if (k == "--stage") stage = v;
    else if (k == "--density") p.density_per_mm3 = std::atof(v.c_str());
    else if (k == "--slab") p.slab_um = std::atof(v.c_str());
    else if (k == "--bin") bin = std::atof(v.c_str());
    else if (k == "--seed") p.seed = static_cast<unsigned>(std::atoi(v.c_str()));
    else if (k == "--cells") cells_path = v;
    else if (k == "--bands") bands_path = v;
    else { std::fprintf(stderr, "unknown option %s\n", k.c_str()); return 2; }
  }
  Geometry g;
  bool found = false;
  for (auto& s : DefaultStages())
    if (s.name == stage) { g = BuildStage(s); found = true; }
  if (!found) { std::fprintf(stderr, "unknown stage %s (S0..S4)\n", stage.c_str()); return 2; }

  auto cells = PlaceCells(g, p);
  FILE* f = std::fopen(cells_path.c_str(), "w");
  if (!f) { std::perror(cells_path.c_str()); return 1; }
  std::fprintf(f, "cell_id,cell_type,x_um,y_um,z_um,region,distance_to_cap_um\n");
  std::map<std::string, long> counts;
  long id = 0;
  for (auto& c : cells) {
    std::fprintf(f, "%ld,%s,%.2f,%.2f,%.2f,%s,%.2f\n", id++, CellTypeName(c.type), c.x, c.y, c.z,
                 RegionName(g.Label(c.x, c.y)), g.DistanceToCap(c.x, c.y));
    counts[CellTypeName(c.type)]++;
  }
  std::fclose(f);

  std::vector<double> edges;
  for (double e = 0; e <= g.r_iel * 2 + bin; e += bin) edges.push_back(e);
  auto area = BandAreas(g, edges);
  FILE* fb = std::fopen(bands_path.c_str(), "w");
  if (!fb) { std::perror(bands_path.c_str()); return 1; }
  std::fprintf(fb, "band_start_um,band_end_um,plaque_area_um2\n");
  for (size_t b = 0; b < area.size(); b++)
    if (area[b] > 0) std::fprintf(fb, "%.0f,%.0f,%.0f\n", edges[b], edges[b + 1], area[b]);
  std::fclose(fb);

  std::printf("stage %s: %ld cells written to %s (", stage.c_str(), id, cells_path.c_str());
  for (auto& c : counts) std::printf(" %s %ld", c.first.c_str(), c.second);
  std::printf(" ); band areas in %s\n", bands_path.c_str());
  return 0;
}

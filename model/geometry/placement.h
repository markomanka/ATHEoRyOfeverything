// Initial cell placement for a stage geometry (no BioDynaMo dependency).
// Used by the section sampler and by the simulation, so both start alike.
//
// Densities and the composition per region are ASSUMPTIONS until measured
// densities arrive (reference register, "Gap" rows).
#ifndef ATHEORY_PLACEMENT_H_
#define ATHEORY_PLACEMENT_H_

#include <random>
#include <string>
#include <utility>
#include <vector>
#include "wall_geometry.h"

namespace atheory {

enum class CellType { kEndothelial = 0, kSmoothMuscle, kMacrophage, kTCell, kFibroblast };
constexpr int kNumCellTypes = 5;

inline const char* CellTypeName(CellType t) {
  switch (t) {
    case CellType::kEndothelial: return "endothelial";
    case CellType::kSmoothMuscle: return "smooth_muscle";
    case CellType::kMacrophage: return "macrophage";
    case CellType::kTCell: return "t_cell";
    case CellType::kFibroblast: return "fibroblast";
  }
  return "unknown";
}

// Composition per region. Plaque immune ratio from the integrated atlas
// (macrophage 19.9 : T cell 28.9, unsorted carotid medians); the smooth muscle
// share and the adventitial mix are assumptions. Macrophages start in one
// undifferentiated state: subsets and regional patterns are outputs.
inline std::vector<std::pair<CellType, double>> Composition(Region r) {
  switch (r) {
    case Region::kCap: case Region::kShoulderLeft: case Region::kShoulderRight:
    case Region::kPlaqueBase: case Region::kPlaqueFreeWall:
      return {{CellType::kSmoothMuscle, 0.50}, {CellType::kMacrophage, 0.205}, {CellType::kTCell, 0.295}};
    case Region::kMedia:
      return {{CellType::kSmoothMuscle, 1.0}};
    case Region::kAdventitia:
      return {{CellType::kFibroblast, 0.9}, {CellType::kMacrophage, 0.1}};
    default:
      return {};  // lumen, necrotic core, outside
  }
}

struct PlacementParams {
  double density_per_mm3 = 90000;  // assumption: a third of packed tissue
  double slab_um = 20;
  double endothelial_spacing_um = 30;  // along the lumen, assumption
  double endothelial_row_um = 15;      // between rows along z
  unsigned seed = 1;
};

struct PlacedCell { CellType type; double x, y, z; };

inline std::vector<PlacedCell> PlaceCells(const Geometry& g, const PlacementParams& p) {
  std::vector<PlacedCell> out;
  std::mt19937_64 rng(p.seed);
  double R = g.r_out();
  std::uniform_real_distribution<double> ux(-R, R), uz(0, p.slab_um), u01(0, 1);
  double box_mm3 = (2 * R) * (2 * R) * p.slab_um * 1e-9;
  std::poisson_distribution<long> npois(p.density_per_mm3 * box_mm3);
  long n = npois(rng);
  for (long i = 0; i < n; i++) {
    double x = ux(rng), y = ux(rng), z = uz(rng);
    auto mix = Composition(g.Label(x, y));
    if (mix.empty()) continue;
    double q = u01(rng), acc = 0;
    for (auto& t : mix) {
      acc += t.second;
      if (q <= acc) { out.push_back({t.first, x, y, z}); break; }
    }
  }
  int around = static_cast<int>(2 * kPi * g.r_l / p.endothelial_spacing_um);
  for (double z = p.endothelial_row_um / 2; z < p.slab_um; z += p.endothelial_row_um)
    for (int k = 0; k < around; k++) {
      double a = 2 * kPi * k / around;
      out.push_back({CellType::kEndothelial, (g.r_l + 1) * std::sin(a),
                     -g.d + (g.r_l + 1) * std::cos(a), z});
    }
  return out;
}

}  // namespace atheory

#endif  // ATHEORY_PLACEMENT_H_

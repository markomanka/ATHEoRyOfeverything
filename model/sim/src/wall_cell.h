#ifndef VESSEL_WALL_WALL_CELL_H_
#define VESSEL_WALL_WALL_CELL_H_

#include "biodynamo.h"

namespace bdm {
namespace vessel_wall {

// A cell of the vessel wall. Type and region use the enums of
// model/geometry (placement.h, wall_geometry.h) stored as integers.
class WallCell : public Cell {
  BDM_AGENT_HEADER(WallCell, Cell, 1);

 public:
  WallCell() {}
  explicit WallCell(const Real3& position) : Base(position) {}
  virtual ~WallCell() {}

  int GetCellType() const { return cell_type_; }
  void SetCellType(int t) { cell_type_ = t; }
  int GetRegion() const { return region_; }
  void SetRegion(int r) { region_ = r; }
  real_t GetDistanceToCap() const { return distance_to_cap_; }
  void SetDistanceToCap(real_t d) { distance_to_cap_ = d; }

 private:
  int cell_type_ = 0;
  int region_ = 0;
  real_t distance_to_cap_ = -1;
};

}  // namespace vessel_wall
}  // namespace bdm

#endif  // VESSEL_WALL_WALL_CELL_H_

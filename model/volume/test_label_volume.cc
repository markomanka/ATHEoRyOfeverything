// Reads volumes written by generate_volume.py and checks lookups.
//   c++ -std=c++17 -O2 -o test_label_volume test_label_volume.cc
//   ./test_label_volume <healthy volume dir> <collar_5w volume dir>
#include <cstdio>
#include <string>
#include "label_volume.h"

using atheory::LabelVolume;
static int failures = 0;
#define CHECK(cond, ...)                                                        \
  do {                                                                          \
    if (!(cond)) { failures++; std::printf("FAIL: " __VA_ARGS__); std::printf("\n"); } \
  } while (0)

int main(int argc, char** argv) {
  if (argc < 3) { std::printf("usage: %s <healthy dir> <collar_5w dir>\n", argv[0]); return 2; }
  LabelVolume h, c;
  std::string err;
  CHECK(h.Load(argv[1], &err), "load healthy: %s", err.c_str());
  CHECK(c.Load(argv[2], &err), "load collar_5w: %s", err.c_str());
  if (failures) return 1;
  // Healthy wall far from the collar: lumen 125, IEL 127, EEL 152, outer 180 um.
  const double z = 500;
  CHECK(h.LabelName(0, 0, z) == "lumen", "centre is lumen");
  CHECK(h.LabelName(0, 140, z) == "media", "r=140 is media (got %s)", h.LabelName(0, 140, z).c_str());
  CHECK(h.LabelName(170, 0, z) == "adventitia", "r=170 is adventitia");
  CHECK(h.LabelName(0, 200, z) == "outside", "r=200 is outside");
  CHECK(h.Label(0, 0, -50) == h.RegionIndex("outside"), "beyond the volume is outside");
  CHECK(h.DistanceToCap(0, 140, z) < 0, "healthy wall has no cap");
  // Inside the collar the outer radius is limited to 150 um.
  CHECK(h.LabelName(0, 160, 3000) == "outside", "r=160 inside the collar is outside");
  CHECK(h.LabelName(0, 140, 3000) == "adventitia", "r=140 inside the collar is adventitia (got %s)",
        h.LabelName(0, 140, 3000).c_str());
  // The 5-week plaque: some cap exists, distance 0 there and growing away.
  double xmin, xmax, ymin, ymax, zmin, zmax;
  c.Bounds(&xmin, &xmax, &ymin, &ymax, &zmin, &zmax);
  int cap = c.RegionIndex("cap"), found = 0;
  for (double zz = zmin + 2.5; zz < 1600 && !found; zz += 5)
    for (double yy = 0; yy < ymax && !found; yy += 2.5)
      if (c.Label(0, yy, zz) == cap) {
        found = 1;
        CHECK(c.DistanceToCap(0, yy, zz) == 0.0f, "distance 0 in the cap");
        CHECK(c.DistanceToCap(0, yy + 60, zz) > 0.0f, "distance > 0 deeper in the wall");
      }
  CHECK(found, "cap found upstream of the collar");
  CHECK(c.Depth(0, 0, 500) == 0.0f, "depth 0 in the lumen");
  std::printf(failures ? "%d FAILED\n" : "all label-volume tests passed\n", failures);
  return failures ? 1 : 0;
}

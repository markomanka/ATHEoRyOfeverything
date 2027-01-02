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
  // Healthy wall far from the collar, in vivo: lumen 250, IEL 251, EEL 264, outer 280 um.
  const double z = 500;
  CHECK(h.LabelName(0, 0, z) == "lumen", "centre is lumen");
  CHECK(h.LabelName(0, 257, z) == "media", "r=257 is media (got %s)", h.LabelName(0, 257, z).c_str());
  CHECK(h.LabelName(272, 0, z) == "adventitia", "r=272 is adventitia");
  CHECK(h.LabelName(0, 300, z) == "outside", "r=300 is outside");
  CHECK(h.Label(0, 0, -50) == h.RegionIndex("outside"), "beyond the volume is outside");
  CHECK(h.DistanceToCap(0, 257, z) < 0, "healthy wall has no cap");
  // Inside the collar the outer radius is limited to 150 um.
  CHECK(h.LabelName(0, 160, 4500) == "outside", "r=160 inside the collar is outside");
  CHECK(h.LabelName(0, 146, 4500) == "adventitia", "r=146 inside the collar is adventitia (got %s)",
        h.LabelName(0, 146, 4500).c_str());
  // The 5-week plaque: some cap exists, distance 0 there and growing away.
  double xmin, xmax, ymin, ymax, zmin, zmax;
  c.Bounds(&xmin, &xmax, &ymin, &ymax, &zmin, &zmax);
  int cap = c.RegionIndex("cap"), found = 0;
  for (double zz = zmin + 2.5; zz < 3000 && !found; zz += 5)
    for (double yy = 0; yy < ymax && !found; yy += 2.5)
      if (c.Label(0, yy, zz) == cap) {
        found = 1;
        CHECK(c.DistanceToCap(0, yy, zz) == 0.0f, "distance 0 in the cap");
        CHECK(c.DistanceToCap(0, yy + 60, zz) > 0.0f, "distance > 0 deeper in the wall");
      }
  CHECK(found, "cap found upstream of the collar");
  CHECK(c.Depth(0, 0, 500) == 0.0f, "depth 0 in the lumen");
  // Endothelium: a closed sheet on the lumen, over the plaque too.
  auto healthy = h.LumenSurface(), plaque = c.LumenSurface();
  CHECK(healthy.size() > 15000 && healthy.size() < 17000, "%zu endothelial cells on the healthy vessel (about 16,000)", healthy.size());
  CHECK(plaque.size() == healthy.size(), "the plaque keeps its endothelium (%zu)", plaque.size());
  for (const auto& p : healthy)
    if (p.z < 1000) { double r = std::hypot(p.x, p.y); CHECK(r > 244 && r < 258, "endothelial cell at radius %.1f", r); }
  long on_cap = 0;
  for (const auto& p : plaque) on_cap += c.Label(p.x, p.y, p.z) == cap;
  CHECK(on_cap > 100, "%ld endothelial cells over the cap", on_cap);
  std::printf(failures ? "%d FAILED\n" : "all label-volume tests passed\n", failures);
  return failures ? 1 : 0;
}

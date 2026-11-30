// Unit tests for wall_geometry.h. Build and run:
//   c++ -std=c++17 -O2 -o test_wall_geometry test_wall_geometry.cc && ./test_wall_geometry
#include <cstdio>
#include <random>
#include "wall_geometry.h"

using namespace atheory;

static int failures = 0;
#define CHECK(cond, ...)                                    \
  do {                                                      \
    if (!(cond)) { failures++; std::printf("FAIL: " __VA_ARGS__); std::printf("\n"); } \
  } while (0)
static bool Near(double a, double b, double tol) { return std::abs(a - b) <= tol; }

// Stage descriptors agree with scripts/geometry/stages.py (docs/figures/stages.json).
void TestStageDescriptors() {
  auto st = DefaultStages();
  Geometry s0 = BuildStage(st[0]), s2 = BuildStage(st[2]), s3 = BuildStage(st[3]), s4 = BuildStage(st[4]);
  CHECK(Near(s0.rpa(), 0.045, 0.001), "S0 RPA %.3f", s0.rpa());
  CHECK(Near(s2.rpa(), 0.40, 1e-9), "S2 RPA %.3f", s2.rpa());
  CHECK(Near(s2.remodelling(), 1.262, 0.001), "S2 rho %.3f", s2.remodelling());
  CHECK(Near(s2.r_l, 3900, 1e-6), "S2 lumen kept");
  CHECK(Near(CoreFraction(s2), 0.33, 0.01), "S2 core fraction %.3f", CoreFraction(s2));
  CHECK(Near(s3.r_l, 3180, 5), "S3 lumen %.0f", s3.r_l);
  CHECK(Near(CoreFraction(s3), 0.41, 0.01), "S3 core fraction %.3f", CoreFraction(s3));
  CHECK(Near(s4.r_l, 1950, 5), "S4 lumen %.0f", s4.r_l);
  CHECK(Near(CoreFraction(s4), 0.42, 0.005), "S4 core fraction %.3f", CoreFraction(s4));
  CHECK(Near(s4.core / kDeg, 80, 2), "S4 core angle %.1f", s4.core / kDeg);
  CHECK(Near(s4.phi_s / kDeg, 70, 2), "S4 shoulder angle %.1f", s4.phi_s / kDeg);
  CHECK(Near(s2.phi_s / kDeg, 79, 2), "S2 shoulder angle %.1f", s2.phi_s / kDeg);
  CHECK(s0.phi_s == 0 && s0.d == 0, "S0 has no shoulders");
}

// Sampled areas agree with the formulas, and regions tile the section.
void TestAreas() {
  for (auto& spec : DefaultStages()) {
    Geometry g = BuildStage(spec);
    const double step = 10;
    double R = g.r_out();
    std::array<double, kNumRegions> area{};
    for (double x = -R; x <= R; x += step)
      for (double y = -R; y <= R; y += step)
        area[static_cast<int>(g.Label(x, y))] += step * step;
    double lumen = area[0];
    double plaque = 0;
    for (int r = 1; r <= 6; r++) plaque += area[r];
    double media = area[static_cast<int>(Region::kMedia)];
    double tol_rel = 0.01;
    CHECK(Near(lumen, kPi * g.r_l * g.r_l, tol_rel * kPi * g.r_l * g.r_l), "%s lumen area", g.stage.c_str());
    double iel_area = kPi * g.r_iel * g.r_iel;
    CHECK(Near(lumen + plaque, iel_area, tol_rel * iel_area), "%s IEL area", g.stage.c_str());
    double media_exact = kPi * (g.r_eel() * g.r_eel() - g.r_iel * g.r_iel);
    CHECK(Near(media, media_exact, 0.02 * media_exact), "%s media area", g.stage.c_str());
    if (g.core > 0) {
      double cf = area[static_cast<int>(Region::kNecroticCore)] / plaque;
      CHECK(Near(cf, CoreFraction(g), 0.01), "%s core fraction sampled %.3f vs %.3f", g.stage.c_str(), cf, CoreFraction(g));
    }
  }
}

// Shoulders are mirror images; the cap sits between lumen and core.
void TestSymmetryAndOrder() {
  Geometry g = BuildStage(DefaultStages()[4]);
  std::mt19937 rng(1);
  std::uniform_real_distribution<double> u(-g.r_out(), g.r_out());
  int checked = 0;
  for (int i = 0; i < 20000; i++) {
    double x = u(rng), y = u(rng);
    Region a = g.Label(x, y), b = g.Label(-x, y);
    if (a == Region::kShoulderLeft) { CHECK(b == Region::kShoulderRight, "mirror shoulder"); checked++; }
    if (a == Region::kCap || a == Region::kNecroticCore) CHECK(b == a, "mirror cap/core");
  }
  CHECK(checked > 0, "shoulders sampled");
  // Along phi = 0 from the lumen: lumen, cap, core, base, media, adventitia.
  double y0 = -g.d;
  CHECK(g.Label(0, y0 + g.r_l - 1) == Region::kLumen, "order lumen");
  CHECK(g.Label(0, y0 + g.r_l + g.t_cap / 2) == Region::kCap, "order cap");
  CHECK(g.Label(0, y0 + g.r_l + g.t_cap + 50) == Region::kNecroticCore, "order core");
  CHECK(g.Label(0, g.r_iel - g.t_base / 2) == Region::kPlaqueBase, "order base");
  CHECK(g.Label(0, g.r_iel + g.t_media / 2) == Region::kMedia, "order media");
  CHECK(g.Label(0, g.r_eel() + g.t_adventitia / 2) == Region::kAdventitia, "order adventitia");
  CHECK(g.Label(0, -(g.r_iel - 20)) == Region::kPlaqueFreeWall, "plaque-free wall opposite");
}

// Analytic distance to cap matches brute force over sampled cap points.
void TestDistanceToCap() {
  Geometry g = BuildStage(DefaultStages()[4]);
  std::vector<std::array<double, 2>> cap;
  const double step = 4;
  for (double x = -g.r_iel; x <= g.r_iel; x += step)
    for (double y = -g.r_iel; y <= g.r_iel; y += step)
      if (g.Label(x, y) == Region::kCap) cap.push_back({x, y});
  CHECK(!cap.empty(), "cap sampled");
  std::mt19937 rng(2);
  std::uniform_real_distribution<double> u(-g.r_out(), g.r_out());
  double worst = 0;
  for (int i = 0; i < 400; i++) {
    double x = u(rng), y = u(rng);
    if (g.Label(x, y) == Region::kLumen) continue;
    double brute = 1e18;
    for (auto& p : cap) brute = std::min(brute, std::hypot(x - p[0], y - p[1]));
    worst = std::max(worst, std::abs(brute - g.DistanceToCap(x, y)));
  }
  CHECK(worst < 2 * step, "distance to cap error %.1f um", worst);
  CHECK(g.DistanceToCap(0, -g.d + g.r_l + g.t_cap / 2) == 0, "zero inside cap");
  CHECK(BuildStage(DefaultStages()[1]).DistanceToCap(0, 0) < 0, "no cap in S1");
}

// Measuring the geometry from cells recovers the prescribed one.
void TestMeasurement() {
  Geometry g = BuildStage(DefaultStages()[3]);
  std::mt19937 rng(3);
  std::normal_distribution<double> noise(0, 5);
  std::uniform_real_distribution<double> ang(-kPi, kPi), rad(0, 1);
  std::vector<std::array<double, 2>> endo, media;
  for (int i = 0; i < 800; i++) {
    double a = ang(rng);
    endo.push_back({g.r_l * std::sin(a) + noise(rng), -g.d + g.r_l * std::cos(a) + noise(rng)});
  }
  for (int i = 0; i < 20000; i++) {
    double a = ang(rng), r = g.r_iel + rad(rng) * g.t_media;
    media.push_back({r * std::cos(a), r * std::sin(a)});
  }
  Measured m = MeasureGeometry(endo, media);
  CHECK(m.ok, "measurement ran");
  CHECK(Near(m.r_l, g.r_l, 10), "measured lumen %.0f vs %.0f", m.r_l, g.r_l);
  CHECK(Near(m.r_iel, g.r_iel, 25), "measured IEL %.0f vs %.0f", m.r_iel, g.r_iel);
  CHECK(Near(m.d, g.d, 25), "measured offset %.0f vs %.0f", m.d, g.d);
  CHECK(Near(m.rpa, g.rpa(), 0.02), "measured RPA %.3f vs %.3f", m.rpa, g.rpa());
}

int main() {
  TestStageDescriptors();
  TestAreas();
  TestSymmetryAndOrder();
  TestDistanceToCap();
  TestMeasurement();
  for (auto& s : DefaultStages()) {
    Geometry g = BuildStage(s);
    std::printf("%s  RPA %.3f  rho %.3f  e %.2f  lumen %.0f um  core %.0f deg  core fraction %.2f  shoulder %.0f deg\n",
                g.stage.c_str(), g.rpa(), g.remodelling(), g.eccentricity(), g.r_l, g.core / kDeg,
                CoreFraction(g), g.phi_s / kDeg);
  }
  std::printf(failures ? "%d FAILED\n" : "all tests passed\n", failures);
  return failures ? 1 : 0;
}

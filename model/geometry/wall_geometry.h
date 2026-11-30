// Wall cross-section geometry, regions and measurements.
// Cross-section of a stage geometry; see docs/vessel-segment-spec.md. Header-only, no BioDynaMo
// dependency, so it can be tested on its own and used by both the simulation
// and the analysis tools.
//
// Units: micrometres and radians. Vessel centre at (0, 0); the plaque points
// towards +y. The lumen is a circle of radius r_l centred at (0, -d).
// Plaque regions use polar coordinates (rho, phi) around the lumen centre,
// phi = 0 pointing at the plaque, phi > 0 towards +x.
#ifndef ATHEORY_WALL_GEOMETRY_H_
#define ATHEORY_WALL_GEOMETRY_H_

#include <algorithm>
#include <array>
#include <cmath>
#include <limits>
#include <string>
#include <vector>

namespace atheory {

constexpr double kPi = 3.14159265358979323846;
constexpr double kDeg = kPi / 180.0;

// ---------------------------------------------------------------- parameters
// Wall constants. Sources in references/reference_register.csv.
struct WallParams {
  double t_intima = 90;            // Gamble 1993, verified
  double t_media = 610;            // Gamble 1993, verified
  double t_adventitia = 350;       // Gamble 1993, verified
  double lumen_healthy = 3900;     // Schulte-Altedorneburg 2001, tool-extracted
  double rpa_end_of_compensation = 0.40;  // Glagov 1987, verified (coronary)
  double shoulder_width = 20 * kDeg;      // assumption
  double core_fraction_target = 0.42;     // Funaki 2011, non-mobile plaques
};

// Inputs that define one developmental stage.
struct StageSpec {
  std::string name;
  double rpa;          // relative plaque area; < 0 means healthy wall
  bool lumen_kept;     // true while outward remodelling compensates
  double eccentricity; // 0 concentric .. 1 plaque-free wall reduced to t_intima
  double core_deg;     // core angle in degrees; < 0 means fit to target
  double t_cap;        // cap thickness
  double t_base;       // plaque tissue left between core and IEL
};

// The five stages of the specification. S1, S3 and S4 sizes are illustrative.
inline std::vector<StageSpec> DefaultStages() {
  return {{"S0", -1, true, 0.0, 0, 0, 0},
          {"S1", 0.15, true, 1.0, 0, 0, 0},
          {"S2", 0.40, true, 1.0, 90, 500, 250},
          {"S3", 0.60, false, 0.85, 90, 300, 250},
          {"S4", 0.85, false, 0.70, -1, 100, 200}};
}

// ------------------------------------------------------------------ regions
enum class Region {
  kLumen = 0,
  kCap,
  kNecroticCore,
  kShoulderLeft,   // phi < 0, towards -x
  kShoulderRight,  // phi > 0, towards +x
  kPlaqueBase,
  kPlaqueFreeWall,  // remaining intima / plaque tissue
  kMedia,
  kAdventitia,
  kOutside
};

inline const char* RegionName(Region r) {
  switch (r) {
    case Region::kLumen: return "lumen";
    case Region::kCap: return "cap";
    case Region::kNecroticCore: return "necrotic_core";
    case Region::kShoulderLeft: return "shoulder_left";
    case Region::kShoulderRight: return "shoulder_right";
    case Region::kPlaqueBase: return "plaque_base";
    case Region::kPlaqueFreeWall: return "plaque_free_wall";
    case Region::kMedia: return "media";
    case Region::kAdventitia: return "adventitia";
    case Region::kOutside: return "outside";
  }
  return "unknown";
}

constexpr int kNumRegions = 10;

// ----------------------------------------------------------------- geometry
struct Geometry {
  std::string stage;
  double r_iel = 0, r_l = 0, d = 0;    // IEL radius, lumen radius, lumen offset
  double core = 0;                     // core angle (full width)
  double t_cap = 0, t_base = 0;
  double phi_s = 0;                    // shoulder centre angle
  double shoulder_width = 0;
  double t_intima = 0, t_media = 0, t_adventitia = 0;
  double r_iel0 = 0;                   // healthy IEL radius, for rho

  double r_eel() const { return r_iel + t_media; }
  double r_out() const { return r_eel() + t_adventitia; }
  double rpa() const { return 1.0 - (r_l * r_l) / (r_iel * r_iel); }
  double remodelling() const { return r_iel / r_iel0; }
  double eccentricity() const {
    double room = r_iel - t_intima - r_l;
    return room > 0 ? d / room : 0.0;
  }

  // Lumen-centred polar coordinates of a point.
  void LumenPolar(double x, double y, double* rho, double* phi) const {
    double dy = y + d;
    *rho = std::hypot(x, dy);
    *phi = std::atan2(x, dy);
  }

  // Distance from the lumen centre to the IEL along direction phi.
  double RhoIEL(double phi) const {
    // Lumen centre c = (0, -d); direction v = (sin phi, cos phi).
    double b = -d * std::cos(phi);           // v . c
    double cc = d * d - r_iel * r_iel;       // |c|^2 - R^2
    return -b + std::sqrt(b * b - cc);
  }

  Region Label(double x, double y) const {
    double rho, phi;
    LumenPolar(x, y, &rho, &phi);
    if (rho < r_l) return Region::kLumen;
    double r = std::hypot(x, y);
    if (r >= r_out()) return Region::kOutside;
    if (r >= r_eel()) return Region::kAdventitia;
    if (r >= r_iel) return Region::kMedia;
    double half = core / 2;
    if (core > 0 && std::abs(phi) <= half) {
      if (rho < r_l + t_cap) return Region::kCap;
      if (rho < RhoIEL(phi) - t_base) return Region::kNecroticCore;
    }
    if (d > 0 && std::abs(std::abs(phi) - phi_s) <= shoulder_width / 2)
      return phi < 0 ? Region::kShoulderLeft : Region::kShoulderRight;
    if (core > 0 && std::abs(phi) <= half) return Region::kPlaqueBase;
    return Region::kPlaqueFreeWall;
  }

  // Shortest distance from (x, y) to the cap region; 0 inside the cap.
  // Returns -1 when the stage has no cap.
  double DistanceToCap(double x, double y) const {
    if (core <= 0 || t_cap <= 0) return -1;
    double rho, phi;
    LumenPolar(x, y, &rho, &phi);
    double half = core / 2, r_in = r_l, r_outc = r_l + t_cap;
    if (std::abs(phi) <= half) {
      if (rho < r_in) return r_in - rho;
      if (rho > r_outc) return rho - r_outc;
      return 0.0;
    }
    // Outside the angular range: nearest point lies on one of the two radial
    // edges of the sector (distance grows with angular separation).
    double best = std::numeric_limits<double>::max();
    for (double a : {half, -half}) {
      double ux = std::sin(a), uy = std::cos(a);
      double px = x, py = y + d;  // point relative to lumen centre
      double t = std::clamp(px * ux + py * uy, r_in, r_outc);
      best = std::min(best, std::hypot(px - t * ux, py - t * uy));
    }
    return best;
  }
};

// Plaque thickness measured outward from the lumen.
inline double PlaqueThickness(const Geometry& g, double phi) {
  return g.RhoIEL(phi) - g.r_l;
}

// Share of the plaque area occupied by the core (numerical integration).
inline double CoreFraction(const Geometry& g) {
  if (g.core <= 0) return 0.0;
  const int n = 2000;
  double h = g.core / 2, sum = 0, step = g.core / n;
  for (int i = 0; i <= n; i++) {
    double p = -h + i * step;
    double outer = g.RhoIEL(p) - g.t_base, inner = g.r_l + g.t_cap;
    double v = std::max(outer * outer - inner * inner, 0.0) / 2;
    sum += (i == 0 || i == n) ? v / 2 : v;
  }
  double plaque = kPi * (g.r_iel * g.r_iel - g.r_l * g.r_l);
  return sum * step / plaque;
}

// Pasterkamp 1999: shoulder where plaque thickness changes fastest.
inline double ShoulderAngle(const Geometry& g) {
  if (g.d <= 0) return 0.0;
  const int n = 3600;
  double best = 0, best_phi = 0;
  for (int i = 1; i < n; i++) {
    double p = kPi * i / n, dp = kPi / n;
    double grad = std::abs(PlaqueThickness(g, p + dp) - PlaqueThickness(g, p - dp)) / (2 * dp);
    if (grad > best) { best = grad; best_phi = p; }
  }
  return best_phi;
}

inline Geometry BuildStage(const StageSpec& s, const WallParams& w = WallParams()) {
  Geometry g;
  g.stage = s.name;
  g.t_intima = w.t_intima;
  g.t_media = w.t_media;
  g.t_adventitia = w.t_adventitia;
  g.shoulder_width = w.shoulder_width;
  g.r_iel0 = w.lumen_healthy + w.t_intima;
  if (s.rpa < 0) {
    g.r_iel = g.r_iel0;
    g.r_l = w.lumen_healthy;
  } else if (s.lumen_kept) {
    g.r_iel = w.lumen_healthy / std::sqrt(1 - s.rpa);
    g.r_l = w.lumen_healthy;
  } else {
    g.r_iel = w.lumen_healthy / std::sqrt(1 - w.rpa_end_of_compensation);
    g.r_l = g.r_iel * std::sqrt(1 - s.rpa);
  }
  g.d = s.eccentricity * std::max(g.r_iel - w.t_intima - g.r_l, 0.0);
  g.t_cap = s.t_cap;
  g.t_base = s.t_base;
  if (s.core_deg >= 0) {
    g.core = s.core_deg * kDeg;
  } else {  // fit the core angle to the target core fraction
    double best_err = 1e9, best = 0;
    for (int a = 40; a < 300; a += 1) {
      g.core = a * kDeg;
      double err = std::abs(CoreFraction(g) - w.core_fraction_target);
      if (err < best_err) { best_err = err; best = g.core; }
    }
    g.core = best;
  }
  g.phi_s = ShoulderAngle(g);
  return g;
}

// ------------------------------------------------------------- measurement
// Algebraic (Kasa) circle fit; returns false with fewer than 3 points.
struct Circle { double cx = 0, cy = 0, r = 0; };

inline bool FitCircle(const std::vector<std::array<double, 2>>& pts, Circle* out) {
  if (pts.size() < 3) return false;
  // Solve least squares for x^2 + y^2 + A x + B y + C = 0.
  double sx = 0, sy = 0, sxx = 0, syy = 0, sxy = 0, sz = 0, sxz = 0, syz = 0;
  double n = static_cast<double>(pts.size());
  for (auto& p : pts) {
    double x = p[0], y = p[1], z = x * x + y * y;
    sx += x; sy += y; sxx += x * x; syy += y * y; sxy += x * y;
    sz += z; sxz += x * z; syz += y * z;
  }
  // Normal equations M [A B C]^T = -[sxz syz sz]^T
  double m[3][4] = {{sxx, sxy, sx, -sxz}, {sxy, syy, sy, -syz}, {sx, sy, n, -sz}};
  for (int i = 0; i < 3; i++) {  // Gauss-Jordan with partial pivoting
    int piv = i;
    for (int k = i + 1; k < 3; k++)
      if (std::abs(m[k][i]) > std::abs(m[piv][i])) piv = k;
    for (int j = 0; j < 4; j++) std::swap(m[i][j], m[piv][j]);
    if (std::abs(m[i][i]) < 1e-12) return false;
    for (int k = 0; k < 3; k++) {
      if (k == i) continue;
      double f = m[k][i] / m[i][i];
      for (int j = i; j < 4; j++) m[k][j] -= f * m[i][j];
    }
  }
  double A = m[0][3] / m[0][0], B = m[1][3] / m[1][1], C = m[2][3] / m[2][2];
  out->cx = -A / 2;
  out->cy = -B / 2;
  double r2 = out->cx * out->cx + out->cy * out->cy - C;
  if (r2 <= 0) return false;
  out->r = std::sqrt(r2);
  return true;
}

// Inner envelope of a ring of points: in each angular bin around (cx, cy)
// keep the point closest to the centre. Used to find the IEL from media cells.
inline std::vector<std::array<double, 2>> InnerEnvelope(
    const std::vector<std::array<double, 2>>& pts, double cx, double cy, int bins = 72) {
  std::vector<double> best(bins, std::numeric_limits<double>::max());
  std::vector<std::array<double, 2>> pick(bins);
  std::vector<bool> has(bins, false);
  for (auto& p : pts) {
    double dx = p[0] - cx, dy = p[1] - cy;
    double a = std::atan2(dy, dx) + kPi;
    int b = std::min(bins - 1, static_cast<int>(a / (2 * kPi) * bins));
    double r = std::hypot(dx, dy);
    if (r < best[b]) { best[b] = r; pick[b] = p; has[b] = true; }
  }
  std::vector<std::array<double, 2>> out;
  for (int b = 0; b < bins; b++)
    if (has[b]) out.push_back(pick[b]);
  return out;
}

// Descriptors measured from cells, the same way for model and histology:
// lumen circle from endothelial cells, IEL from the inner envelope of media cells.
struct Measured {
  bool ok = false;
  double r_l = 0, r_iel = 0, d = 0, rpa = 0;
  double lumen_cx = 0, lumen_cy = 0, iel_cx = 0, iel_cy = 0;
};

inline Measured MeasureGeometry(const std::vector<std::array<double, 2>>& endothelium,
                                const std::vector<std::array<double, 2>>& media) {
  Measured m;
  Circle lum, iel;
  if (!FitCircle(endothelium, &lum)) return m;
  // First guess of the vessel centre: centre of all media cells.
  double cx = 0, cy = 0;
  for (auto& p : media) { cx += p[0]; cy += p[1]; }
  if (media.empty()) return m;
  cx /= media.size();
  cy /= media.size();
  if (!FitCircle(InnerEnvelope(media, cx, cy), &iel)) return m;
  m.ok = true;
  m.r_l = lum.r;
  m.r_iel = iel.r;
  m.lumen_cx = lum.cx; m.lumen_cy = lum.cy;
  m.iel_cx = iel.cx; m.iel_cy = iel.cy;
  m.d = std::hypot(lum.cx - iel.cx, lum.cy - iel.cy);
  m.rpa = 1.0 - (lum.r * lum.r) / (iel.r * iel.r);
  return m;
}

// Area of plaque tissue (inside the IEL, outside the lumen) in each band of
// distance to the cap, by grid sampling. Needed to turn cell counts per band
// into densities. bin_edges in micrometres, ascending.
inline std::vector<double> BandAreas(const Geometry& g, const std::vector<double>& bin_edges,
                                     double step = 5.0) {
  std::vector<double> area(bin_edges.size() > 0 ? bin_edges.size() - 1 : 0, 0.0);
  double R = g.r_iel;
  for (double x = -R; x <= R; x += step) {
    for (double y = -R; y <= R; y += step) {
      if (std::hypot(x, y) >= R) continue;
      Region reg = g.Label(x, y);
      if (reg == Region::kLumen) continue;
      double dist = g.DistanceToCap(x, y);
      if (dist < 0) continue;
      for (size_t b = 0; b + 1 < bin_edges.size(); b++)
        if (dist >= bin_edges[b] && dist < bin_edges[b + 1]) { area[b] += step * step; break; }
    }
  }
  return area;
}

}  // namespace atheory

#endif  // ATHEORY_WALL_GEOMETRY_H_

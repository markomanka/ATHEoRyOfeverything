// Reader for label volumes written by model/volume/generate_volume.py (or by
// a converter from imaged geometries): region label, 3D distance to the cap
// and depth below the lumen surface, looked up at any position.
//
// Header-only, C++17, no dependencies. Files in the volume folder:
//   volume.txt            shape_zxy, voxel_um, origin_zxy_um, regions
//   labels.u8             uint8, index [z][x][y]
//   distance_to_cap.f32   float32 little-endian, -1 where the stage has no cap
//   depth.f32             float32 little-endian
#ifndef ATHEORY_LABEL_VOLUME_H_
#define ATHEORY_LABEL_VOLUME_H_

#include <cmath>
#include <cstdint>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>

namespace atheory {

class LabelVolume {
 public:
  bool Load(const std::string& dir, std::string* error = nullptr) {
    std::ifstream meta(dir + "/volume.txt");
    if (!meta) return Fail(error, "cannot open " + dir + "/volume.txt");
    std::string line;
    while (std::getline(meta, line)) {
      std::istringstream in(line);
      std::string key;
      in >> key;
      if (key == "shape_zxy") in >> nz_ >> nx_ >> ny_;
      else if (key == "voxel_um") in >> voxel_;
      else if (key == "origin_zxy_um") in >> z0_ >> x0_ >> y0_;
      else if (key == "regions") {
        regions_.clear();
        std::string r;
        while (in >> r) regions_.push_back(r);
      }
    }
    if (nz_ <= 0 || nx_ <= 0 || ny_ <= 0 || voxel_ <= 0 || regions_.empty())
      return Fail(error, "incomplete volume.txt");
    outside_ = RegionIndex("outside");
    const size_t n = static_cast<size_t>(nz_) * nx_ * ny_;
    return ReadRaw(dir + "/labels.u8", &labels_, n, error) &&
           ReadRaw(dir + "/distance_to_cap.f32", &distance_, n, error) &&
           ReadRaw(dir + "/depth.f32", &depth_, n, error);
  }

  // Region index at a position; "outside" beyond the volume.
  int Label(double x, double y, double z) const {
    long i = Index(x, y, z);
    return i < 0 ? outside_ : labels_[i];
  }
  const std::string& LabelName(double x, double y, double z) const {
    return regions_[Label(x, y, z)];
  }
  // 3D distance to the cap in micrometres; -1 beyond the volume or without a cap.
  float DistanceToCap(double x, double y, double z) const {
    long i = Index(x, y, z);
    return i < 0 ? -1.0f : distance_[i];
  }
  // Distance below the lumen surface in micrometres; 0 in the lumen.
  float Depth(double x, double y, double z) const {
    long i = Index(x, y, z);
    return i < 0 ? -1.0f : depth_[i];
  }
  int RegionIndex(const std::string& name) const {
    for (size_t i = 0; i < regions_.size(); i++)
      if (regions_[i] == name) return static_cast<int>(i);
    return -1;
  }
  const std::vector<std::string>& Regions() const { return regions_; }
  double Voxel() const { return voxel_; }
  // Extent along each axis: [min, max) in micrometres.
  void Bounds(double* xmin, double* xmax, double* ymin, double* ymax, double* zmin,
              double* zmax) const {
    *xmin = x0_; *xmax = x0_ + nx_ * voxel_;
    *ymin = y0_; *ymax = y0_ + ny_ * voxel_;
    *zmin = z0_; *zmax = z0_ + nz_ * voxel_;
  }

 private:
  long Index(double x, double y, double z) const {
    long iz = static_cast<long>(std::floor((z - z0_) / voxel_));
    long ix = static_cast<long>(std::floor((x - x0_) / voxel_));
    long iy = static_cast<long>(std::floor((y - y0_) / voxel_));
    if (iz < 0 || iz >= nz_ || ix < 0 || ix >= nx_ || iy < 0 || iy >= ny_) return -1;
    return (iz * nx_ + ix) * ny_ + iy;
  }
  template <typename T>
  static bool ReadRaw(const std::string& path, std::vector<T>* out, size_t n, std::string* error) {
    std::ifstream f(path, std::ios::binary);
    if (!f) return Fail(error, "cannot open " + path);
    out->resize(n);
    f.read(reinterpret_cast<char*>(out->data()), static_cast<std::streamsize>(n * sizeof(T)));
    if (static_cast<size_t>(f.gcount()) != n * sizeof(T)) return Fail(error, "short file " + path);
    return true;
  }
  static bool Fail(std::string* error, const std::string& msg) {
    if (error) *error = msg;
    return false;
  }

  long nz_ = 0, nx_ = 0, ny_ = 0;
  double voxel_ = 0, z0_ = 0, x0_ = 0, y0_ = 0;
  int outside_ = -1;
  std::vector<std::string> regions_;
  std::vector<uint8_t> labels_;
  std::vector<float> distance_;
  std::vector<float> depth_;
};

}  // namespace atheory

#endif  // ATHEORY_LABEL_VOLUME_H_

# Model

See `docs/model-notes.md` for the design and `docs/data-format.md` for the
per-cell output format.

Geometry tests and the synthetic sampler need only a C++17 compiler:

```bash
cd model/geometry && mkdir -p build
c++ -std=c++17 -O2 -o build/test_wall_geometry test_wall_geometry.cc && build/test_wall_geometry
c++ -std=c++17 -O2 -o build/section_sample section_sample.cc
build/section_sample --stage S4 --cells build/cells.csv --bands build/bands.csv
python ../../analysis/distance_profiles.py --cells build/cells.csv --bands build/bands.csv --out build/profile.csv
```

The simulation needs the BioDynaMo fork (`-Dnuma=OFF` when BioDynaMo was built
without libnuma); it reads `wall.cfg` from the
directory it runs in and writes per-cell tables to its output folder:

```bash
cd model/sim && mkdir -p build && cd build && cmake .. -Dnuma=OFF && make -j4
cd .. && ./build/vessel_wall    # run from model/sim, where wall.cfg is
```

# Model

See `docs/model-notes.md` for the design and `docs/data-format.md` for the
per-cell output format and the label-volume files.

Geometry tests and the synthetic cross-section sampler need only a C++17 compiler:

```bash
cd model/geometry && mkdir -p build
c++ -std=c++17 -O2 -o build/test_wall_geometry test_wall_geometry.cc && build/test_wall_geometry
c++ -std=c++17 -O2 -o build/section_sample section_sample.cc
build/section_sample --stage S4 --cells build/cells.csv --bands build/bands.csv
python ../../analysis/distance_profiles.py --cells build/cells.csv --bands build/bands.csv --out build/profile.csv
```

3D label volumes need numpy and scipy:

```bash
python model/volume/test_volume.py model/volume/build
python model/volume/generate_volume.py --preset collar_5w --out model/sim/volume/collar_5w
```

The simulation needs the BioDynaMo skunkworks fork (v1.07 or later). It reads
`wall.cfg` from the directory it runs in, or the file named by
`ATHEORY_CONFIG`, and writes per-cell tables to its output folder:

```bash
cd model/sim && mkdir -p build && cd build && cmake .. && make -j4
cd .. && ./build/vessel_wall                              # thin-slab harness
ATHEORY_CONFIG=wall3d.cfg ./build/vessel_wall             # 3D label volume
```

The volume is at in vivo size. Virtual sections of a 3D run are deformed to
what a slide shows under a histology protocol (`model/volume/deformation.py`)
and measured like slides; `--from` and `--to` are positions along the living
vessel, `--every` is the spacing on the processed block:

```bash
python analysis/virtual_section.py --volume model/sim/volume/collar_5w \
  --cells model/sim/output/vessel_wall/cells_step_000010.csv \
  --from 1000 --to 3000 --every 100 --protocol immersion_paraffin --out sections.csv
python analysis/distance_profiles.py --cells sections.csv --out profile.csv
```

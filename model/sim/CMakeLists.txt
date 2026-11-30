# Vessel wall simulation on the BioDynaMo fork (github.com/markomanka/biodynamo).
cmake_minimum_required(VERSION 3.19.3)
project(vessel_wall)

find_package(BioDynaMo REQUIRED)
include(${BDM_USE_FILE})
include_directories("src" "../geometry" "../volume")

file(GLOB_RECURSE HEADERS src/*.h ../geometry/*.h ../volume/*.h)
file(GLOB_RECURSE SOURCES src/*.cc)

bdm_add_executable(vessel_wall
                   HEADERS ${HEADERS}
                   SOURCES ${SOURCES}
                   LIBRARIES ${BDM_REQUIRED_LIBRARIES})

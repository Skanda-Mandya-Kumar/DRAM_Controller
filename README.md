# DRAM_Controller

Educational Python architecture reference model.

## Architecture and algorithm

Request → bank availability → row hit or miss → completion

```text
Request → bank availability → row hit or miss → completion
```

## Run locally

Python 3.10 or newer; standard library only.

```bash
git clone https://github.com/Skanda-Mandya-Kumar/DRAM_Controller.git
cd DRAM_Controller
python demo.py
python -m unittest discover -v
```

## Files and configuration

- model.py: simulation API; parameters are passed through constructors or functions.
- demo.py: example workload; modify its arguments to explore the model.
- test_model.py: deterministic reference test.
- docs/architecture.md: planned broader design.
- .github/workflows/tests.yml: CI test configuration.

## Scope and limitations

Single bank; simplified activation, precharge and CAS timing. No refresh or JEDEC compliance. No benchmarking or hardware validation is claimed. Broader architecture features are planned, not implemented.

## C++17 implementation

The Python reference model remains at the repository root (`model.py`, `demo.py`, `test_model.py`). The independent C++ implementation is in `cpp/main.cpp`, with `cpp/CMakeLists.txt` for building. Both demonstrate single-bank row timing; C++ uses fixed default timing values.

Requires C++17 and CMake 3.16+:

```bash
cmake -S cpp -B build
cmake --build build
./build/simulator
```

Alternatively use `g++ -std=c++17 -O2 cpp/main.cpp -o simulator && ./simulator`. Edit the C++ example workload in `cpp/main.cpp`. C++ build execution has not been verified.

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

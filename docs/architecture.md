# DRAM controller

Status: planned architecture; implementation and validation pending.

## Data flow

```text
Requests → address mapping → scheduler → banks → completion
```

## Metrics

Latency, row hits, bandwidth.

## Validation strategy

Use deterministic synthetic workloads, hand-computed reference cases, boundary tests and reproducible parameter sweeps. Distinguish modeled estimates from hardware measurements. Document assumptions and unsupported features before reporting results.

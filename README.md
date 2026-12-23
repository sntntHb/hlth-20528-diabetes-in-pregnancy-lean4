# HLTH-20528: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20528: Diabetes in Pregnancy 100 Years After Insulin, Perinatal Risk, and Maternal Access

[![Verify Lean 4](https://github.com/sntntHb/hlth-20528-diabetes-in-pregnancy-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20528-diabetes-in-pregnancy-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25514218.svg)](https://doi.org/10.5281/zenodo.25514218)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20528** (Ravi Retnakaran, *"Diabetes in pregnancy 100 years after the discovery of insulin: Hot topics and open questions to be addressed in the coming years"*, *Metabolism*, 2021, `doi:10.1016/j.metabol.2021.154772`).

## Verification
```bash
lean -o DiabetesInPregnancyResolution.olean DiabetesInPregnancyResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25514218`](https://doi.org/10.5281/zenodo.25514218)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25514216`](https://doi.org/10.5281/zenodo.25514216)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.

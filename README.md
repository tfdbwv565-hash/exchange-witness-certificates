# Exchange and Witness Certificates

An English research note on restricted observations, finite conflict certificates, and approximate certificates in Hilbert spaces.

- [Research report](REPORT.md)
- [Author-side technical review and prior-art audit](REVIEW.md)
- [Partial Lean formalization](ExchangeCore.lean)

## Reproduce the checks

Run the following from the repository root with Lean 4.36.0 and Python 3.

```sh
lean ExchangeCore.lean
python exchange_certificates.py
python cross_domain_checks.py
python quantifier_spectrum.py
```

The Lean file checks two supporting lemmas. The Python scripts exercise finite examples and do not replace the general proofs. The note has not been independently refereed and makes no priority claim.

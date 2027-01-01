# DriftGuard-IoT research release v1.0.0

This release accompanies *DriftGuard-IoT: Drift-Aware Intrusion Detection with Delayed Labels for Resource-Constrained IoT Edge Gateways*. The two archives cover the Python simulation and its synthetic results. The portal, presentations, manuscript, third-party datasets and trained models are outside this release.

Run `python research-release/build.py` with Python 3.11 from a clean repository checkout at the source revision below plus this directory. The builder checks the pinned inputs and writes two archives to `dist/`. Extract each into a separate directory. Verify each extracted archive with `sha256sum -c SHA256SUMS` or `shasum -a 256 -c SHA256SUMS` on macOS.

- **Software** — DriftGuard-IoT: Python Software for Drift-Aware Intrusion Detection with Delayed Labels. MIT applies to the exported software. The research release version is independent of the upstream Python package version 0.0.1.
- **Dataset** — DriftGuard-IoT: Synthetic Stream Evaluation Results for Delayed-Label Intrusion Detection. CC BY 4.0 applies to the exported dataset. It includes 150 run records, policy and classifier summaries, recovery ratios, host benchmarks, explanation statistics and engineering calculations.

Creators for both archives, in citation order

1. Arun Kumar Gharami, Florida Atlantic University, https://orcid.org/0009-0001-5302-0377
2. Mohammad Nasir Uddin, Westcliff University
3. Ankith Gajam, Florida Atlantic University

Source revision https://github.com/Arungharami/DriftGuard-IoT/tree/7db1e4ed603eaf9b2ddd20b4d2be6c3b64afa54c

The eight result files also match revision 2fce8b55707156ebc604abe6edd40d253c4fbad4. The export replaces the repository README with usage instructions and sets the archive's creator and license metadata in pyproject.toml. Git history and original package credits remain available at the source revision. Licenses here cover only the designated archives.

## Publication checklist

Check for an existing Zenodo record or enabled GitHub archiving before creating a new record. Use separate software and dataset records. Reserve both DOIs and link them as related works. Record the actual publication date, version 1.0.0 and keywords IoT security, concept drift, delayed labels, synthetic data and edge computing. Verify the final archive checksums before publishing. Add the registered DOIs to the GitHub release notes.

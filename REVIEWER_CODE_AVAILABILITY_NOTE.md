# Code Availability Note for Review

This repository is prepared as a public reproducibility package for the manuscript:

**Wind Power Forecasting Method Based on RANSAC Data Cleaning and CNN-GRU Model**

## Publicly available for review

The repository provides:

- Public baseline cleaning scripts and parameter files.
- Public baseline forecasting scripts and parameter files.
- Data schema and chronological split protocol.
- Metric definitions and reproducibility manifest.
- Public interfaces for the protected method.
- Dependency list and packaging/checksum helper scripts.

These materials allow reviewers to inspect the experimental protocol, hyperparameters, metric definitions, data requirements, and public baseline implementations.

## Protected during patent application

The claim-critical implementation details of the proposed protected method are not released in source-code form while the patent application is in progress. The protected folder therefore exposes only the high-level interface and guarded entry points.

This release policy is intended to balance two requirements:

1. Provide sufficient material for scientific review and reproducibility checks.
2. Avoid premature public disclosure of claim-critical implementation details before patent protection is secured.

## Suggested wording for the response letter

The full public reproducibility package, including parameter files, data schema, public baseline implementations, and protected-method public interfaces, has been made available at this GitHub repository. To avoid premature disclosure of claim-critical implementation details during the ongoing patent application, the core protected method is released as an inspectable interface with guarded execution, while all non-protected baseline code and experimental configuration files are publicly provided.

# Protein Embedding Explorer

    Protein-family clustering workflow with ESM-2-ready scripts and precomputed demo embeddings.

    ## Dataset

    Synthetic protein-family metadata plus an adapter design for public UniProt downloads.

    ## Methods

    - Sequence metadata table
- Embedding matrix
- 2D projection for clustering
- Nearest-neighbor ready coordinates

    ## Reproduce

    ```bash
    python scripts/run_pipeline.py
    ```

    ## Outputs

    - `data/proteins.csv`
- `outputs/protein_embeddings.npy`
- `outputs/embedding_coordinates.csv`
- `figures/embedding_map.svg`

    ## Analysis Report

    Open `reports/analysis_report.html` for the full hypothesis, data provenance,
    process, outputs, and interpretation narrative.

    ## Portfolio Note

    This repository uses public or synthetic demonstration data only. It is
    intended to show reproducible computational biology and AI/ML workflow
    design without relying on confidential or employer-owned material.

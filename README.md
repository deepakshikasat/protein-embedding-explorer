# Protein Embedding Explorer

Upgraded from synthetic proteins to **real public UniProt human proteins** across GPCR, kinase, cytokine, and complement examples. The current projection uses transparent amino-acid composition features so it runs lightweight; the repo remains structured for replacing those features with ESM-2 embeddings.

## Reproduce

```bash
python scripts/run_pipeline.py
```

## Outputs

- `data/uniprot_proteins.csv`
- `outputs/sequence_features.csv`
- `outputs/embedding_coordinates.csv`
- `figures/embedding_map.svg`

## Analysis Report

Open `reports/analysis_report.html` for the hypothesis, public data provenance, process, outputs, and interpretation.

## Portfolio Note

This repository uses public data sources or clearly labelled synthetic demonstration data only. No employer-owned or confidential data are included.

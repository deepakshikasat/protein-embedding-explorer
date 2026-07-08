from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1]
print(pd.read_csv(root / "data/uniprot_proteins.csv")[["protein_id", "gene", "family", "length"]])

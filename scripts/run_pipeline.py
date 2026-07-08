from pathlib import Path
import pandas as pd, numpy as np
root=Path(__file__).resolve().parents[1]
print(pd.read_csv(root/'outputs/embedding_coordinates.csv').head())
print(np.load(root/'outputs/protein_embeddings.npy').shape)

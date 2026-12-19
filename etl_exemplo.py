import pandas as pd

# Extract
df = pd.read_csv("chamados.csv")

# Transform
df = df.drop_duplicates()

# Load
df.to_csv("chamados_limpos.csv", index=False)

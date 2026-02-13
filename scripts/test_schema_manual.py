from src.data.loaders import load_csv
from src.data.schema import validate_dataframe

df = load_csv("artifacts/sample_data/bad.csv")
clean = validate_dataframe(df)

print(clean)

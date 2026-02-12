from src.data.loaders import load_csv, load_json, load_image_folder

df = load_csv("artifacts/sample_data/sample.csv")
print(df.head())

data = load_json("artifacts/sample_data/sample.json")
print(data)

imgs = load_image_folder("artifacts/sample_images")
print(len(imgs))

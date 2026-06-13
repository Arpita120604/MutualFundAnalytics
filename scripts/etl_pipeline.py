import pandas as pd
print(pd.__version__)
import os

raw_folder = "data/raw"
processed_folder = "data/processed"

os.makedirs(processed_folder, exist_ok=True)

for file in os.listdir(raw_folder):

    if file.endswith(".csv"):

        path = os.path.join(raw_folder, file)

        try:
            df = pd.read_csv(path)

            # Remove duplicates
            df = df.drop_duplicates()

            # Convert date column
            if "date" in df.columns:
                df["date"] = pd.to_datetime(
                    df["date"],
                    dayfirst=True,
                    errors="coerce"
                )

            output_path = os.path.join(
                processed_folder,
                file
            )

            df.to_csv(output_path, index=False)

            print(f"Processed: {file}")

        except Exception as e:
            print(f"Error processing {file}: {e}")
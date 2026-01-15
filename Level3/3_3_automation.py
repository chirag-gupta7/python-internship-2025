import pandas as pd

def automated_data_processing(input_file, output_file):
    # Load data from a CSV file
    df = pd.read_csv(input_file)

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Fill missing numeric values with column mean
    numeric_cols = df.select_dtypes(include=['number']).columns
    for col in numeric_cols:
        mean_val = df[col].mean()
        df[col] = df[col].fillna(mean_val)

    # Fill missing categorical values with the mode (most frequent value)
    categorical_cols = df.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        mode_val = df[col].mode()
        if not mode_val.empty:
            df[col] = df[col].fillna(mode_val[0])

    # Save the cleaned data to a new CSV file
    df.to_csv(output_file, index=False)
    print(f"Data processing complete. Cleaned data saved to {output_file}")

# Usage
if __name__ == "__main__":
    input_path = input("Enter input CSV file path: ")
    output_path = input("Enter output CSV file path: ")
    automated_data_processing(input_path, output_path)

import csv

# Custom exception for invalid CSV format
class InvalidCSVFormatError(Exception):
    def __init__(self, row):
        super().__init__(f"Invalid CSV format in row: {row}")

# Function to log invalid CSV rows
def log_invalid_row(row, error):
    with open("csv_upload_errors.log", "a") as f:
        f.write(f"{type(error).__name__}: {error} | Row: {row}\n")

# Function to upload and validate CSV
def csv_data_uploader():
    filename = input("Enter CSV filename: ")
    file = None
    valid_data = []

    try:
        try:
            file = open(filename, newline="")
            reader = csv.reader(file)
        except FileNotFoundError as fnf:
            print(f"Error: File '{filename}' not found.")
            return
        except Exception as e:
            print(f"Error opening file: {e}")
            return

        try:
            for row in reader:
                # Example validation: row must have exactly 3 columns and all numeric values in last two columns
                try:
                    if len(row) != 3:
                        raise InvalidCSVFormatError(row)
                    name = row[0]
                    val1 = float(row[1])
                    val2 = float(row[2])
                    valid_data.append((name, val1, val2))
                except (ValueError, InvalidCSVFormatError) as e:
                    print(f"Invalid row skipped: {row} | Error: {e}")
                    log_invalid_row(row, e)
        except csv.Error as e:
            print(f"CSV parsing error: {e}")
        else:
            print("\nValid data uploaded successfully:")
            for data in valid_data:
                print(data)
        finally:
            print(f"Finished processing CSV file '{filename}'.")

    finally:
        if file:
            file.close()
            print(f"File '{filename}' closed.")

# Run CSV uploader
if __name__ == "__main__":
    csv_data_uploader()

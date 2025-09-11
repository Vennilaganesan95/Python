"""
CSV to Table Converter
- Takes CSV string as input
- Splits and formats as a table
- Aligns columns using spacing
"""

def csv_to_table(csv_string):
    # Split CSV into rows
    rows = csv_string.strip().split("\n")
    # Split each row into list of columns
    data = [row.split(",") for row in rows]

    # Find max width of each column for alignment
    col_widths = [max(len(col.strip()) for col in column) for column in zip(*data)]

    # Build formatted table
    table_lines = []
    for row in data:
        formatted_row = " | ".join(f"{col.strip():<{col_widths[i]}}" for i, col in enumerate(row))
        table_lines.append(formatted_row)

    # Join all rows into a single string
    return "\n".join(table_lines)


# Example usage
if __name__ == "__main__":
    csv_data = """Name,Age,Department
Alice,30,HR
Bob,25,IT
Charlie,28,Finance"""

    print("📋 CSV to Table:")
    print(csv_to_table(csv_data))

import pandas as pd
from bs4 import BeautifulSoup
import re
import html
import os # Used for creating a sample file

# ----------------------------------------------------------------------------
# 1. THE CLEANING FUNCTION (Unchanged from before)
# ----------------------------------------------------------------------------
def clean_text_advanced(raw_text: str) -> str:
    """
    Cleans a string containing standard or escaped HTML, MathML, etc.
    """
    # Ensure input is a string, handle potential non-string data like NaN
    if not isinstance(raw_text, str):
        return "" # Return an empty string for non-string inputs

    # Decode HTML entities (e.g., &lt; to <)
    unscaped_text = html.unescape(raw_text)

    # Use BeautifulSoup to parse and remove all tags
    soup = BeautifulSoup(unscaped_text, 'html.parser')
    text_only = soup.get_text(separator=' ') # Use a space as a separator

    # Use regex to clean up remaining artifacts
    cleaned_text = re.sub(r'\s+', ' ', text_only)

    return cleaned_text.strip()


# ----------------------------------------------------------------------------
# 2. THE CSV PROCESSING FUNCTION (New)
# ----------------------------------------------------------------------------
def process_csv(input_filepath: str, output_filepath: str, column_to_clean: str):
    """
    Reads a CSV, cleans a specified text column, and saves the result to a new CSV.

    Args:
        input_filepath: Path to the source CSV file.
        output_filepath: Path to save the new CSV file.
        column_to_clean: The name of the column containing the messy text.
    """
    print(f"🔄 Starting to process '{input_filepath}'...")
    try:
        # Read the CSV file into a pandas DataFrame
        df = pd.read_csv(input_filepath)
        print(f"✅ Successfully loaded {len(df)} rows.")

        # Check if the specified column exists
        if column_to_clean not in df.columns:
            print(f"❌ Error: Column '{column_to_clean}' not found in the CSV!")
            print(f"Available columns are: {list(df.columns)}")
            return

        # Apply the cleaning function to the specified column
        # .astype(str) handles any non-string data in the column
        # The new column will be named 'cleaned_text'
        print(f"🧼 Cleaning text in column '{column_to_clean}'...")
        df['cleaned_text'] = df[column_to_clean].astype(str).apply(clean_text_advanced)

        # Save the updated DataFrame to a new CSV file
        df.to_csv(output_filepath, index=False, encoding='utf-8')
        print(f"✨ Success! Cleaned data saved to '{output_filepath}'")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_filepath}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# ----------------------------------------------------------------------------
# 3. EXAMPLE USAGE
# ----------------------------------------------------------------------------
if __name__ == "__main__":
    # --- Create a sample CSV for demonstration ---
    sample_data = {
        'id': [1, 2, 3],
        'messy_content': [
            '<p>Here is <b>bold</b> text &amp; a math equation: <math><mi>a</mi><msup><mi>x</mi><mn>2</mn></msup></math></p>',
            '<p>Yes, joining the &lt;a href="..."&gt;top colleges&lt;/a&gt; can be worthwhile.',
            'Just some      regular text with   extra spaces.'
        ],
        'other_data': ['A', 'B', 'C']
    }
    sample_df = pd.DataFrame(sample_data)
    sample_input_file = 'sample_input.csv'
    sample_df.to_csv(sample_input_file, index=False)

    # --- Configuration: YOU NEED TO SET THESE VARIABLES ---
    # The name of your input file
    input_file = '500 ICNC ATFs cleaned.csv'
    # The name of the column you want to clean
    column_name = 'cleaned_text1'
    # The name for your output file
    output_file = 'cleaned_output.csv'

    # --- Run the processing function ---
    process_csv(
        input_filepath=input_file,
        output_filepath=output_file,
        column_to_clean=column_name
    )

    # --- (Optional) Display the results ---
    if os.path.exists(output_file):
        print("\n--- Preview of the Output File ---")
        result_df = pd.read_csv(output_file)
        print(result_df)


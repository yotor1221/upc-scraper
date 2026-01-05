import pandas as pd
import requests
import logging
import openpyxl
from openpyxl.styles import PatternFill

def professional_format(csv_file, excel_file):
    """Automates the conversion of CSV to a formatted Excel report."""
    # Read the final result
    df = pd.read_csv(csv_file)
    df.to_excel(excel_file, index=False)
    
    # Load for formatting
    wb = openpyxl.load_workbook(excel_file)
    ws = wb.active
    
    # Define colors
    green_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
    red_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")

    # Apply formatting based on 'Status' column (usually the last column)
    if "Status" in df.columns:
        status_col_idx = df.columns.get_loc("Status") + 1
        
        for row in range(2, ws.max_row + 1):
            cell = ws.cell(row=row, column=status_col_idx)
            if cell.value == "Success":
                cell.fill = green_fill
            elif cell.value and ("Error" in str(cell.value) or "Failed" in str(cell.value)):
                cell.fill = red_fill

    # Auto-adjust column widths
    for col in ws.columns:
        max_length = 0
        column = col[0].column_letter
        for cell in col:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        ws.column_dimensions[column].width = min(max_length + 2, 50)

    wb.save(excel_file)
    print(f"Professional report generated: {excel_file}")

def validate_upc(upc):
    """Clean and pad UPCs to 12 digits (handles Excel float errors)."""
    raw_upc = str(upc).strip().split('.')[0]
    if len(raw_upc) < 12:
        raw_upc = raw_upc.zfill(12)
    return raw_upc

def fetch_rainforest_data(upc, api_key):
    """Retrieves product data from Rainforest API using the gtin parameter."""
    clean_upc = validate_upc(upc)
    
    # Rainforest API parameters for product lookup by GTIN/UPC
    params = {
        'api_key': api_key,
        'type': 'product',
        'amazon_domain': 'amazon.com',
        'gtin': clean_upc,
        'include_summarization_attributes': 'true', # For review summaries
        'skip_gtin_cache': 'true'  # Force fresh GTIN-to-ASIN lookup (costs 2 credits instead of 1)
    }

    try:
        response = requests.get('https://api.rainforestapi.com/request', params=params, timeout=20)
        response.raise_for_status()
        data = response.json()

        if not data.get('product'):
            return {"UPC": clean_upc, "Status": "Not Found"}

        p = data['product']
        
        # Handle customers_say - can be dict or list
        review_summary = 'N/A'
        customers_say = p.get('customers_say')
        if isinstance(customers_say, dict):
            review_summary = customers_say.get('summary', 'N/A')
        elif isinstance(customers_say, list) and len(customers_say) > 0:
            review_summary = customers_say[0] if customers_say[0] else 'N/A'
        
        return {
            "UPC": clean_upc,
            "ASIN": p.get('asin'),
            "Brand": p.get('brand'),
            "Title": p.get('title'),
            "BSR": p.get('bestsellers_rank_flat'),
            "Rating": p.get('rating'),
            "Global_Ratings": p.get('ratings_total'),
            "Review_Summary": review_summary,
            "Status": "Success"
        }
    except Exception as e:
        logging.error(f"Error on UPC {clean_upc}: {str(e)}")
        return {"UPC": clean_upc, "Status": f"Failed: {str(e)}"}

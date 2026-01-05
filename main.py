import pandas as pd
import logging
import os
import dotenv
from concurrent.futures import ThreadPoolExecutor, as_completed
import scraper

# Load environment variables
dotenv.load_dotenv()

# --- CONFIGURATION ---
INPUT_FILE = 'input/input_file.csv'         
OUTPUT_FILE = 'output/product_results.csv'
LOG_FILE = 'system.log'             
API_KEY = os.getenv('API_KEY')      
MAX_WORKERS = 10                    

# --- LOGGING SETUP ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.FileHandler(LOG_FILE), logging.StreamHandler()]
)

def main():
    if not os.path.exists(INPUT_FILE):
        logging.error(f"Missing {INPUT_FILE}")
        return

    # Load and clean UPC list
    df_input = pd.read_csv(INPUT_FILE)
    all_upcs = [scraper.validate_upc(u) for u in df_input['upc'].unique()]

    # Checkpoint: Skip already processed UPCs
    processed_upcs = set()
    if os.path.exists(OUTPUT_FILE):
        df_existing = pd.read_csv(OUTPUT_FILE)
        processed_upcs = set(df_existing['UPC'].astype(str).tolist())
        logging.info(f"Resuming: {len(processed_upcs)} already done.")

    to_process = [u for u in all_upcs if u not in processed_upcs]
    logging.info(f"Queue size: {len(to_process)}")

    results_batch = []
    
    # Concurrency Engine
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        # Pass API_KEY to fetch_rainforest_data
        futures = {executor.submit(scraper.fetch_rainforest_data, upc, API_KEY): upc for upc in to_process}
        
        for i, future in enumerate(as_completed(futures), 1):
            results_batch.append(future.result())
            
            # Batch save every 20 records to the CSV
            if len(results_batch) >= 20:
                pd.DataFrame(results_batch).to_csv(
                    OUTPUT_FILE, 
                    mode='a', 
                    index=False, 
                    header=not os.path.exists(OUTPUT_FILE)
                )
                results_batch = []
                logging.info(f"Processed {i}/{len(to_process)} items...")

    # Final cleanup save
    if results_batch:
        pd.DataFrame(results_batch).to_csv(OUTPUT_FILE, mode='a', index=False, header=not os.path.exists(OUTPUT_FILE))

    logging.info("Run finished.")
    
    # Optional: Professional format generation
    # scraper.professional_format(OUTPUT_FILE, 'Final_Product_Report.xlsx')

if __name__ == "__main__":
    main()
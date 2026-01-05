# UPC Scraper

A Python tool to scrape Amazon product data using UPC codes via the Rainforest API.

## Features

- ✅ Batch UPC processing with concurrency
- ✅ Automatic checkpoint/resume functionality
- ✅ Clean separation of concerns (modular design)
- ✅ Comprehensive error handling and logging
- ✅ CSV output with optional Excel formatting
- ✅ Support for 12-digit UPC codes with automatic padding

## Prerequisites

- Python 3.7+
- [Rainforest API](https://www.rainforestapi.com/) account and API key

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/upcScraper.git
cd upcScraper
```

2. Create and activate virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure your API key:
```bash
# Create .env file
echo "API_KEY=your_rainforest_api_key_here" > .env
```

## Usage

1. Add UPCs to `input/input_file.csv`:
```csv
upc,Product Expected,Note
630509512638,Monopoly Classic,Board Game
194252157053,Apple USB-C Adapter,Electronics
```

2. Run the scraper:
```bash
python main.py
```

3. Check results in `output/product_results.csv`

## Output Fields

- **UPC**: Product UPC code
- **ASIN**: Amazon Standard Identification Number
- **Brand**: Product brand
- **Title**: Product title
- **BSR**: Best Sellers Rank
- **Rating**: Average customer rating
- **Global_Ratings**: Total number of ratings
- **Review_Summary**: Customer review summary
- **Status**: Success/Not Found/Failed

## Project Structure

```
upcScraper/
├── main.py              # Entry point and orchestration
├── scraper.py           # Core scraping logic
├── input/               # Input CSV files
├── output/              # Output CSV files
├── .env                 # API credentials (not in git)
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Configuration

Edit `main.py` to customize:
- `MAX_WORKERS`: Number of concurrent threads (default: 10)
- `INPUT_FILE`: Input CSV path
- `OUTPUT_FILE`: Output CSV path

## API Credits

- Each UPC lookup costs **2 credits** (with cache skip enabled)
- Monitor your usage in the logs

## Troubleshooting

**401 Unauthorized**: Check your API key in `.env`

**Not Found**: UPC doesn't exist in Amazon's database

**Rate Limiting**: Reduce `MAX_WORKERS` if you hit rate limits

## License

MIT License - feel free to use and modify!

## Contributing

Pull requests welcome! Please ensure code follows existing style.

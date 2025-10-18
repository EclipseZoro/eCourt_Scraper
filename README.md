# eCourts India Case Listing Scraper

Python script to fetch court listings from [eCourts India](https://services.ecourts.gov.in/ecourtindia_v6/).

## 🌟 Key Feature: Cause List PDF Export

**PRIMARY FUNCTIONALITY:** Scrape district court cause lists and save as professional PDF documents!

## Features

- ✅ **Download entire cause list and save as PDF** ⭐ (Main Feature)
- ✅ Search by CNR number
- ✅ Search by Case Type, Number, and Year
- ✅ Check if case is listed today or tomorrow
- ✅ Display serial number and court name for listed cases
- ✅ Save results as JSON files (backup)
- ✅ Professional PDF formatting with tables and colors
- ✅ Command-line interface with multiple options
- ✅ REST API with web interface (bonus)
- ✅ Clean, minimal code
- ✅ Unit tests included
- ✅ Windows batch scripts for easy setup

## 🚀 Quick Start Guide

**👉 NEW TO THIS PROJECT? Read the complete flow guide:** [`HOW_TO_RUN.md`](HOW_TO_RUN.md)

### Windows (Fastest):

```bash
# 1. Setup (run once)
setup.bat

# 2. Verify
python verify_setup.py

# 3. See demo PDF output
python demo_pdf.py

# 4. Interactive menu
run.bat
```

### Linux/Mac:

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Verify
python verify_setup.py

# 3. See demo PDF output
python demo_pdf.py
```

## 📖 Complete Testing Flow

See [`HOW_TO_RUN.md`](HOW_TO_RUN.md) for:
- ✅ Complete setup instructions
- ✅ Testing checklist
- ✅ Production usage flow
- ✅ Troubleshooting guide
- ✅ Expected outputs

## Usage

### Search by CNR Number

```bash
python ecourts_scraper.py --cnr MHAU019999992015 --today
```

### Search by Case Details

```bash
python ecourts_scraper.py --state MH --district AU --court 01 --case-type CS --case-no 123 --case-year 2023 --tomorrow
```

### Download Cause List (Saves as PDF + JSON) ⭐

```bash
python ecourts_scraper.py --causelist --state MH --district AU --court 01
```

**Output:**
- `causelist_18-10-2025_timestamp.pdf` - Professional PDF document (PRIMARY OUTPUT)
- `causelist_18-10-2025_timestamp.json` - JSON backup

Download cause list for specific date:

```bash
python ecourts_scraper.py --causelist --state MH --district AU --court 01 --date 18-10-2025
```

### Try PDF Demo (No eCourts Connection Needed)

```bash
python demo_pdf.py
```

This creates a sample PDF to show the format without needing eCourts access.

### Check Both Today and Tomorrow

```bash
python ecourts_scraper.py --cnr MHAU019999992015 --today --tomorrow
```

## Command-Line Options

| Option | Description |
|--------|-------------|
| `--cnr` | CNR number (16 digit alphanumeric) |
| `--case-type` | Case type (e.g., CS, CRL, etc.) |
| `--case-no` | Case number |
| `--case-year` | Case year |
| `--state` | State code |
| `--district` | District code |
| `--court` | Court code |
| `--today` | Check if case is listed today |
| `--tomorrow` | Check if case is listed tomorrow |
| `--causelist` | Download entire cause list |
| `--date` | Date for cause list (DD-MM-YYYY format) |
| `--output-dir` | Output directory (default: ecourts_output) |

## Output

- Console output with formatted case details
- JSON files saved in `ecourts_output/` directory
- Filenames include timestamps for organization

## Notes

- **Captcha Required**: The script will save a captcha image and prompt you to enter it manually
- **Session Management**: Uses persistent session for multiple requests
- **Error Handling**: Gracefully handles network errors and parsing issues
- **Date Format**: Dates should be in DD-MM-YYYY format

## Example Output

```
============================================================
CASE DETAILS
============================================================
Case Number: CS/123/2023
Party Names: ABC vs XYZ
Court: District Court

------------------------------------------------------------
COURT LISTINGS
------------------------------------------------------------

Date: 18-10-2025
Serial Number: 15
Court Name: Court Room No. 5

============================================================
CASE IS LISTED!
============================================================
Date: 18-10-2025
Serial Number: 15
Court Name: Court Room No. 5
============================================================

[✓] Saved to: ecourts_output/case_CS123_20251018_143052.json
```

## Architecture

- `ECourtsScraper`: Core scraping functionality
- `ECourtsCLI`: Command-line interface and output handling
- Clean separation of concerns
- Minimal comments, self-documenting code

## REST API Server (Bonus Feature)

Start the API server:

```bash
python api_server.py
```

Visit `http://localhost:5000` for interactive API documentation.

### API Endpoints

- `GET /api/captcha` - Get captcha information
- `POST /api/search/cnr` - Search by CNR number
- `POST /api/search/case` - Search by case details
- `POST /api/causelist` - Get cause list
- `POST /api/check-listing` - Check if case is listed

### Example API Request

```bash
curl -X POST http://localhost:5000/api/search/cnr \
  -H "Content-Type: application/json" \
  -d '{"cnr": "MHAU019999992015", "captcha": "ABC123"}'
```

## Running Tests

```bash
python test_scraper.py
```

## Project Structure

```
InternOpps/
├── ecourts_scraper.py    # Main scraper script
├── api_server.py         # REST API server
├── test_scraper.py       # Unit tests
├── requirements.txt      # Python dependencies
├── config.json          # Configuration file
├── setup.bat            # Windows setup script
├── run.bat              # Windows interactive menu
├── README.md            # Documentation
└── ecourts_output/      # Output directory (auto-created)
```

## Configuration

Edit `config.json` to customize default settings:

```json
{
  "output_directory": "ecourts_output",
  "default_state": "MH",
  "default_district": "AU",
  "default_court": "01",
  "auto_save": true,
  "date_format": "%d-%m-%Y",
  "timeout": 30,
  "retry_attempts": 3
}
```

## Future Enhancements

- Automatic captcha solving (OCR/ML)
- Bulk case monitoring
- Email/SMS notifications
- Database integration
- Scheduled monitoring with cron jobs

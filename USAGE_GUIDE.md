# eCourts Scraper - Complete Usage Guide

## Table of Contents
1. [Getting Started](#getting-started)
2. [Command Line Usage](#command-line-usage)
3. [API Usage](#api-usage)
4. [Advanced Features](#advanced-features)
5. [Troubleshooting](#troubleshooting)

## Getting Started

### Installation

**Windows:**
```bash
setup.bat
```

**Linux/Mac:**
```bash
pip install -r requirements.txt
```

### First Run

```bash
python ecourts_scraper.py --help
```

## Command Line Usage

### 1. Search by CNR Number

**Check if case is listed today:**
```bash
python ecourts_scraper.py --cnr MHAU019999992015 --today
```

**Check if case is listed tomorrow:**
```bash
python ecourts_scraper.py --cnr MHAU019999992015 --tomorrow
```

**Check both today and tomorrow:**
```bash
python ecourts_scraper.py --cnr MHAU019999992015 --today --tomorrow
```

### 2. Search by Case Details

**Basic case search:**
```bash
python ecourts_scraper.py ^
  --state MH ^
  --district AU ^
  --court 01 ^
  --case-type CS ^
  --case-no 123 ^
  --case-year 2023 ^
  --today
```

### 3. Download Cause List

**Today's cause list:**
```bash
python ecourts_scraper.py --causelist --state MH --district AU --court 01
```

**Specific date cause list:**
```bash
python ecourts_scraper.py --causelist --state MH --district AU --court 01 --date 18-10-2025
```

### 4. Custom Output Directory

```bash
python ecourts_scraper.py --cnr MHAU019999992015 --today --output-dir my_results
```

## API Usage

### Starting the Server

```bash
python api_server.py
```

Server will start at: `http://localhost:5000`

### API Endpoints

#### 1. Get Captcha Info
```bash
curl http://localhost:5000/api/captcha
```

#### 2. Search by CNR
```bash
curl -X POST http://localhost:5000/api/search/cnr \
  -H "Content-Type: application/json" \
  -d "{\"cnr\": \"MHAU019999992015\", \"captcha\": \"ABC123\"}"
```

#### 3. Search by Case Details
```bash
curl -X POST http://localhost:5000/api/search/case \
  -H "Content-Type: application/json" \
  -d "{
    \"state\": \"MH\",
    \"district\": \"AU\",
    \"court\": \"01\",
    \"case_type\": \"CS\",
    \"case_no\": \"123\",
    \"case_year\": \"2023\",
    \"captcha\": \"ABC123\"
  }"
```

#### 4. Get Cause List
```bash
curl -X POST http://localhost:5000/api/causelist \
  -H "Content-Type: application/json" \
  -d "{
    \"state\": \"MH\",
    \"district\": \"AU\",
    \"court\": \"01\",
    \"date\": \"18-10-2025\",
    \"captcha\": \"ABC123\"
  }"
```

#### 5. Check Listing Status
```bash
curl -X POST http://localhost:5000/api/check-listing \
  -H "Content-Type: application/json" \
  -d "{
    \"cnr\": \"MHAU019999992015\",
    \"check_today\": true,
    \"check_tomorrow\": true,
    \"captcha\": \"ABC123\"
  }"
```

### Python API Client Example

```python
import requests

class ECourtClient:
    def __init__(self, base_url="http://localhost:5000"):
        self.base_url = base_url
    
    def search_cnr(self, cnr, captcha):
        url = f"{self.base_url}/api/search/cnr"
        data = {"cnr": cnr, "captcha": captcha}
        response = requests.post(url, json=data)
        return response.json()
    
    def check_listing(self, cnr, captcha, today=True, tomorrow=False):
        url = f"{self.base_url}/api/check-listing"
        data = {
            "cnr": cnr,
            "captcha": captcha,
            "check_today": today,
            "check_tomorrow": tomorrow
        }
        response = requests.post(url, json=data)
        return response.json()

client = ECourtClient()
result = client.search_cnr("MHAU019999992015", "ABC123")
print(result)
```

## Advanced Features

### Batch Processing

Create a batch file for multiple cases:

**cases.txt:**
```
MHAU019999992015
MHAU019999992016
MHAU019999992017
```

**batch_process.py:**
```python
from ecourts_scraper import ECourtsCLI

cli = ECourtsCLI()

with open('cases.txt', 'r') as f:
    for cnr in f:
        cnr = cnr.strip()
        print(f"Processing: {cnr}")
        cli.run_cnr_search(cnr, check_today=True, check_tomorrow=False)
```

### Scheduled Monitoring

**Windows Task Scheduler:**
```bash
schtasks /create /tn "eCourts Check" /tr "python d:\programming\InternOpps\ecourts_scraper.py --cnr MHAU019999992015 --today" /sc daily /st 09:00
```

**Linux Cron:**
```bash
# Add to crontab
0 9 * * * cd /path/to/InternOpps && python ecourts_scraper.py --cnr MHAU019999992015 --today
```

## Troubleshooting

### Issue: "Captcha required" error

**Solution:**
- The script will save a captcha image
- Open the image and enter the text manually
- Make sure you enter the captcha correctly

### Issue: "No case found" error

**Possible causes:**
1. Incorrect CNR or case details
2. Invalid captcha
3. Case doesn't exist in the system

**Solution:**
- Verify CNR/case details on eCourts website
- Try again with correct captcha

### Issue: Connection timeout

**Solution:**
```bash
# Increase timeout in config.json
{
  "timeout": 60,
  "retry_attempts": 5
}
```

### Issue: Module not found

**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: Permission denied on output directory

**Solution:**
```bash
# Windows
mkdir ecourts_output
icacls ecourts_output /grant Users:F

# Linux/Mac
mkdir ecourts_output
chmod 777 ecourts_output
```

## Common State/District Codes

| State | Code | District Examples |
|-------|------|-------------------|
| Maharashtra | MH | Mumbai: MB, Aurangabad: AU |
| Delhi | DL | Central: CN, South: SD |
| Karnataka | KA | Bangalore: BN, Mysore: MY |
| Tamil Nadu | TN | Chennai: CH, Madurai: MD |

**Note:** Visit eCourts website to find exact codes for your jurisdiction.

## Output Files

All outputs are saved in `ecourts_output/` directory:

- **Case searches:** `case_<identifier>_<timestamp>.json`
- **Cause lists:** `causelist_<date>_<timestamp>.json`

### JSON Structure Example

```json
{
  "Case Number": "CS/123/2023",
  "Party Names": "ABC vs XYZ",
  "listings": [
    {
      "date": "18-10-2025",
      "serial_number": "15",
      "court_name": "Court Room No. 5"
    }
  ]
}
```

## Best Practices

1. **Always verify CNR/case details** before running
2. **Solve captcha quickly** - sessions may timeout
3. **Save important results** - they're timestamped
4. **Use API for automation** - easier than CLI for scripts
5. **Respect rate limits** - don't overwhelm the server
6. **Check output directory** regularly for saved files

## Support & Contributing

- Report issues on GitHub
- Submit pull requests for improvements
- Share your use cases and feedback

---

**Remember:** This tool is for educational purposes. Always comply with eCourts terms of service.

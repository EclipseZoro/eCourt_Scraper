# ⚡ QUICK START GUIDE

Get started with eCourts Scraper in 3 minutes!

## 🚀 Setup (1 minute)

### Windows
```bash
setup.bat
```

### Linux/Mac
```bash
pip install -r requirements.txt
```

## 🎯 First Run (30 seconds)

### Option 1: Interactive Menu (Windows)
```bash
run.bat
```

### Option 2: Command Line
```bash
python ecourts_scraper.py --help
```

### Option 3: Examples
```bash
python examples.py
```

## 📝 Basic Usage (1 minute)

### Search by CNR
```bash
python ecourts_scraper.py --cnr MHAU019999992015 --today
```

**What happens:**
1. Script fetches captcha from eCourts
2. Saves captcha as `captcha_temp.png`
3. Prompts you to enter captcha
4. Searches for your case
5. Checks if listed today
6. Shows results on console
7. Saves JSON to `ecourts_output/`

### Download Cause List
```bash
python ecourts_scraper.py --causelist --state MH --district AU --court 01
```

**What you get:**
- Complete cause list for today
- All case serial numbers
- Party names and details
- Saved as JSON file

## 🌐 Start API Server (30 seconds)

```bash
python api_server.py
```

Then visit: **http://localhost:5000**

## ✅ Verify Installation

```bash
python verify_setup.py
```

## 🔥 Quick Examples

### 1. Check if case is listed today
```bash
python ecourts_scraper.py --cnr YOUR_CNR_HERE --today
```

### 2. Check both today and tomorrow
```bash
python ecourts_scraper.py --cnr YOUR_CNR_HERE --today --tomorrow
```

### 3. Search by case details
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

### 4. Custom output directory
```bash
python ecourts_scraper.py --cnr YOUR_CNR_HERE --today --output-dir my_results
```

## 📖 Need Help?

### Quick Reference
- **Full Documentation:** `README.md`
- **Detailed Guide:** `USAGE_GUIDE.md`
- **API Reference:** Start `api_server.py` and visit http://localhost:5000
- **Examples:** Run `python examples.py`
- **Troubleshooting:** Check `USAGE_GUIDE.md` troubleshooting section

### Common Commands
```bash
# Show help
python ecourts_scraper.py --help

# Run tests
python test_scraper.py

# Start API
python api_server.py

# Interactive examples
python examples.py
```

## 🎓 Understanding the Output

### Console Output
```
============================================================
CASE DETAILS
============================================================
Case Number: CS/123/2023
Party Names: ABC vs XYZ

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

### JSON Output
```json
{
  "Case Number": "CS/123/2023",
  "Party Names": "ABC vs XYZ",
  "Court": "District Court",
  "listings": [
    {
      "date": "18-10-2025",
      "serial_number": "15",
      "court_name": "Court Room No. 5"
    }
  ]
}
```

## 💡 Pro Tips

1. **Save CNR numbers** in a text file for repeated searches
2. **Check output directory** regularly for saved results
3. **Use API for automation** - easier than CLI for scripts
4. **Run tests first** to ensure everything is working
5. **Read USAGE_GUIDE.md** for advanced features

## ⚠️ Important Notes

1. **Captcha Required:** You must enter captcha manually (respects eCourts ToS)
2. **Internet Connection:** Active connection required
3. **Court Codes:** You need to know state/district/court codes
4. **Session Timeout:** Complete quickly after entering captcha

## 🎯 What's Next?

### For Basic Users
1. Read `README.md`
2. Try `examples.py`
3. Use CLI for your searches

### For Developers
1. Read `ARCHITECTURE.md`
2. Check `PROJECT_SUMMARY.md`
3. Explore the API
4. Run unit tests
5. Extend the functionality

### For API Users
1. Start API server
2. Visit http://localhost:5000
3. Read interactive documentation
4. Make API calls from your app

## 📦 Project Structure (Quick View)

```
InternOpps/
├── ecourts_scraper.py    ← Main script (START HERE)
├── api_server.py         ← REST API
├── examples.py           ← Try this first!
├── test_scraper.py       ← Run tests
├── README.md             ← Read this!
└── USAGE_GUIDE.md        ← Complete guide
```

## 🆘 Quick Troubleshooting

### "Module not found" error
```bash
pip install -r requirements.txt
```

### "Captcha required" error
- This is normal! Enter the captcha when prompted

### "No case found" error
- Verify CNR/case details on eCourts website
- Try again with correct captcha

### API not starting
```bash
pip install flask
python api_server.py
```

## ✅ Quick Checklist

Before you start:
- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`setup.bat` or `pip install -r requirements.txt`)
- [ ] Internet connection active
- [ ] Know your CNR or case details
- [ ] Ready to enter captcha manually

## 🎉 You're Ready!

Choose your path:

**👉 Just want to search a case?**
```bash
run.bat  # Windows
# or
python ecourts_scraper.py --cnr YOUR_CNR --today
```

**👉 Want to try examples first?**
```bash
python examples.py
```

**👉 Want to build something with the API?**
```bash
python api_server.py
# Visit http://localhost:5000
```

**👉 Want to understand everything?**
```bash
# Read the documentation
README.md → USAGE_GUIDE.md → ARCHITECTURE.md
```

---

## 🚀 ONE-LINE QUICKSTART

```bash
# Windows: Run this and follow prompts
setup.bat && run.bat

# Linux/Mac: Run this
pip install -r requirements.txt && python examples.py
```

---

**Need more help?** Check `USAGE_GUIDE.md` or `README.md`

**Ready to code?** Check `ARCHITECTURE.md` and `PROJECT_SUMMARY.md`

**Have fun!** 🎉

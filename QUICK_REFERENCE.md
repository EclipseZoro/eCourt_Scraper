# 📋 QUICK REFERENCE CARD

## eCourts Scraper - Command Cheat Sheet

---

## 🚀 FIRST TIME SETUP

```bash
# Windows
.\setup.bat

# Linux/Mac  
pip install -r requirements.txt

# Verify
python verify_setup.py
```

---

## 🧪 TESTING (Do this first!)

```bash
# 1. Run unit tests
python test_scraper.py
# ✅ Should show: Ran 9 tests - OK

# 2. Generate demo PDF (no internet needed)
python demo_pdf.py
# ✅ Creates PDF in ecourts_output/ folder

# 3. Check output
dir ecourts_output    # Windows
ls ecourts_output/    # Linux/Mac
```

---

## ⭐ MAIN FEATURE: Cause List PDF Export

### Today's Cause List:
```bash
python ecourts_scraper.py --causelist --state MH --district AU --court 01
```

### Specific Date:
```bash
python ecourts_scraper.py --causelist --state MH --district AU --court 01 --date 20-10-2025
```

**Output:**
- ✅ `causelist_DATE_TIME.pdf` ← Main output
- ✅ `causelist_DATE_TIME.json` ← Backup

---

## 🔍 OTHER SEARCHES

### Search by CNR (today):
```bash
python ecourts_scraper.py --cnr MHAU019999992015 --today
```

### Search by CNR (tomorrow):
```bash
python ecourts_scraper.py --cnr MHAU019999992015 --tomorrow
```

### Search by CNR (both):
```bash
python ecourts_scraper.py --cnr MHAU019999992015 --today --tomorrow
```

### Search by Case Details:
```bash
python ecourts_scraper.py --state MH --district AU --court 01 --case-type CS --case-no 123 --case-year 2023 --today
```

---

## 🌐 API SERVER

### Start Server:
```bash
python api_server.py
```

### Access:
```
http://localhost:5000
```

---

## 📚 HELP & DOCS

```bash
# Show help
python ecourts_scraper.py --help

# Interactive examples
python examples.py

# Interactive menu (Windows)
.\run.bat
```

---

## 📁 OUTPUT LOCATION

All files saved in:
```
ecourts_output/
├── causelist_*.pdf    ← PDFs here
└── causelist_*.json   ← JSONs here
```

---

## ⚡ QUICK FLOW

```
1. Setup     → .\setup.bat
2. Verify    → python verify_setup.py
3. Test      → python demo_pdf.py
4. Use       → python ecourts_scraper.py --causelist ...
5. Check PDF → Open ecourts_output/*.pdf
```

---

## 🐛 COMMON ISSUES

### Module not found:
```bash
pip install -r requirements.txt
```

### Permission denied:
```bash
mkdir ecourts_output
```

### Captcha timeout:
- Enter captcha quickly
- Check internet connection

---

## 📊 SUCCESS CHECKS

✅ `verify_setup.py` → All checks passed  
✅ `test_scraper.py` → 9/9 tests OK  
✅ `demo_pdf.py` → PDF created (2-3 KB)  
✅ PDF opens with table  
✅ No error messages  

---

## 🎯 STATE/DISTRICT CODES

Common codes (find more on eCourts website):

| State | Code | Example Districts |
|-------|------|-------------------|
| Maharashtra | MH | Mumbai: MB, Aurangabad: AU |
| Delhi | DL | Central: CN, South: SD |
| Karnataka | KA | Bangalore: BN |
| Tamil Nadu | TN | Chennai: CH |

---

## 📖 FULL DOCUMENTATION

- `HOW_TO_RUN.md` - Complete flow guide
- `README.md` - Main documentation
- `USAGE_GUIDE.md` - Detailed usage
- `VERIFICATION_REPORT.md` - Test results

---

## ⏱️ TIME TO RUN

| Task | Time |
|------|------|
| Setup | 2-3 min |
| Tests | < 1 min |
| Demo | < 1 min |
| Real scrape | 2-3 min |

---

**🎉 You're ready to go! Start with `python demo_pdf.py` to see output!**

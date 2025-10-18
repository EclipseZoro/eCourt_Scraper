# 🚀 HOW TO RUN AND TEST - Complete Flow Guide

## eCourts Scraper Project

**Current Status:** ✅ Ready to Run  
**Date:** October 18, 2025

---

## 📋 Table of Contents

1. [Quick Start (5 minutes)](#quick-start-5-minutes)
2. [Detailed Setup (First Time)](#detailed-setup-first-time)
3. [Testing Flow](#testing-flow)
4. [Production Usage Flow](#production-usage-flow)
5. [Troubleshooting](#troubleshooting)

---

## 🎯 Quick Start (5 minutes)

### For Windows Users:

```powershell
# Step 1: Setup (run once)
.\setup.bat

# Step 2: Verify installation
python verify_setup.py

# Step 3: Run demo (see PDF output without eCourts)
python demo_pdf.py

# Step 4: Check output
dir ecourts_output
```

### For Linux/Mac Users:

```bash
# Step 1: Install dependencies
pip install -r requirements.txt

# Step 2: Verify installation
python verify_setup.py

# Step 3: Run demo
python demo_pdf.py

# Step 4: Check output
ls ecourts_output/
```

---

## 🔧 Detailed Setup (First Time)

### Step 1: Check Prerequisites

```powershell
# Check Python version (need 3.8+)
python --version
# Should show: Python 3.13.2 or higher
```

**Expected Output:**
```
Python 3.13.2
```

---

### Step 2: Navigate to Project

```powershell
cd D:\programming\InternOpps
```

---

### Step 3: Install Dependencies

**Option A - Automated (Windows):**
```powershell
.\setup.bat
```

**Option B - Manual:**
```powershell
pip install -r requirements.txt
```

**Expected Output:**
```
Successfully installed requests-2.32.5 beautifulsoup4-4.14.2 
lxml-6.0.2 flask-3.1.2 reportlab-[version]
```

---

### Step 4: Verify Installation

```powershell
python verify_setup.py
```

**Expected Output:**
```
============================================================
eCourts Scraper - Installation Verification
============================================================

Checking Python version...
✓ Python 3.13.2 - OK

Checking required modules...
✓ requests - Installed
✓ bs4 - Installed
✓ flask - Installed

============================================================
✓ All checks passed! Ready to use.
============================================================
```

If you see this ✅ you're ready to proceed!

---

## 🧪 Testing Flow

### Test 1: Run Unit Tests

```powershell
python test_scraper.py
```

**Expected Output:**
```
.........
----------------------------------------------------------------------
Ran 9 tests in 0.020s

OK
```

**What this tests:**
- ✅ Session initialization
- ✅ Date formatting
- ✅ JSON save/load
- ✅ HTML parsing
- ✅ Directory creation
- ✅ Listing detection

---

### Test 2: Test Help Menu

```powershell
python ecourts_scraper.py --help
```

**Expected Output:**
```
usage: ecourts_scraper.py [-h] [--cnr CNR] [--case-type CASE_TYPE]...

eCourts India Case Listing Scraper

options:
  --cnr CNR             CNR number (16 digit alphanumeric)
  --causelist           Download cause list
  --today               Check if listed today
  --tomorrow            Check if listed tomorrow
  ...

Examples:
  ecourts_scraper.py --cnr MHAU019999992015 --today
  ecourts_scraper.py --causelist --state MH --district AU --court 01
```

---

### Test 3: Generate Demo PDF (No eCourts Connection Needed)

```powershell
python demo_pdf.py
```

**Expected Output:**
```
======================================================================
               eCourts Cause List PDF Demo
======================================================================

[INFO] This demo creates a sample cause list PDF
[*] Creating sample cause list PDF...
[*] Date: 18-10-2025
[*] Court: District Court, Sample District
[*] Total Cases: 5

======================================================================
SAMPLE CAUSE LIST
======================================================================

S.No: 1
Case Number: CS/123/2023
Parties: Plaintiff Name vs Defendant Name
Type: Civil Suit
Purpose: Arguments on IA
----------------------------------------------------------------------

[✓] PDF saved to: ecourts_output\DEMO_causelist_18-10-2025_*.pdf
[✓] Saved to: ecourts_output\DEMO_causelist_18-10-2025_*.json

======================================================================
[✓] DEMO COMPLETED SUCCESSFULLY!
======================================================================
```

---

### Test 4: Verify Generated Files

```powershell
dir ecourts_output
```

**Expected Output:**
```
Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a----        18-10-2025     10:46           1224 DEMO_causelist_*.json
-a----        18-10-2025     10:46           2636 DEMO_causelist_*.pdf
```

✅ **Success!** You should see both PDF and JSON files.

---

### Test 5: Open the PDF

**Windows:**
```powershell
start ecourts_output\DEMO_causelist_*.pdf
```

**Linux/Mac:**
```bash
xdg-open ecourts_output/DEMO_causelist_*.pdf
# or
open ecourts_output/DEMO_causelist_*.pdf
```

**What you should see in PDF:**
- Header with "eCourts India - Cause List"
- Date, Court name, Total cases
- Table with case details
- Professional formatting
- Footer with timestamp

---

### Test 6: Run Interactive Examples

```powershell
python examples.py
```

**What happens:**
```
############################################################
#                                                          #
#        eCourts Scraper - Usage Examples                 #
#                                                          #
############################################################

Available examples:
  1. CNR Search
  2. Case Details Search
  3. Download Cause List
  4. REST API Usage
  5. Run all examples
  0. Exit

Select an example (0-5):
```

Choose option 3 or 4 to see more demos.

---

## 🎯 Production Usage Flow

### Flow 1: Download Cause List (Main Feature) ⭐

This is the **PRIMARY FEATURE** of the assignment.

#### Step-by-Step:

**1. Prepare Your Information:**
   - State code (e.g., MH for Maharashtra)
   - District code (e.g., AU for Aurangabad)
   - Court code (e.g., 01)

**2. Run the Command:**

```powershell
python ecourts_scraper.py --causelist --state MH --district AU --court 01
```

**3. What Happens Next:**

```
[*] Fetching cause list for 18-10-2025

[!] Captcha saved to captcha_temp.png
[!] Please open the image and enter the captcha below:
Enter captcha: _
```

**4. Enter Captcha:**
   - Open `captcha_temp.png` in your folder
   - Look at the captcha image
   - Type the captcha text
   - Press Enter

**5. Scraping Happens:**
```
[*] Fetching data from eCourts...
[*] Parsing HTML response...
[*] Extracting case details...
```

**6. Results Display:**
```
======================================================================
CAUSE LIST (25 cases)
======================================================================

S.No: 1
Case Number: CS/123/2023
Parties: Plaintiff Name vs Defendant Name
Type: Civil Suit
Purpose: Arguments on IA
----------------------------------------------------------------------

S.No: 2
Case Number: CRL/456/2023
...
```

**7. Files Generated:**
```
[✓] PDF saved to: ecourts_output\causelist_18-10-2025_20251018_143052.pdf
[✓] Saved to: ecourts_output\causelist_18-10-2025_20251018_143052.json
```

**8. Check Your Files:**
```powershell
dir ecourts_output
```

You should see:
- ✅ `causelist_18-10-2025_*.pdf` ← **PRIMARY OUTPUT**
- ✅ `causelist_18-10-2025_*.json` ← Backup data

---

### Flow 2: Download Cause List for Specific Date

```powershell
python ecourts_scraper.py --causelist --state MH --district AU --court 01 --date 20-10-2025
```

Same flow as above, but for the specified date.

---

### Flow 3: Search Case by CNR

```powershell
python ecourts_scraper.py --cnr MHAU019999992015 --today
```

**Process:**
1. Enter captcha when prompted
2. See case details on console
3. Check if case is listed today
4. JSON file saved (no PDF for CNR search)

---

### Flow 4: Search Case and Check Tomorrow

```powershell
python ecourts_scraper.py --cnr MHAU019999992015 --tomorrow
```

**Process:**
1. Enter captcha
2. See case details
3. Check if listed tomorrow
4. Results displayed and saved

---

### Flow 5: Check Both Today and Tomorrow

```powershell
python ecourts_scraper.py --cnr MHAU019999992015 --today --tomorrow
```

Checks listing for both days.

---

### Flow 6: Start REST API Server

```powershell
python api_server.py
```

**Output:**
```
============================================================
eCourts Scraper API Server
============================================================

Server running at: http://localhost:5000
API Documentation: http://localhost:5000

Press CTRL+C to stop
============================================================

 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://192.168.x.x:5000
```

**Open in Browser:**
```
http://localhost:5000
```

You'll see interactive API documentation!

---

## 📊 Complete Testing Checklist

Use this checklist to verify everything works:

### Basic Tests:
- [ ] ✅ `python --version` shows Python 3.8+
- [ ] ✅ `pip install -r requirements.txt` completes successfully
- [ ] ✅ `python verify_setup.py` shows all checks passed
- [ ] ✅ `python test_scraper.py` shows all tests passed
- [ ] ✅ `python ecourts_scraper.py --help` displays help menu

### Demo Tests:
- [ ] ✅ `python demo_pdf.py` generates PDF
- [ ] ✅ PDF file appears in `ecourts_output/` folder
- [ ] ✅ JSON file appears in `ecourts_output/` folder
- [ ] ✅ PDF opens and displays table correctly
- [ ] ✅ PDF has header, table, and footer

### Interactive Tests:
- [ ] ✅ `python examples.py` runs without errors
- [ ] ✅ Can navigate the examples menu
- [ ] ✅ Examples execute properly

### API Tests:
- [ ] ✅ `python api_server.py` starts server
- [ ] ✅ Can access http://localhost:5000
- [ ] ✅ API documentation displays
- [ ] ✅ Can stop server with CTRL+C

### Production Tests (Requires eCourts):
- [ ] ⚠️ Captcha image appears
- [ ] ⚠️ Can enter captcha successfully
- [ ] ⚠️ Data scrapes from eCourts
- [ ] ⚠️ PDF generates with real data
- [ ] ⚠️ Files saved correctly

---

## 🎮 Interactive Menu (Windows Only)

For a user-friendly experience:

```powershell
.\run.bat
```

**Menu appears:**
```
================================================
eCourts Scraper - Quick Start Menu
================================================

1. Search by CNR (today)
2. Search by CNR (tomorrow)
3. Download today's cause list
4. Start API server
5. Run tests
6. Show help
7. Exit

Enter your choice (1-7): _
```

Choose option 3 for the main feature (cause list PDF).

---

## 🔄 Complete Workflow Diagram

```
START
  │
  ├─► [Setup] ──► pip install -r requirements.txt
  │
  ├─► [Verify] ──► python verify_setup.py
  │                  │
  │                  └─► ✅ All checks pass?
  │                        │
  │                        ├─► YES: Continue
  │                        └─► NO: Fix dependencies
  │
  ├─► [Test] ──► python test_scraper.py
  │                │
  │                └─► ✅ All tests pass?
  │                      │
  │                      ├─► YES: Continue
  │                      └─► NO: Check errors
  │
  ├─► [Demo] ──► python demo_pdf.py
  │                │
  │                ├─► Check ecourts_output/ folder
  │                ├─► Open PDF file
  │                └─► ✅ Verify formatting
  │
  └─► [Production] ──► python ecourts_scraper.py --causelist
                         --state XX --district YY --court ZZ
                         │
                         ├─► Enter captcha
                         ├─► Scrape data
                         ├─► Generate PDF ⭐
                         ├─► Save JSON
                         └─► ✅ DONE!
```

---

## 🐛 Troubleshooting

### Issue 1: "Module not found" error

**Problem:**
```
ModuleNotFoundError: No module named 'requests'
```

**Solution:**
```powershell
pip install -r requirements.txt
```

---

### Issue 2: "Python not found"

**Problem:**
```
'python' is not recognized as an internal or external command
```

**Solution:**
```powershell
# Try with full path
C:\Python313\python.exe ecourts_scraper.py --help

# Or add Python to PATH
```

---

### Issue 3: No PDF generated

**Problem:**
PDF file doesn't appear in output folder.

**Solution:**
1. Check console for errors
2. Verify reportlab is installed:
   ```powershell
   pip install reportlab
   ```
3. Check write permissions on `ecourts_output/` folder

---

### Issue 4: Captcha timeout

**Problem:**
"Session timeout" or "Invalid captcha" error.

**Solution:**
1. Enter captcha quickly
2. Make sure captcha text is correct
3. Check internet connection
4. Try again with fresh captcha

---

### Issue 5: Permission denied

**Problem:**
```
PermissionError: [Errno 13] Permission denied: 'ecourts_output'
```

**Solution:**
```powershell
# Create directory manually
mkdir ecourts_output

# Or run as administrator
```

---

## 📝 Expected Output Summary

After successful run, you should have:

```
InternOpps/
├── ecourts_output/
│   ├── causelist_18-10-2025_*.pdf     ← Main output (2-5 KB)
│   ├── causelist_18-10-2025_*.json    ← Backup (1-3 KB)
│   ├── DEMO_causelist_*.pdf           ← Demo output
│   └── DEMO_causelist_*.json          ← Demo backup
│
├── captcha_temp.png                    ← Temporary (deleted after)
│
└── [All source files]
```

---

## 🎯 Quick Reference Commands

| Task | Command |
|------|---------|
| **Setup** | `.\setup.bat` or `pip install -r requirements.txt` |
| **Verify** | `python verify_setup.py` |
| **Test** | `python test_scraper.py` |
| **Demo** | `python demo_pdf.py` |
| **Help** | `python ecourts_scraper.py --help` |
| **Cause List** | `python ecourts_scraper.py --causelist --state XX --district YY --court ZZ` |
| **CNR Search** | `python ecourts_scraper.py --cnr XXXXXXXXXXXXXXXX --today` |
| **API** | `python api_server.py` |
| **Examples** | `python examples.py` |
| **Menu** | `.\run.bat` (Windows only) |

---

## ⏱️ Time Estimates

| Task | Time |
|------|------|
| First-time setup | 2-3 minutes |
| Run tests | < 1 minute |
| Generate demo PDF | < 1 minute |
| Scrape real cause list | 2-3 minutes (with captcha) |
| Total first-time flow | ~5-10 minutes |

---

## 🎉 Success Indicators

You'll know everything is working when:

✅ `verify_setup.py` shows all checks passed  
✅ `test_scraper.py` shows 9/9 tests passed  
✅ `demo_pdf.py` generates PDF file  
✅ PDF file opens and displays table  
✅ JSON file contains structured data  
✅ No error messages in console  
✅ Files appear in `ecourts_output/` folder  

---

## 📞 Need Help?

1. **Read Documentation:**
   - `README.md` - Quick start
   - `USAGE_GUIDE.md` - Detailed guide
   - `VERIFICATION_REPORT.md` - Test results

2. **Check Examples:**
   - Run `python examples.py`

3. **View Demo:**
   - Run `python demo_pdf.py`

4. **Check Status:**
   - Run `python verify_setup.py`

---

**That's it! You're ready to scrape eCourts cause lists and generate professional PDFs!** 🚀

Last Updated: October 18, 2025

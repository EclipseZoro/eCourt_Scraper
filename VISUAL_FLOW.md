# 🎯 PROJECT FLOW - Visual Guide

```
╔════════════════════════════════════════════════════════════════╗
║                   ECOURTS SCRAPER PROJECT                       ║
║              Complete Testing & Usage Flow                      ║
╚════════════════════════════════════════════════════════════════╝


█████████████████████████████████████████████████████████████████
                    STEP 1: SETUP (2-3 minutes)
█████████████████████████████████████████████████████████████████

    ┌───────────────────────────────────────────────────────┐
    │  Open PowerShell in project folder:                   │
    │  D:\programming\InternOpps                            │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  Windows:           │  Linux/Mac:                     │
    │  .\setup.bat        │  pip install -r requirements.txt│
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  Wait for packages to install...                      │
    │  ✓ requests                                           │
    │  ✓ beautifulsoup4                                     │
    │  ✓ lxml                                               │
    │  ✓ flask                                              │
    │  ✓ reportlab                                          │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  ✅ Setup complete!                                   │
    └───────────────────────────────────────────────────────┘


█████████████████████████████████████████████████████████████████
                 STEP 2: VERIFY INSTALLATION (30 sec)
█████████████████████████████████████████████████████████████████

    ┌───────────────────────────────────────────────────────┐
    │  Command:                                             │
    │  python verify_setup.py                               │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  Expected Output:                                     │
    │  ════════════════════════════════════                 │
    │  ✓ Python 3.13.2 - OK                                │
    │  ✓ requests - Installed                               │
    │  ✓ bs4 - Installed                                    │
    │  ✓ flask - Installed                                  │
    │  ════════════════════════════════════                 │
    │  ✓ All checks passed! Ready to use.                  │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  ✅ If you see this, proceed to Step 3                │
    │  ❌ If errors, run setup again                        │
    └───────────────────────────────────────────────────────┘


█████████████████████████████████████████████████████████████████
                    STEP 3: RUN TESTS (1 minute)
█████████████████████████████████████████████████████████████████

    ┌───────────────────────────────────────────────────────┐
    │  Command:                                             │
    │  python test_scraper.py                               │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  Expected Output:                                     │
    │  .........                                            │
    │  ────────────────────────────────────────             │
    │  Ran 9 tests in 0.020s                               │
    │  OK                                                   │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  ✅ All 9 tests passed! Core functionality works      │
    └───────────────────────────────────────────────────────┘


█████████████████████████████████████████████████████████████████
              STEP 4: GENERATE DEMO PDF (1 minute)
█████████████████████████████████████████████████████████████████

    ┌───────────────────────────────────────────────────────┐
    │  Command:                                             │
    │  python demo_pdf.py                                   │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  What happens:                                        │
    │  1. Creates sample cause list (5 cases)              │
    │  2. Displays on console                               │
    │  3. Generates PDF file                                │
    │  4. Saves JSON backup                                 │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  Console Output:                                      │
    │  ══════════════════════════════════                   │
    │  SAMPLE CAUSE LIST                                    │
    │  ══════════════════════════════════                   │
    │  S.No: 1                                              │
    │  Case Number: CS/123/2023                            │
    │  Parties: Plaintiff vs Defendant                      │
    │  ...                                                  │
    │  ──────────────────────────────────                   │
    │  [✓] PDF saved to: ecourts_output\DEMO_*.pdf         │
    │  [✓] Saved to: ecourts_output\DEMO_*.json            │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  Check Files Created:                                 │
    │  Command: dir ecourts_output                          │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  Should see:                                          │
    │  ├─ DEMO_causelist_*.pdf  (2,636 bytes)              │
    │  └─ DEMO_causelist_*.json (1,224 bytes)              │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  Open PDF:                                            │
    │  start ecourts_output\DEMO_causelist_*.pdf            │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  ✅ PDF should display professional table with:      │
    │  • Header (title, date, court)                        │
    │  • Table (cases with details)                         │
    │  • Footer (timestamp)                                 │
    │  • Color-coded rows                                   │
    └───────────────────────────────────────────────────────┘


█████████████████████████████████████████████████████████████████
        STEP 5: PRODUCTION USE - Real eCourts (2-3 minutes)
█████████████████████████████████████████████████████████████████

    ┌───────────────────────────────────────────────────────┐
    │  Command (Cause List - Main Feature):                │
    │  python ecourts_scraper.py --causelist \              │
    │    --state MH --district AU --court 01                │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  Step 1: Captcha appears                              │
    │  ──────────────────────────────────────               │
    │  [*] Fetching cause list for 18-10-2025              │
    │  [!] Captcha saved to captcha_temp.png               │
    │  [!] Enter the captcha below:                         │
    │  Enter captcha: _                                     │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  What you do:                                         │
    │  1. Open captcha_temp.png from folder                │
    │  2. Look at the image                                 │
    │  3. Type the text you see                             │
    │  4. Press Enter                                       │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  Step 2: Scraping happens                             │
    │  ──────────────────────────────────────               │
    │  [*] Connecting to eCourts...                         │
    │  [*] Fetching data...                                 │
    │  [*] Parsing HTML...                                  │
    │  [*] Extracting case details...                       │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  Step 3: Results display                              │
    │  ══════════════════════════════════                   │
    │  CAUSE LIST (25 cases)                                │
    │  ══════════════════════════════════                   │
    │  S.No: 1                                              │
    │  Case Number: CS/123/2023                            │
    │  Parties: Real Party Names                            │
    │  Type: Civil Suit                                     │
    │  Purpose: Arguments                                   │
    │  ──────────────────────────────────                   │
    │  ... (more cases)                                     │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  Step 4: Files generated                              │
    │  ──────────────────────────────────────               │
    │  [✓] PDF saved to: ecourts_output\                   │
    │      causelist_18-10-2025_143052.pdf                  │
    │  [✓] Saved to: ecourts_output\                       │
    │      causelist_18-10-2025_143052.json                 │
    └───────────────────────────────────────────────────────┘
                            ▼
    ┌───────────────────────────────────────────────────────┐
    │  ✅ SUCCESS! You now have:                           │
    │  • PDF with real cause list data                      │
    │  • JSON backup of the data                            │
    └───────────────────────────────────────────────────────┘


█████████████████████████████████████████████████████████████████
              OPTIONAL: OTHER FEATURES TO TRY
█████████████████████████████████████████████████████████████████

    ┌───────────────────────────────────────────────────────┐
    │  CNR Search:                                          │
    │  python ecourts_scraper.py --cnr XXXXXXXX --today     │
    └───────────────────────────────────────────────────────┘

    ┌───────────────────────────────────────────────────────┐
    │  Start API Server:                                    │
    │  python api_server.py                                 │
    │  Then visit: http://localhost:5000                    │
    └───────────────────────────────────────────────────────┘

    ┌───────────────────────────────────────────────────────┐
    │  Interactive Examples:                                │
    │  python examples.py                                   │
    └───────────────────────────────────────────────────────┘

    ┌───────────────────────────────────────────────────────┐
    │  Interactive Menu (Windows):                          │
    │  .\run.bat                                            │
    └───────────────────────────────────────────────────────┘


█████████████████████████████████████████████████████████████████
                      SUCCESS CHECKLIST
█████████████████████████████████████████████████████████████████

    ✅ Step 1: Setup completed without errors
    ✅ Step 2: verify_setup.py shows all checks passed
    ✅ Step 3: test_scraper.py shows 9/9 tests passed
    ✅ Step 4: demo_pdf.py generated PDF file
    ✅ Step 5: Can open and view PDF with table
    ✅ Step 6: PDF has header, table, footer
    ✅ Step 7: JSON file also created
    ✅ Step 8: No error messages anywhere

    If all ✅ = You're ready for production use!


█████████████████████████████████████████████████████████████████
                       FILE LOCATIONS
█████████████████████████████████████████████████████████████████

    Your project structure:
    
    D:\programming\InternOpps\
    │
    ├── 📄 ecourts_scraper.py      ← Main script
    ├── 📄 demo_pdf.py              ← Demo script
    ├── 📄 test_scraper.py          ← Tests
    ├── 📄 verify_setup.py          ← Verification
    │
    ├── 📁 ecourts_output/          ← OUTPUT FILES HERE
    │   ├── 📄 *.pdf                ← PDF files
    │   └── 📄 *.json               ← JSON files
    │
    ├── 📄 setup.bat                ← Setup script
    ├── 📄 run.bat                  ← Interactive menu
    ├── 📄 requirements.txt         ← Dependencies
    │
    └── 📚 Documentation:
        ├── README.md               ← Main docs
        ├── HOW_TO_RUN.md          ← This flow guide
        ├── QUICK_REFERENCE.md      ← Command cheat sheet
        └── USAGE_GUIDE.md          ← Detailed guide


█████████████████████████████████████████████████████████████████
                    TROUBLESHOOTING
█████████████████████████████████████████████████████████████████

    ❌ Module not found?
       → pip install -r requirements.txt

    ❌ Tests fail?
       → Check Python version (need 3.8+)
       → Reinstall dependencies

    ❌ No PDF created?
       → Check console for errors
       → Verify reportlab installed
       → Check folder permissions

    ❌ Captcha timeout?
       → Enter captcha faster
       → Check internet connection
       → Try again


█████████████████████████████████████████████████████████████════
                        QUICK HELP
█████████████████████████████████████████████════════════════════

    📖 Read: HOW_TO_RUN.md          (Complete guide)
    📖 Read: QUICK_REFERENCE.md     (Command cheatsheet)
    📖 Read: README.md              (Main documentation)
    
    🚀 Run: python demo_pdf.py      (See output without eCourts)
    🧪 Run: python test_scraper.py  (Test functionality)
    ❓ Run: python ecourts_scraper.py --help  (Show all options)


█████████████████████████████████████████████████████████████════
                      TIME ESTIMATES
█████████████████████████████████████████████████████████████════

    ⏱️ Setup:              2-3 minutes
    ⏱️ Verify:             30 seconds
    ⏱️ Run tests:          30 seconds
    ⏱️ Generate demo PDF:  30 seconds
    ⏱️ Real scrape:        2-3 minutes (with captcha)
    ─────────────────────────────────────────────
    ⏱️ Total first run:    5-10 minutes


█████████████████████████████████████████████████████████████════

🎉 YOU'RE READY TO GO!

Start with: python demo_pdf.py

Then try: python ecourts_scraper.py --causelist --state MH --district AU --court 01

█████████████████████████████████████████████████████████████████
```

# eCourts Scraper - Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     eCourts Scraper System                       │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                        User Interfaces                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │   CLI Tool   │  │  REST API    │  │  Examples    │         │
│  │              │  │              │  │              │         │
│  │ ecourts_     │  │ api_server   │  │ examples.py  │         │
│  │ scraper.py   │  │ .py          │  │              │         │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘         │
│         │                  │                  │                  │
└─────────┼──────────────────┼──────────────────┼──────────────────┘
          │                  │                  │
          └──────────────────┴──────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Core Components                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌────────────────────────────────────────────────────────┐    │
│  │              ECourtsScraper Class                       │    │
│  ├────────────────────────────────────────────────────────┤    │
│  │                                                         │    │
│  │  • Session Management                                   │    │
│  │  • Captcha Handling                                     │    │
│  │  • HTTP Requests                                        │    │
│  │  • HTML Parsing                                         │    │
│  │  • Data Extraction                                      │    │
│  │                                                         │    │
│  │  Methods:                                               │    │
│  │  ├─ get_captcha()                                       │    │
│  │  ├─ search_by_cnr()                                     │    │
│  │  ├─ search_by_case_details()                           │    │
│  │  ├─ get_cause_list()                                    │    │
│  │  ├─ check_listing_for_dates()                          │    │
│  │  └─ download_case_pdf()                                │    │
│  │                                                         │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                  │
│  ┌────────────────────────────────────────────────────────┐    │
│  │              ECourtsCLI Class                           │    │
│  ├────────────────────────────────────────────────────────┤    │
│  │                                                         │    │
│  │  • User Interface Logic                                 │    │
│  │  • Output Formatting                                    │    │
│  │  • File Management                                      │    │
│  │                                                         │    │
│  │  Methods:                                               │    │
│  │  ├─ display_case_info()                                │    │
│  │  ├─ display_listing()                                   │    │
│  │  ├─ save_json()                                         │    │
│  │  ├─ run_cnr_search()                                    │    │
│  │  └─ run_cause_list()                                    │    │
│  │                                                         │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    External Services                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌────────────────────────────────────────────────────────┐    │
│  │          eCourts India Website                          │    │
│  │    https://services.ecourts.gov.in/ecourtindia_v6/     │    │
│  ├────────────────────────────────────────────────────────┤    │
│  │                                                         │    │
│  │  Endpoints:                                             │    │
│  │  ├─ /home/index (CNR Search)                           │    │
│  │  ├─ /casestatus/index (Case Search)                    │    │
│  │  ├─ /cause_list/index (Cause List)                     │    │
│  │  └─ /vendor/securimage/* (Captcha)                     │    │
│  │                                                         │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Data Storage                                │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌────────────────────────────────────────────────────────┐    │
│  │            ecourts_output/ Directory                    │    │
│  ├────────────────────────────────────────────────────────┤    │
│  │                                                         │    │
│  │  • case_<id>_<timestamp>.json                          │    │
│  │  • causelist_<date>_<timestamp>.json                   │    │
│  │  • captcha_temp.png (temporary)                         │    │
│  │                                                         │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘


═══════════════════════════════════════════════════════════════════
                          Data Flow
═══════════════════════════════════════════════════════════════════

User Request
     │
     ├──> CLI / API / Examples
     │
     └──> ECourtsCLI
            │
            ├──> Get Captcha
            │      │
            │      └──> User Input (Manual)
            │
            ├──> ECourtsScraper
            │      │
            │      ├──> HTTP Request to eCourts
            │      │
            │      ├──> Parse HTML Response
            │      │
            │      └──> Extract Data
            │
            ├──> Check Listing Dates
            │
            ├──> Format Output
            │      │
            │      ├──> Console Display
            │      │
            │      └──> Save JSON File
            │
            └──> Return Result


═══════════════════════════════════════════════════════════════════
                     Technology Stack
═══════════════════════════════════════════════════════════════════

┌─────────────────────────────────────────────────────────────────┐
│  Language:  Python 3.8+                                          │
├─────────────────────────────────────────────────────────────────┤
│  Web Scraping:                                                   │
│    • requests (HTTP client)                                      │
│    • beautifulsoup4 (HTML parsing)                               │
│    • lxml (XML/HTML parser)                                      │
├─────────────────────────────────────────────────────────────────┤
│  CLI:                                                            │
│    • argparse (argument parsing)                                 │
├─────────────────────────────────────────────────────────────────┤
│  API:                                                            │
│    • Flask (web framework)                                       │
├─────────────────────────────────────────────────────────────────┤
│  Testing:                                                        │
│    • unittest (unit testing)                                     │
├─────────────────────────────────────────────────────────────────┤
│  Data Format:                                                    │
│    • JSON (structured data)                                      │
└─────────────────────────────────────────────────────────────────┘


═══════════════════════════════════════════════════════════════════
                      Project Structure
═══════════════════════════════════════════════════════════════════

InternOpps/
│
├── Core Application
│   ├── ecourts_scraper.py     [Main scraper + CLI]
│   ├── api_server.py           [REST API server]
│   └── examples.py             [Usage examples]
│
├── Configuration
│   ├── requirements.txt        [Dependencies]
│   └── config.json            [Settings]
│
├── Testing
│   ├── test_scraper.py        [Unit tests]
│   └── verify_setup.py        [Installation check]
│
├── Documentation
│   ├── README.md              [Quick start]
│   ├── USAGE_GUIDE.md         [Complete guide]
│   ├── PROJECT_SUMMARY.md     [Overview]
│   └── CHANGELOG.md           [Version history]
│
├── Automation (Windows)
│   ├── setup.bat              [Setup script]
│   └── run.bat                [Interactive menu]
│
└── Other
    ├── .gitignore             [Git ignore]
    ├── LICENSE                [MIT license]
    └── ARCHITECTURE.md        [This file]


═══════════════════════════════════════════════════════════════════
                    API Architecture
═══════════════════════════════════════════════════════════════════

Client (Browser/curl/Python)
     │
     │ HTTP Request (JSON)
     ▼
┌─────────────────────┐
│   Flask Server      │
│   (Port 5000)       │
└─────────┬───────────┘
          │
          ├──> Route Handlers
          │      │
          │      ├─ GET  /
          │      ├─ GET  /api/captcha
          │      ├─ POST /api/search/cnr
          │      ├─ POST /api/search/case
          │      ├─ POST /api/causelist
          │      └─ POST /api/check-listing
          │
          └──> ECourtsScraper
                 │
                 └──> eCourts Website
                        │
                        └──> Response (JSON)


═══════════════════════════════════════════════════════════════════
                  Security Considerations
═══════════════════════════════════════════════════════════════════

✓ Manual Captcha Solving
  - Respects eCourts ToS
  - No automated bypassing

✓ No Credential Storage
  - No user passwords stored
  - Session-based only

✓ Rate Limiting Friendly
  - Manual captcha prevents abuse
  - Configurable timeouts

✓ Educational Purpose
  - Clear disclaimers
  - MIT License with disclaimer

⚠ Consider Adding:
  - Request rate limiting
  - User authentication (for API)
  - HTTPS enforcement
  - Input validation enhancement
```

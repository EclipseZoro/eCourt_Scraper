#!/usr/bin/env python3

from ecourts_scraper import ECourtsScraper, ECourtsCLI
from datetime import datetime
import json


def example_cnr_search():
    print("\n" + "="*60)
    print("EXAMPLE 1: CNR Search")
    print("="*60)
    
    cli = ECourtsCLI()
    cnr = "MHAU019999992015"
    
    print(f"\nSearching for CNR: {cnr}")
    print("Note: You'll need to enter the captcha manually")
    
    cli.run_cnr_search(cnr, check_today=True, check_tomorrow=True)


def example_case_search():
    print("\n" + "="*60)
    print("EXAMPLE 2: Case Details Search")
    print("="*60)
    
    cli = ECourtsCLI()
    
    print("\nSearching for case: CS/123/2023")
    print("Note: You'll need to enter the captcha manually")
    
    cli.run_case_search(
        state="MH",
        district="AU", 
        court="01",
        case_type="CS",
        case_no="123",
        case_year="2023",
        check_today=True,
        check_tomorrow=False
    )


def example_cause_list():
    print("\n" + "="*60)
    print("EXAMPLE 3: Download Cause List")
    print("="*60)
    
    cli = ECourtsCLI()
    today = datetime.now().strftime("%d-%m-%Y")
    
    print(f"\nFetching cause list for: {today}")
    print("Note: You'll need to enter the captcha manually")
    
    cli.run_cause_list(
        state="MH",
        district="AU",
        court="01",
        date=today
    )


def example_api_usage():
    print("\n" + "="*60)
    print("EXAMPLE 4: Using REST API")
    print("="*60)
    
    print("\nTo use the REST API:")
    print("1. Start the server: python api_server.py")
    print("2. Visit: http://localhost:5000")
    print("3. Use the API endpoints")
    
    print("\nExample API call using requests:")
    example_code = """
import requests

url = "http://localhost:5000/api/search/cnr"
data = {
    "cnr": "MHAU019999992015",
    "captcha": "ABC123"
}

response = requests.post(url, json=data)
result = response.json()
print(result)
"""
    print(example_code)


def main():
    print("\n" + "#"*60)
    print("#" + " "*58 + "#")
    print("#" + "  eCourts Scraper - Usage Examples".center(58) + "#")
    print("#" + " "*58 + "#")
    print("#"*60)
    
    print("\nThis script demonstrates different ways to use the eCourts scraper.")
    print("\nAvailable examples:")
    print("  1. CNR Search")
    print("  2. Case Details Search")
    print("  3. Download Cause List")
    print("  4. REST API Usage")
    print("  5. Run all examples (requires captcha input)")
    print("  0. Exit")
    
    while True:
        try:
            choice = input("\nSelect an example (0-5): ").strip()
            
            if choice == "1":
                example_cnr_search()
                break
            elif choice == "2":
                example_case_search()
                break
            elif choice == "3":
                example_cause_list()
                break
            elif choice == "4":
                example_api_usage()
                break
            elif choice == "5":
                print("\n[!] Running all examples...")
                print("[!] You'll need to solve captchas multiple times")
                input("\nPress Enter to continue...")
                example_cnr_search()
                example_case_search()
                example_cause_list()
                example_api_usage()
                break
            elif choice == "0":
                print("\nExiting...")
                break
            else:
                print("[!] Invalid choice. Please select 0-5")
                
        except KeyboardInterrupt:
            print("\n\nInterrupted by user. Exiting...")
            break
    
    print("\n" + "="*60)
    print("Thank you for trying eCourts Scraper!")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()

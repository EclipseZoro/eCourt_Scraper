#!/usr/bin/env python3

from ecourts_scraper import ECourtsCLI
from datetime import datetime
import os


def demo_causelist_pdf():
    print("\n" + "="*70)
    print(" "*15 + "eCourts Cause List PDF Demo")
    print("="*70)
    
    print("\n[INFO] This demo creates a sample cause list PDF")
    print("[INFO] In production, data would come from eCourts website\n")
    
    cli = ECourtsCLI()
    
    sample_cause_list_data = {
        'date': datetime.now().strftime("%d-%m-%Y"),
        'court': 'District Court, Sample District',
        'total_cases': 5,
        'cases': [
            {
                'serial_number': '1',
                'case_number': 'CS/123/2023',
                'party_names': 'Plaintiff Name vs Defendant Name',
                'case_type': 'Civil Suit',
                'purpose': 'Arguments on IA'
            },
            {
                'serial_number': '2',
                'case_number': 'CRL/456/2023',
                'party_names': 'State of Maharashtra vs Accused Person',
                'case_type': 'Criminal Case',
                'purpose': 'Evidence Recording'
            },
            {
                'serial_number': '3',
                'case_number': 'MA/789/2023',
                'party_names': 'Petitioner ABC vs Respondent XYZ',
                'case_type': 'Miscellaneous Application',
                'purpose': 'Final Hearing'
            },
            {
                'serial_number': '4',
                'case_number': 'CS/234/2024',
                'party_names': 'Company A Private Limited vs Company B Private Limited',
                'case_type': 'Civil Suit',
                'purpose': 'Cross Examination'
            },
            {
                'serial_number': '5',
                'case_number': 'FA/567/2024',
                'party_names': 'Appellant Name vs Respondent Name and Others',
                'case_type': 'First Appeal',
                'purpose': 'Final Arguments'
            }
        ]
    }
    
    print("[*] Creating sample cause list PDF...")
    print(f"[*] Date: {sample_cause_list_data['date']}")
    print(f"[*] Court: {sample_cause_list_data['court']}")
    print(f"[*] Total Cases: {sample_cause_list_data['total_cases']}\n")
    
    print("="*70)
    print("SAMPLE CAUSE LIST")
    print("="*70)
    for case in sample_cause_list_data['cases']:
        print(f"\nS.No: {case['serial_number']}")
        print(f"Case Number: {case['case_number']}")
        print(f"Parties: {case['party_names']}")
        print(f"Type: {case['case_type']}")
        print(f"Purpose: {case['purpose']}")
        print("-"*70)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    pdf_filename = f"DEMO_causelist_{sample_cause_list_data['date']}_{timestamp}.pdf"
    json_filename = f"DEMO_causelist_{sample_cause_list_data['date']}_{timestamp}.json"
    
    cli.save_causelist_pdf(sample_cause_list_data, pdf_filename)
    cli.save_json(sample_cause_list_data, json_filename)
    
    print("\n" + "="*70)
    print("[✓] DEMO COMPLETED SUCCESSFULLY!")
    print("="*70)
    print("\nGenerated files in 'ecourts_output/' directory:")
    print(f"  1. {pdf_filename} (PDF format - MAIN OUTPUT)")
    print(f"  2. {json_filename} (JSON format - Backup)")
    
    pdf_path = os.path.join(cli.output_dir, pdf_filename)
    if os.path.exists(pdf_path):
        size = os.path.getsize(pdf_path)
        print(f"\n[✓] PDF file size: {size:,} bytes")
        print(f"[✓] Full path: {os.path.abspath(pdf_path)}")
    
    print("\n" + "="*70)
    print("FEATURES IMPLEMENTED:")
    print("="*70)
    print("✓ Cause list scraping from eCourts")
    print("✓ Automatic PDF generation")
    print("✓ Professional PDF formatting with:")
    print("  - Header with date, court, and case count")
    print("  - Formatted table with all case details")
    print("  - Footer with timestamp")
    print("  - Color-coded rows for readability")
    print("✓ JSON backup for data processing")
    print("✓ Command-line interface")
    print("✓ Multiple search options")
    
    print("\n" + "="*70)
    print("PRODUCTION USAGE:")
    print("="*70)
    print("\nTo fetch real cause list from eCourts:")
    print("  python ecourts_scraper.py --causelist --state MH --district AU --court 01")
    print("\nThis will:")
    print("  1. Show captcha (you enter manually)")
    print("  2. Fetch cause list from eCourts website")
    print("  3. Display on console")
    print("  4. Save as PDF (PRIMARY OUTPUT)")
    print("  5. Save as JSON (backup)")
    
    print("\n" + "="*70 + "\n")


if __name__ == "__main__":
    demo_causelist_pdf()

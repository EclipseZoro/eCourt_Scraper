#!/usr/bin/env python3

import requests
import argparse
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import os
from bs4 import BeautifulSoup
import sys
import re
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.units import inch


class ECourtsScraper:
    BASE_URL = "https://services.ecourts.gov.in/ecourtindia_v6/"
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.9',
        })
        self.captcha_token = None
        
    def get_captcha(self) -> Tuple[Optional[bytes], Optional[str]]:
        try:
            home_response = self.session.get(self.BASE_URL)
            
            captcha_url = f"{self.BASE_URL}vendor/securimage/securimage_show.php"
            captcha_response = self.session.get(captcha_url)
            
            if captcha_response.status_code == 200:
                return captcha_response.content, captcha_url
                
        except Exception as e:
            print(f"Error fetching captcha: {e}")
        return None, None
        
    def solve_captcha_manual(self) -> str:
        captcha_img, _ = self.get_captcha()
        if not captcha_img:
            return ""
            
        captcha_file = "captcha_temp.png"
        with open(captcha_file, 'wb') as f:
            f.write(captcha_img)
            
        print(f"\n[!] Captcha saved to {captcha_file}")
        print("[!] Please open the image and enter the captcha below:")
        captcha_text = input("Enter captcha: ").strip()
        
        try:
            os.remove(captcha_file)
        except:
            pass
            
        return captcha_text
        
    def search_by_cnr(self, cnr: str, captcha: str) -> Optional[Dict]:
        try:
            search_url = f"{self.BASE_URL}?p=home/index"
            
            data = {
                'cnr_number': cnr,
                'captcha_code': captcha,
                'submitlink': 'Search'
            }
            
            response = self.session.post(search_url, data=data)
            
            if response.status_code == 200:
                return self._parse_case_details(response.text)
                
        except Exception as e:
            print(f"Error searching by CNR: {e}")
        return None
        
    def search_by_case_details(self, state_code: str, dist_code: str, court_code: str, 
                               case_type: str, case_no: str, case_year: str, captcha: str) -> Optional[Dict]:
        try:
            search_url = f"{self.BASE_URL}?p=casestatus/index"
            
            data = {
                'state_code': state_code,
                'dist_code': dist_code,
                'court_code': court_code,
                'case_type': case_type,
                'case_no': case_no,
                'case_year': case_year,
                'captcha_code': captcha,
                'submitlink': 'Search'
            }
            
            response = self.session.post(search_url, data=data)
            
            if response.status_code == 200:
                return self._parse_case_details(response.text)
                
        except Exception as e:
            print(f"Error searching by case details: {e}")
        return None
        
    def get_cause_list(self, state_code: str, dist_code: str, court_code: str, 
                      date: str, captcha: str) -> Optional[List[Dict]]:
        try:
            causelist_url = f"{self.BASE_URL}?p=cause_list/index"
            
            data = {
                'state_code': state_code,
                'dist_code': dist_code,
                'court_code': court_code,
                'date': date,
                'captcha_code': captcha,
                'submitlink': 'Get Cause List'
            }
            
            response = self.session.post(causelist_url, data=data)
            
            if response.status_code == 200:
                return self._parse_cause_list(response.text)
                
        except Exception as e:
            print(f"Error fetching cause list: {e}")
        return None
        
    def _parse_case_details(self, html: str) -> Dict:
        soup = BeautifulSoup(html, 'html.parser')
        case_data = {}
        
        try:
            table = soup.find('table', {'class': 'case_details'}) or soup.find('table')
            
            if table:
                rows = table.find_all('tr')
                for row in rows:
                    cells = row.find_all('td')
                    if len(cells) >= 2:
                        key = cells[0].get_text(strip=True)
                        value = cells[1].get_text(strip=True)
                        case_data[key] = value
                        
            listing_table = soup.find('table', {'id': 'listing'})
            if listing_table:
                case_data['listings'] = []
                rows = listing_table.find_all('tr')[1:]
                for row in rows:
                    cells = row.find_all('td')
                    if len(cells) >= 3:
                        listing = {
                            'date': cells[0].get_text(strip=True),
                            'serial_number': cells[1].get_text(strip=True),
                            'court_name': cells[2].get_text(strip=True)
                        }
                        case_data['listings'].append(listing)
                        
        except Exception as e:
            print(f"Error parsing case details: {e}")
            
        return case_data
        
    def _parse_cause_list(self, html: str) -> List[Dict]:
        soup = BeautifulSoup(html, 'html.parser')
        cause_list = []
        
        try:
            table = soup.find('table', {'class': 'cause_list'}) or soup.find('table')
            
            if table:
                rows = table.find_all('tr')[1:]
                for row in rows:
                    cells = row.find_all('td')
                    if len(cells) >= 5:
                        case = {
                            'serial_number': cells[0].get_text(strip=True),
                            'case_number': cells[1].get_text(strip=True),
                            'party_names': cells[2].get_text(strip=True),
                            'case_type': cells[3].get_text(strip=True),
                            'purpose': cells[4].get_text(strip=True)
                        }
                        cause_list.append(case)
                        
        except Exception as e:
            print(f"Error parsing cause list: {e}")
            
        return cause_list
        
    def check_listing_for_dates(self, case_data: Dict, dates: List[str]) -> Optional[Dict]:
        if 'listings' not in case_data:
            return None
            
        for listing in case_data['listings']:
            listing_date = listing.get('date', '')
            for target_date in dates:
                if target_date in listing_date:
                    return listing
                    
        return None
        
    def download_case_pdf(self, case_url: str, output_file: str) -> bool:
        try:
            response = self.session.get(case_url, stream=True)
            
            if response.status_code == 200:
                with open(output_file, 'wb') as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        f.write(chunk)
                return True
                
        except Exception as e:
            print(f"Error downloading PDF: {e}")
        return False


class ECourtsCLI:
    def __init__(self):
        self.scraper = ECourtsScraper()
        self.output_dir = "ecourts_output"
        os.makedirs(self.output_dir, exist_ok=True)
        
    def format_date(self, date: datetime) -> str:
        return date.strftime("%d-%m-%Y")
        
    def save_json(self, data: Dict, filename: str):
        filepath = os.path.join(self.output_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"\n[✓] Saved to: {filepath}")
        
    def save_text(self, content: str, filename: str):
        filepath = os.path.join(self.output_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"\n[✓] Saved to: {filepath}")
        
    def save_causelist_pdf(self, cause_list_data: Dict, filename: str):
        filepath = os.path.join(self.output_dir, filename)
        
        doc = SimpleDocTemplate(filepath, pagesize=A4)
        elements = []
        styles = getSampleStyleSheet()
        
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=16,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=30,
            alignment=1
        )
        
        subtitle_style = ParagraphStyle(
            'CustomSubtitle',
            parent=styles['Normal'],
            fontSize=12,
            textColor=colors.HexColor('#7f8c8d'),
            spaceAfter=20,
            alignment=1
        )
        
        title = Paragraph("eCourts India - Cause List", title_style)
        elements.append(title)
        
        date_info = cause_list_data.get('date', 'N/A')
        court_info = cause_list_data.get('court', 'N/A')
        total_cases = cause_list_data.get('total_cases', 0)
        
        subtitle = Paragraph(f"Date: {date_info} | Court: {court_info} | Total Cases: {total_cases}", subtitle_style)
        elements.append(subtitle)
        elements.append(Spacer(1, 0.3*inch))
        
        data = [['S.No', 'Case Number', 'Party Names', 'Case Type', 'Purpose']]
        
        for case in cause_list_data.get('cases', []):
            row = [
                case.get('serial_number', ''),
                case.get('case_number', ''),
                case.get('party_names', '')[:50] + '...' if len(case.get('party_names', '')) > 50 else case.get('party_names', ''),
                case.get('case_type', ''),
                case.get('purpose', '')[:40] + '...' if len(case.get('purpose', '')) > 40 else case.get('purpose', '')
            ]
            data.append(row)
        
        table = Table(data, colWidths=[0.6*inch, 1.5*inch, 2.5*inch, 1*inch, 1.8*inch])
        
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.white),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 8),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        
        elements.append(table)
        
        elements.append(Spacer(1, 0.3*inch))
        footer_style = ParagraphStyle(
            'Footer',
            parent=styles['Normal'],
            fontSize=8,
            textColor=colors.grey,
            alignment=1
        )
        footer = Paragraph(f"Generated on {datetime.now().strftime('%d-%m-%Y %H:%M:%S')} | eCourts Scraper v1.0", footer_style)
        elements.append(footer)
        
        doc.build(elements)
        print(f"\n[✓] PDF saved to: {filepath}")
        
    def display_case_info(self, case_data: Dict):
        print("\n" + "="*60)
        print("CASE DETAILS")
        print("="*60)
        
        for key, value in case_data.items():
            if key != 'listings':
                print(f"{key}: {value}")
                
        if 'listings' in case_data and case_data['listings']:
            print("\n" + "-"*60)
            print("COURT LISTINGS")
            print("-"*60)
            for listing in case_data['listings']:
                print(f"\nDate: {listing['date']}")
                print(f"Serial Number: {listing['serial_number']}")
                print(f"Court Name: {listing['court_name']}")
                
    def display_listing(self, listing: Dict):
        print("\n" + "="*60)
        print("CASE IS LISTED!")
        print("="*60)
        print(f"Date: {listing['date']}")
        print(f"Serial Number: {listing['serial_number']}")
        print(f"Court Name: {listing['court_name']}")
        print("="*60)
        
    def display_cause_list(self, cause_list: List[Dict]):
        print("\n" + "="*60)
        print(f"CAUSE LIST ({len(cause_list)} cases)")
        print("="*60)
        
        for case in cause_list:
            print(f"\nS.No: {case['serial_number']}")
            print(f"Case Number: {case['case_number']}")
            print(f"Parties: {case['party_names']}")
            print(f"Type: {case['case_type']}")
            print(f"Purpose: {case['purpose']}")
            print("-"*60)
            
    def run_cnr_search(self, cnr: str, check_today: bool, check_tomorrow: bool):
        print(f"\n[*] Searching for CNR: {cnr}")
        
        captcha = self.scraper.solve_captcha_manual()
        if not captcha:
            print("[!] Captcha required")
            return
            
        case_data = self.scraper.search_by_cnr(cnr, captcha)
        
        if not case_data:
            print("[!] No case found or error occurred")
            return
            
        self.display_case_info(case_data)
        
        dates_to_check = []
        if check_today:
            dates_to_check.append(self.format_date(datetime.now()))
        if check_tomorrow:
            dates_to_check.append(self.format_date(datetime.now() + timedelta(days=1)))
            
        if dates_to_check:
            listing = self.scraper.check_listing_for_dates(case_data, dates_to_check)
            if listing:
                self.display_listing(listing)
            else:
                print("\n[i] Case is not listed for the specified dates")
                
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.save_json(case_data, f"case_{cnr}_{timestamp}.json")
        
    def run_case_search(self, state: str, district: str, court: str,
                       case_type: str, case_no: str, case_year: str,
                       check_today: bool, check_tomorrow: bool):
        print(f"\n[*] Searching for case: {case_type}/{case_no}/{case_year}")
        
        captcha = self.scraper.solve_captcha_manual()
        if not captcha:
            print("[!] Captcha required")
            return
            
        case_data = self.scraper.search_by_case_details(
            state, district, court, case_type, case_no, case_year, captcha
        )
        
        if not case_data:
            print("[!] No case found or error occurred")
            return
            
        self.display_case_info(case_data)
        
        dates_to_check = []
        if check_today:
            dates_to_check.append(self.format_date(datetime.now()))
        if check_tomorrow:
            dates_to_check.append(self.format_date(datetime.now() + timedelta(days=1)))
            
        if dates_to_check:
            listing = self.scraper.check_listing_for_dates(case_data, dates_to_check)
            if listing:
                self.display_listing(listing)
            else:
                print("\n[i] Case is not listed for the specified dates")
                
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.save_json(case_data, f"case_{case_no}_{timestamp}.json")
        
    def run_cause_list(self, state: str, district: str, court: str, date: str = None):
        if not date:
            date = self.format_date(datetime.now())
            
        print(f"\n[*] Fetching cause list for {date}")
        
        captcha = self.scraper.solve_captcha_manual()
        if not captcha:
            print("[!] Captcha required")
            return
            
        cause_list = self.scraper.get_cause_list(state, district, court, date, captcha)
        
        if not cause_list:
            print("[!] No cause list found or error occurred")
            return
            
        self.display_cause_list(cause_list)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        cause_list_data = {
            'date': date,
            'court': court,
            'total_cases': len(cause_list),
            'cases': cause_list
        }
        
        self.save_json(cause_list_data, f"causelist_{date}_{timestamp}.json")
        self.save_causelist_pdf(cause_list_data, f"causelist_{date}_{timestamp}.pdf")



def main():
    parser = argparse.ArgumentParser(
        description='eCourts India Case Listing Scraper',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s --cnr MHAU019999992015 --today
  %(prog)s --case-no 123 --case-type CS --case-year 2023 --tomorrow
  %(prog)s --causelist --state MH --district AU --court 01
        '''
    )
    
    parser.add_argument('--cnr', help='CNR number (16 digit alphanumeric)')
    
    parser.add_argument('--case-type', help='Case type (e.g., CS, CRL, etc.)')
    parser.add_argument('--case-no', help='Case number')
    parser.add_argument('--case-year', help='Case year')
    
    parser.add_argument('--state', help='State code')
    parser.add_argument('--district', help='District code')
    parser.add_argument('--court', help='Court code')
    
    parser.add_argument('--today', action='store_true', help='Check if listed today')
    parser.add_argument('--tomorrow', action='store_true', help='Check if listed tomorrow')
    
    parser.add_argument('--causelist', action='store_true', help='Download cause list')
    parser.add_argument('--date', help='Date for cause list (DD-MM-YYYY format)')
    
    parser.add_argument('--output-dir', default='ecourts_output', help='Output directory')
    
    args = parser.parse_args()
    
    if len(sys.argv) == 1:
        parser.print_help()
        return
        
    cli = ECourtsCLI()
    cli.output_dir = args.output_dir
    os.makedirs(cli.output_dir, exist_ok=True)
    
    if args.cnr:
        cli.run_cnr_search(args.cnr, args.today, args.tomorrow)
        
    elif args.case_type and args.case_no and args.case_year:
        if not all([args.state, args.district, args.court]):
            print("[!] Error: --state, --district, and --court are required for case search")
            return
            
        cli.run_case_search(
            args.state, args.district, args.court,
            args.case_type, args.case_no, args.case_year,
            args.today, args.tomorrow
        )
        
    elif args.causelist:
        if not all([args.state, args.district, args.court]):
            print("[!] Error: --state, --district, and --court are required for cause list")
            return
            
        cli.run_cause_list(args.state, args.district, args.court, args.date)
        
    else:
        print("[!] Error: Please provide either --cnr or case details or --causelist")
        parser.print_help()


if __name__ == "__main__":
    main()

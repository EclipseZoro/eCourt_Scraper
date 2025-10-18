from flask import Flask, request, jsonify, render_template_string
from ecourts_scraper import ECourtsScraper
from datetime import datetime, timedelta
import os

app = Flask(__name__)
scraper = ECourtsScraper()

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>eCourts Scraper API</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            max-width: 900px;
            margin: 50px auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        h1 {
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }
        .endpoint {
            background: #ecf0f1;
            padding: 15px;
            margin: 15px 0;
            border-radius: 5px;
            border-left: 4px solid #3498db;
        }
        .method {
            display: inline-block;
            padding: 5px 10px;
            background: #3498db;
            color: white;
            border-radius: 3px;
            font-weight: bold;
            margin-right: 10px;
        }
        code {
            background: #2c3e50;
            color: #ecf0f1;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
        }
        .example {
            background: #fff9e6;
            padding: 10px;
            margin-top: 10px;
            border-radius: 3px;
            font-size: 0.9em;
        }
        ul {
            line-height: 1.8;
        }
        a {
            color: #3498db;
            text-decoration: none;
        }
        a:hover {
            text-decoration: underline;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>📋 eCourts India Scraper API</h1>
        <p>Simple REST API to fetch court listings from eCourts India</p>
        
        <div class="endpoint">
            <span class="method">POST</span>
            <strong>/api/search/cnr</strong>
            <p>Search case by CNR number</p>
            <div class="example">
                <strong>Request Body:</strong><br>
                <code>{"cnr": "MHAU019999992015", "captcha": "ABC123"}</code>
            </div>
        </div>
        
        <div class="endpoint">
            <span class="method">POST</span>
            <strong>/api/search/case</strong>
            <p>Search case by details</p>
            <div class="example">
                <strong>Request Body:</strong><br>
                <code>{"state": "MH", "district": "AU", "court": "01", "case_type": "CS", "case_no": "123", "case_year": "2023", "captcha": "ABC123"}</code>
            </div>
        </div>
        
        <div class="endpoint">
            <span class="method">POST</span>
            <strong>/api/causelist</strong>
            <p>Get cause list for a date</p>
            <div class="example">
                <strong>Request Body:</strong><br>
                <code>{"state": "MH", "district": "AU", "court": "01", "date": "18-10-2025", "captcha": "ABC123"}</code>
            </div>
        </div>
        
        <div class="endpoint">
            <span class="method">POST</span>
            <strong>/api/check-listing</strong>
            <p>Check if case is listed today/tomorrow</p>
            <div class="example">
                <strong>Request Body:</strong><br>
                <code>{"cnr": "MHAU019999992015", "check_today": true, "check_tomorrow": true, "captcha": "ABC123"}</code>
            </div>
        </div>
        
        <div class="endpoint">
            <span class="method">GET</span>
            <strong>/api/captcha</strong>
            <p>Get captcha image URL</p>
        </div>
        
        <h2>📖 Usage Notes</h2>
        <ul>
            <li>All search endpoints require a valid captcha code</li>
            <li>Get captcha from <code>/api/captcha</code> endpoint first</li>
            <li>Results are returned as JSON</li>
            <li>Date format: DD-MM-YYYY</li>
        </ul>
        
        <h2>🔗 Quick Links</h2>
        <p>
            <a href="/api/captcha" target="_blank">View Captcha</a> | 
            <a href="https://services.ecourts.gov.in/ecourtindia_v6/" target="_blank">eCourts Website</a>
        </p>
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/captcha', methods=['GET'])
def get_captcha():
    captcha_img, captcha_url = scraper.get_captcha()
    
    if captcha_img:
        return {
            'status': 'success',
            'message': 'Please solve the captcha manually from eCourts website',
            'captcha_url': f"{scraper.BASE_URL}vendor/securimage/securimage_show.php"
        }
    
    return jsonify({'status': 'error', 'message': 'Failed to fetch captcha'}), 500

@app.route('/api/search/cnr', methods=['POST'])
def search_cnr():
    data = request.get_json()
    
    if not data or 'cnr' not in data or 'captcha' not in data:
        return jsonify({'status': 'error', 'message': 'CNR and captcha required'}), 400
    
    result = scraper.search_by_cnr(data['cnr'], data['captcha'])
    
    if result:
        return jsonify({'status': 'success', 'data': result})
    
    return jsonify({'status': 'error', 'message': 'Case not found or invalid captcha'}), 404

@app.route('/api/search/case', methods=['POST'])
def search_case():
    data = request.get_json()
    
    required = ['state', 'district', 'court', 'case_type', 'case_no', 'case_year', 'captcha']
    if not data or not all(k in data for k in required):
        return jsonify({'status': 'error', 'message': f'Required fields: {", ".join(required)}'}), 400
    
    result = scraper.search_by_case_details(
        data['state'], data['district'], data['court'],
        data['case_type'], data['case_no'], data['case_year'],
        data['captcha']
    )
    
    if result:
        return jsonify({'status': 'success', 'data': result})
    
    return jsonify({'status': 'error', 'message': 'Case not found or invalid captcha'}), 404

@app.route('/api/causelist', methods=['POST'])
def get_causelist():
    data = request.get_json()
    
    required = ['state', 'district', 'court', 'captcha']
    if not data or not all(k in data for k in required):
        return jsonify({'status': 'error', 'message': f'Required fields: {", ".join(required)}'}), 400
    
    date = data.get('date', datetime.now().strftime("%d-%m-%Y"))
    
    result = scraper.get_cause_list(
        data['state'], data['district'], data['court'],
        date, data['captcha']
    )
    
    if result:
        return jsonify({
            'status': 'success',
            'date': date,
            'total_cases': len(result),
            'data': result
        })
    
    return jsonify({'status': 'error', 'message': 'Cause list not found or invalid captcha'}), 404

@app.route('/api/check-listing', methods=['POST'])
def check_listing():
    data = request.get_json()
    
    if not data or 'cnr' not in data or 'captcha' not in data:
        return jsonify({'status': 'error', 'message': 'CNR and captcha required'}), 400
    
    case_data = scraper.search_by_cnr(data['cnr'], data['captcha'])
    
    if not case_data:
        return jsonify({'status': 'error', 'message': 'Case not found or invalid captcha'}), 404
    
    dates_to_check = []
    if data.get('check_today'):
        dates_to_check.append(datetime.now().strftime("%d-%m-%Y"))
    if data.get('check_tomorrow'):
        dates_to_check.append((datetime.now() + timedelta(days=1)).strftime("%d-%m-%Y"))
    
    if not dates_to_check:
        return jsonify({'status': 'error', 'message': 'Specify check_today or check_tomorrow'}), 400
    
    listing = scraper.check_listing_for_dates(case_data, dates_to_check)
    
    if listing:
        return jsonify({
            'status': 'success',
            'is_listed': True,
            'listing': listing,
            'case_data': case_data
        })
    
    return jsonify({
        'status': 'success',
        'is_listed': False,
        'message': 'Case is not listed for specified dates',
        'case_data': case_data
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'service': 'eCourts Scraper API'})

if __name__ == '__main__':
    print("\n" + "="*60)
    print("eCourts Scraper API Server")
    print("="*60)
    print("\nServer running at: http://localhost:5000")
    print("API Documentation: http://localhost:5000")
    print("\nPress CTRL+C to stop")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)

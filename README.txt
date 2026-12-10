CLOUD SECURITY SCANNER
======================

Requirements:
- Python 3.9 or newer
- Internet connection for the first Flask installation

Setup:
1. Extract the ZIP file.
2. Open a terminal in the extracted cloud_security folder.
3. (Optional but recommended) Create a virtual environment:
   python -m venv .venv

4. Activate it:
   Windows:
     .venv\Scripts\activate
   macOS/Linux:
     source .venv/bin/activate

5. Install dependencies:
   python -m pip install -r requirements.txt

6. Start the application:
   python app.py

7. Open this address in your browser:
   http://127.0.0.1:5000

The page starts with sample configuration. Click "Scan Cloud Security"
to see four sample findings. You can replace the JSON with your own
configuration values and scan again.

Expected JSON keys (all values must be true or false):
- storage_public
- ssh_open_to_world
- encryption_enabled
- mfa_enabled
- audit_logging_enabled

Important:
This is an educational configuration-checking demo. It does not connect
to AWS, Azure, Google Cloud, or any real cloud account. It does not
replace a professional security audit. Flask debug mode is enabled for
local development only; do not expose this development server publicly.

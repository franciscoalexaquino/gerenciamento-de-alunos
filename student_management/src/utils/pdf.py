import io
import os
import requests

PDF_API_URL = os.environ.get('PDF_API_URL', 'http://localhost:5001/extract')


def send_pdf_to_service(file_storage):
    # file_storage is Werkzeug FileStorage
    files = {'pdf': (file_storage.filename, file_storage.stream, file_storage.mimetype or 'application/pdf')}
    resp = requests.post(PDF_API_URL, files=files, timeout=30)
    resp.raise_for_status()
    return resp.json()

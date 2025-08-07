from io import StringIO
import pandas as pd
from flask import Flask, request, send_file
from tempfile import NamedTemporaryFile

app = Flask(__name__)

@app.route('/api/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return {'error': 'No file part'}, 400

    file = request.files['file']
    df = pd.read_csv(file)

    # Example processing: add a dummy column
    df['processed'] = True

    # Save to temporary CSV file
    with NamedTemporaryFile(delete=False, suffix=".csv") as tmp:
        df.to_csv(tmp.name, index=False)
        tmp.seek(0)
        return send_file(tmp.name, as_attachment=True, download_name="master_sheet.csv")
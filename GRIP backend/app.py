from flask import Flask, jsonify, request
# This is the corrected import path
from src.core.engine import ResistanceScanner

# --- Run the one-time data setup BEFORE starting the app ---
# setup_gene_library()
# -----------------------------------------------------------

app = Flask(__name__)

@app.route("/api/predict", methods=["POST"])
def predict():
    if 'file' not in request.files:
        return jsonify({"status": "error", "message": "No file part in the request"}), 400

    file = request.files['file']
    print(file)

    if file.filename == '':
        return jsonify({"status": "error", "message": "No selected file"}), 400

    if file:
        try:
            fasta_content = file.read().decode("utf-8")
            scanner = ResistanceScanner(use_ml=False) # Start with ML off for simpler testing
            print ("Processing file {file.fileName}")
            report = scanner.scanContent(fasta_content, sampleName="file.filename")
            return jsonify(report)
        except Exception as e:
            print(f"An error occurred: {e}")
            return jsonify({"status": "error", "message": "An internal server error occurred."}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
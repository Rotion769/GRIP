from pretrained_amr import PretrainedAMRPredictor

predictor = PretrainedAMRPredictor()

# Your BLAST results
detected_genes = {
    'blaTEM': 95.5,
    'mecA': 96.1
}

# Get instant predictions
report = predictor.generate_report(
    sample_name="patient_001",
    detected_genes=detected_genes,
    output_json="report.json",
    output_html="report.html"
)
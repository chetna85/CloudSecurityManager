import argparse
import logging
from src.config_scanner import run_checkov
from src.log_analyzer import detect_anomalies
from src.ai_triage import triage_risks
from src.reporter import generate_reports

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def main():
    parser = argparse.ArgumentParser(description="Cloud & API Security Posture Management MVP")
    parser.add_argument("--config-dir", required=True, help="Directory containing Infrastructure-as-Code files")
    parser.add_argument("--logs", required=True, help="Path to API access logs (JSON/CSV)")
    
    args = parser.parse_args()
    
    logging.info("Starting Scan Pipeline")
    
    # 1. Config Scanning
    config_findings = run_checkov(args.config_dir)
    logging.info(f"Found {len(config_findings)} IaC misconfigurations.")
    
    # 2. Log Anomaly Detection
    api_anomalies = detect_anomalies(args.logs)
    logging.info(f"Detected {len(api_anomalies)} anomalous API events.")
    
    # 3. AI Triage
    llm_analysis = triage_risks(config_findings, api_anomalies)
    
    # 4. Reporting
    json_report, md_report = generate_reports(llm_analysis)
    
    logging.info("Scan Pipeline Complete")
    logging.info(f"JSON Report saved to: {json_report}")
    logging.info(f"Markdown Report saved to: {md_report}")

if __name__ == "__main__":
    main()

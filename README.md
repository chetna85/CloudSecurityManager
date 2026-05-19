# Cloud & API Security Posture Management (MVP)

An AI-driven security posture management system that combines static Infrastructure-as-Code (IaC) analysis, machine learning-based API log anomaly detection, and LLM-driven alert triage to proactively detect vulnerabilities and combat security alert fatigue.

Read the full architecture breakdown in [Part 1: Designing an AI-Driven System for Cloud and API Security Risk Detection](https://medium.com/@msg.chetna.sharma/part-1-designing-an-ai-driven-system-for-cloud-and-api-security-risk-detection-44dca7ff81a4).

## Features
- **Static Configuration Scanning:** Analyzes Terraform/YAML files using `Checkov` to flag insecure infrastructure defaults before deployment.
- **Dynamic API Anomaly Detection:** Uses an `scikit-learn` Isolation Forest model to analyze API access logs and flag statistically anomalous behavior (e.g., unusual payload sizes, irregular request frequencies).
- **AI Virtual Analyst (Triage):** Correlates static weaknesses with dynamic anomalies via an LLM (OpenAI GPT-4o) to filter out false positives and highlight actionable, high-priority threats.

## Prerequisites
- Python 3.11+
- OpenAI API Key

## Getting Started

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd CloudSecurityManager
   ```

2. **Create and activate a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set your OpenAI API Key**
   ```bash
   export OPENAI_API_KEY="sk-your-api-key"
   ```

## Usage

The project comes with a set of sample data out-of-the-box for quick testing:
- `infra/main.tf`: Contains a deliberately vulnerable AWS S3 bucket configuration.
- `api_logs.json`: Contains synthetic API logs featuring a simulated anomalous data-exfiltration event.

To execute the complete security pipeline against the sample data:
```bash
python run_scan.py --config-dir ./infra --logs ./api_logs.json
```

### Output

The orchestrator will output its progress to the console and automatically generate two report files in a new `reports/` directory:
1. `scan_result_<timestamp>.json`: The raw structured JSON output from the AI triage model.
2. `scan_summary_<timestamp>.md`: A human-readable Markdown report summarizing the security posture and the highest priority threats.

## Core Architecture
- **`src/config_scanner.py`**: Interacts with the `checkov` subprocess to extract vulnerability findings.
- **`src/log_analyzer.py`**: Uses `pandas` to extract numerical features and flags outliers using an Isolation Forest.
- **`src/ai_triage.py`**: Bundles the static vulnerabilities and dynamic anomalies, prompting the LLM for correlation and prioritization.
- **`src/reporter.py`**: Formats and exports the final actionable output.

import os
import json
import logging
from openai import OpenAI

def triage_risks(config_findings: list, api_anomalies: list) -> dict:
    """Uses LLM to triage and correlate risks."""
    logging.info("Starting AI Risk Triage.")
    
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        logging.error("OPENAI_API_KEY environment variable not set. Skipping AI triage.")
        return {"error": "Missing OpenAI API Key"}
        
    client = OpenAI(api_key=api_key)
    
    config_sample = config_findings[:50]
    anomaly_sample = api_anomalies[:50]

    prompt = f"""
    You are an expert security analyst. Given the following IaC misconfigurations and anomalous API events, 
    identify if any API anomalies exploit the misconfigurations. Filter out low-risk events and return a 
    structured JSON response containing the top 3 highest priority threats with a human-readable justification.

    IaC Misconfigurations:
    {json.dumps(config_sample, indent=2)}

    Anomalous API Events:
    {json.dumps(anomaly_sample, indent=2)}
    
    Response format should be exactly like this JSON:
    {{
        "top_threats": [
            {{
                "title": "Threat Title",
                "description": "Detailed justification of why this is a high priority threat, correlating IaC and API logs if applicable.",
                "severity": "High/Critical",
                "recommendation": "Remediation steps"
            }}
        ],
        "summary": "Overall summary of the security posture."
    }}
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a cloud security expert assistant that outputs valid JSON."},
                {"role": "user", "content": prompt}
            ],
            response_format={ "type": "json_object" }
        )
        
        result_content = response.choices[0].message.content
        return json.loads(result_content)
    except Exception as e:
        logging.error(f"Error during LLM triage: {e}")
        return {"error": str(e)}

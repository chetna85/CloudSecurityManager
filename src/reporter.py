import json
import os
from datetime import datetime

def generate_reports(llm_analysis: dict, output_dir: str = "reports"):
    """Generates JSON and Markdown reports."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_path = os.path.join(output_dir, f"scan_result_{timestamp}.json")
    md_path = os.path.join(output_dir, f"scan_summary_{timestamp}.md")
    
    # Write JSON
    with open(json_path, 'w') as f:
        json.dump(llm_analysis, f, indent=4)
        
    # Write Markdown
    with open(md_path, 'w') as f:
        f.write("# Cloud & API Security Posture Management Report\n\n")
        f.write(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        if "error" in llm_analysis:
            f.write(f"## Error\n\n{llm_analysis['error']}\n")
            return json_path, md_path
            
        f.write("## Executive Summary\n\n")
        f.write(f"{llm_analysis.get('summary', 'No summary provided.')}\n\n")
        
        f.write("## Top Threats Identified\n\n")
        threats = llm_analysis.get('top_threats', [])
        if not threats:
            f.write("No significant threats identified.\n")
        else:
            for i, threat in enumerate(threats, 1):
                f.write(f"### {i}. {threat.get('title', 'Unknown Threat')} ({threat.get('severity', 'Unknown')})\n\n")
                f.write(f"**Description:** {threat.get('description', '')}\n\n")
                f.write(f"**Recommendation:** {threat.get('recommendation', '')}\n\n")
                
    return json_path, md_path

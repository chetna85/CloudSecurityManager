import subprocess
import json
import logging

def run_checkov(config_dir: str) -> list:
    """Runs Checkov on the given directory and returns findings."""
    logging.info(f"Running Checkov on directory: {config_dir}")
    try:
        # Run checkov, ask for JSON output
        result = subprocess.run(
            ['checkov', '-d', config_dir, '-o', 'json', '--quiet'],
            capture_output=True,
            text=True
        )
        
        # Checkov might return non-zero exit code if issues are found, which is normal.
        if not result.stdout:
            logging.warning("No output from Checkov. Error: " + result.stderr)
            return []
            
        try:
            output = json.loads(result.stdout)
            
            # checkov output might be a dict or a list of dicts depending on the scan
            results = []
            if isinstance(output, list):
                for res in output:
                    if 'results' in res and 'failed_checks' in res['results']:
                        results.extend(res['results']['failed_checks'])
            elif isinstance(output, dict):
                if 'results' in output and 'failed_checks' in output['results']:
                    results.extend(output['results']['failed_checks'])
                    
            return results
        except json.JSONDecodeError:
            logging.error("Failed to parse Checkov output as JSON.")
            return []
            
    except Exception as e:
        logging.error(f"Error running Checkov: {e}")
        return []

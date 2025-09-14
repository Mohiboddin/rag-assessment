import requests
import time

API_URL = "http://localhost:5000"

def submit_job(job_type, data):
    response = requests.post(f"{API_URL}/jobs/{job_type}", json=data)
    return response.json()["job_id"] if response.status_code == 202 else None

def get_status(job_id):
    response = requests.get(f"{API_URL}/jobs/{job_id}/status")
    return response.json()

def monitor_job(job_id):
    while True:
        status = get_status(job_id)
        print(f"Status: {status['status']} | Progress: {status.get('progress', 0)}%")
        
        if status['status'] in ['completed', 'failed']:
            if status['status'] == 'completed':
                print(f"Result: {status.get('result', {})}")
            else:
                print(f"Error: {status.get('error', 'Unknown')}")
            break
        time.sleep(2)

# Example usage
if __name__ == "__main__":
    # Test data processing
    job_id = submit_job("data-processing", {"dataset_path": "data.csv", "chunk_size": 1000})
    if job_id:
        monitor_job(job_id)
    
    # Test report generation
    job_id = submit_job("report-generation", {"report_type": "monthly"})
    if job_id:
        monitor_job(job_id)
    
    # Test general task
    job_id = submit_job("general", {"task_name": "test_task", "duration": 5})
    if job_id:
        monitor_job(job_id)

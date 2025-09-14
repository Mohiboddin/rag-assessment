from flask import Flask, request, jsonify
from celery_config import celery_app
from tasks import data_processing_task, report_generation_task, general_task

app = Flask(__name__)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

@app.route('/jobs/data-processing', methods=['POST'])
def submit_data_job():
    data = request.get_json()
    task = data_processing_task.delay(data['dataset_path'], data.get('chunk_size', 1000))
    return jsonify({'job_id': task.id, 'status': 'submitted'}), 202

@app.route('/jobs/report-generation', methods=['POST'])
def submit_report_job():
    data = request.get_json()
    task = report_generation_task.delay(data['report_type'])
    return jsonify({'job_id': task.id, 'status': 'submitted'}), 202

@app.route('/jobs/general', methods=['POST'])
def submit_general_job():
    data = request.get_json()
    task = general_task.delay(data['task_name'], data.get('duration', 10))
    return jsonify({'job_id': task.id, 'status': 'submitted'}), 202

@app.route('/jobs/<job_id>/status', methods=['GET'])
def get_job_status(job_id):
    task_result = celery_app.AsyncResult(job_id)
    
    if task_result.state == 'PENDING':
        return jsonify({'job_id': job_id, 'status': 'pending', 'progress': 0})
    elif task_result.state == 'PROGRESS':
        return jsonify({
            'job_id': job_id, 
            'status': 'running', 
            'progress': task_result.info.get('progress', 0),
            'message': task_result.info.get('message', '')
        })
    elif task_result.state == 'SUCCESS':
        return jsonify({
            'job_id': job_id, 
            'status': 'completed', 
            'progress': 100,
            'result': task_result.result
        })
    elif task_result.state == 'FAILURE':
        return jsonify({
            'job_id': job_id, 
            'status': 'failed', 
            'error': str(task_result.info)
        })
    else:
        return jsonify({'job_id': job_id, 'status': task_result.state.lower()})

if __name__ == '__main__':
    app.run(debug=True, port=5000)

import time
import random
from celery import current_task
from celery_config import celery_app

@celery_app.task(bind=True)
def data_processing_task(self, dataset_path, chunk_size=1000):
    """Process large dataset with progress tracking"""
    try:
        # Update progress
        current_task.update_state(state='PROGRESS', meta={'progress': 0, 'message': 'Starting...'})
        
        # Simulate processing
        for i in range(10):
            time.sleep(1)
            progress = (i + 1) * 10
            current_task.update_state(
                state='PROGRESS', 
                meta={'progress': progress, 'message': f'Processing chunk {i+1}/10'}
            )
        
        result = {'processed_rows': 10000, 'output_file': f'processed_{dataset_path}'}
        current_task.update_state(state='SUCCESS', meta={'progress': 100, 'result': result})
        return result
        
    except Exception as exc:
        current_task.update_state(state='FAILURE', meta={'error': str(exc)})
        raise self.retry(countdown=60, exc=exc)

@celery_app.task(bind=True)
def report_generation_task(self, report_type):
    """Generate report with progress tracking"""
    try:
        current_task.update_state(state='PROGRESS', meta={'progress': 0, 'message': 'Starting...'})
        
        # Simulate report generation
        for i in range(5):
            time.sleep(2)
            progress = (i + 1) * 20
            current_task.update_state(
                state='PROGRESS', 
                meta={'progress': progress, 'message': f'Generating section {i+1}/5'}
            )
        
        result = {'report_id': f'report_{int(time.time())}', 'type': report_type}
        current_task.update_state(state='SUCCESS', meta={'progress': 100, 'result': result})
        return result
        
    except Exception as exc:
        current_task.update_state(state='FAILURE', meta={'error': str(exc)})
        raise self.retry(countdown=60, exc=exc)

@celery_app.task(bind=True)
def general_task(self, task_name, duration=10):
    """General purpose task"""
    try:
        for i in range(duration):
            time.sleep(1)
            progress = (i + 1) * 100 // duration
            current_task.update_state(
                state='PROGRESS', 
                meta={'progress': progress, 'message': f'{task_name} - Step {i+1}/{duration}'}
            )
        
        result = {'task_name': task_name, 'status': 'completed'}
        current_task.update_state(state='SUCCESS', meta={'progress': 100, 'result': result})
        return result
        
    except Exception as exc:
        current_task.update_state(state='FAILURE', meta={'error': str(exc)})
        raise self.retry(countdown=30, exc=exc)

# Minimal Job Queue System

A minimal job queue system with Celery and Redis.

## Setup

1. Install: `pip install -r requirements.txt`
2. Start Redis: `redis-server`
3. Start worker: `celery -A celery_config worker --loglevel=info`
4. Start API: `python api.py`
5. Test: `python example_usage.py`

## API Endpoints

- `POST /jobs/data-processing` - Submit data processing job
- `POST /jobs/report-generation` - Submit report generation job  
- `POST /jobs/general` - Submit general job
- `GET /jobs/{job_id}/status` - Get job status
- `GET /health` - Health check

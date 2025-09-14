import os
import json
import time
import requests
from dataclasses import dataclass
from typing import Optional

@dataclass
class Config:
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = "production_db"
    api_key: str = ""
    api_base_url: str = "https://api.example.com/v1"
    max_retries: int = 3
    timeout: int = 30
    batch_size: int = 100
    retry_wait: int = 5

class ConfigManager:
    _instance = None
    
    def __new__(cls):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if hasattr(self, '_config'):
            return
        self._config = Config()
        self._load_from_env()
        self._load_from_file()
    
    def _load_from_env(self):
        """Load configuration from environment variables"""
        env_mappings = {
            'DB_HOST': 'db_host', 'DB_PORT': ('db_port', int),
            'DB_NAME': 'db_name', 'API_KEY': 'api_key',
            'API_BASE_URL': 'api_base_url', 'MAX_RETRIES': ('max_retries', int),
            'TIMEOUT': ('timeout', int), 'BATCH_SIZE': ('batch_size', int),
            'RETRY_WAIT': ('retry_wait', int)
        }
        
        for env_var, attr in env_mappings.items():
            value = os.getenv(env_var)
            if value:
                if isinstance(attr, tuple):
                    attr_name, converter = attr
                    setattr(self._config, attr_name, converter(value))
                else:
                    setattr(self._config, attr, value)
    
    def _load_from_file(self, filename: str = 'config.json'):
        """Load configuration from JSON file"""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
                for key, value in data.items():
                    if hasattr(self._config, key):
                        setattr(self._config, key, value)
        except FileNotFoundError:
            pass 
    
    @property
    def config(self) -> Config:
        return self._config
    
    def reload(self):
        """Hot reload configuration"""
        self._load_from_file()

class DataProcessor:
    def __init__(self, config_manager: Optional[ConfigManager] = None):
        self.config_mgr = config_manager or ConfigManager()
    
    @property
    def config(self) -> Config:
        return self.config_mgr.config
    
    def process_data(self, data):
        cfg = self.config
        url = f"{cfg.api_base_url}/process"
        headers = {"Authorization": f"Bearer {cfg.api_key}"}
        
        if len(data) > cfg.batch_size:
            raise ValueError(f"Batch too large (max: {cfg.batch_size})")
            
        for i in range(cfg.max_retries):
            try:
                response = requests.post(url, json=data, timeout=cfg.timeout)
                if response.status_code == 200:
                    return response.json()
            except:
                if i < cfg.max_retries - 1:
                    time.sleep(cfg.retry_wait)
        
        return None

# Factory function for easy instantiation
def create_processor(config_file: Optional[str] = None) -> DataProcessor:
    """Factory function with dependency injection"""
    config_mgr = ConfigManager()
    if config_file:
        config_mgr._load_from_file(config_file)
    return DataProcessor(config_mgr)

if __name__ == "__main__":
    # Create example config.json
    example_config = {
        "api_key": "sk-prod-key-xyz",
        "batch_size": 200,
        "max_retries": 5,
        "timeout": 60
    }
    with open('config.json', 'w') as f:
        json.dump(example_config, f)
    
    # Set environment variable (overrides config file)
    os.environ['API_KEY'] = 'sk-env-override-123'
    
    # Usage examples
    processor1 = DataProcessor() 
    processor2 = create_processor('config.json') 
    
    print(f"Processor 1 API key: {processor1.config.api_key}")
    print(f"Processor 2 API key: {processor2.config.api_key}")
    print(f"Processor 2 batch size: {processor2.config.batch_size}")
    
    # Hot reload example
    processor2.config_mgr.reload()
    
    # Cleanup
    os.remove('config.json')
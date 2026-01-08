import hashlib
import json
from datetime import datetime, timedelta
from typing import Any, Optional

class SimpleCache:
    """
    A simple in-memory cache with TTL for reducing OpenAI API calls
    """
    def __init__(self):
        self._cache = {}
    
    def _generate_key(self, *args, **kwargs) -> str:
        """Generate a unique key for cache based on arguments"""
        key_data = {
            'args': args,
            'kwargs': kwargs
        }
        key_str = json.dumps(key_data, sort_keys=True, default=str)
        return hashlib.md5(key_str.encode()).hexdigest()
    
    def get(self, *args, **kwargs) -> Optional[Any]:
        """Get value from cache if it exists and hasn't expired"""
        key = self._generate_key(*args, **kwargs)
        if key in self._cache:
            cached_item = self._cache[key]
            if datetime.now() < cached_item['expires_at']:
                return cached_item['value']
            else:
                # Remove expired item
                del self._cache[key]
        return None
    
    def set(self, ttl_minutes: int, *args, **kwargs) -> None:
        """Set a value in cache with TTL"""
        key = self._generate_key(*args, **kwargs)
        expires_at = datetime.now() + timedelta(minutes=ttl_minutes)
        self._cache[key] = {
            'value': kwargs.get('value'),
            'expires_at': expires_at
        }
    
    def clear_expired(self):
        """Remove all expired entries"""
        now = datetime.now()
        expired_keys = [k for k, v in self._cache.items() if now >= v['expires_at']]
        for key in expired_keys:
            del self._cache[key]

# Global cache instance
cache = SimpleCache()
import time
from typing import Dict, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta

@dataclass
class TokenUsage:
    """Track token usage for cost optimization"""
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    timestamp: datetime = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()

class TokenTracker:
    """Track and monitor OpenAI token usage"""
    def __init__(self):
        self.usage_history: list[TokenUsage] = []
        self.daily_limit: Optional[int] = None
        self.daily_usage: int = 0
        self.reset_daily_usage()
    
    def reset_daily_usage(self):
        """Reset daily usage counter"""
        self.daily_usage = 0
        # Reset at midnight
        now = datetime.now()
        tomorrow = datetime(now.year, now.month, now.day) + timedelta(days=1)
        self.next_reset_time = tomorrow
    
    def track_usage(self, prompt_tokens: int, completion_tokens: int, total_tokens: int):
        """Track token usage from an API call"""
        usage = TokenUsage(prompt_tokens, completion_tokens, total_tokens)
        self.usage_history.append(usage)
        self.daily_usage += total_tokens
        
        # Check if we need to reset daily usage
        now = datetime.now()
        if now >= self.next_reset_time:
            self.reset_daily_usage()
    
    def get_total_usage(self) -> int:
        """Get total tokens used"""
        return sum(u.total_tokens for u in self.usage_history)
    
    def get_daily_usage(self) -> int:
        """Get tokens used today"""
        return self.daily_usage
    
    def get_usage_stats(self) -> Dict[str, int]:
        """Get usage statistics"""
        return {
            'total_tokens': self.get_total_usage(),
            'daily_tokens': self.get_daily_usage(),
            'api_calls': len(self.usage_history),
            'avg_tokens_per_call': self.get_total_usage() / len(self.usage_history) if self.usage_history else 0
        }
    
    def is_within_limits(self) -> bool:
        """Check if usage is within limits"""
        if self.daily_limit is None:
            return True
        return self.daily_usage < self.daily_limit

# Global token tracker instance
token_tracker = TokenTracker()
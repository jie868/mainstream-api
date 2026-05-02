"""
速率限制模块
基于内存的简单速率限制
"""
import time
from typing import Dict, Tuple
from threading import Lock
from collections import defaultdict

class RateLimiter:
    """简单的内存速率限制器"""
    
    def __init__(self, max_requests: int = 100, window_seconds: int = 3600):
        """
        Args:
            max_requests: 时间窗口内最大请求数
            window_seconds: 时间窗口大小（秒）
        """
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests: Dict[str, list] = defaultdict(list)
        self.lock = Lock()
    
    def is_allowed(self, identifier: str) -> Tuple[bool, int, int]:
        """
        检查是否允许请求
        
        Args:
            identifier: 标识符（用户ID/IP等）
        
        Returns:
            (是否允许, 剩余请求数, 剩余时间秒)
        """
        with self.lock:
            now = time.time()
            # 清理过期记录
            self.requests[identifier] = [
                ts for ts in self.requests[identifier]
                if now - ts < self.window_seconds
            ]
            
            # 检查限制
            if len(self.requests[identifier]) >= self.max_requests:
                oldest = min(self.requests[identifier])
                wait_time = int(self.window_seconds - (now - oldest))
                return False, 0, max(0, wait_time)
            
            # 记录请求
            self.requests[identifier].append(now)
            
            remaining = self.max_requests - len(self.requests[identifier])
            return True, remaining, 0
    
    def reset(self, identifier: str):
        """重置用户限制"""
        with self.lock:
            if identifier in self.requests:
                del self.requests[identifier]
    
    def get_usage(self, identifier: str) -> Dict:
        """获取用户使用情况"""
        with self.lock:
            now = time.time()
            self.requests[identifier] = [
                ts for ts in self.requests[identifier]
                if now - ts < self.window_seconds
            ]
            return {
                'used': len(self.requests[identifier]),
                'remaining': self.max_requests - len(self.requests[identifier]),
                'reset_in': self.window_seconds
            }


# 全局限速器实例
_global_limiter = None

def get_rate_limiter() -> RateLimiter:
    """获取全局速率限制器实例"""
    global _global_limiter
    if _global_limiter is None:
        from .config import RATE_LIMIT_REQUESTS, RATE_LIMIT_WINDOW
        _global_limiter = RateLimiter(RATE_LIMIT_REQUESTS, RATE_LIMIT_WINDOW)
    return _global_limiter


def check_rate_limit(identifier: str) -> Tuple[bool, Dict]:
    """
    检查速率限制的便捷函数
    
    Returns:
        (是否允许, 限制信息)
    """
    limiter = get_rate_limiter()
    allowed, remaining, wait_time = limiter.is_allowed(identifier)
    
    return allowed, {
        'allowed': allowed,
        'remaining': remaining,
        'wait_seconds': wait_time,
        'limit': limiter.max_requests,
        'window_seconds': limiter.window_seconds
    }

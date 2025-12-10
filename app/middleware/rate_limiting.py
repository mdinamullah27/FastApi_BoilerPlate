from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp
import time
from collections import defaultdict

class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app: ASGIApp, limit: int = 100, window: int = 60):
        super().__init__(app)
        self.limit = limit
        self.window = window
        self.requests = defaultdict(list)

    async def dispatch(self, request: Request, call_next):
        client_ip = request.client.host
        current_time = time.time()
        
        # Clean up old requests
        self.requests[client_ip] = [
            t for t in self.requests[client_ip] 
            if current_time - t < self.window
        ]
        
        if len(self.requests[client_ip]) >= self.limit:
            return Response("Rate limit exceeded", status_code=429)
            
        self.requests[client_ip].append(current_time)
        response = await call_next(request)
        return response

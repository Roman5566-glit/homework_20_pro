import logging
from django.http import HttpRequest, HttpResponse
from typing import Callable


logger = logging.getLogger(__name__)

class AccessLogMiddleware:
    """Middleware to log access attempts to protected areas"""
    def __init__(self, get_response: Callable):
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        response = self.get_response(request)
        
        if request.path.startswith('/admin/') and request.user.is_anonymous:
            logger.warning(f"Unauthorized access attempt to {request.path} from IP {request.META.get('REMOTE_ADDR')}")
        
        return response
    
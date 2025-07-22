# middleware/session_check.py

from django.http import JsonResponse

class SessionMiddlewareCheck:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith('/api/protected'):
            if not request.user.is_authenticated:
                return JsonResponse({'error': 'Authentication required'}, status=403)
        return self.get_response(request)

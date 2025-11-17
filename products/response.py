from rest_framework.response import Response

def api_response(message="", data=None, status=200):
    return Response({
        "message": message,
        "data": data,
        "status": status
    }, status=status)
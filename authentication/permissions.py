from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission) :

    def has_permission(self, request, view):

        return bool(request.user and request.user.role=='admin' and request.user.is_authenticated)

class IsUser(BasePermission) :

    def has_permission(self, request, view):
    
        return bool(request.user and request.user.role=='user' and request.user.is_authenticated)
    

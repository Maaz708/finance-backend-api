from rest_framework.permissions import BasePermission



class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.role == 'ADMIN'
    
class IsAnalystOrAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ['ANALYST','ADMIN']
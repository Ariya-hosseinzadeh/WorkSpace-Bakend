from django.db.models import Q
from rest_framework import permissions
from rest_framework.permissions import BasePermission


class IsWorkSpaceOwner(BasePermission):
    def has_permission(self, request, view):
        return True
    def has_object_permission(self, request, view,obj):
        return obj.owner == request.user

class IsWorkspaceAdmin(BasePermission):
    message = "Only workspace admins have permission."

    def has_permission(self, request, view):
        return True
    def has_object_permission(self, request, view, obj):
        return obj.memberships.filter(user=request.user).exists()

class IsOwnerOrIsAdminUser(BasePermission):
    def has_permission(self, request, view):
        return True
    def has_object_permission(self, request, view, obj):
        is_owner=(request.user == obj.owner)
        is_admin=obj.memberships.filter(user=request.user,role='admin').exists()
        return is_owner or is_admin
class IsWorkSpaceMember(BasePermission):
    message = "Only workspace members have permission."
    def has_permission(self, request, view):
        return True
    def has_object_permission(self, request, view, obj):
        return obj.memberships.filter(user=request.user).exists()
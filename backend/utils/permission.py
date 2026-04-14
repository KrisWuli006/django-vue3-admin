from rest_framework.permissions import BasePermission
from django.contrib.auth.models import AnonymousUser


class CustomPermission(BasePermission):
    """自定义权限"""

    def has_permission(self, request, view):
        if isinstance(request.user, AnonymousUser):
            return False
        # 判断是否是超级管理员
        if request.user.is_superuser:
            return True
        else:
            # 简化权限检查，只要用户有角色就允许访问
            role_info = request.user.role
            if role_info.exists():
                return True
            else:
                return False

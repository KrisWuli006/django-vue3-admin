"""
Time:     2026/04/13 08:00
Author:   KrisWuli006，【github】https://github.com/KrisWuli006/django-vue-admin
Version:  V 0.1
File:     serializer
Describe:
"""
import hashlib

from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.utils.translation import gettext_lazy as _

from app_user.models import Users
from utils.json_response import DetailResponse


class LoginSerializer(TokenObtainPairSerializer):
    """
    登录的序列化器:
    重写djangorestframework-simplejwt的序列化器
    """
    username = serializers.CharField(required=True)
    password = serializers.CharField(required=True, write_only=True)

    class Meta:
        model = Users
        fields = ["username", "password"]
        read_only_fields = ["id"]

    default_error_messages = {"no_active_account": _("账号/密码错误")}

    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')
        user = Users.objects.filter(username=username).first()

        if not user:
            raise serializers.ValidationError({"code": 400, "msg": "账号/密码不正确"})

        if user and not user.is_staff:  # 判断是否允许登录后台
            raise serializers.ValidationError({"code": 400, "msg": "您没有权限登录后台"})

        if user and not user.is_active:
            raise serializers.ValidationError({"code": 400, "msg": "该账号已被禁用,请联系管理员"})

        # 对密码进行MD5哈希，与存储的密码比对
        md5_password = hashlib.md5(password.encode(encoding="UTF-8")).hexdigest()
        if user and user.check_password(md5_password):
            # 设置self.user供父类使用
            self.user = user
            # 获取token
            refresh = self.get_token(user)

            # 返回包含token的数据
            result_data = {
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'username': user.username,
                'userId': user.id
            }
            return result_data
        else:
            raise serializers.ValidationError({"code": 400, "msg": "账号/密码不正确"})
"""
Time:     2023/8/28 14:19
Author:   KrisWuli-Admin，系统性能和占用的大模型可视化动态模型
Version:  V 0.1
File:     serializers
Describe: 
"""
from rest_framework import serializers

from app_dept.models import Dept
from app_menu.models import Menu
from app_role.models import Role
from utils.serializers import CustomModelSerializer


class RoleSerializer(CustomModelSerializer):
    """
    角色-序列化器
    """
    class Meta:
        model = Role
        fields = "__all__"
        read_only_fields = ["id"]


class RoleCreateSerializer(CustomModelSerializer):
    api = serializers.ListField(
        write_only=True,
        allow_null=True,  # 允许字段为空
        required=False  # 不强制要求字段存在
    )
    dept = serializers.PrimaryKeyRelatedField(
        queryset=Dept.objects.all(),
        many=True,
        allow_null=True,  # 允许字段为空
        required=False  # 不强制要求字段存在
    )
    menu = serializers.PrimaryKeyRelatedField(
        queryset=Menu.objects.all(),
        many=True,
        allow_null=True,  # 允许字段为空
        required=False  # 不强制要求字段存在
    )

    def create(self, validated_data):
        if 'api' in validated_data.keys():
            api_data = validated_data.pop('api')
            # 简化逻辑，移除对enforcer的调用

        return super().create(validated_data)

    def update(self, instance, validated_data):
        if 'api' in validated_data.keys():
            api_data = validated_data.pop('api')
            # 简化逻辑，移除对enforcer的调用

        return super().update(instance, validated_data)

    class Meta:
        model = Role
        fields = "__all__"
        read_only_fields = ["id"]

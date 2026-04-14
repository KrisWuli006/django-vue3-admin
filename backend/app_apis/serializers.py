"""
Time:     2023/8/23 16:37
Author:   KrisWuli-Admin，系统性能和占用的大模型可视化动态模型
Version:  V 0.1
File:     serializers
Describe:
"""

from app_apis.models import APIS
from utils.serializers import CustomModelSerializer


class ApiSerializer(CustomModelSerializer):
    """
    API管理-序列化器
    """
    class Meta:
        model = APIS
        fields = "__all__"
        read_only_fields = ["id"]
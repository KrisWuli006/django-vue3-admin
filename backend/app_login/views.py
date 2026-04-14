"""
Time:     2026/04/13 08:00
Author:   KrisWuli006，【github】https://github.com/KrisWuli006/django-vue-admin
Version:  V 0.1
File:
Describe:
"""

# Create your views here.
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken

from app_login.serializer import LoginSerializer
from utils.json_response import DetailResponse, ErrorResponse


class CaptchaView(APIView):
    """
    获取图片验证码 - 简化版本，返回固定验证码
    """

    def get(self, request):
        # 返回模拟的验证码数据
        json_data = {"key": "mock-key", "image_base": ""}
        return DetailResponse(data=json_data)


class LoginView(TokenObtainPairView):
    """
    登录接口
    """
    serializer_class = LoginSerializer
    permission_classes = []

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        
        try:
            serializer.is_valid(raise_exception=True)
        except Exception as e:
            # 获取序列化器返回的错误信息
            if hasattr(e, 'detail'):
                if isinstance(e.detail, dict) and 'code' in e.detail:
                    return ErrorResponse(msg=e.detail.get('msg', '登录失败'), code=e.detail.get('code', 400))
                elif isinstance(e.detail, dict) and 'msg' in e.detail:
                    return ErrorResponse(msg=e.detail.get('msg'), code=e.detail.get('code', 400))
                elif isinstance(e.detail, list):
                    return ErrorResponse(msg=str(e.detail[0]), code=400)
                else:
                    return ErrorResponse(msg=str(e.detail), code=400)
            return ErrorResponse(msg="登录失败", code=400)
        
        # 序列化器验证成功，返回数据
        return DetailResponse(data=serializer.validated_data, msg="请求成功")

"""
Time:     2023/9/11 15:00
Author:   KrisWuli-Admin，系统性能和占用的大模型可视化动态模型
Version:  V 0.1
File:     urls
Describe:
"""
from rest_framework import routers

from app_dict.views import DictDataViewSet, DictTypeViewSet

system_url = routers.SimpleRouter()
system_url.register(r'dict-type', DictTypeViewSet)
system_url.register(r'dict-data', DictDataViewSet)

urlpatterns = [

]
urlpatterns += system_url.urls
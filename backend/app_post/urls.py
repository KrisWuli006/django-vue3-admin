"""
Time:     2023/8/22 10:40
Author:   KrisWuli-Admin，系统性能和占用的大模型可视化动态模型
Version:  V 0.1
File:     urls
Describe: 
"""
from django.urls import path
from rest_framework import routers

from app_post.views import PostViewSet

system_url = routers.SimpleRouter()
system_url.register(r'post', PostViewSet)

urlpatterns = [
    path('post/get-all-posts/', PostViewSet.as_view({'get': 'get_all_posts'})),
    path('post/export_to_excel/', PostViewSet.as_view({'get': 'export_to_excel'}))
]
urlpatterns += system_url.urls
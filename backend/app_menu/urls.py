"""
Time:     2023/8/22 10:40
Author:   KrisWuli-Admin，系统性能和占用的大模型可视化动态模型
Version:  V 0.1
File:     urls
Describe: 
"""
from django.urls import re_path
from rest_framework import routers

from app_menu.views import MenuViewSet

system_url = routers.SimpleRouter()
system_url.register(r'menu', MenuViewSet)

urlpatterns = [
    re_path('menu/menu-tree/', MenuViewSet.as_view({"get": "menu_tree"})),
    re_path('menu/menu-tree-simple/', MenuViewSet.as_view({"get": "menu_tree_simple"})),
]
urlpatterns += system_url.urls
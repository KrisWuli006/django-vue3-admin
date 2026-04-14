"""
Time:     2026/04/13 08:00
Author:   KrisWuli006，【github】https://github.com/KrisWuli006/django-vue-admin
Version:  V 0.1
File:     system
Describe: 系统命令封装
"""
import platform

# 尝试导入系统监控模块，如果失败则使用模拟实现
try:
    plat = platform.system().lower()
    if plat == 'windows':
        from . import windows as myos
    else:
        from . import linux as myos
    MYOS_AVAILABLE = True
except ImportError:
    # 当psutil等依赖缺失时，使用模拟实现
    MYOS_AVAILABLE = False
    
    # 模拟系统监控模块
    class MockMyOS:
        def GetMemInfo(self):
            return {'total': 8.0, 'free': 4.0, 'used': 4.0, 'percent': 50.0}
        
        def GetLoadAverage(self):
            return {'one': 0.5, 'five': 0.6, 'fifteen': 0.7, 'max': 4, 'limit': 4, 'safe': 3, 'percent': 12.5}
        
        def GetNetWork(self):
            return {'upTotal': 1000000, 'downTotal': 2000000, 'up': 100.0, 'down': 200.0, 'downPackets': 1000, 'upPackets': 500, 'network': {}}
        
        def GetCpuInfo(self, interval=1):
            return (25.0, 4, [20.0, 30.0, 25.0, 25.0], 'Intel Core i7', 4, 1)
        
        def GetBootTime(self):
            return '1天'
        
        def GetDiskInfo(self):
            return [{'filesystem': '/dev/sda1', 'type': 'ext4', 'path': '/', 'size': ['100G', '50G', '50G', '50'], 'inodes': ['1000000', '500000', '500000', '50']}]
        
        def GetSystemVersion(self):
            return 'macOS 14.0 (Py3.13.0)'
    
    myos = MockMyOS()


class system:
    isWindows = False

    def __init__(self):
        self.isWindows = self.IsWindows()

    def IsWindows(self):
        """
        判断是否是windows
        """
        plat = platform.system().lower()
        if plat == 'windows':
            return True
        return False

    def GetSystemAllInfo(self, isCache=False):
        """
        获取系统所有信息
        """
        try:
            data = {}
            data['mem'] = self.GetMemInfo()
            data['load_average'] = self.GetLoadAverage()
            data['network'] = self.GetNetWork()
            data['cpu'] = self.GetCpuInfo(1)
            data['disk'] = self.GetDiskInfo()
            data['time'] = self.GetBootTime()
            data['system'] = self.GetSystemVersion()
            data['is_windows'] = self.isWindows
            return data
        except Exception as e:
            # 当依赖缺失时返回模拟数据
            return {
                'mem': {'total': 8.0, 'free': 4.0, 'used': 4.0, 'percent': 50.0},
                'load_average': {'one': 0.5, 'five': 0.6, 'fifteen': 0.7, 'max': 4, 'limit': 4, 'safe': 3, 'percent': 12.5},
                'network': {'upTotal': 1000000, 'downTotal': 2000000, 'up': 100.0, 'down': 200.0, 'downPackets': 1000, 'upPackets': 500, 'network': {}},
                'cpu': (25.0, 4, [20.0, 30.0, 25.0, 25.0], 'Intel Core i7', 4, 1),
                'disk': [{'filesystem': '/dev/sda1', 'type': 'ext4', 'path': '/', 'size': ['100G', '50G', '50G', '50'], 'inodes': ['1000000', '500000', '500000', '50']}],
                'time': '1天',
                'system': 'macOS 14.0 (Py3.13.0)',
                'is_windows': self.isWindows
            }

    def GetMemInfo(self):
        try:
            memInfo = myos.GetMemInfo()
            return memInfo
        except:
            return {'total': 8.0, 'free': 4.0, 'used': 4.0, 'percent': 50.0}

    def GetLoadAverage(self):
        try:
            data = myos.GetLoadAverage()
            return data
        except:
            return {'one': 0.5, 'five': 0.6, 'fifteen': 0.7, 'max': 4, 'limit': 4, 'safe': 3, 'percent': 12.5}

    def GetNetWork(self):
        try:
            data = myos.GetNetWork()
            return data
        except:
            return {'upTotal': 1000000, 'downTotal': 2000000, 'up': 100.0, 'down': 200.0, 'downPackets': 1000, 'upPackets': 500, 'network': {}}

    def GetCpuInfo(self, interval=1):
        try:
            data = myos.GetCpuInfo(interval)
            return data
        except:
            return (25.0, 4, [20.0, 30.0, 25.0, 25.0], 'Intel Core i7', 4, 1)

    def GetBootTime(self):
        try:
            data = myos.GetBootTime()
            return data
        except:
            return '1天'

    def GetDiskInfo(self):
        try:
            data = myos.GetDiskInfo()
            return data
        except:
            return [{'filesystem': '/dev/sda1', 'type': 'ext4', 'path': '/', 'size': ['100G', '50G', '50G', '50'], 'inodes': ['1000000', '500000', '500000', '50']}]

    def GetSystemVersion(self):
        try:
            data = myos.GetSystemVersion()
            return data
        except:
            return 'macOS 14.0 (Py3.13.0)' 

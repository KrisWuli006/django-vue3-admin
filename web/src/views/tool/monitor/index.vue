<template>
  <div class="server-monitor-container">
    <!-- 顶部控制栏 -->
    <div class="control-bar">
      <div class="control-left">
        <div class="status-indicator" :class="{ 'active': state.timer }">
          <span class="status-dot"></span>
          <span class="status-text">{{ state.timer ? '监控中' : '已停止' }}</span>
        </div>
        <div class="system-info">
          <i :class="['iconfont', state.iconClass]"></i>
          <span class="system-name">{{ state.monitorData.system || 'Unknown' }}</span>
          <el-tag size="small" type="info" effect="plain">运行 {{ state.monitorData.time || '0天' }}</el-tag>
        </div>
      </div>
      <div class="control-right">
        <div class="refresh-control">
          <span class="refresh-label">刷新间隔</span>
          <el-select v-model="state.refreshInterval" size="small" @change="restartIntervalMonitor" style="width: 80px">
            <el-option label="3秒" :value="3" />
            <el-option label="5秒" :value="5" />
            <el-option label="10秒" :value="10" />
            <el-option label="30秒" :value="30" />
            <el-option label="60秒" :value="60" />
          </el-select>
        </div>
        <el-button 
          :type="state.timer ? 'danger' : 'success'" 
          size="small"
          @click="toggleMonitor"
        >
          {{ state.timer ? '停止' : '开始' }}
        </el-button>
        <el-button 
          type="primary" 
          size="small"
          :loading="state.loading"
          @click="handleServer"
        >
          刷新
        </el-button>
      </div>
    </div>

    <!-- 核心指标区 - 第一行：CPU、内存 -->
    <div class="metrics-row primary-metrics">
      <!-- CPU -->
      <div class="metric-card cpu-card">
        <div class="metric-header">
          <div class="metric-icon">
            <i class="iconfont icon-cpu"></i>
          </div>
          <div class="metric-title">
            <span class="title-text">CPU 使用率</span>
            <el-tag :type="getStatusType(state.monitorData.cpu[0])" size="small" effect="dark">
              {{ getStatusText(state.monitorData.cpu[0]) }}
            </el-tag>
          </div>
        </div>
        <div class="metric-body">
          <div class="metric-chart">
            <el-progress 
              type="dashboard" 
              :percentage="Math.round(state.monitorData.cpu[0])" 
              :stroke-width="12"
              :width="140"
              :color="colors"
            />
          </div>
          <div class="metric-details">
            <div class="detail-item">
              <span class="detail-label">型号</span>
              <span class="detail-value" :title="state.monitorData.cpu[3]">{{ state.monitorData.cpu[3] || 'Unknown' }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">物理核心</span>
              <span class="detail-value">{{ state.monitorData.cpu[5] * state.monitorData.cpu[4] }} 个</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">逻辑核心</span>
              <span class="detail-value">{{ state.monitorData.cpu[1] }} 个</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 内存 -->
      <div class="metric-card memory-card">
        <div class="metric-header">
          <div class="metric-icon">
            <i class="iconfont icon-memory"></i>
          </div>
          <div class="metric-title">
            <span class="title-text">内存 使用率</span>
            <el-tag :type="getStatusType(state.monitorData.mem.percent)" size="small" effect="dark">
              {{ getStatusText(state.monitorData.mem.percent) }}
            </el-tag>
          </div>
        </div>
        <div class="metric-body">
          <div class="metric-chart">
            <el-progress 
              type="dashboard" 
              :percentage="Math.round(state.monitorData.mem.percent)" 
              :stroke-width="12"
              :width="140"
              :color="colors"
            />
          </div>
          <div class="metric-details">
            <div class="detail-item">
              <span class="detail-label">总内存</span>
              <span class="detail-value">{{ state.monitorData.mem.total }} GB</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">已使用</span>
              <span class="detail-value">{{ state.monitorData.mem.used }} GB</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">剩余</span>
              <span class="detail-value">{{ state.monitorData.mem.free }} GB</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 核心指标区 - 第二行：负载、硬盘 -->
    <div class="metrics-row secondary-metrics">
      <!-- 负载 -->
      <div class="metric-card load-card" v-if="!state.monitorData.is_windows">
        <div class="metric-header">
          <div class="metric-icon">
            <i class="iconfont icon-chart"></i>
          </div>
          <div class="metric-title">
            <span class="title-text">系统负载</span>
            <el-tag :type="getLoadStatusType(state.monitorData.load_average.percent)" size="small" effect="dark">
              {{ getLoadStatusText(state.monitorData.load_average.percent) }}
            </el-tag>
          </div>
        </div>
        <div class="metric-body compact">
          <div class="load-chart">
            <el-progress 
              type="dashboard" 
              :percentage="Math.round(state.monitorData.load_average.percent)" 
              :stroke-width="10"
              :width="100"
              :color="colors"
            />
          </div>
          <div class="load-details">
            <div class="load-item">
              <span class="load-time">1分钟</span>
              <el-progress :percentage="getLoadPercent(state.monitorData.load_average.one)" :show-text="false" :stroke-width="6" :color="colors" />
              <span class="load-value">{{ state.monitorData.load_average.one }}</span>
            </div>
            <div class="load-item">
              <span class="load-time">5分钟</span>
              <el-progress :percentage="getLoadPercent(state.monitorData.load_average.five)" :show-text="false" :stroke-width="6" :color="colors" />
              <span class="load-value">{{ state.monitorData.load_average.five }}</span>
            </div>
            <div class="load-item">
              <span class="load-time">15分钟</span>
              <el-progress :percentage="getLoadPercent(state.monitorData.load_average.fifteen)" :show-text="false" :stroke-width="6" :color="colors" />
              <span class="load-value">{{ state.monitorData.load_average.fifteen }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 硬盘 -->
      <div class="metric-card disk-card" v-for="(disk, index) in state.monitorData.disk" :key="index">
        <div class="metric-header">
          <div class="metric-icon">
            <i class="iconfont icon-disk"></i>
          </div>
          <div class="metric-title">
            <span class="title-text">硬盘 {{ disk.path }}</span>
            <el-tag :type="getStatusType(parseFloat(disk.size[3]))" size="small" effect="dark">
              {{ getStatusText(parseFloat(disk.size[3])) }}
            </el-tag>
          </div>
        </div>
        <div class="metric-body compact">
          <div class="disk-chart">
            <el-progress 
              type="dashboard" 
              :percentage="parseFloat(disk.size[3])" 
              :stroke-width="10"
              :width="100"
              :color="colors"
            />
          </div>
          <div class="disk-details">
            <div class="detail-item">
              <span class="detail-label">总容量</span>
              <span class="detail-value">{{ disk.size[0] }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">已使用</span>
              <span class="detail-value">{{ disk.size[1] }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">剩余</span>
              <span class="detail-value">{{ disk.size[2] }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 网络流量区 -->
    <div class="network-section" v-if="state.monitorData.network">
      <div class="section-header">
        <div class="section-title">
          <i class="iconfont icon-network"></i>
          <span>网络流量</span>
        </div>
        <div class="network-legend">
          <span class="legend-item upload"><i></i>上传</span>
          <span class="legend-item download"><i></i>下载</span>
        </div>
      </div>
      <div class="network-grid">
        <div class="network-stat-card upload">
          <div class="stat-header">
            <i class="iconfont icon-arrow-up"></i>
            <span>上传速度</span>
          </div>
          <div class="stat-value">{{ formatSpeed(state.monitorData.network.up) }}</div>
          <div class="stat-chart">
            <div class="bar" :style="{ height: getNetworkBarHeight(state.monitorData.network.up) + '%' }"></div>
          </div>
        </div>
        <div class="network-stat-card download">
          <div class="stat-header">
            <i class="iconfont icon-arrow-down"></i>
            <span>下载速度</span>
          </div>
          <div class="stat-value">{{ formatSpeed(state.monitorData.network.down) }}</div>
          <div class="stat-chart">
            <div class="bar" :style="{ height: getNetworkBarHeight(state.monitorData.network.down) + '%' }"></div>
          </div>
        </div>
        <div class="network-stat-card total">
          <div class="stat-header">
            <i class="iconfont icon-data"></i>
            <span>总上传</span>
          </div>
          <div class="stat-value">{{ formatBytes(state.monitorData.network.upTotal) }}</div>
        </div>
        <div class="network-stat-card total">
          <div class="stat-header">
            <i class="iconfont icon-data"></i>
            <span>总下载</span>
          </div>
          <div class="stat-value">{{ formatBytes(state.monitorData.network.downTotal) }}</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { reactive, onMounted, onUnmounted } from "vue";
import { getServer } from "@/api/tool/monitor";
import { ElMessage } from "element-plus";

const state = reactive({
  loading: false,
  iconClass: 'icon-computer',
  monitorData: {
    cpu: [0, 0, [0, 0, 0, 0], "", 0, 1],
    disk: [{ path: "", size: ["0GB", "0GB", "0GB", 0], inodes: false }],
    is_windows: true,
    load_average: { one: 0, five: 0, fifteen: 0, max: 0, limit: 0, safe: 0, percent: 0 },
    mem: { percent: 0, total: 0, free: 0, used: 0 },
    system: "",
    time: "0天",
    network: {
      up: 0,
      down: 0,
      downTotal: 0,
      upTotal: 0,
      network: {}
    }
  },
  refreshInterval: 3,
  timer: null as any,
  maxNetworkSpeed: 1024 * 1024,
});

const colors = [
  { color: '#67C23A', percentage: 30 },
  { color: '#409EFF', percentage: 70 },
  { color: '#E6A23C', percentage: 85 },
  { color: '#F56C6C', percentage: 95 },
];

const getStatusType = (percent: number) => {
  if (percent < 50) return 'success';
  if (percent < 80) return 'warning';
  return 'danger';
};

const getStatusText = (percent: number) => {
  if (percent < 50) return '正常';
  if (percent < 80) return '偏高';
  return '过高';
};

const getLoadStatusType = (percent: number) => {
  if (percent < 50) return 'success';
  if (percent < 80) return 'warning';
  return 'danger';
};

const getLoadStatusText = (percent: number) => {
  if (percent < 50) return '流畅';
  if (percent < 80) return '正常';
  return '拥堵';
};

const getLoadPercent = (load: number) => {
  return Math.min(Math.round((load / 4) * 100), 100);
};

const formatBytes = (bytes: number) => {
  if (!bytes || bytes === 0) return '0 B';
  const k = 1024;
  const sizes = ['B', 'KB', 'MB', 'GB', 'TB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
};

const formatSpeed = (bytes: number) => {
  if (!bytes || bytes === 0) return '0 KB/s';
  const kb = bytes / 1024;
  if (kb < 1024) {
    return kb.toFixed(2) + ' KB/s';
  } else if (kb < 1024 * 1024) {
    return (kb / 1024).toFixed(2) + ' MB/s';
  } else {
    return (kb / 1024 / 1024).toFixed(2) + ' GB/s';
  }
};

const getNetworkBarHeight = (bytes: number) => {
  if (!bytes || bytes === 0) return 10;
  const percentage = (bytes / state.maxNetworkSpeed) * 100;
  return Math.min(Math.max(percentage, 10), 100);
};

const handleServer = async () => {
  state.loading = true;
  try {
    const res: any = await getServer();
    if (res.code == 200) {
      state.monitorData = res.data;
      const systemName = res.data.system?.split(" ")[0]?.toLowerCase() || 'computer';
      state.iconClass = 'icon-' + systemName;
    } else {
      ElMessage.error("获取服务信息失败");
    }
  } catch (error) {
    ElMessage.error("获取服务信息失败");
  } finally {
    state.loading = false;
  }
};

const toggleMonitor = () => {
  if (state.timer) {
    clearIntervalMonitor();
  } else {
    restartIntervalMonitor();
  }
};

const intervalMonitor = () => {
  state.timer = setInterval(() => {
    handleServer();
  }, state.refreshInterval * 1000);
};

const restartIntervalMonitor = () => {
  clearIntervalMonitor();
  intervalMonitor();
};

const clearIntervalMonitor = () => {
  if (state.timer) {
    clearInterval(state.timer);
    state.timer = null;
  }
};

onMounted(() => {
  handleServer();
  intervalMonitor();
});

onUnmounted(() => {
  clearIntervalMonitor();
});
</script>

<style scoped>
.server-monitor-container {
  padding: 20px;
  background: #f0f2f5;
  min-height: 100vh;
}

/* 控制栏 */
.control-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 20px;
  background: white;
  border-radius: 12px;
  margin-bottom: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}

.control-left {
  display: flex;
  align-items: center;
  gap: 24px;
}

.status-indicator {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 6px 12px;
  background: #f5f5f5;
  border-radius: 20px;
  transition: all 0.3s;
}

.status-indicator.active {
  background: #e8f5e9;
}

.status-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #909399;
  transition: all 0.3s;
}

.status-indicator.active .status-dot {
  background: #67C23A;
  box-shadow: 0 0 8px #67C23A;
  animation: pulse 1.5s infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.5; }
}

.status-text {
  font-size: 13px;
  color: #606266;
  font-weight: 500;
}

.system-info {
  display: flex;
  align-items: center;
  gap: 10px;
}

.system-info .iconfont {
  font-size: 20px;
  color: #409EFF;
}

.system-name {
  font-size: 14px;
  font-weight: 500;
  color: #303133;
}

.control-right {
  display: flex;
  align-items: center;
  gap: 12px;
}

.refresh-control {
  display: flex;
  align-items: center;
  gap: 8px;
}

.refresh-label {
  font-size: 13px;
  color: #606266;
}

/* 指标卡片区域 */
.metrics-row {
  display: grid;
  gap: 20px;
  margin-bottom: 20px;
}

.primary-metrics {
  grid-template-columns: repeat(2, 1fr);
}

.secondary-metrics {
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
}

.metric-card {
  background: white;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
  transition: all 0.3s ease;
}

.metric-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.1);
}

.metric-header {
  display: flex;
  align-items: center;
  gap: 16px;
  margin-bottom: 20px;
}

.metric-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
}

.cpu-card .metric-icon {
  background: linear-gradient(135deg, #409EFF 0%, #53a8ff 100%);
  color: white;
}

.memory-card .metric-icon {
  background: linear-gradient(135deg, #67C23A 0%, #85ce61 100%);
  color: white;
}

.load-card .metric-icon {
  background: linear-gradient(135deg, #E6A23C 0%, #ebb563 100%);
  color: white;
}

.disk-card .metric-icon {
  background: linear-gradient(135deg, #909399 0%, #a6a9ad 100%);
  color: white;
}

.metric-title {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.title-text {
  font-size: 16px;
  font-weight: 600;
  color: #303133;
}

.metric-body {
  display: flex;
  align-items: center;
  gap: 32px;
}

.metric-body.compact {
  gap: 24px;
}

.metric-chart {
  flex-shrink: 0;
}

.metric-details {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.detail-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 0;
  border-bottom: 1px solid #f0f0f0;
}

.detail-item:last-child {
  border-bottom: none;
}

.detail-label {
  font-size: 13px;
  color: #909399;
}

.detail-value {
  font-size: 13px;
  font-weight: 500;
  color: #303133;
  max-width: 150px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

/* 负载详情 */
.load-details {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.load-item {
  display: flex;
  align-items: center;
  gap: 12px;
}

.load-time {
  width: 50px;
  font-size: 12px;
  color: #909399;
  flex-shrink: 0;
}

.load-item .el-progress {
  flex: 1;
}

.load-value {
  width: 50px;
  text-align: right;
  font-size: 13px;
  font-weight: 500;
  color: #303133;
  font-family: 'Courier New', monospace;
}

/* 硬盘详情 */
.disk-details {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

/* 网络区域 */
.network-section {
  background: white;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.section-title {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 16px;
  font-weight: 600;
  color: #303133;
}

.section-title .iconfont {
  font-size: 20px;
  color: #409EFF;
}

.network-legend {
  display: flex;
  gap: 20px;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  color: #606266;
}

.legend-item i {
  width: 12px;
  height: 12px;
  border-radius: 2px;
}

.legend-item.upload i {
  background: #E6A23C;
}

.legend-item.download i {
  background: #67C23A;
}

.network-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
}

.network-stat-card {
  background: #f8f9fa;
  border-radius: 12px;
  padding: 20px;
  position: relative;
  overflow: hidden;
  transition: all 0.3s ease;
}

.network-stat-card:hover {
  background: #f0f2f5;
  transform: translateY(-2px);
}

.network-stat-card.upload {
  border-top: 3px solid #E6A23C;
}

.network-stat-card.download {
  border-top: 3px solid #67C23A;
}

.network-stat-card.total {
  border-top: 3px solid #909399;
}

.stat-header {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 12px;
  font-size: 13px;
  color: #606266;
}

.stat-header .iconfont {
  font-size: 16px;
}

.upload .stat-header .iconfont {
  color: #E6A23C;
}

.download .stat-header .iconfont {
  color: #67C23A;
}

.total .stat-header .iconfont {
  color: #909399;
}

.stat-value {
  font-size: 20px;
  font-weight: 600;
  color: #303133;
  font-family: 'Courier New', monospace;
}

.upload .stat-value {
  color: #E6A23C;
}

.download .stat-value {
  color: #67C23A;
}

.stat-chart {
  position: absolute;
  right: 20px;
  bottom: 0;
  width: 40px;
  height: 50px;
  display: flex;
  align-items: flex-end;
  justify-content: center;
}

.stat-chart .bar {
  width: 20px;
  background: linear-gradient(to top, #409EFF, #67C23A);
  border-radius: 4px 4px 0 0;
  transition: height 0.5s ease;
  opacity: 0.6;
}

.upload .stat-chart .bar {
  background: linear-gradient(to top, #E6A23C, #f0c78a);
}

.download .stat-chart .bar {
  background: linear-gradient(to top, #67C23A, #95d475);
}

/* 响应式 */
@media (max-width: 1200px) {
  .primary-metrics {
    grid-template-columns: 1fr;
  }
  
  .network-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .control-bar {
    flex-direction: column;
    gap: 16px;
  }
  
  .control-left {
    flex-direction: column;
    gap: 12px;
    width: 100%;
  }
  
  .metric-body {
    flex-direction: column;
  }
  
  .network-grid {
    grid-template-columns: 1fr;
  }
}
</style>
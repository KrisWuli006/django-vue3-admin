<template>
  <div class="status-cards">
    <!-- 负载状态 -->
    <el-card class="status-card" shadow="hover" v-if="!dataList.is_windows">
      <template #header>
        <div class="card-header">
          <span><i class="iconfont icon-chart"></i> 负载状态</span>
          <el-tag :type="getLoadStatus(dataList.load_average.percent).type" effect="dark" size="small">
            {{ getLoadStatus(dataList.load_average.percent).text }}
          </el-tag>
        </div>
      </template>
      <div class="card-body">
        <el-progress type="dashboard" :percentage="dataList.load_average.percent" :stroke-width="10" :width="120" :color="colors" />
        <div class="status-info">
          <div class="info-row">
            <span class="label">1分钟:</span>
            <span class="value">{{ dataList.load_average.one }}</span>
          </div>
          <div class="info-row">
            <span class="label">5分钟:</span>
            <span class="value">{{ dataList.load_average.five }}</span>
          </div>
          <div class="info-row">
            <span class="label">15分钟:</span>
            <span class="value">{{ dataList.load_average.fifteen }}</span>
          </div>
        </div>
      </div>
    </el-card>

    <!-- CPU使用率 -->
    <el-card class="status-card" shadow="hover">
      <template #header>
        <div class="card-header">
          <span><i class="iconfont icon-cpu"></i> CPU使用率</span>
          <el-tag :type="getUsageStatus(dataList.cpu[0]).type" effect="dark" size="small">
            {{ getUsageStatus(dataList.cpu[0]).text }}
          </el-tag>
        </div>
      </template>
      <div class="card-body">
        <el-progress type="dashboard" :percentage="Math.round(dataList.cpu[0])" :stroke-width="10" :width="120" :color="colors" />
        <div class="status-info">
          <div class="info-row">
            <span class="label">型号:</span>
            <span class="value" :title="dataList.cpu[3]">{{ dataList.cpu[3] || 'Unknown' }}</span>
          </div>
          <div class="info-row">
            <span class="label">物理CPU:</span>
            <span class="value">{{ dataList.cpu[5] }}颗</span>
          </div>
          <div class="info-row">
            <span class="label">物理核心:</span>
            <span class="value">{{ dataList.cpu[5] * dataList.cpu[4] }}个</span>
          </div>
          <div class="info-row">
            <span class="label">逻辑核心:</span>
            <span class="value">{{ dataList.cpu[1] }}个</span>
          </div>
        </div>
      </div>
    </el-card>

    <!-- 内存使用率 -->
    <el-card class="status-card" shadow="hover">
      <template #header>
        <div class="card-header">
          <span><i class="iconfont icon-memory"></i> 内存使用率</span>
          <el-tag :type="getUsageStatus(dataList.mem.percent).type" effect="dark" size="small">
            {{ getUsageStatus(dataList.mem.percent).text }}
          </el-tag>
        </div>
      </template>
      <div class="card-body">
        <el-progress type="dashboard" :percentage="Math.round(dataList.mem.percent)" :stroke-width="10" :width="120" :color="colors" />
        <div class="status-info">
          <div class="info-row">
            <span class="label">总共:</span>
            <span class="value">{{ dataList.mem.total }}GB</span>
          </div>
          <div class="info-row">
            <span class="label">已用:</span>
            <span class="value">{{ dataList.mem.used }}GB</span>
          </div>
          <div class="info-row">
            <span class="label">剩余:</span>
            <span class="value">{{ dataList.mem.free }}GB</span>
          </div>
        </div>
      </div>
    </el-card>

    <!-- 硬盘使用率 -->
    <el-card class="status-card" shadow="hover" v-for="(item, index) in dataList.disk" :key="index">
      <template #header>
        <div class="card-header">
          <span><i class="iconfont icon-disk"></i> 硬盘: {{ item.path }}</span>
          <el-tag :type="getUsageStatus(parseFloat(item.size[3])).type" effect="dark" size="small">
            {{ getUsageStatus(parseFloat(item.size[3])).text }}
          </el-tag>
        </div>
      </template>
      <div class="card-body">
        <el-progress type="dashboard" :percentage="parseFloat(item.size[3])" :stroke-width="10" :width="120" :color="colors" />
        <div class="status-info">
          <div class="info-row">
            <span class="label">总共:</span>
            <span class="value">{{ item.size[0] }}</span>
          </div>
          <div class="info-row">
            <span class="label">已用:</span>
            <span class="value">{{ item.size[1] }}</span>
          </div>
          <div class="info-row">
            <span class="label">剩余:</span>
            <span class="value">{{ item.size[2] }}</span>
          </div>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script>
export default {
  name: "StatusCard",
  data() {
    return {
      dataList: {
        cpu: [0, 0, [0, 0, 0, 0], "Intel(R) Core(TM) i5-7500 CPU @ 3.40GHz * 1", 0, 1],
        disk: [{ path: "", size: ["0GB", "0GB", "0GB", 0], inodes: false }],
        is_windows: true,
        load_average: { one: 0, five: 0, fifteen: 0, max: 0, limit: 0, safe: 0, percent: 0 },
        mem: { percent: 0, total: 0, free: 0, used: 0 },
        system: "Windows 10 Pro (build 16299) x64 (Py3.9.8)",
        time: "0天"
      },
      colors: [
        { color: '#5cb87a', percentage: 30 },
        { color: '#1989fa', percentage: 70 },
        { color: '#e6a23c', percentage: 80 },
        { color: '#f56c6c', percentage: 90 },
      ],
    }
  },
  mounted() {
    this.dataList = this.modelValue
  },
  props: {
    modelValue: {
      type: Object,
      default: () => ({
        cpu: [0, 0, [0, 0, 0, 0], "Intel(R) Core(TM) i5-7500 CPU @ 3.40GHz * 1", 0, 1],
        disk: [{ path: "", size: ["0GB", "0GB", "0GB", 0], inodes: false }],
        is_windows: true,
        load_average: { one: 0, five: 0, fifteen: 0, max: 0, limit: 0, safe: 0, percent: 0 },
        mem: { percent: 0, total: 0, free: 0, used: 0 },
        system: "Windows 10 Pro (build 16299) x64 (Py3.9.8)",
        time: "0天"
      })
    },
  },
  watch: {
    modelValue: function (nval) {
      this.dataList = nval;
    },
    dataList: function (nval) {
      this.$emit('update:modelValue', nval);
    }
  },
  methods: {
    // 获取使用率状态
    getUsageStatus(percent) {
      if (percent < 50) {
        return { type: 'success', text: '正常' };
      } else if (percent < 80) {
        return { type: 'warning', text: '偏高' };
      } else {
        return { type: 'danger', text: '过高' };
      }
    },
    // 获取负载状态
    getLoadStatus(percent) {
      if (percent < 50) {
        return { type: 'success', text: '流畅' };
      } else if (percent < 80) {
        return { type: 'warning', text: '正常' };
      } else {
        return { type: 'danger', text: '拥堵' };
      }
    }
  }
}
</script>

<style scoped>
.status-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 15px;
}

.status-card {
  transition: all 0.3s ease;
}

.status-card:hover {
  transform: translateY(-3px);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.card-header i {
  margin-right: 5px;
  font-size: 16px;
}

.card-body {
  display: flex;
  align-items: center;
  gap: 20px;
  padding: 10px;
}

.status-info {
  flex: 1;
  min-width: 0;
}

.info-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
  font-size: 12px;
}

.info-row:last-child {
  margin-bottom: 0;
}

.label {
  color: #909399;
}

.value {
  color: #303133;
  font-weight: 500;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  max-width: 150px;
}

@media (max-width: 768px) {
  .card-body {
    flex-direction: column;
    align-items: center;
  }
  
  .status-info {
    width: 100%;
  }
}
</style>
<template>
  <div class="home-container">
    <el-row :gutter="15">
      <el-col :sm="6" class="mb15">
        <div class="home-card-item home-card-first">
          <div class="flex-margin flex">
            <img :src="getUserInfos.photo" />
            <div class="home-card-first-right ml15">
              <div class="flex-margin">
                <div class="home-card-first-right-title">
                  {{ currentTime }}，{{
                    getUserInfos.username === "" ? "test" : getUserInfos.username
                  }}！
                </div>
                <div class="home-card-first-right-msg mt5">
                  {{ getUserInfos.username === "admin" ? "超级管理" : "普通用户" }}
                </div>
              </div>
            </div>
          </div>
        </div>
      </el-col>
      <el-col :sm="6" class="mb15" v-for="(v, k) in state.topCardItemList" :key="k">
        <div class="home-card-item home-card-item-box" :style="{ background: v.color }">
          <div class="home-card-item-flex">
            <div class="home-card-item-title pb3">{{ v.title }}</div>
            <div class="home-card-item-title-num pb6">{{ v.titleNum }}</div>
            <div class="home-card-item-tip pb3">{{ v.tip }}</div>
            <div class="home-card-item-tip-num">{{ v.tipNum }}</div>
          </div>
          <i :class="v.icon" :style="{ color: v.iconColor }"></i>
        </div>
      </el-col>
    </el-row>
    <el-row :gutter="15">
      <el-col :xs="24" :sm="10" :md="10" :lg="8" :xl="8" class="mb15">
        <el-card shadow="hover" :header="$t('message.card.title2')">
          <div class="resource-monitor">
            <!-- CPU 使用率 -->
            <div class="resource-item">
              <div class="resource-header">
                <i class="iconfont icon-cpu"></i>
                <span>CPU使用率</span>
                <span class="resource-percent" :style="{ color: getCpuColor(state.systemInfo?.cpu?.[0] || 0) }">{{ (state.systemInfo?.cpu?.[0] || 0).toFixed(1) }}%</span>
              </div>
              <div class="resource-body">
                <el-progress :percentage="Math.round(state.systemInfo?.cpu?.[0] || 0)" :color="monitorColors" :stroke-width="6" :show-text="false" />
                <div class="resource-detail">
                  <span>型号: {{ state.systemInfo?.cpu?.[3] || 'Unknown' }}</span>
                  <span>核心: {{ state.systemInfo?.cpu?.[1] || 0 }}核</span>
                </div>
              </div>
            </div>

            <!-- 内存使用率 -->
            <div class="resource-item">
              <div class="resource-header">
                <i class="iconfont icon-memory"></i>
                <span>内存使用率</span>
                <span class="resource-percent" :style="{ color: getMemoryColor(state.systemInfo?.mem?.percent || 0) }">{{ (state.systemInfo?.mem?.percent || 0).toFixed(1) }}%</span>
              </div>
              <div class="resource-body">
                <el-progress :percentage="Math.round(state.systemInfo?.mem?.percent || 0)" :color="monitorColors" :stroke-width="6" :show-text="false" />
                <div class="resource-detail">
                  <span>总计: {{ (state.systemInfo?.mem?.total || 0).toFixed(1) }}GB</span>
                  <span>已用: {{ (state.systemInfo?.mem?.used || 0).toFixed(1) }}GB</span>
                </div>
              </div>
            </div>

            <!-- 系统负载 -->
            <div class="resource-item" v-if="!state.systemInfo?.is_windows">
              <div class="resource-header">
                <i class="iconfont icon-chart"></i>
                <span>系统负载</span>
                <span class="resource-percent" :style="{ color: getLoadColor(state.systemInfo?.load_average?.one || 0) }">{{ (state.systemInfo?.load_average?.one || 0).toFixed(2) }}</span>
              </div>
              <div class="resource-body">
                <el-progress :percentage="Math.round(state.systemInfo?.load_average?.percent || 0)" :color="monitorColors" :stroke-width="6" :show-text="false" />
                <div class="resource-detail">
                  <span>1分钟: {{ (state.systemInfo?.load_average?.one || 0).toFixed(2) }}</span>
                  <span>5分钟: {{ (state.systemInfo?.load_average?.five || 0).toFixed(2) }}</span>
                </div>
              </div>
            </div>

            <!-- 硬盘使用率 -->
            <div class="resource-item" v-if="state.systemInfo?.disk && state.systemInfo.disk.length > 0">
              <div class="resource-header">
                <i class="iconfont icon-disk"></i>
                <span>硬盘使用率</span>
                <span class="resource-percent">{{ state.systemInfo.disk[0].size?.[3] || 0 }}%</span>
              </div>
              <div class="resource-body">
                <el-progress :percentage="parseFloat(state.systemInfo.disk[0].size?.[3] || 0)" :color="monitorColors" :stroke-width="6" :show-text="false" />
                <div class="resource-detail">
                  <span>路径: {{ state.systemInfo.disk[0].path || '/' }}</span>
                  <span>已用: {{ state.systemInfo.disk[0].size?.[1] || '0GB' }}</span>
                </div>
              </div>
            </div>

            <!-- 网络流量 -->
            <div class="resource-item network-item" v-if="state.systemInfo?.network">
              <div class="resource-header">
                <i class="iconfont icon-network"></i>
                <span>网络流量</span>
              </div>
              <div class="network-flow">
                <div class="flow-stat">
                  <span class="flow-label">上传:</span>
                  <span class="flow-value upload">{{ formatSpeed(state.systemInfo?.network?.up || 0) }}</span>
                </div>
                <div class="flow-stat">
                  <span class="flow-label">下载:</span>
                  <span class="flow-value download">{{ formatSpeed(state.systemInfo?.network?.down || 0) }}</span>
                </div>
                <div class="flow-stat">
                  <span class="flow-label">总上传:</span>
                  <span class="flow-value">{{ formatBytes(state.systemInfo?.network?.upTotal || 0) }}</span>
                </div>
                <div class="flow-stat">
                  <span class="flow-label">总下载:</span>
                  <span class="flow-value">{{ formatBytes(state.systemInfo?.network?.downTotal || 0) }}</span>
                </div>
              </div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :xs="24" :sm="14" :md="14" :lg="16" :xl="16" class="mb15">
        <el-card shadow="hover" :header="$t('message.card.title1')">
          <div style="height: 200px" ref="homeLaboratoryRef"></div>
        </el-card>
      </el-col>
    </el-row>
    <el-row :gutter="15">
      <el-col :xs="24" :sm="14" :md="14" :lg="16" :xl="16" class="home-warning-media">
        <el-card
          shadow="hover"
          :header="$t('message.card.title3')"
          class="home-warning-card"
        >
          <el-table :data="state.tableData.data" style="width: 100%" stripe>
            <el-table-column
              prop="date"
              :label="$t('message.table.th1')"
            ></el-table-column>
            <el-table-column
              prop="name"
              :label="$t('message.table.th2')"
            ></el-table-column>
            <el-table-column
              prop="address"
              :label="$t('message.table.th3')"
            ></el-table-column>
          </el-table>
        </el-card>
      </el-col>
      <el-col :xs="24" :sm="10" :md="10" :lg="8" :xl="8" class="home-dynamic-media">
        <el-card shadow="hover" :header="$t('message.card.title4')">
          <div class="home-dynamic">
            <el-scrollbar>
              <div
                class="home-dynamic-item"
                v-for="(v, k) in state.activitiesList"
                :key="k"
              >
                <div class="home-dynamic-item-left">
                  <div class="home-dynamic-item-left-time1 mb5">{{ v.time1 }}</div>
                  <div class="home-dynamic-item-left-time2">{{ v.time2 }}</div>
                </div>
                <div class="home-dynamic-item-line">
                  <i class="iconfont icon-fangkuang"></i>
                </div>
                <div class="home-dynamic-item-right">
                  <div class="home-dynamic-item-right-title mb5">
                    <SvgIcon name="elementComment" />
                    <span>{{ v.title }}</span>
                  </div>
                  <div class="home-dynamic-item-right-label">{{ v.label }}</div>
                </div>
              </div>
            </el-scrollbar>
          </div>
        </el-card>
      </el-col>
    </el-row>
    <el-row>
      <el-col :xs="24" :sm="24" :md="24" :lg="24" :xl="24" class="mt15">
        <el-card shadow="hover" :header="$t('message.card.title5')">
          <div style="height: 200px" ref="homeOvertimeRef"></div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import {
  reactive,
  onMounted,
  onUnmounted,
  nextTick,
  computed,
  getCurrentInstance,
  watch,
  onActivated,
} from "vue";
import * as echarts from "echarts";
import { CountUp } from "countup.js";
import { formatAxis } from "@/utils/formatTime";
import { useTagsViewRoutesStore } from "@/stores/tagsViewRoutes";
import { useUserInfosState } from "@/stores/userInfos";
import { topCardItemList, activitiesList } from "./mock";
import { getServer } from "@/api/tool/monitor";

const { proxy } = getCurrentInstance() as any;

const tagsViewRoutes = useTagsViewRoutesStore();
const userInfos = useUserInfosState();
const state = reactive({
  topCardItemList,
  environmentList: [] as any[],
  activitiesList,
  tableData: {
    data: [
      {
        date: "2025-01-01",
        name: "爬虫管理平台",
        address: "TaskPyro",
      },
      {
        date: "2025-02-01",
        name: "Django-admin-vue3管理平台",
        address: "Django-admin-vue3管理平台",
      },
      {
        date: "2025-03-01",
        name: "和鲸社区创作者",
        address: "https://www.heywhale.com/home/user/profile/5eef5c2435465c002d90c878",
      },
    ],
  },
  myCharts: [] as any[],
  systemInfo: null as any,
});

// 格式化字节大小
const formatBytes = (bytes: number) => {
  if (bytes === 0) return '0 B';
  const k = 1024;
  const sizes = ['B', 'KB', 'MB', 'GB', 'TB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
};

// 格式化网络速度（默认显示为 KB/s）
const formatSpeed = (bytes: number) => {
  if (bytes === 0) return '0 KB/s';
  const kb = bytes / 1024;
  if (kb < 1024) {
    return kb.toFixed(2) + ' KB/s';
  } else if (kb < 1024 * 1024) {
    return (kb / 1024).toFixed(2) + ' MB/s';
  } else {
    return (kb / 1024 / 1024).toFixed(2) + ' GB/s';
  }
};

// 获取系统监控数据
const getSystemInfo = async () => {
  try {
    const res = await getServer();
    console.log('系统监控数据:', res.data);
    if (res.data) {
      state.systemInfo = res.data;
      // 打印 CPU 和内存数据
      console.log('CPU数据:', state.systemInfo?.cpu);
      console.log('内存数据:', state.systemInfo?.mem);
    }
  } catch (error) {
    console.error('获取系统信息失败:', error);
  }
};

// 获取CPU颜色
const getCpuColor = (percent: number) => {
  if (percent < 50) return '#67C23A';
  if (percent < 80) return '#E6A23C';
  return '#F56C6C';
};

// 获取内存颜色
const getMemoryColor = (percent: number) => {
  if (percent < 60) return '#67C23A';
  if (percent < 85) return '#E6A23C';
  return '#F56C6C';
};

// 获取负载颜色
const getLoadColor = (load: number) => {
  if (load < 1) return '#67C23A';
  if (load < 2) return '#E6A23C';
  return '#F56C6C';
};

// 获取负载百分比（用于进度条）
const getLoadPercentage = (load: number) => {
  // 假设最大负载为4，转换为百分比
  const percentage = (load / 4) * 100;
  return Math.min(Math.round(percentage), 100);
};

// 监控颜色配置（与系统性能监控页保持一致）
const monitorColors = [
  { color: '#5cb87a', percentage: 30 },
  { color: '#1989fa', percentage: 70 },
  { color: '#e6a23c', percentage: 80 },
  { color: '#f56c6c', percentage: 90 },
];
// 获取用户信息 pinia
const getUserInfos = computed(() => {
  return userInfos.userInfos;
});
// 当前时间提示语
const currentTime = computed(() => {
  return formatAxis(new Date());
});

// 项目统计
const initHomeLaboratory = () => {
  const myChart = echarts.init(proxy.$refs.homeLaboratoryRef);
  const option = {
    grid: {
      top: 50,
      right: 20,
      bottom: 30,
      left: 30,
    },
    tooltip: {
      trigger: "axis",
    },
    legend: {
      data: ["项目活跃度", "代码提交量"],
      right: 13,
    },
    xAxis: {
      data: [
        "1月",
        "2月",
        "3月",
        "4月",
        "5月",
        "6月",
        "7月",
        "8月",
        "9月",
        "10月",
        "11月",
        "12月",
      ],
    },
    yAxis: [
      {
        type: "value",
        name: "数量",
      },
    ],
    series: [
      {
        name: "项目活跃度",
        type: "bar",
        data: [20, 25, 32, 45, 50, 65, 71, 85, 95, 105, 115, 121],
        itemStyle: {
          barBorderRadius: [4, 4, 0, 0],
          color: {
            x: 0,
            y: 0,
            x2: 0,
            y2: 1,
            type: "linear",
            global: false,
            colorStops: [
              {
                offset: 0,
                color: "#3DD2B4",
              },
              {
                offset: 1,
                color: "#63caff",
              },
            ],
          },
        },
      },
      {
        name: "代码提交量",
        type: "line",
        data: [15, 18, 22, 35, 42, 55, 62, 75, 82, 90, 95, 100],
        itemStyle: {
          color: "#E88662",
        },
      },
    ],
  };
  myChart.setOption(option);
  state.myCharts.push(myChart);
};
// 项目活动统计
const initHomeOvertime = () => {
  const myChart = echarts.init(proxy.$refs.homeOvertimeRef);
  const option = {
    grid: {
      top: 50,
      right: 20,
      bottom: 30,
      left: 30,
    },
    tooltip: {
      trigger: "axis",
    },
    legend: {
      data: ["开源项目", "技术文章", "平台用户", "活跃贡献"],
      right: 13,
    },
    xAxis: {
      data: [
        "1月",
        "2月",
        "3月",
        "4月",
        "5月",
        "6月",
        "7月",
        "8月",
        "9月",
        "10月",
        "11月",
        "12月",
      ],
    },
    yAxis: [
      {
        type: "value",
        name: "数量",
      },
    ],
    series: [
      {
        name: "开源项目",
        type: "bar",
        data: [2, 3, 3, 4, 4, 5, 5, 6, 7, 8, 9, 10],
      },
      {
        name: "技术文章",
        type: "bar",
        data: [5, 8, 12, 15, 20, 25, 30, 35, 40, 43, 47, 50],
      },
      {
        name: "平台用户",
        type: "line",
        data: [10, 15, 25, 35, 45, 55, 65, 75, 82, 88, 95, 100],
      },
      {
        name: "活跃贡献",
        type: "line",
        data: [5, 8, 12, 18, 25, 32, 38, 45, 52, 58, 65, 72],
      },
    ],
  };
  myChart.setOption(option);
  state.myCharts.push(myChart);
};
// 批量设置 echarts resize
const initEchartsResizeFun = () => {
  nextTick(() => {
    for (let i = 0; i < state.myCharts.length; i++) {
      state.myCharts[i].resize();
    }
  });
};
// 批量设置 echarts resize
const initEchartsResize = () => {
  window.addEventListener("resize", initEchartsResizeFun);
};
// 页面加载时
onMounted(() => {
  initHomeLaboratory();
  initHomeOvertime();
  initEchartsResize();
  getSystemInfo();
  // 每3秒刷新一次系统监控数据
  const timer = setInterval(() => {
    getSystemInfo();
  }, 3000);
  // 组件卸载时清除定时器
  onUnmounted(() => {
    clearInterval(timer);
  });
});
// 由于页面缓存原因，keep-alive
onActivated(() => {
  initEchartsResizeFun();
  getSystemInfo();
});
// 监听 vuex 中的 tagsview 开启全屏变化，重新 resize 图表，防止不出现/大小不变等
watch(
  () => tagsViewRoutes.isTagsViewCurrenFull,
  () => {
    initEchartsResizeFun();
  }
);
</script>

<style scoped lang="scss">
.home-container {
  overflow-x: hidden;
  .home-card-item {
    width: 100%;
    height: 103px;
    background: var(--el-text-color-secondary);
    border-radius: 15px;
    transition: all ease 0.3s;
    &:hover {
      box-shadow: 0 2px 12px 0 rgb(0 0 0 / 10%);
      transition: all ease 0.3s;
    }
  }
  .home-card-item-box {
    display: flex;
    align-items: center;
    position: relative;
    overflow: hidden;
    &:hover {
      i {
        right: 0px !important;
        bottom: 0px !important;
        transition: all ease 0.3s;
      }
    }
    i {
      position: absolute;
      right: -10px;
      bottom: -10px;
      font-size: 70px;
      transform: rotate(-30deg);
      transition: all ease 0.3s;
    }
    .home-card-item-flex {
      padding: 0 20px;
      color: var(--color-whites);
      .home-card-item-title,
      .home-card-item-tip {
        font-size: 13px;
      }
      .home-card-item-title-num {
        font-size: 18px;
      }
      .home-card-item-tip-num {
        font-size: 13px;
      }
    }
  }
  .home-card-first {
    background: var(--el-color-white);
    border: 1px solid var(--el-border-color-light, #ebeef5);
    display: flex;
    align-items: center;
    img {
      width: 60px;
      height: 60px;
      border-radius: 100%;
      border: 2px solid var(--color-primary-light-5);
    }
    .home-card-first-right {
      flex: 1;
      display: flex;
      flex-direction: column;
      .home-card-first-right-title {
        color: var(--el-color-black);
      }
      .home-card-first-right-msg {
        font-size: 13px;
        color: var(--el-text-color-secondary);
      }
    }
  }
  // 资源监控样式
  .resource-monitor {
    .resource-item {
      margin-bottom: 12px;
      padding: 10px;
      background: #f5f7fa;
      border-radius: 6px;
      border: 1px solid #e4e7ed;
      
      &:last-child {
        margin-bottom: 0;
      }
      
      .resource-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 8px;
        font-size: 13px;
        font-weight: 600;
        color: #303133;
        
        i {
          margin-right: 6px;
          font-size: 14px;
        }
        
        .resource-percent {
          font-size: 14px;
          font-weight: bold;
          font-family: 'Courier New', monospace;
        }
      }
      
      .resource-body {
        .resource-detail {
          display: flex;
          justify-content: space-between;
          margin-top: 6px;
          font-size: 11px;
          color: #606266;
          
          span {
            white-space: nowrap;
          }
        }
      }
      
      &.network-item {
        .network-flow {
          display: grid;
          grid-template-columns: repeat(2, 1fr);
          gap: 8px;
          margin-top: 8px;
          
          .flow-stat {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 6px 8px;
            background: #fff;
            border-radius: 4px;
            font-size: 11px;
            
            .flow-label {
              color: #909399;
            }
            
            .flow-value {
              font-weight: 600;
              font-family: 'Courier New', monospace;
              color: #303133;
              
              &.upload {
                color: #E6A23C;
              }
              
              &.download {
                color: #67C23A;
              }
            }
          }
        }
      }
    }
  }
  
  // 新版资源监控样式
  .home-monitor-new {
    padding: 5px;
    
    .monitor-row {
      display: flex;
      gap: 10px;
      margin-bottom: 10px;
      
      &:last-child {
        margin-bottom: 0;
      }
    }
    
    .monitor-box {
      flex: 1;
      background: var(--el-bg-color);
      border: 1px solid var(--el-border-color-light);
      border-radius: 8px;
      overflow: hidden;
      transition: all 0.3s ease;
      
      &:hover {
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
        transform: translateY(-2px);
      }
      
      .monitor-title {
        display: flex;
        align-items: center;
        gap: 6px;
        padding: 8px 10px;
        background: #f5f7fa;
        border-bottom: 1px solid #e4e7ed;
        font-size: 13px;
        font-weight: 600;
        color: #303133;
        
        i {
          font-size: 16px;
        }
      }
      
      .monitor-content {
        padding: 12px 8px;
        display: flex;
        align-items: center;
        gap: 10px;
        
        .monitor-info {
          flex: 1;
          min-width: 0;
          
          .info-item {
            display: flex;
            align-items: center;
            margin-bottom: 4px;
            font-size: 11px;
            line-height: 1.4;
            
            &:last-child {
              margin-bottom: 0;
            }
            
            .info-label {
              color: #606266;
              flex-shrink: 0;
            }
            
            .info-value {
              color: #303133;
              font-weight: 500;
              overflow: hidden;
              text-overflow: ellipsis;
              white-space: nowrap;
              max-width: 100px;
            }
          }
        }
      }
    }
    
    // 网络流量区域
    .network-section {
      margin-top: 10px;
      background: var(--el-bg-color);
      border: 1px solid var(--el-border-color-light);
      border-radius: 8px;
      overflow: hidden;
      
      .network-title {
        display: flex;
        align-items: center;
        gap: 6px;
        padding: 8px 10px;
        background: var(--el-fill-color-light);
        border-bottom: 1px solid var(--el-border-color-lighter);
        font-size: 13px;
        font-weight: 600;
        color: var(--el-text-color-primary);
        
        i {
          font-size: 16px;
        }
      }
      
      .network-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 8px;
        padding: 10px;
        
        .network-box {
          display: flex;
          flex-direction: column;
          align-items: center;
          padding: 10px 5px;
          background: var(--el-fill-color-light);
          border-radius: 6px;
          text-align: center;
          transition: all 0.3s ease;
          
          &:hover {
            background: var(--el-fill-color);
          }
          
          &.upload {
            .network-icon {
              background: rgba(230, 162, 60, 0.15);
              color: #E6A23C;
            }
            .network-value {
              color: #E6A23C;
            }
          }
          
          &.download {
            .network-icon {
              background: rgba(103, 194, 58, 0.15);
              color: #67C23A;
            }
            .network-value {
              color: #67C23A;
            }
          }
          
          .network-icon {
            width: 32px;
            height: 32px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-bottom: 6px;
            background: rgba(64, 158, 255, 0.15);
            color: #409EFF;
            
            i {
              font-size: 16px;
            }
            
            &.total {
              background: rgba(144, 147, 153, 0.15);
              color: #909399;
            }
          }
          
          .network-data {
            display: flex;
            flex-direction: column;
            gap: 2px;
            
            .network-label {
              font-size: 10px;
              color: var(--el-text-color-secondary);
            }
            
            .network-value {
              font-size: 11px;
              font-weight: 600;
              font-family: 'Courier New', monospace;
            }
          }
        }
      }
    }
    
    // 进度条样式优化
    :deep(.el-progress--dashboard) {
      .el-progress__text {
        font-size: 14px !important;
        font-weight: bold;
      }
    }
  }
  .home-warning-card {
    height: 292px;
    ::v-deep(.el-card) {
      height: 100%;
    }
  }
  .home-dynamic {
    height: 200px;
    .home-dynamic-item {
      display: flex;
      width: 100%;
      height: 60px;
      overflow: hidden;
      &:first-of-type {
        .home-dynamic-item-line {
          i {
            color: orange !important;
          }
        }
      }
      .home-dynamic-item-left {
        text-align: right;
        .home-dynamic-item-left-time1 {
        }
        .home-dynamic-item-left-time2 {
          font-size: 13px;
          color: var(--el-text-color-secondary);
        }
      }
      .home-dynamic-item-line {
        height: 60px;
        border-right: 2px dashed var(--el-border-color-light, #ebeef5);
        margin: 0 20px;
        position: relative;
        i {
          color: var(--color-primary);
          font-size: 12px;
          position: absolute;
          top: 1px;
          left: -6px;
          transform: rotate(46deg);
          background: var(--el-color-white);
        }
      }
      .home-dynamic-item-right {
        flex: 1;
        .home-dynamic-item-right-title {
          i {
            margin-right: 5px;
            border: 1px solid var(--el-border-color-light, #ebeef5);
            width: 20px;
            height: 20px;
            border-radius: 100%;
            padding: 3px 2px 2px;
            text-align: center;
            color: var(--color-primary);
          }
        }
        .home-dynamic-item-right-label {
          font-size: 13px;
          color: var(--el-text-color-secondary);
        }
      }
    }
  }
}
</style>

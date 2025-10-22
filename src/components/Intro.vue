<script setup lang="ts">
import * as echarts from 'echarts';
import { onMounted, ref } from 'vue';
import axios from 'axios';

const chart1Ref = ref(null);
const chart2Ref = ref(null);

onMounted(async () => {
  const res = await axios.get('http://localhost:3000/api/bugNums');
  const data = res.data;

  const singleContract = [
    { name: '时间戳依赖攻击', value: data.timestamp_attack || 0 },
    { name: '重入攻击', value: data.reentrancy_attack || 0 },
    { name: '交易顺序依赖攻击', value: data.tx_order_dependency || 0 },
    { name: '委托调用攻击', value: data.delegatecall_attack || 0 },
    { name: '新型漏洞攻击', value: data.novel_attack || 0 },
  ];

  const crossContract = [
    { name: '闪电贷攻击', value: data.flashloan_attack || 0 },
    { name: '通缩代币攻击', value: data.deflation_token_attack || 0 },
    { name: '三明治攻击', value: data.sandwich_attack || 0 },
    { name: '拉地毯式攻击', value: data.rugpull_attack || 0 },
    { name: '权限重新委派攻击', value: data.delegation_attack || 0 },
  ];

  const chart1 = echarts.init(chart1Ref.value);
  const chart2 = echarts.init(chart2Ref.value);

  const baseOption = (title: string, data: any) => ({
    title: { text: title, left: 'center' },
    tooltip: { trigger: 'item' },
    series: [{
      name: title,
      type: 'pie',
      radius: ['40%', '70%'],
      roseType: 'radius',
      itemStyle: { borderRadius: 10, borderColor: '#fff', borderWidth: 2 },
      label: { show: true },
      data
    }]
  });

  chart1.setOption(baseOption('单合约漏洞', singleContract));
  chart2.setOption(baseOption('跨合约漏洞', crossContract));
});
</script>

<template>
  <div class="whole-container">
    <el-scrollbar>
      <div class="header-1">支持DeFi跨合约场景的多样智能合约漏洞检测平台</div>
      <p class="description">欢迎使用本系统进行异常智能合约检测与防护，本系统主要包括以下功能：</p>
      <div class="card-container">
        <router-link to="/bugDetection" class="card-link">
          <el-card shadow="hover">
            <template #footer>
              <div class="card-text">合约检测</div>
            </template>
            <div class="img-container">
              <img src="/bugDetection.png" class="card-img" />
            </div>
          </el-card>
        </router-link>
        <router-link to="/basicKnowledge" class="card-link">
          <el-card shadow="hover">
            <template #footer>
              <div class="card-text">漏洞原理</div>
            </template>
            <div class="img-container">
              <img src="/knowledge.png" class="card-img" />
            </div>
          </el-card>
        </router-link>
        <router-link to="/attackPresentation" class="card-link">
          <el-card shadow="hover">
            <template #footer>
              <div class="card-text">攻击&防护演示</div>
            </template>
            <div class="img-container">
              <img src="/attackPresentation.png" class="card-img" />
            </div>
          </el-card>
        </router-link>
      </div>

      <!-- 添加图表区域 -->
      <div class="charts-container">
        <div ref="chart1Ref" class="chart"></div>
        <div ref="chart2Ref" class="chart"></div>
      </div>
    </el-scrollbar>
  </div>
</template>

<style scoped>
.whole-container {
  padding: 0 30px 0;
}
p.description {
  text-indent: 30pt;
}
.card-container {
  margin-top: 20px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.img-container {
  display: flex;
  justify-content: center;
}
.card-text {
  font-size: 20px;
  font-weight: bold;
  text-align: center;
}
.card-img {
  width: 60%;
}
.card-link {
  display: block;
  width: 30%;
  text-decoration: none;
  color: inherit;
}

.charts-container {
  display: flex;
  justify-content: space-around;
  margin-top: 40px;
}
.chart {
  width: 45%;
  height: 400px;
}
</style>

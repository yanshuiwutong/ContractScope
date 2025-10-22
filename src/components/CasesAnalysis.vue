<script setup lang="ts">
import { computed, ref } from 'vue'

import { Search } from '@element-plus/icons-vue'

interface Case {
  name: string
  type: CaseType
  status: CaseStatus
  detailUrl: string
}

enum CaseType {
  Reentrancy = '重入漏洞',
  Timestamp = '时间戳依赖漏洞',
  TransactionOrder = '事务排序依赖漏洞',
  DelegateCall = '委派调用漏洞',
  IntegerOverflow = '整数溢出漏洞'
}

enum CaseStatus {
  Solved = '已解决',
  Unsolved = '未解决'
}

const caseTypes = [
  '全部',
  CaseType.Reentrancy,
  CaseType.Timestamp,
  CaseType.TransactionOrder,
  CaseType.DelegateCall,
  CaseType.IntegerOverflow
]

const allCases = ref<Case[]>([
  {
    name: 'SpankChain',
    type: CaseType.Reentrancy,
    status: CaseStatus.Solved,
    detailUrl: 'https://www.spankchain.com/'
  },
  {
    name: 'The DAO',
    type: CaseType.Reentrancy,
    status: CaseStatus.Solved,
    detailUrl: 'https://www.coindesk.com/ethereum-hard-fork-software-update'
  },
  {
    name: 'SMT',
    type: CaseType.IntegerOverflow,
    status: CaseStatus.Solved,
    detailUrl: 'https://www.smt.com/'
  },
  {
    name: 'xSurge',
    type: CaseType.Reentrancy,
    status: CaseStatus.Unsolved,
    detailUrl: 'https://www.xsurge.com/'
  },
  {
    name: 'Euler Finance',
    type: CaseType.DelegateCall,
    status: CaseStatus.Unsolved,
    detailUrl: 'https://www.eulerfinance.com/'
  },
  {
    name: 'vDice',
    type: CaseType.Timestamp,
    status: CaseStatus.Solved,
    detailUrl: 'https://www.vdice.com/'
  },
  {
    name: 'Parity Wallet',
    type: CaseType.TransactionOrder,
    status: CaseStatus.Solved,
    detailUrl: 'https://www.parity.io/'
  }
])

const searchedCases = computed(() => {
  return allCases.value.filter(
    (item) =>
      item.name.includes(keyword.value) &&
      (selectedCaseType.value === '全部' || item.type === selectedCaseType.value)
  )
})

const selectedCaseType = ref<string>(CaseType.Reentrancy)
const keyword = ref<string>('')
</script>
<template>
  <div class="whole-container">
    <el-scrollbar>
      <div class="header-1">案例分析</div>
      <el-row style="margin-bottom: 50px">
        <el-col :span="14">
          <el-segmented v-model="selectedCaseType" :options="caseTypes" size="large"></el-segmented>
        </el-col>
        <el-col :span="10">
          <el-input
            v-model="keyword"
            placeholder="搜索案例..."
            :prefix-icon="Search"
            style="height: 100%"
          />
        </el-col>
      </el-row>
      <el-table :data="searchedCases" stripe>
        <el-table-column prop="name" label="案例名称" />
        <el-table-column prop="type" label="漏洞类型" />
        <el-table-column prop="status" label="状态" />
        <el-table-column label="查看详情">
          <template #default="{ row }">
            <el-link :href="row.detailUrl" target="_blank">查看详情</el-link>
          </template>
        </el-table-column>
      </el-table>
    </el-scrollbar>
  </div>
</template>

<style scoped>
.whole-container {
  padding: 0 30px 0;
  height: 100%;
}
</style>

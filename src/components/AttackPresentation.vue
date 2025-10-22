<script setup lang="ts">
import { ref } from 'vue'

import TimestampAttack from '@/components/TimestampAttack.vue'
import ReentrancyAttack from '@/components/ReentrancyAttack.vue'
import TransactionOrderAttack from '@/components/TransactionOrderAttack.vue'
import DelegateCallAttack from '@/components/DelegateCallAttack.vue'
import NewTypesAttack from '@/components/NewTypesAttack.vue'

import FlashLoanAttack from '@/components/FlashLoanAttack.vue'
import DeflationTokenAttack from '@/components/DeflationTokenAttack.vue'
import SandwichAttack from '@/components/SandwichAttack.vue'
import RugPullAttack from '@/components/RugPullAttack.vue'
import PrivilegeReassignAttack from '@/components/PrivilegeReassignAttack.vue'

import LogPanel from '@/components/LogPanel.vue'

const category = ref('single')
const activeNameSingle = ref('timestamp')
const activeNameCross = ref('flashLoan')
</script>

<template>
  <el-container class="whole-container">
    <el-main style="padding: 0">
      <el-scrollbar style="padding-right: 50px">
        <div class="header-1">攻击&防护演示</div>
        <el-tabs v-model="category" type="border-card" class="main-category-tabs">
          <el-tab-pane label="单合约漏洞" name="single">
            <el-tabs v-model="activeNameSingle" type="card" class="demo-tabs">
              <el-tab-pane label="时间戳依赖攻击" name="timestamp">
                <TimestampAttack />
              </el-tab-pane>
              <el-tab-pane label="重入攻击" name="reentrancy">
                <ReentrancyAttack />
              </el-tab-pane>
              <el-tab-pane label="交易顺序依赖攻击" name="transactionOrder">
                <TransactionOrderAttack />
              </el-tab-pane>
              <el-tab-pane label="委托调用攻击" name="DelegateCall">
                <DelegateCallAttack />
              </el-tab-pane>
              <el-tab-pane label="新型漏洞攻击" name="NewTypes">
                <NewTypesAttack />
              </el-tab-pane>
            </el-tabs>
          </el-tab-pane>

          <el-tab-pane label="跨合约漏洞" name="cross">
            <el-tabs v-model="activeNameCross" type="card" class="demo-tabs">
              <el-tab-pane label="闪电贷攻击" name="flashLoan">
                <FlashLoanAttack />
              </el-tab-pane>
              <el-tab-pane label="通缩代币攻击" name="deflationToken">
                <DeflationTokenAttack />
              </el-tab-pane>
              <el-tab-pane label="三明治攻击" name="sandwich">
                <SandwichAttack />
              </el-tab-pane>
              <el-tab-pane label="拉地毯式攻击" name="rugPull">
                <RugPullAttack />
              </el-tab-pane>
              <el-tab-pane label="权限重新委派攻击" name="privilegeReassign">
                <PrivilegeReassignAttack />
              </el-tab-pane>
            </el-tabs>
          </el-tab-pane>
        </el-tabs>
      </el-scrollbar>
    </el-main>

    <el-aside
        width="400px"
        style="border-left: 1px solid lightgray; background-color: var(--right-panel-background-color);"
    >
      <LogPanel />
    </el-aside>
  </el-container>
</template>

<style scoped>
.whole-container {
  padding: 0 0 0 30px;
}
</style>

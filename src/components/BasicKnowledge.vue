<script setup lang="ts">
import { onMounted, ref } from 'vue'

const containerRef = ref<HTMLElement | null>(null)

const singleVulnerabilities = [
  {
    name: '重入漏洞',
    principle: '攻击者利用合约状态未及时更新进行多次调用获取非法利益',
    defense: '使用 Checks-Effects-Interactions 模式或重入锁（reentrancy guard）'
  },
  {
    name: '交易顺序依赖漏洞',
    principle: '区块内事务顺序可控，导致奖励被恶意用户抢占',
    defense: '加入防止同一地址连续调用逻辑或随机性'
  },
  {
    name: '时间戳依赖漏洞',
    principle: '区块时间戳可被矿工操控，影响条件判断',
    defense: '避免依赖时间戳做重要决策，使用区块高度等替代方案'
  },
  {
    name: '委托调用漏洞',
    principle: 'delegatecall 改变上下文，执行恶意逻辑',
    defense: '严格限制 delegatecall 目标地址的控制权'
  }
]

const crossVulnerabilities = [
  {
    name: '闪电贷攻击',
    principle: '利用无抵押贷款操控市场或执行复杂攻击',
    defense: '引入时间加权价格（TWAP）或外部验证机制'
  },
  {
    name: '通缩代币攻击',
    principle: '转账时销毁机制影响外部合约逻辑',
    defense: '在合约中加入代币白名单或校验真实转账金额'
  },
  {
    name: '三明治攻击',
    principle: '前置买入后置卖出操作挤压用户价格空间套利',
    defense: '使用“保护交易池”或支持 MEV-resistance 策略'
  },
  {
    name: '拉地毯式攻击',
    principle: '项目方移除流动性或销毁合约使Token变废',
    defense: '锁定流动性、透明治理机制、代码审计'
  },
  {
    name: '权限重新委派攻击',
    principle: '诱导用户授权控制权转移',
    defense: '授权前提示风险，权限最小化设计，限制调用者'
  }
]

onMounted(() => {
  const el = document.querySelector('.el-scrollbar__wrap.el-scrollbar__wrap--hidden-default')
  if (el) containerRef.value = el as HTMLElement
})
</script>

<template>
  <el-container class="whole-container">
    <el-main class="main-container">
      <el-scrollbar>
        <div class="header-1">
          漏洞原理
          <div class="header-2" id="智能合约中常见漏洞概述">
            智能合约中常见漏洞概述

            <!-- 单合约漏洞表格 -->
            <h3 style="margin-top: 20px">单合约漏洞</h3>
            <el-table
                :data="singleVulnerabilities"
                border
                style="width: 100%; margin-top: 10px"
            >
              <el-table-column prop="name" label="漏洞名称" width="180" />
              <el-table-column prop="principle" label="攻击原理" />
              <el-table-column prop="defense" label="防护方法" />
            </el-table>

            <!-- 跨合约漏洞表格 -->
            <h3 style="margin-top: 40px">跨合约漏洞</h3>
            <el-table
                :data="crossVulnerabilities"
                border
                style="width: 100%; margin-top: 10px"
            >
              <el-table-column prop="name" label="漏洞名称" width="180" />
              <el-table-column prop="principle" label="攻击原理" />
              <el-table-column prop="defense" label="防护方法" />
            </el-table>
          </div>

          <!-- 案例展示区域 -->
          <div class="header-2" id="经典案例介绍" style="margin-top: 40px">
            经典案例介绍

            <!-- 单合约案例 -->
            <h3 style="margin-top: 10px">单合约漏洞案例</h3>
            <el-tabs style="margin: 10px 0" type="border-card">
              <el-tab-pane label="案例一"><p>SpankChain在2024年遭重入攻击，损失160多个ETH与Token。</p></el-tab-pane>
              <el-tab-pane label="案例二"><p>The DAO事件因递归调用漏洞被攻击，损失近6000万美元，以太坊因此硬分叉。</p></el-tab-pane>
              <el-tab-pane label="案例三"><p>2018年SMT项目发生整数溢出漏洞，攻击者抛售超额代币导致价格崩盘。</p></el-tab-pane>
              <el-tab-pane label="案例四"><p>xSurgeToken合约因设计缺陷被套利，BNB资产被盗并引发代币暴跌。</p></el-tab-pane>
              <el-tab-pane label="案例五"><p>2023年Euler Finance因流动性检查失误被重入攻击，损失近2亿美元。</p></el-tab-pane>
            </el-tabs>

            <!-- 跨合约案例 -->
            <h3 style="margin-top: 30px">跨合约漏洞案例</h3>
            <el-tabs style="margin: 10px 0" type="border-card">
              <el-tab-pane label="案例一"><p>2020年bZx平台两次遭闪电贷攻击，操控预言机，获利数十万美元。</p></el-tab-pane>
              <el-tab-pane label="案例二"><p>MoonSwap遭通缩代币攻击，攻击者利用转账销毁机制套利。</p></el-tab-pane>
              <el-tab-pane label="案例三"><p>Uniswap频繁遭三明治攻击，攻击者插入交易操控价格获利。</p></el-tab-pane>
              <el-tab-pane label="案例四"><p>Squid Game代币方拉地毯套现后销毁流动性池，用户资产归零。</p></el-tab-pane>
              <el-tab-pane label="案例五"><p>Multichain权限委派被利用，攻击者转移资金，造成超1亿美元损失。</p></el-tab-pane>
            </el-tabs>
          </div>
        </div>
      </el-scrollbar>
    </el-main>

    <!-- 锚点导航 -->
    <el-aside>
      <nav class="anchor-container">
        <div class="anchor-title">内容</div>
        <el-anchor
            :container="containerRef"
            direction="vertical"
            type="default"
            :offset="30"
            style="background-color: var(--main-background-color)"
        >
          <el-anchor-link href="#智能合约中常见漏洞概述" title="智能合约中常见漏洞概述" />
          <el-anchor-link href="#经典案例介绍" title="经典案例介绍" />
        </el-anchor>
      </nav>
    </el-aside>
  </el-container>
</template>

<style scoped>
.whole-container {
  height: 100%;
}
.main-container {
  padding: 0 30px 0;
}
.anchor-container {
  position: sticky;
  top: calc(var(--header-height) + 32px);
  margin: 32px 0;
  width: 200px;
}
.anchor-title {
  font-size: 20px;
  font-weight: bold;
  margin: 0 0 14px 14px;
}
.header-1 {
  font-size: 24px;
  font-weight: bold;
  margin-top: 10px;
}
.header-2 {
  font-size: 20px;
  font-weight: bold;
  margin-top: 20px;
}
</style>

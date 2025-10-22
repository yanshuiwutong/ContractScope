<script setup lang="ts">
import router from '@/router'
import { Menu, Sunny, Moon } from '@element-plus/icons-vue'
import { useDark, useToggle } from '@vueuse/core'

const isDark = useDark()

const [menuCollapsed, toggleMenu] = useToggle()

function handleSelect(index: string) {
  router.push('/' + index)
}
</script>

<template>
  <el-container class="whole-container">
    <el-header class="navbar">
      <el-button text @click="toggleMenu()" style="padding: 0; width: 50px; height: 50px">
        <el-icon :size="30" style="color: white"><Menu /></el-icon>
      </el-button>
      <div class="title-text" @click="router.push('/')">
        支持DeFi跨合约场景的多样智能合约漏洞检测平台
      </div>
    </el-header>
    <el-container class="menu-content-container">
      <el-aside width="150px" :class="{ sidebar: true, collapsed: menuCollapsed }"
        ><el-menu class="nav-menu" @select="handleSelect">
          <el-menu-item index="basicKnowledge">
            <div class="menu-item">
              <el-icon><Reading /></el-icon>漏洞原理
            </div>
          </el-menu-item>
          <el-menu-item index="bugDetection">
            <div class="menu-item">
              <el-icon><Cpu /></el-icon>漏洞检测
            </div>
          </el-menu-item>
          <el-menu-item index="attackPresentation">
            <div class="menu-item">
              <el-icon><VideoPlay /></el-icon>攻击&防护演示
            </div>
          </el-menu-item>
          <el-menu-item index="userManual">
            <div class="menu-item">
              <el-icon><Document /></el-icon>使用指南
            </div>
          </el-menu-item>
        </el-menu></el-aside
      >
      <el-main :class="{ 'content-container': true, expanded: menuCollapsed }">
        <RouterView />
      </el-main>
    </el-container>
  </el-container>
</template>

<style scoped>
.whole-container {
  height: 100%;
}

.navbar {
  background-color: var(--nav-bar-background-color);
  color: white;
  border-bottom: 1px solid lightgray;
  display: flex;
  justify-content: space-between;
  align-items: center;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
  z-index: 1;
}

.navbar .el-button.is-text:not(.is-disabled):hover {
  background-color: var(--right-panel-background-color);
}

.menu-content-container {
  min-height: 0;
}

.content-container {
  padding: 0 0 0 20px;
  margin-left: 150px;
  transition: margin-left 0.3s;
  background-color: var(--main-background-color);
}

.content-container.expanded {
  margin-left: 0;
  transition: margin-left 0.3s;
}

.title-text {
  font-size: 20px;
  font-weight: bold;
  cursor: pointer;
  display: flex;
  justify-content: center;
  flex: 1;
}

.sidebar {
  position: fixed;
  left: 0;
  height: 100%;
  transition: left 0.3s;
}

.sidebar.collapsed {
  left: -150px;
  transition: left 0.3s;
}

.nav-menu {
  height: 100%;
  background-color: var(--left-panel-background-color);
}

.menu-item {
  display: flex;
  justify-content: center;
  align-items: center;
  width: 100%;
  font-size: 16px;
  color: white;
}

.el-menu-item:hover {
  background-color: var(--right-panel-background-color);
}
</style>

<script setup lang="ts">
import { logs } from '@/stateControl'
</script>

<template>
  <div class="panel-container">
    <div class="log-header">攻击防护日志</div>
    <el-scrollbar class="panel">
      <template v-for="log in logs">
        <br v-if="log === 'br'" />
        <div class="log-item" v-else>{{ log }}</div>
      </template>
    </el-scrollbar>
  </div>
</template>

<style scoped>
.panel-container {
  height: 100%;
  display: flex;
  flex-direction: column;
  background-color: #e5e9f3;
}

.log-header {
  font-size: 1.2rem;
  font-weight: bold;
  padding: 20px;
  border-bottom: 1px solid lightgray;
}

.panel {
  font:
    0.8rem Inconsolata,
    monospace;
  text-shadow: 0 0 2px #c8c8c8;
  word-break: break-all;
  padding: 0 20px;
  flex: 1;
  min-height: 0;
  overflow: auto;
}
</style>

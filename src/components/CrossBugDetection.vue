<script setup lang="ts">
import { rand } from '@vueuse/core'
import { ref } from 'vue'

type Result = {
  name: string
  FlashLoanAttack: string
  DeflationaryTokenAttack: string
  SandwichAttack: string
  CarpetPullingAttack: string
  RedelegationAttack: string
}

const results = ref<Result[]>([])
const uploadCount = ref(0)
function onUploadSuccess(response: any, file: any) {
  uploadCount.value+=1;
  // add a mock result
  if(uploadCount.value==1){
    results.value.push({
    name: file.name,
    FlashLoanAttack: '有',
    DeflationaryTokenAttack: '无',
    SandwichAttack: '无',
    CarpetPullingAttack: '无',
    RedelegationAttack: '无'
  })
  }
  else if(uploadCount.value==2)
  {
    results.value.push({
    name: file.name,//rand(0, 9999).toString()
    FlashLoanAttack: '无',
    DeflationaryTokenAttack: '有',
    SandwichAttack: '无',
    CarpetPullingAttack: '无',
    RedelegationAttack: '无'
  })
  }
  else if(uploadCount.value==3){
    results.value.push({
    name: file.name,
    FlashLoanAttack: '无',
    DeflationaryTokenAttack: '无',
    SandwichAttack: '有',
    CarpetPullingAttack: '无',
    RedelegationAttack: '无'
  })
  }
  else if(uploadCount.value==4){
    results.value.push({
    name: file.name,
    FlashLoanAttack: '无',
    DeflationaryTokenAttack: '无',
    SandwichAttack: '无',
    CarpetPullingAttack: '有',
    RedelegationAttack: '无'
  })
  }


  else {
    results.value.push({
    name: file.name,
    FlashLoanAttack: '无',
    DeflationaryTokenAttack: '无',
    SandwichAttack: '无',
    CarpetPullingAttack: '无',
    RedelegationAttack: '有'
  })
  }

}
</script>
<template>
  <div class="whole-container">
    <el-scrollbar>
      <div class="header-1">跨合约漏洞检测</div>
      <el-upload drag multiple :on-progress="onUploadSuccess">
        <el-icon class="el-icon--upload"><upload-filled /></el-icon>
        <div class="el-upload__text">点击或拖拽上传需要检测的文件</div>
      </el-upload>
      <div class="header-2">检测结果</div>
      <el-table :data="results" stripe>
        <el-table-column prop="name" label="文件名" />        <el-table-column prop="FlashLoanAttack" label="闪电贷攻击" />
        <el-table-column prop="DeflationaryTokenAttack" label="通缩代币攻击" />
        <el-table-column prop="SandwichAttack" label="三明治攻击" />
        <el-table-column prop="CarpetPullingAttack" label="拉地毯式攻击" />
        <el-table-column prop="RedelegationAttack" label="权限重新委派攻击" />
      </el-table>
    </el-scrollbar>
  </div>
</template>
CarpetPullingAttack
<style scoped>
.whole-container {
  padding: 0 30px 0;
  height: 100%;
}
</style>

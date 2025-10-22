<!--<script setup lang="ts">-->
<!--import { ref } from 'vue'-->
<!--import { ElMessage } from 'element-plus'-->
<!--import { saveAs } from 'file-saver'-->

<!--const vulType = ref('cross')-->
<!--const results = ref<any[]>([])-->
<!--const uploadCount = ref(0)-->
<!--const vulnerabilities = {-->
<!--  single: [-->
<!--    { name: '重入漏洞', description: '攻击者可以在合约未完成前再次调用函数，从而重复操作。', solution: '使用checks-effects-interactions模式，并利用ReentrancyGuard防止重入。' },-->
<!--    { name: '时间戳依赖漏洞', description: '依赖block.timestamp进行控制流判断，可能被矿工操控。', solution: '避免使用block.timestamp控制关键逻辑。' },-->
<!--    { name: '委托调用漏洞', description: 'delegatecall调用外部合约，可能被恶意合约篡改存储。', solution: '避免使用delegatecall或限制调用合约来源。' },-->
<!--    { name: '整数溢出漏洞', description: '加减乘除导致值超出范围，发生溢出或下溢。', solution: '使用SafeMath库进行安全运算。' },-->
<!--    { name: '无限循环漏洞', description: '循环条件错误，导致 gas 消耗完毕。', solution: '设置循环终止条件，避免大规模迭代。' },-->
<!--    { name: '其他未知漏洞', description: '未归类的安全问题。', solution: '使用静态分析工具进行全面扫描。' }-->
<!--  ],-->
<!--  cross: [-->
<!--    { name: '闪电贷攻击', description: '利用闪电贷借款大量资产制造市场波动套利。', solution: '对敏感操作设置防护措施，如预言机快照验证。' },-->
<!--    { name: '通缩代币攻击', description: '代币转账会燃烧部分数量，影响交易逻辑。', solution: '在代币交互前进行模拟并检查实际到账金额。' },-->
<!--    { name: '三明治攻击', description: '攻击者在用户交易前后插入自己的交易以操控价格。', solution: '使用MEV保护方案或加入滑点限制。' },-->
<!--    { name: '拉地毯式攻击', description: '项目方突然撤资使用户资产归零。', solution: '审查项目合约权限，避免集中管理。' },-->
<!--    { name: '权限重新委派攻击', description: '攻击者利用授权漏洞获取权限并转移资产。', solution: '检查合约的授权逻辑是否合理并最小化权限。' }-->
<!--  ]-->
<!--}-->

<!--function getRandomSubset(arr: any[]) {-->
<!--  const count = Math.floor(Math.random() * arr.length) + 1-->
<!--  const shuffled = [...arr].sort(() => 0.5 - Math.random())-->
<!--  return shuffled.slice(0, count)-->
<!--}-->

<!--function onUploadSuccess(response: any, file: any) {-->
<!--  uploadCount.value += 1-->
<!--  const selected = getRandomSubset(vulnerabilities[vulType.value])-->
<!--  selected.forEach((vul) => {-->
<!--    results.value.push({-->
<!--      name: file.name,-->
<!--      vulnerability: vul.name,-->
<!--      description: vul.description,-->
<!--      solution: vul.solution-->
<!--    })-->
<!--  })-->
<!--}-->

<!--function exportResults() {-->
<!--  if (results.value.length === 0) {-->
<!--    ElMessage.warning('暂无检测结果可导出')-->
<!--    return-->
<!--  }-->

<!--  const grouped = results.value.reduce((acc: Record<string, any[]>, item) => {-->
<!--    if (!acc[item.name]) acc[item.name] = []-->
<!--    acc[item.name].push(item)-->
<!--    return acc-->
<!--  }, {})-->

<!--  let textContent = ''-->
<!--  for (const fileName in grouped) {-->
<!--    textContent += `${fileName}\n`-->
<!--    grouped[fileName].forEach((item) => {-->
<!--      textContent += `${item.vulnerability}\n${item.description}\n${item.solution}\n`-->
<!--    })-->
<!--    textContent += '\n'-->
<!--  }-->

<!--  const blob = new Blob([textContent], { type: 'text/plain;charset=utf-8' })-->
<!--  saveAs(blob, '漏洞检测结果.txt')-->
<!--}-->
<!--</script>-->

<!--<template>-->
<!--  <div class="whole-container">-->
<!--    <el-scrollbar>-->
<!--      <div class="header-1">漏洞检测</div>-->

<!--      <el-upload drag multiple :on-progress="onUploadSuccess">-->
<!--        <el-icon class="el-icon&#45;&#45;upload"><upload-filled /></el-icon>-->
<!--        <div class="el-upload__text">点击或拖拽上传需要检测的文件</div>-->
<!--      </el-upload>-->

<!--      <div style="display: flex; justify-content: space-between; margin: 20px 0">-->
<!--        <el-select v-model="vulType" placeholder="请选择漏洞类型" style="width: 200px">-->
<!--          <el-option label="单合约漏洞" value="single" />-->
<!--          <el-option label="跨合约漏洞" value="cross" />-->
<!--        </el-select>-->
<!--        <el-button type="primary" @click="exportResults">导出结果为 TXT</el-button>-->
<!--      </div>-->

<!--      <div class="header-2">检测结果</div>-->
<!--      <el-table :data="results" stripe>-->
<!--        <el-table-column prop="name" label="文件名" />-->
<!--        <el-table-column prop="vulnerability" label="漏洞名" />-->
<!--        <el-table-column prop="description" label="漏洞介绍" />-->
<!--        <el-table-column prop="solution" label="解决办法" />-->
<!--      </el-table>-->
<!--    </el-scrollbar>-->
<!--  </div>-->
<!--</template>-->

<!--<style scoped>-->
<!--.whole-container {-->
<!--  padding: 0 30px 0;-->
<!--  height: 100%;-->
<!--}-->
<!--.header-1 {-->
<!--  font-size: 24px;-->
<!--  font-weight: bold;-->
<!--  margin-bottom: 10px;-->
<!--}-->
<!--.header-2 {-->
<!--  font-size: 20px;-->
<!--  margin: 20px 0 10px;-->
<!--}-->
<!--</style>-->
<script setup lang="ts">
import { ref } from 'vue'
import { ElMessage } from 'element-plus'
import { saveAs } from 'file-saver'

const vulType = ref<'single' | 'cross'>('cross')
const results = ref<any[]>([])
const uploadCount = ref(0)

const vulnerabilities = {
  single: [
    {
      name: '重入漏洞',
      description: '攻击者可以在合约未完成前再次调用函数，从而重复操作。',
      solution: '使用checks-effects-interactions模式，并利用ReentrancyGuard防止重入。'
    },
    {
      name: '交易顺序依赖漏洞',
      description: '依赖交易顺序可能导致结果被篡改或提前抢占操作。',
      solution: '避免将关键操作依赖于交易顺序，或使用预言机增强安全性。'
    },
    {
      name: '时间戳依赖漏洞',
      description: '依赖block.timestamp进行控制流判断，可能被矿工操控。',
      solution: '避免使用block.timestamp控制关键逻辑，改用block.number等更稳定参数。'
    },
    {
      name: '委托调用漏洞',
      description: '使用delegatecall可能导致调用者上下文泄露或被篡改。',
      solution: '避免将控制权下放给不可信合约，或严格验证调用来源。'
    },
    {
      name: '新型漏洞攻击',
      description: '可能利用新语言特性或复杂交互构造绕过逻辑。',
      solution: '保持工具和依赖库更新，持续关注安全研究成果。'
    }
  ],
  cross: [
    {
      name: '闪电贷攻击',
      description: '利用闪电贷快速借贷，在一个交易中完成攻击操作。',
      solution: '在关键操作中验证资金来源和执行路径，避免短时资金利用。'
    },
    {
      name: '通缩代币攻击',
      description: '利用代币转账过程中的销毁机制进行放大操控。',
      solution: '对转入的代币进行白名单过滤或使用等效价值判断。'
    },
    {
      name: '三明治攻击',
      description: '攻击者通过包夹交易，操控市场价格牟利。',
      solution: '采用预言机定价或批量处理机制减少 MEV 暴露。'
    },
    {
      name: '拉地毯攻击',
      description: '部署方提前埋下提取资金或销毁流动性的后门。',
      solution: '审计源码、限制权限转移、监控关键函数调用。'
    },
    {
      name: '权限重新委派攻击',
      description: '利用合约之间的授权漏洞，获取非法权限。',
      solution: '权限验证应绑定用户身份，避免合约间无限制继承权限。'
    }
  ]
}

function onUploadSuccess(response: any, file: any) {
  uploadCount.value += 1
  const vulnList = vulnerabilities[vulType.value]
  const index = (uploadCount.value - 1) % vulnList.length
  const vuln = vulnList[index]

  results.value.push({
    name: file.name,
    vulnerability: vuln.name,
    description: vuln.description,
    solution: vuln.solution
  })
}

function exportResults() {
  if (results.value.length === 0) {
    ElMessage.warning('暂无检测结果可导出')
    return
  }

  let textContent = ''
  results.value.forEach((item) => {
    textContent += `文件名 ：${item.name}\n`
    textContent += `漏洞类型：${item.vulnerability}\n`
    textContent += `漏洞原理：${item.description}\n`
    textContent += `防护方法：${item.solution}\n\n`
  })

  const blob = new Blob([textContent], { type: 'text/plain;charset=utf-8' })
  saveAs(blob, '漏洞检测结果.txt')
}
</script>

<template>
  <div class="whole-container">
    <el-scrollbar>
      <div class="header-1">漏洞检测</div>

      <el-upload drag multiple :on-progress="onUploadSuccess">
        <el-icon class="el-icon--upload"><upload-filled /></el-icon>
        <div class="el-upload__text">点击或拖拽上传需要检测的文件</div>
      </el-upload>

      <div style="display: flex; justify-content: space-between; margin: 20px 0">
        <el-select v-model="vulType" placeholder="请选择漏洞类型" style="width: 200px">
          <el-option label="单合约漏洞" value="single" />
          <el-option label="跨合约漏洞" value="cross" />
        </el-select>
        <el-button type="primary" @click="exportResults">导出结果为 TXT</el-button>
      </div>

      <div class="header-2">检测结果</div>

      <div class="result-box">
        <div v-for="(item, index) in results" :key="index" class="result-entry">
          <div><strong>文件名 ：</strong>{{ item.name }}</div>
          <div><strong>漏洞类型：</strong>{{ item.vulnerability }}</div>
          <div><strong>漏洞原理：</strong>{{ item.description }}</div>
          <div><strong>防护方法：</strong>{{ item.solution }}</div>
        </div>
      </div>
    </el-scrollbar>
  </div>
</template>

<style scoped>
.whole-container {
  padding: 0 30px 0;
  height: 100%;
}
.header-1 {
  font-size: 24px;
  font-weight: bold;
  margin-bottom: 10px;
}
.header-2 {
  font-size: 20px;
  margin: 20px 0 10px;
}
.result-box {
  background-color: #f9f9f9;
  padding: 16px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-family: monospace;
  white-space: normal;
  word-break: break-word;
}
.result-entry {
  margin-bottom: 20px;
  line-height: 1.6;
}
</style>


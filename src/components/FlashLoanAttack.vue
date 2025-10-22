<script setup lang="ts">
import { ref } from 'vue'
import { log } from '@/stateControl'

interface Transaction {
  hash: string
  sender: string
  receiver: string
  amount: number
  status: string
  aliceBalance: number
  bobBalance: number
}

const transactions = ref<Transaction[]>([])

const formRules = {
  attacker: [{ required: true, message: '请输入攻击者', trigger: 'blur' }],
  victim: [{ required: true, message: '请输入被攻击者', trigger: 'blur' }],
  amount: [{ required: true, message: '请输入金额', trigger: 'blur' }]
}

const attackFormRef = ref()
const defendFormRef = ref()

const attackData = ref({
  attacker: '',
  victim: '',
  amount: 1
})

const defendData = ref({
  attacker: '',
  victim: '',
  amount: 1
})

function addLog(type: string, from: string, to: string, amount: number, hash: string, timestamp: string) {
  log([
    'br',
    '函数: ' + type,
    '调用: contract success',
    '交易哈希: ' + hash,
    '平台: fisco_bcos',
    '操作系统: ubuntu',
    '命令: goduck ether contract invoke-key-path',
    '密钥路径: $HOME/goduck/scripts/doclOu1tart/account.key',
    '地址: http://123.157.213.104:9090',
    'abi路径: $HOME/goduck/scripts/example/transfer',
    '发送方: ' + from,
    '接收方: ' + to,
    '金额: ' + amount,
    '时间戳: ' + timestamp,
    'br'
  ])
}

function addTransaction(type: string, sender: string, receiver: string, amount: number, status: string, aliceBalance: number, bobBalance: number, delay = 0) {
  const hash = '0x' + Math.random().toString(16).slice(2, 18)
  const timestamp = new Date().toLocaleString()
  setTimeout(() => {
    transactions.value.push({ hash, sender, receiver, amount, status, aliceBalance, bobBalance })
  }, delay)
  addLog(type, sender, receiver, amount, hash, timestamp)
}

function attack() {
  attackFormRef.value.validate((valid: boolean) => {
    if (!valid) return
    addTransaction('flashloan_attack', attackData.value.attacker, attackData.value.victim, attackData.value.amount, '攻击交易执行', 1000, 10)
    addTransaction('flashloan_attack', attackData.value.attacker, attackData.value.victim, attackData.value.amount, '闪电贷获利，资金归还', 1200, 0, 4000)
  })
}

function defend() {
  defendFormRef.value.validate((valid: boolean) => {
    if (!valid) return
    addTransaction('flashloan_defend', defendData.value.attacker, defendData.value.victim, defendData.value.amount, '检测到风险行为', 0, 10)
    addTransaction('flashloan_defend', defendData.value.attacker, defendData.value.victim, defendData.value.amount, '拦截交易，防护成功', 0, 10, 4000)
  })
}
</script>

<template>
  <div class="header-2">基本原理</div>
  <p>通过闪电贷在单个区块内借出大额资金，并操控多个合约套利或实施攻击。</p>

  <el-form :rules="formRules" ref="attackFormRef" :model="attackData">
    <el-row :gutter="20">
      <el-col :span="8"><el-form-item label="攻击者" prop="attacker"><el-input v-model="attackData.attacker" /></el-form-item></el-col>
      <el-col :span="8"><el-form-item label="被攻击者" prop="victim"><el-input v-model="attackData.victim" /></el-form-item></el-col>
      <el-col :span="8"><el-form-item label="金额" prop="amount"><el-input-number v-model="attackData.amount" :min="1" /></el-form-item></el-col>
    </el-row>
    <el-form-item>
      <div style="text-align: right; width: 100%">
        <el-button type="primary" @click="attack">攻击演示</el-button>
      </div>
    </el-form-item>
  </el-form>

  <div class="header-2">防护原理</div>
  <p>通过检测异常的调用行为和资金流，阻止利用闪电贷的合约攻击。</p>

  <el-form :rules="formRules" ref="defendFormRef" :model="defendData">
    <el-row :gutter="20">
      <el-col :span="8"><el-form-item label="攻击者" prop="attacker"><el-input v-model="defendData.attacker" /></el-form-item></el-col>
      <el-col :span="8"><el-form-item label="被攻击者" prop="victim"><el-input v-model="defendData.victim" /></el-form-item></el-col>
      <el-col :span="8"><el-form-item label="金额" prop="amount"><el-input-number v-model="defendData.amount" :min="1" /></el-form-item></el-col>
    </el-row>
    <el-form-item>
      <div style="text-align: right; width: 100%">
        <el-button type="primary" @click="defend">防护演示</el-button>
      </div>
    </el-form-item>
  </el-form>

  <div class="header-2">交易列表</div>
  <el-table :data="transactions" stripe>
    <el-table-column prop="hash" label="交易哈希" />
    <el-table-column prop="sender" label="发送方" />
    <el-table-column prop="receiver" label="接收方" />
    <el-table-column prop="amount" label="金额" />
    <el-table-column prop="status" label="状态" />
    <el-table-column prop="aliceBalance" label="Alice余额" />
    <el-table-column prop="bobBalance" label="Bob余额" />
  </el-table>
</template>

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

const attackData = ref({ attacker: '', victim: '', amount: 1 })
const defendData = ref({ attacker: '', victim: '', amount: 1 })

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
    addTransaction('sandwich_attack', attackData.value.attacker, attackData.value.victim, attackData.value.amount, '插入前置交易，抬高价格', 100, 10)
    addTransaction('sandwich_attack', attackData.value.attacker, attackData.value.victim, attackData.value.amount, '插入后置交易，套利成功', 110, 8, 4000)
  })
}

function defend() {
  defendFormRef.value.validate((valid: boolean) => {
    if (!valid) return
    addTransaction('sandwich_attack_defend', defendData.value.attacker, defendData.value.victim, defendData.value.amount, '监测到可疑前置交易', 0, 10)
    addTransaction('sandwich_attack_defend', defendData.value.attacker, defendData.value.victim, defendData.value.amount, '防护成功，交易中止', 0, 10, 4000)
  })
}
</script>

<template>
  <div class="header-2">基本原理</div>
  <p>攻击者在用户交易前后插入交易，操控价格从中套利，形成“夹心交易”。</p>

  <el-form :rules="formRules" ref="attackFormRef" :model="attackData">
    <el-row :gutter="20">
      <el-col :span="8"><el-form-item label="攻击者" prop="attacker"><el-input v-model="attackData.attacker" /></el-form-item></el-col>
      <el-col :span="8"><el-form-item label="被攻击者" prop="victim"><el-input v-model="attackData.victim" /></el-form-item></el-col>
      <el-col :span="8"><el-form-item label="金额" prop="amount"><el-input-number v-model="attackData.amount" :min="1" /></el-form-item></el-col>
    </el-row>
    <el-form-item><div style="text-align: right; width: 100%"><el-button type="primary" @click="attack">攻击演示</el-button></div></el-form-item>
  </el-form>

  <div class="header-2">防护原理</div>
  <p>通过交易排序防护和滑点限制，防止套利交易对用户交易造成影响。</p>

  <el-form :rules="formRules" ref="defendFormRef" :model="defendData">
    <el-row :gutter="20">
      <el-col :span="8"><el-form-item label="攻击者" prop="attacker"><el-input v-model="defendData.attacker" /></el-form-item></el-col>
      <el-col :span="8"><el-form-item label="被攻击者" prop="victim"><el-input v-model="defendData.victim" /></el-form-item></el-col>
      <el-col :span="8"><el-form-item label="金额" prop="amount"><el-input-number v-model="defendData.amount" :min="1" /></el-form-item></el-col>
    </el-row>
    <el-form-item><div style="text-align: right; width: 100%"><el-button type="primary" @click="defend">防护演示</el-button></div></el-form-item>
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

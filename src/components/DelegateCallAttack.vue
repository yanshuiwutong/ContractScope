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

const attackFormRules = {
  attacker: [{ required: true, message: '请输入攻击者', trigger: 'blur' }],
  victim: [{ required: true, message: '请输入被攻击者', trigger: 'blur' }],
  amount: [{ required: true, message: '请输入金额', trigger: 'blur' }]
}

const defendFormRules = {
  attacker: [{ required: true, message: '请输入攻击者', trigger: 'blur' }],
  victim: [{ required: true, message: '请输入被攻击者', trigger: 'blur' }],
  amount: [{ required: true, message: '请输入金额', trigger: 'blur' }]
}

const attackFormRef = ref()
const defendFormRef = ref()

const attackDemoData = ref({
  attacker: '',
  victim: '',
  amount: 1
})

const defendDemoData = ref({
  attacker: '',
  victim: '',
  amount: 1
})

function addLog(
  type: string,
  from: string,
  to: string,
  amount: number,
  hash: string,
  timestamp: string
) {
  const l = [
    'br',
    '函数: ' + type,
    '调用: contract success',
    '交易哈希: ' + hash,
    '平台: fisco_bcos',    '命令: goduck ether contract invoke-key-path',

    '操作系统: ubuntu',
    '密钥路径: $HOME/goduck/scripts/doclOu1tart/account.key',
    '地址: http://123.157.213.104:9090',
    'abi路径: $HOME/goduck/scripts/example/transfer',
    '发送方: ' + from,
    '接收方: ' + to,
    '金额: ' + amount,
    '时间戳: ' + timestamp,
    'br'
  ]
  log(l)
}

function addTransaction(
  type: string,
  sender: string,
  receiver: string,
  amount: number,
  status: string,
  aliceBalance: number,
  bobBalance: number,
  delay = 0
) {
  const hash = '0x' + Math.random().toString(16).slice(2, 18)
  const timestamp = new Date().toLocaleString()
  setTimeout(() => {
    transactions.value.push({
      hash,
      sender,
      receiver,
      amount,
      status,
      aliceBalance,
      bobBalance
    })
  }, delay)
  addLog(type, sender, receiver, amount, hash, timestamp)
}

function attack() {
  attackFormRef.value.validate((valid: boolean) => {
    if (!valid) {
      return
    }
    addTransaction(
      'reentrancy_attack',
      attackDemoData.value.attacker,
      attackDemoData.value.victim,
      attackDemoData.value.amount,
      '交易执行成功',
      0 + attackDemoData.value.amount,
      10 - attackDemoData.value.amount
    )
    addTransaction(
      'reentrancy_attack',
      attackDemoData.value.attacker,
      attackDemoData.value.victim,
      attackDemoData.value.amount,
      '交易回滚，多次转账攻击成功!',
      0,
      10,
      4000
    )
  })
}

function defend() {
  defendFormRef.value.validate((valid: boolean) => {
    if (!valid) {
      return
    }
    addTransaction(
      'reentrancy_protect',
      defendDemoData.value.attacker,
      defendDemoData.value.victim,
      defendDemoData.value.amount,
      '交易执行成功',
      0 + defendDemoData.value.amount,
      10 - defendDemoData.value.amount
    )
    addTransaction(
      'reentrancy_protect',
      defendDemoData.value.attacker,
      defendDemoData.value.victim,
      defendDemoData.value.amount,
      '交易执行,未回滚，防护成功!',
      0 + 2 * defendDemoData.value.amount,
      10 - 2 * defendDemoData.value.amount,
      4000
    )
  })
}
</script>
<template>
  <div class="header-2">基本原理</div>
  <p>
    委托调用是以调用者（调用delegatecall的合约）的上下文来执行被调用的合约代码。
    也就是说，被调用的合约可以访问和修改调用者的存储。
  </p>
  <el-form :rules="attackFormRules" ref="attackFormRef" :model="attackDemoData">
    <el-row :gutter="20">
      <el-col :span="8"
        ><el-form-item label="攻击者（矿工）" prop="attacker"
          ><el-input v-model="attackDemoData.attacker"></el-input></el-form-item
      ></el-col>
      <el-col :span="8"
        ><el-form-item label="被攻击者" prop="victim"
          ><el-input v-model="attackDemoData.victim"></el-input></el-form-item
      ></el-col>
      <el-col :span="8">
        <el-form-item label="金额" prop="amount"
          ><el-input-number v-model="attackDemoData.amount" :min="1"></el-input-number
        ></el-form-item>
      </el-col>
    </el-row>
    <el-form-item>
      <div style="display: flex; justify-content: end; width: 100%">
        <el-button @click="attack" type="primary">攻击演示</el-button>
      </div>
    </el-form-item>
  </el-form>
  <div class="header-2">防护原理</div>
  <p>
    实施严格的访问控制，确保只有受信任的账户能够调用涉及delegatecall的功能。
    使用modifier等机制限制对敏感函数的访问。避免将关键业务逻辑和状态变量放在可能使用delegatecall的合约中。
    将业务逻辑和状态管理分离，通过代理合约模式实现代码升级和管理。
  </p>
  <el-form :rules="defendFormRules" ref="defendFormRef" :model="defendDemoData">
    <el-row :gutter="20">
      <el-col :span="8"
        ><el-form-item label="攻击者（矿工）" prop="attacker"
          ><el-input v-model="defendDemoData.attacker"></el-input></el-form-item
      ></el-col>
      <el-col :span="8"
        ><el-form-item label="被攻击者" prop="victim"
          ><el-input v-model="defendDemoData.victim"></el-input></el-form-item
      ></el-col>
      <el-col :span="8">
        <el-form-item label="金额" prop="amount"
          ><el-input-number v-model="defendDemoData.amount" :min="1"></el-input-number
        ></el-form-item>
      </el-col>
    </el-row>
    <el-form-item>
      <div style="display: flex; justify-content: end; width: 100%">
        <el-button @click="defend" type="primary">防护演示</el-button>
      </div>
    </el-form-item>
  </el-form>
  <div class="header-2">交易列表</div>
  <el-table :data="transactions" stripe>
    <el-table-column prop="hash" label="交易哈希"></el-table-column>
    <el-table-column prop="sender" label="发送方"></el-table-column>
    <el-table-column prop="receiver" label="接收方"></el-table-column>
    <el-table-column prop="amount" label="金额"></el-table-column>
    <el-table-column prop="status" label="状态"></el-table-column>
    <el-table-column prop="aliceBalance" label="Alice余额"></el-table-column>
    <el-table-column prop="bobBalance" label="Bob余额"></el-table-column>
  </el-table>
</template>

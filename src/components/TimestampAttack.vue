<script setup lang="ts">
import { ref } from 'vue'
import { log } from '@/stateControl'

interface Transaction {
  id: number
  hash: string
  node: string
  sender: string
  receiver: string
  amount: number
  status: string
  timestamp: string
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

const counter = ref(0)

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
  ]
  log(l)
}

function addTransaction(
  type: string,
  node: string,
  sender: string,
  receiver: string,
  amount: number,
  status: string,
  delay = 100
) {
  const hash = '0x' + Math.random().toString(16).slice(2, 18)
  const timestamp = new Date().toLocaleString()
  setTimeout(() => {
    transactions.value.push({
      id: counter.value++,
      hash,
      node,
      sender,
      receiver,
      amount,
      status,
      timestamp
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
      'timerelay_attack',
      'Node1',
      attackDemoData.value.attacker,
      attackDemoData.value.victim,
      100,
      '交易回退'
    )
    addTransaction(
      'timerelay_attack',
      'Node2(攻击节点)',
      attackDemoData.value.attacker,
      attackDemoData.value.victim,
      100,
      '交易执行，攻击成功!',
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
      'timerelay_protect',
      'Node1',
      defendDemoData.value.attacker,
      defendDemoData.value.victim,
      100,
      '交易回退'
    )
    addTransaction(
      'timerelay_protect',
      'Node2(攻击节点)',
      defendDemoData.value.attacker,
      defendDemoData.value.victim,
      100,
      '交易回退,防护成功!',
      4000
    )
  })
}
</script>
<template>
  <div class="header-2">基本原理</div>
  <p>攻击者利用区块链中的时间戳来实施攻击，从而影响转账交易判断的先决条件或其它相关操作。</p>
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
    时间戳依赖攻击的防护原理是在合约中检测是否判断语句的判断条件中是否有时间戳或者用时间戳作为判定或改变重要状态的决定性因素。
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
    <el-table-column prop="id" label="交易ID"></el-table-column>
    <el-table-column prop="hash" label="交易哈希"></el-table-column>
    <el-table-column prop="node" label="节点"></el-table-column>
    <el-table-column prop="sender" label="发送者"></el-table-column>
    <el-table-column prop="receiver" label="接收者"></el-table-column>
    <el-table-column prop="amount" label="金额"></el-table-column>
    <el-table-column prop="status" label="状态"></el-table-column>
  </el-table>
</template>

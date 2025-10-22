<script setup lang="ts">
import { ref } from 'vue'
import { log } from '@/stateControl'

interface Transaction {
  hash: string
  sender: string
  receiver: string
  fee: number
  order: number
  amount: number
  status: string
}

const transactions = ref<Transaction[]>([])

const attackFormRules = {
  sender: [{ required: true, message: '请输入发送方', trigger: 'blur' }],
  receiver: [{ required: true, message: '请输入接收方', trigger: 'blur' }],
  amount: [{ required: true, message: '请输入金额', trigger: 'blur' }],
  fee: [{ required: true, message: '请输入交易费', trigger: 'blur' }]
}

const defendFormRules = {
  sender: [{ required: true, message: '请输入发送方', trigger: 'blur' }],
  receiver: [{ required: true, message: '请输入接收方', trigger: 'blur' }],
  amount: [{ required: true, message: '请输入金额', trigger: 'blur' }],
  fee: [{ required: true, message: '请输入交易费', trigger: 'blur' }]
}

const attackFormRef = ref()
const defendFormRef = ref()

const attackDemoData = ref({
  sender: '',
  receiver: '',
  amount: 100,
  fee: 10
})

const defendDemoData = ref({
  sender: '',
  receiver: '',
  amount: 100,
  fee: 10
})

const counter = ref(0)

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
  sender: string,
  receiver: string,
  order: number,
  fee: number,
  amount: number,
  status: string,
  delay = 0
) {
  const hash = '0x' + Math.random().toString(16).slice(2, 18)
  const timestamp = new Date().toLocaleString()
  setTimeout(() => {
    transactions.value.push({
      hash,
      sender,
      receiver,
      order,
      fee,
      amount,
      status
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
      'transaction_order_attack',
      attackDemoData.value.sender,
      attackDemoData.value.receiver,
      counter.value++,
      attackDemoData.value.fee,
      attackDemoData.value.amount,
      '交易失败,矿工未打包'
    )
    addTransaction(
      'transaction_order_attack',
      attackDemoData.value.sender,
      attackDemoData.value.receiver,
      counter.value++,
      attackDemoData.value.fee + 1,
      attackDemoData.value.amount,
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
      'transaction_order_protect',
      defendDemoData.value.sender,
      defendDemoData.value.receiver,
      counter.value++,
      defendDemoData.value.fee,
      defendDemoData.value.amount,
      '交易成功'
    )
    addTransaction(
      'transaction_order_protect',
      defendDemoData.value.sender,
      defendDemoData.value.receiver,
      counter.value++,
      defendDemoData.value.fee + 1,
      defendDemoData.value.amount,
      '交易未打包,防护成功!',
      4000
    )
  })
}
</script>
<template>
  <div class="header-2">基本原理</div>
  <p>
    交易顺序依赖攻击利用了区块链的并发性和不可更改性，通过控制交易的执行顺序来获得不当利益或产生不正确的结果。
  </p>
  <el-form :rules="attackFormRules" ref="attackFormRef" :model="attackDemoData">
    <el-row :gutter="20">
      <el-col :span="6"
        ><el-form-item label="发送方" prop="sender"
          ><el-input v-model="attackDemoData.sender"></el-input></el-form-item
      ></el-col>
      <el-col :span="6"
        ><el-form-item label="接收方" prop="receiver"
          ><el-input v-model="attackDemoData.receiver"></el-input></el-form-item
      ></el-col>
      <el-col :span="6">
        <el-form-item label="金额" prop="amount"
          ><el-input-number v-model="attackDemoData.amount" :min="1"></el-input-number
        ></el-form-item>
      </el-col>
      <el-col :span="6">
        <el-form-item label="交易费" prop="fee"
          ><el-input-number v-model="attackDemoData.fee" :min="1"></el-input-number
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
    交易顺序依赖攻击的防护可以通过设计交易排序机制，使用交易优先级确保交易按照预期的顺序执行而非由矿工决定。
  </p>
  <el-form :rules="defendFormRules" ref="defendFormRef" :model="defendDemoData">
    <el-row :gutter="20">
      <el-col :span="6"
        ><el-form-item label="发送方" prop="sender"
          ><el-input v-model="defendDemoData.sender"></el-input></el-form-item
      ></el-col>
      <el-col :span="6"
        ><el-form-item label="接收方" prop="receiver"
          ><el-input v-model="defendDemoData.receiver"></el-input></el-form-item
      ></el-col>
      <el-col :span="6">
        <el-form-item label="金额" prop="amount"
          ><el-input-number v-model="defendDemoData.amount" :min="1"></el-input-number
        ></el-form-item>
      </el-col>
      <el-col :span="6">
        <el-form-item label="交易费" prop="fee"
          ><el-input-number v-model="defendDemoData.fee" :min="1"></el-input-number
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
    <el-table-column prop="fee" label="交易费"></el-table-column>
    <el-table-column prop="order" label="提交顺序"></el-table-column>
    <el-table-column prop="amount" label="金额"></el-table-column>
    <el-table-column prop="status" label="状态"></el-table-column>
  </el-table>
</template>

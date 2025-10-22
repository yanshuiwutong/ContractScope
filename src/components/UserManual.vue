<template>
  <el-container class="whole-container">
    <el-main class="main-container">
      <el-scrollbar>
        <div class="header-1">
          {{ contents.title }}
          <div class="header-2" v-for="h2 in contents.children" :key="h2.title" :id="h2.title">
            {{ h2.title }}
            <p>{{ h2.content }}</p>
            <div class="header-3" v-for="h3 in h2.children" :key="h3.title" :id="h3.title">
              {{ h3.title }}
              <p>{{ h3.content }}</p>
              <div class="header-4" v-for="h4 in h3.children" :key="h4.title" :id="h4.title">
                {{ h4.title }}
                <p>{{ h4.content }}</p>
              </div>
            </div>
          </div>
        </div>
        <!-- <img src="/attackPresentation.png" /> -->
        <!-- 添加下载链接 -->
        <div class="download-link">
          <!-- <p>生成合约模型源码下载链接：</p> -->
          <a :href="contractSourceUrl" download="contractSource.sol" class="download-button">点击下载合约源码</a>
        </div>
        <div class="contact">
          联系我们：2632815648@qq.com
        </div>
      </el-scrollbar>
    </el-main>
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
          <el-anchor-link
            v-for="h2 in contents.children"
            :key="h2.title"
            :href="'#' + h2.title"
            :title="h2.title"
          >
            <template #sub-link>
              <el-anchor-link
                v-for="h3 in h2.children"
                :key="h3.title"
                :href="'#' + h3.title"
                :title="h3.title"
              >
                <template #sub-link>
                  <el-anchor-link
                    v-for="h4 in h3.children"
                    :key="h4.title"
                    :href="'#' + h4.title"
                    :title="h4.title"
                  />
                </template>
              </el-anchor-link>
            </template>
          </el-anchor-link>
        </el-anchor>
      </nav>
    </el-aside>
  </el-container>
</template>

<script setup lang="ts">
import { h, onMounted, ref } from 'vue'

const containerRef = ref<HTMLElement | null>(null)

interface Content {
  title: string
  children: Array<{
    title: string
    content?: string
    children?: Array<{
      title: string
      content?: string
      children?: Array<{
        title: string
        content?: string
      }>
    }>
  }>
}

const contents: Content = {
  title: '使用指南',
  children: [
    {
      title: '平台优势',
      children: [
        {
          title: '平台特色',
          content:
            '本平台使用的智能合约框架是第一个基于生成和迁移学习的智能合约生成框架，具有出色的可扩展性和泛化性能，能够有效检测已知的脆弱合约和其他异常合约。该模型支持针对新漏洞类型的轻量级迁移学习，使其具有可扩展性和可推广性，可以帮助研究人员轻松获得新的漏洞合约生成模型，提高深度学习模型检测漏洞的能力。本平台提出了一种新的异常合约检测方法来检测未知漏洞。我们使用具有多个漏洞的合同的混合数据集来训练生成模型，并获得异常合同生成模型。合并潜在变量使生成VAE模型能够生成原始数据中不存在的新数据，并可以检测具有已知漏洞变体的模型未知的漏洞。'
        },
        {
          title: '现状',
          content:
            '智能合约中的安全漏洞可能会带来严重的经济后果。现有的智能合约漏洞检测方法主要依赖于专家定义的严格规则，使得目前的研究仅限于检测特定的已知漏洞，难以处理其他类型的异常合约。'
        },
        {
          title: '漏洞检测方法分类',
          children: [
            {
              title: '经典的智能合约漏洞检测方法',
              content:
                '经典的智能合约漏洞检测工具通过符号执行、模糊测试和形式验证等静态分析方法检测智能合约漏洞。符号执行方法可能很慢，因为它们需要检查所有程序路径，并且数据流分析的覆盖范围有限，这可能导致假阴性。这些经典的智能合约漏洞检测方法在很大程度上依赖于专家定义的规则，这些规则可能是错误的，很容易被狡猾的攻击者利用。此外，针对智能合约的攻击往往利用多个漏洞，这增加了难度。'
            },
            {
              title: '基于深度学习的智能合约漏洞检测方法',
              content:
                '基于深度学习的智能合约漏洞检测方法的研究主要从两个角度展开，即基于NLP的方法和基于图结构的方法。'
            }
          ]
        },
        {
          title:'生成合约模型源码下载'
        }
      ]
    }
  ]
}



const contractSourceUrl = 'http://example.com/contractSource.sol' // 假设你的合约源码是一个URL

onMounted(() => {
  const el = document.querySelector('.el-scrollbar__wrap.el-scrollbar__wrap--hidden-default')
  if (el) {
    containerRef.value = el as HTMLElement
  }
})
</script>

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

.download-link {
  margin-top: 40px; /* 两行间隙 */
  font-size: 16px;
  text-align: center; /* 居中对齐 */
}

.download-button {
  display: inline-block;
  margin-top: 10px; /* 控制链接与文本之间的间距 */
  padding: 10px 20px;
  background-color: #409eff; /* 按钮背景颜色 */
  color: white; /* 按钮文字颜色 */
  text-decoration: none;
  border-radius: 5px; /* 圆角 */
  transition: background-color 0.3s ease;
}

.download-button:hover {
  background-color: #66b1ff; /* 按钮悬停背景颜色 */
}
.contact{
  font-size: 1.5rem;
  font-weight: bold;
}
</style>

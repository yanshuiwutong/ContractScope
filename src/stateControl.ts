import { ref } from 'vue'

export const logs = ref<string[]>([])

export const queuedLogs = ref<string[]>([])

function scrollToBottom() {
  const els = document.getElementsByClassName('log-item')
  els[els.length - 1]?.scrollIntoView()
}

export function log(newLogs: string[]) {
  const shouldPop = queuedLogs.value.length === 0
  queuedLogs.value = queuedLogs.value.concat(newLogs)
  if (shouldPop) {
    let i = 0
    const interval = setInterval(() => {
      if (i < queuedLogs.value.length) {
        logs.value.push(queuedLogs.value[i])
        scrollToBottom()
        i++
      } else {
        clearInterval(interval)
        queuedLogs.value = []
      }
    }, 50)
  }
}

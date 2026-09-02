<template>
  <dialog
    ref="dialog"
    class="m-auto w-[min(520px,calc(100%-32px))] rounded-2xl border border-border bg-surface p-0 text-primary backdrop:bg-black/60"
    aria-labelledby="issue-example-title"
    @close="emit('close')"
  >
    <div v-if="props.issue" class="p-6">
      <div class="flex items-start justify-between gap-4">
        <h2 id="issue-example-title" class="text-xl font-bold">{{ props.issue.title }}</h2>
        <button class="text-2xl leading-none" type="button" aria-label="關閉" @click="close">×</button>
      </div>

      <div v-if="props.issue.examples[0]" class="mt-5 space-y-4 text-sm">
        <div>
          <p class="font-bold text-secondary">修改前</p>
          <p class="mt-1">{{ props.issue.examples[0].original }}</p>
        </div>
        <div>
          <p class="font-bold text-gold-text">修改後</p>
          <p class="mt-1">{{ props.issue.examples[0].improved }}</p>
        </div>
      </div>
      <p v-else class="mt-5 text-sm text-secondary">目前沒有修改範例。</p>
    </div>
  </dialog>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import type { Issue } from '@/type/resumeAnalysis'

interface Props {
  issue: Issue | null
}

const props = defineProps<Props>()
const emit = defineEmits<{ close: [] }>()
const dialog = ref<HTMLDialogElement | null>(null)

function showModal() {
  if (!dialog.value?.open) dialog.value?.showModal()
}

function close() {
  dialog.value?.close()
}

defineExpose({ showModal, close })
</script>

<template>
  <div class="analysis-page min-h-dvh bg-(image:--gradient-background) text-primary">
    <header class="flex h-[62px] items-center justify-between bg-surface px-3.5 md:h-[68px] md:px-5 lg:h-[72px] lg:px-7">
      <RouterLink class="text-xl font-bold tracking-tight" to="/">
        <span class="md:hidden lg:inline">履歷光 ResumeRay</span>
        <span class="hidden md:inline lg:hidden">履歷光</span>
      </RouterLink>

      <!-- <nav class="hidden items-center gap-7 text-sm font-medium text-secondary md:flex">
        <a href="#upload">履歷編輯器</a>
        <a href="#report">履歷建議</a>
      </nav> -->

      <!-- <BaseButton
        class="hidden md:inline-flex"
        label="建立新履歷"
        size="small"
        @click="resetAnalysis"
      /> -->

      <div class="flex items-center gap-3 md:hidden">
        <button class="text-[26px] leading-none" type="button" aria-label="返回" @click="goBack">‹</button>
        <span class="text-lg font-bold">AI 履歷建議</span>
      </div>
    </header>

    <main class="mx-auto max-w-[1440px] px-3 pb-4 pt-4 md:px-8 md:pb-8 md:pt-8 lg:px-16 lg:pb-[114px] lg:pt-10">
      <div class="mb-8 hidden md:block lg:mb-9">
        <h1 class="text-[28px] leading-[1.45] font-bold text-on-dark lg:text-[34px]">AI 履歷建議</h1>
        <p class="mt-1 text-sm text-on-dark-secondary lg:text-[15px]">
          上傳現有 PDF 履歷，從招聘視角快速找出可改善之處。
        </p>
      </div>

      <div class="grid items-start gap-4 md:gap-7 lg:grid-cols-[414px_minmax(0,1fr)]">
        <section id="upload" class="h-[324px] overflow-hidden rounded-[20px] bg-surface p-[18px] md:h-auto md:overflow-visible md:rounded-[22px] md:p-6 lg:min-h-[690px]">
          <p class="hidden text-xs font-medium text-gold-text md:block">AI 履歷健檢</p>
          <h2 class="text-[22px] leading-[1.45] font-bold md:mt-2 md:text-[25px] lg:text-[30px]">
            <span class="md:hidden">上傳 PDF 履歷</span>
            <span class="hidden md:inline">上傳履歷，<br>獲得可執行的改善建議</span>
          </h2>
          <p class="text-xs leading-[1.45] text-secondary md:mt-4 md:text-[13px]">
            <span class="md:hidden">AI 會檢查內容、可讀性與 ATS 關鍵字</span>
            <span class="hidden md:inline">支援 PDF，AI 會檢查內容完整度、可讀性與 ATS 關鍵字。</span>
          </p>

          <input ref="fileInput" class="sr-only" type="file" accept="application/pdf,.pdf" @change="onFileChange">
          <button
            class="mt-[18px] flex h-[132px] w-full cursor-pointer flex-col items-center justify-center rounded-2xl border border-dashed border-gold-accent bg-surface-white text-center transition hover:bg-surface-highlight/40 md:mt-9 md:h-[150px] lg:h-[180px]"
            type="button"
            @click="fileInput?.click()"
            @dragover.prevent
            @drop.prevent="onDrop"
          >
            <BaseBadges class="mobile-pdf-badge" label="PDF" shape="square" />
            <strong class="mt-3 text-xs font-medium md:text-[13px]">
              {{ selectedFile ? selectedFile.name : filePrompt }}
            </strong>
            <span class="mt-1 text-[11px] text-secondary">最大 10 MB · 僅用於本次分析</span>
          </button>

          <label class="mt-4 hidden text-xs font-medium md:block" for="target-position">目標職缺（選填）</label>
          <input
            id="target-position"
            v-model.trim="targetPosition"
            class="mt-3.5 h-[46px] w-full rounded-xl border border-border bg-surface-white px-3.5 text-xs outline-none transition placeholder:text-secondary focus:border-gold-accent md:mt-2 md:h-[50px]"
            :placeholder="targetPlaceholder"
          >

          <BaseButton
            class="mt-1.5 md:mt-5"
            :disabled="isLoading || !selectedFile"
            full-width
            :label="isLoading ? '分析中…' : '開始 AI 分析'"
            size="small"
            @click="submitAnalysis"
          />
          <p v-if="errorMessage" class="mt-3 text-center text-xs text-red-700" role="alert">{{ errorMessage }}</p>
          <p class="mt-3 text-center text-[11px] text-secondary">🔒 檔案不會公開，完成後可立即刪除</p>
        </section>

        <section id="report" class="h-[410px] min-w-0 overflow-hidden rounded-[20px] bg-surface p-[18px] md:h-auto md:overflow-visible md:rounded-[22px] md:p-[22px] lg:min-h-[690px]">
          <!-- <p class="text-[11px] font-medium text-success-text">
            ✓ {{ analysis ? '分析完成' : '最近分析' }} · {{ result.filename }}
          </p> -->

          <h2 class="mt-3 hidden text-2xl leading-[1.45] font-bold md:block">
            {{ result.overview.title }}
          </h2>

          <div class="mt-4 grid gap-[18px] md:mt-7 md:grid-cols-[220px_minmax(0,1fr)]">
            <article class="score-card text-primary md:h-[174px] md:rounded-[20px] md:bg-primary md:px-[22px] md:py-[18px] md:text-white">
              <p class="text-xs font-medium">履歷競爭力</p>
              <div class="mt-2 flex items-end gap-2 md:mt-1">
                <strong class="text-[38px] leading-none md:text-[44px]">{{ result.score }}</strong>
                <span class="mb-1 text-xs md:text-[13px]">/ 100</span>
              </div>
              <div class="mt-4 h-2 overflow-hidden rounded bg-border md:mt-5 md:bg-progress-track">
                <div class="h-full rounded bg-gold-accent" :style="{ width: `${boundedScore}%` }" />
              </div>
              <p class="mt-3 hidden text-[11px] text-on-score md:block">{{ scoreSummary }}</p>
            </article>

            <article v-if="topIssue" class="hidden rounded-[18px] bg-surface-highlight p-[18px] md:block md:h-[174px]">
              <p class="text-[11px] font-bold text-gold-text">最值得先改</p>
              <h3 class="mt-3 text-lg font-bold">{{ topIssue.title }}</h3>
              <p class="mt-2 line-clamp-2 text-xs leading-[1.45] text-secondary">{{ topIssue.description }}</p>
              <!-- <BaseButton class="mt-4" label="AI 幫我改寫" size="small" /> -->
            </article>
          </div>

          <h3 class="mt-7 text-[15px] font-bold md:mt-5 md:text-base">
            優先改善 {{ priorityIssues.length }} 項
          </h3>

          <div class="mt-3 grid gap-3 md:grid-cols-3">
            <BaseCard
              v-for="(issue, index) in priorityIssues"
              :key="issue.id"
              :class="['suggestion-card min-h-[154px] md:min-h-[190px]', { 'hidden md:flex': index > 0 }]"
              action-label="查看修改範例"
              :badge-label="scoreTitle(issue.score_id)"
              :badge-variant="badgeVariant(index)"
              :description="issue.suggestion"
              :title="issue.title"
              @action="selectExample(issue)"
            />
          </div>

          <!-- <form class="mt-3 flex h-11 overflow-hidden rounded-xl bg-primary md:mt-[68px] md:h-12 md:border md:border-border md:bg-surface-white md:rounded-[14px]" @submit.prevent="askAi">
            <input v-model.trim="question" class="min-w-0 flex-1 bg-transparent px-3.5 text-[11px] text-white outline-none placeholder:text-white md:text-xs md:text-primary md:placeholder:text-secondary" placeholder="詢問 AI 關於這份履歷…">
            <button class="w-12 shrink-0 text-base font-bold text-gold-mobile md:w-[82px] md:bg-(image:--gradient-gold) md:text-[13px] md:font-medium md:text-primary" type="submit" aria-label="送出問題">
              <span class="md:hidden">↑</span><span class="hidden md:inline">送出</span>
            </button>
          </form> -->
        </section>
      </div>
    </main>

    <dialog ref="exampleDialog" class="m-auto w-[min(520px,calc(100%-32px))] rounded-2xl border border-border bg-surface p-0 text-primary backdrop:bg-black/60">
      <div v-if="activeIssue" class="p-6">
        <div class="flex items-start justify-between gap-4">
          <h2 class="text-xl font-bold">{{ activeIssue.title }}</h2>
          <button class="text-2xl leading-none" type="button" aria-label="關閉" @click="exampleDialog?.close()">×</button>
        </div>
        <div v-if="activeIssue.examples[0]" class="mt-5 space-y-4 text-sm">
          <div><p class="font-bold text-secondary">修改前</p><p class="mt-1">{{ activeIssue.examples[0].original }}</p></div>
          <div><p class="font-bold text-gold-text">修改後</p><p class="mt-1">{{ activeIssue.examples[0].improved }}</p></div>
        </div>
        <p v-else class="mt-5 text-sm text-secondary">目前沒有修改範例。</p>
      </div>
    </dialog>
  </div>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRouter } from 'vue-router'
import BaseBadges from '@/components/Badges/BaseBadges.vue'
import BaseButton from '@/components/Button/BaseButton.vue'
import BaseCard from '@/components/Cards/BaseCard.vue'
import { postAnalyzeResumeFile } from '@/api/resumeAnalysisAPI'
import type { BadgeVariant } from '@/type/componentVariants'
import type { Issue, ResumeAnalysisResponse } from '@/type/resumeAnalysis'

const DEMO_RESULT: ResumeAnalysisResponse = {
  filename: 'lin-resume.pdf',
  target_position: 'Senior Product Designer',
  score: 82,
  overview: {
    title: '你的履歷已經很有基礎，優先改善 3 個地方會更有競爭力。',
    content: '履歷架構完整，可再強化成果、關鍵字與摘要。',
  },
  scores: [
    { id: 1, title: '內容', score: 86 },
    { id: 2, title: '可讀性', score: 90 },
    { id: 3, title: 'ATS', score: 71 },
  ],
  issues: [
    { id: 1, score_id: 1, title: '補上量化成果', severity: 'high', count: 3, description: '3 段經歷只描述工作內容，加入比例、金額或時間，可讓影響力更清楚。', suggestion: '把「提升效率」改成「縮短流程 25%」。', examples: [{ original: '負責改善團隊工作流程。', improved: '重新設計協作流程，將交付時間縮短 25%。' }] },
    { id: 2, score_id: 3, title: '增加職缺關鍵字', severity: 'medium', count: 2, description: '目前與產品設計職缺匹配度仍可提升。', suggestion: '補上研究、設計系統與跨部門協作。', examples: [{ original: '與團隊合作完成產品。', improved: '主導使用者研究並跨部門建立設計系統。' }] },
    { id: 3, score_id: 2, title: '精簡個人摘要', severity: 'low', count: 1, description: '摘要可以更快傳達你的定位。', suggestion: '保留目標職稱、年資與代表能力。', examples: [{ original: '我是一位喜歡設計與解決問題的人。', improved: '具 5 年經驗的產品設計師，專長為設計系統與使用者研究。' }] },
  ],
}

const router = useRouter()
const fileInput = ref<HTMLInputElement | null>(null)
const exampleDialog = ref<HTMLDialogElement | null>(null)
const selectedFile = ref<File | null>(null)
const targetPosition = ref('')
const analysis = ref<ResumeAnalysisResponse | null>(null)
const isLoading = ref(false)
const errorMessage = ref('')
const question = ref('')
const activeIssue = ref<Issue | null>(null)

const result = computed(() => analysis.value ?? DEMO_RESULT)
const boundedScore = computed(() => Math.min(100, Math.max(0, result.value.score)))
const priorityIssues = computed(() => result.value.issues.slice(0, 3))
const topIssue = computed(() => priorityIssues.value[0])
const scoreSummary = computed(() => result.value.scores.map((score) => `${score.title} ${score.score}`).join('   '))
const filePrompt = computed(() => window.matchMedia('(max-width: 767px)').matches ? '點擊選擇 PDF 檔案' : '拖曳 PDF 到這裡，或點擊選擇檔案')
const targetPlaceholder = computed(() => window.matchMedia('(max-width: 767px)').matches ? '目標職缺（選填）' : '例如：Senior Product Designer')

function badgeVariant(index: number): BadgeVariant {
  return (['gold', 'amber', 'green'] as const)[index] ?? 'gold'
}

function scoreTitle(scoreId: number) {
  return result.value.scores.find((score) => score.id === scoreId)?.title ?? '建議'
}

function setFile(file?: File) {
  errorMessage.value = ''
  if (!file) return
  if (file.type !== 'application/pdf' && !file.name.toLowerCase().endsWith('.pdf')) {
    errorMessage.value = '請選擇 PDF 檔案。'
    return
  }
  if (file.size > 10 * 1024 * 1024) {
    errorMessage.value = '檔案大小不可超過 10 MB。'
    return
  }
  selectedFile.value = file
}

function onFileChange(event: Event) {
  setFile((event.target as HTMLInputElement).files?.[0])
}

function onDrop(event: DragEvent) {
  setFile(event.dataTransfer?.files[0])
}

async function submitAnalysis() {
  if (!selectedFile.value || isLoading.value) return
  isLoading.value = true
  errorMessage.value = ''

  try {
    analysis.value = await postAnalyzeResumeFile(selectedFile.value, targetPosition.value)
    requestAnimationFrame(() => document.querySelector('#report')?.scrollIntoView({ behavior: 'smooth' }))
  } catch (error) {
    errorMessage.value = error instanceof Error ? error.message : '分析失敗，請稍後再試。'
  } finally {
    isLoading.value = false
  }
}

function selectExample(issue: Issue) {
  activeIssue.value = issue
  exampleDialog.value?.showModal()
}

function askAi() {
  if (!question.value) return
  question.value = ''
}

function resetAnalysis() {
  analysis.value = null
  selectedFile.value = null
  targetPosition.value = ''
  errorMessage.value = ''
  fileInput.value && (fileInput.value.value = '')
  document.querySelector('#upload')?.scrollIntoView({ behavior: 'smooth' })
}

function goBack() {
  if (window.history.length > 1) router.back()
  else router.push('/')
}
</script>

<style scoped>
.analysis-page {
  font-family: "Noto Sans TC", "PingFang TC", "Microsoft JhengHei", sans-serif;
}

.suggestion-card :deep(h3) {
  font-size: 15px;
}

.suggestion-card :deep(.text-sm) {
  font-size: 12px;
}

@media (max-width: 767px) {
  .mobile-pdf-badge {
    width: 56px !important;
    height: 50px !important;
    border-radius: 14px !important;
  }

  .analysis-page > header > a,
  .analysis-page > header > button {
    display: none;
  }

  .suggestion-card :deep(button) {
    margin-top: 10px;
  }
}
</style>

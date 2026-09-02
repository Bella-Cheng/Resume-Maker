<template>
  <Teleport to="body">
    <div
      class="fixed inset-0 z-50 flex items-center justify-center bg-black/45 px-4 backdrop-blur-[2px]"
      role="status"
      aria-live="polite"
      aria-label="AI 分析中"
    >
      <div class="flex min-w-44 flex-col items-center rounded-2xl bg-surface-white px-8 py-7 shadow-xl">
        <p class="text-base font-bold text-primary">AI 分析中</p>
        <span class="loading-spinner mt-5" aria-hidden="true" />
      </div>
    </div>
  </Teleport>
</template>

<style scoped>
.loading-spinner {
  width: 48px;
  height: 48px;
  border-radius: 9999px;
  background-image: var(--gradient-gold);
  animation: loading-spin 0.85s linear infinite;
  -webkit-mask:
    radial-gradient(farthest-side, transparent calc(100% - 5px), #000 0),
    conic-gradient(transparent 0 55deg, #000 55deg 360deg);
  -webkit-mask-composite: source-in;
  mask:
    radial-gradient(farthest-side, transparent calc(100% - 5px), #000 0),
    conic-gradient(transparent 0 55deg, #000 55deg 360deg);
  mask-composite: intersect;
}

@keyframes loading-spin {
  to {
    transform: rotate(360deg);
  }
}

@media (prefers-reduced-motion: reduce) {
  .loading-spinner {
    animation-duration: 1.8s;
  }
}
</style>

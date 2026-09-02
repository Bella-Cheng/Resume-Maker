<template>
  <article
    :class="[baseClasses, surfaceClasses[props.surface]]"
  >
    <span class="mb-2 text-xs font-bold text-gold-text">
      <slot name="cardHeaderTitle" />
    </span>
    <BaseBadges
      v-if="props.badgeLabel"
      :label="props.badgeLabel"
      :variant="props.badgeVariant"
      class="mb-3 self-start"
    />

    <h3 class="text-lg leading-normal font-bold text-primary">
      <slot name="title">{{ props.title }}</slot>
    </h3>

    <div class="my-2 text-sm leading-normal font-normal text-secondary">
      <slot>{{ props.description }}</slot>
    </div>
    <BaseButton
      v-if="props.actionLabel"
      class="mt-auto self-start"
      :label="props.actionLabel"
      :variant="props.buttonVariant"
      @click="emit('action')"
    />
  </article>
</template>

<script setup lang="ts">
import BaseBadges from '@/components/Badges/BaseBadges.vue'
import BaseButton from '@/components/Button/BaseButton.vue'
import type { BadgeVariant, ButtonVariant } from '@/type/componentVariants'

type CardSurface = 'white' | 'highlight'

interface Props {
  title: string
  description?: string
  badgeLabel?: string
  actionLabel?: string
  surface?: CardSurface
  badgeVariant?: BadgeVariant
  buttonVariant?: ButtonVariant
}

const emit = defineEmits<{ action: [] }>()

const props = withDefaults(defineProps<Props>(), {
  title: '',
  description: '',
  badgeLabel: '',
  actionLabel: '',
  surface: 'white',
  badgeVariant: 'gold',
  buttonVariant: 'outline',
})

const baseClasses = [
  'flex min-h-[88px] flex-col rounded-3xl border border-border p-4',
]

const surfaceClasses: Record<CardSurface, string> = {
  white: 'bg-surface-white',
  highlight: 'bg-surface-highlight',
}
</script>

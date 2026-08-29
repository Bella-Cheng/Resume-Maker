<template>
  <span
    :class="[baseClasses, shapeClasses[props.shape], variantClasses[props.variant]]"
  >
    <slot>{{ props.label }}</slot>
  </span>
</template>

<script setup lang="ts">
import type { BadgeVariant, BadgeShape } from '@/type/componentVariants'

interface Props {
  label: string
  variant?: BadgeVariant
  shape?: BadgeShape
}

const props = withDefaults(defineProps<Props>(), {
  label: '',
  /** 樣式 */
  variant: 'gold',
  /** 形狀 */
  shape: 'pill',
})

const baseClasses = [
  'inline-flex shrink-0 cursor-default items-center justify-center overflow-hidden',
  'text-center font-bold',
]

const shapeClasses: Record<BadgeShape, string[]> = {
  pill: [
    'h-[26px] min-w-18 rounded-[13px] px-3',
    'text-[10px] leading-[1.45]',
  ],
  square: [
    'size-15 rounded-2xl p-0',
    'text-[13px] leading-[1.45]',
  ],
}

const variantClasses: Record<BadgeVariant, string[]> = {
  gold: ['bg-surface-highlight', 'text-gold-text'],
  amber: ['bg-ats-background', 'text-ats-text'],
  green: ['bg-success-background', 'text-success-text'],
}
</script>

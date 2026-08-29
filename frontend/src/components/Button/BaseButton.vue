<template>
  <button
    :type="props.type"
    :disabled="props.disabled"
    :class="[baseClasses, variantClasses[props.variant], { 'w-full': props.fullWidth }]"
  >
    <span
      v-if="$slots.icon"
      class="shrink-0"
      aria-hidden="true"
    >
      <slot name="icon" />
    </span>

    <span>{{ props.label }}</span>
  </button>
</template>

<script setup lang="ts">
import type { ButtonVariant } from '@/type/componentVariants'

interface Props {
  variant?: ButtonVariant
  label: string
  type?: 'button' | 'submit' | 'reset'
  disabled?: boolean
  fullWidth?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  variant: 'primary',
  type: 'button',
  disabled: false,
  fullWidth: false,
})

const baseClasses = [
  'inline-flex items-center justify-center gap-2',
  'cursor-pointer',
  'min-h-12 rounded-[14px] border px-6 py-3',
  'text-[15px] leading-[1.5] font-medium text-primary',
  'transition duration-200',
  'focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-gold-text',
  'disabled:cursor-not-allowed disabled:opacity-50',
]

const variantClasses: Record<ButtonVariant, string[]> = {
  primary: [
    'border-transparent',
    'bg-(image:--gradient-gold)',
    'shadow-gold',
    'hover:brightness-105',
  ],
  outline: [
    'border-border',
    'bg-surface-white',
    'hover:bg-surface-highlight',
  ],
}
</script>

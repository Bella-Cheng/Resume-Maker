<template>
  <button
    :type="props.type"
    :disabled="props.disabled"
    :class="[baseClasses, variantClasses[props.variant]]"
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
type ButtonVariant = 'primary' | 'outline'

interface Props {
  variant?: ButtonVariant
  label: string
  type?: 'button' | 'submit' | 'reset'
  disabled?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  variant: 'primary',
  type: 'button',
  disabled: false,
})

const baseClasses = [
  'inline-flex items-center justify-center gap-2',
  'cursor-pointer',
  'rounded-xl border px-6 py-3',
  'font-medium text-text-primary',
  'transition duration-200',
  'focus-visible:outline-2 focus-visible:outline-offset-2',
  'disabled:cursor-not-allowed disabled:opacity-50',
]

const variantClasses: Record<ButtonVariant, string[]> = {
  primary: [
    'border-transparent',
    'bg-(image:--gradient-gold)',
    'shadow-button',
    'hover:brightness-105',
  ],
  outline: [
    'border-border',
    'bg-surface-white',
    'hover:bg-surface-highlight',
  ],
}
</script>

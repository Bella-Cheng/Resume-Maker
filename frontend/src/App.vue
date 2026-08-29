<template>
  <h1 class="text-3xl font-bold underline">
    Hello world!
  </h1>
  <BaseButton label="我再看看"/>
  <BaseBadges label="PDF"/>
  <BaseCard title="卡片標題" description="卡片描述" />
</template>

<script setup lang="ts">
import BaseButton from '@/components/Button/BaseButton.vue'
import BaseBadges from '@/components/Badges/BaseBadges.vue'
import BaseCard from '@/components/Cards/BaseCard.vue'
</script>

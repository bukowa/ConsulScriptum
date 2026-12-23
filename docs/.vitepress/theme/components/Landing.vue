<script setup lang="ts">
import { VPHomeHero, VPHomeFeatures } from 'vitepress/theme'
import HeroDemo from './HeroDemo.vue'
</script>

<template>
  <div class="cs-landing">
    <VPHomeHero>
      <template #home-hero-image><HeroDemo /></template>
    </VPHomeHero>
    <VPHomeFeatures />
    <Content />
  </div>
</template>

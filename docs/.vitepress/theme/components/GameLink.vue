<script setup lang="ts">
import { inject, computed } from 'vue'
import { withBase } from 'vitepress'

const props = withDefaults(defineProps<{
  hash?: string
  type?: 'api' | 'events'
}>(), {
  type: 'api'
})

const injectionKey = 'vitepress:tabSharedState'
const sharedState = inject(injectionKey) as any

const game = computed(() => {
  return sharedState?.content?.game || 'Attila'
})

const PAGES = {
  'Attila': { api: 'attila-campaign-api', events: 'attila-events' },
  'Rome II': { api: 'rome2-campaign-api', events: 'rome2-events' },
  'ToB': { api: 'tob-campaign-api', events: 'tob-events' }
}

const href = computed(() => {
  const pages = PAGES[game.value] ?? PAGES['Attila']
  const hashPart = props.hash ? `#${props.hash}` : ''
  return withBase(`/reference/${pages[props.type]}${hashPart}`)
})
</script>

<template>
  <a :href="href"><slot /></a>
</template>

---
title: "Attila Lua API and Events"
description: "Lua scripting reference for Total War: Attila mods: the campaign API, the battle API and the events."
---

<script setup>
import { onMounted } from 'vue'
import { useRouter } from 'vitepress'

const router = useRouter()
onMounted(() => {
  const id = window.location.hash.slice(1)
  if (id && !document.getElementById(id)) {
    router.go(`/reference/attila-${/^(empire-)?battle-/.test(id) ? 'battle' : 'campaign'}-api#${id}`)
  }
})
</script>

# Attila API Reference

- [Campaign API](./attila-campaign-api): factions, characters, armies, regions and the `GAME` interface that changes them.
- [Battle API](./attila-battle-api): units, orders, camera, timers and everything else on the battlefield.
- [Events](./attila-events): what the game reports to your script, and when.

New to this? Start with the [Scripting Manual](../guide/scripting-manual), or with [custom battle scripts](../guide/custom-battle-scripts).

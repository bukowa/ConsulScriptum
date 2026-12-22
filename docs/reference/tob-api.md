---
title: "Thrones of Britannia Lua API and Events"
description: "Lua scripting reference for Total War Saga: Thrones of Britannia mods: the campaign API, the battle API and the events."
---

<script setup>
import { onMounted } from 'vue'
import { useRouter } from 'vitepress'

const router = useRouter()
onMounted(() => {
  const id = window.location.hash.slice(1)
  if (id && !document.getElementById(id)) {
    router.go(`/reference/tob-${/^(empire-)?battle-/.test(id) ? 'battle' : 'campaign'}-api#${id}`)
  }
})
</script>

# Thrones of Britannia API Reference

- [Campaign API](./tob-campaign-api): factions, characters, armies, regions and the `GAME` interface that changes them.
- [Battle API](./tob-battle-api): units, orders, camera, timers and everything else on the battlefield.
- [Events](./tob-events): what the game reports to your script, and when.

New to this? Start with the [Scripting Manual](../guide/scripting-manual), or with [custom battle scripts](../guide/custom-battle-scripts).

---
title: "Total War: Thrones of Britannia Lua API - Modding & Scripting Reference"
titleTemplate: false
description: "Lua API reference for Total War Saga: Thrones of Britannia mods: every campaign and battle method and every event, with arguments, return values and pitfalls."
---

<script setup>
import { onMounted } from 'vue'
import { useRouter } from 'vitepress'

const router = useRouter()
onMounted(() => {
  const id = window.location.hash.slice(1)
  if (id && !document.getElementById(id)) {
    const page = id === 'uicomponent' ? id : /^(empire-)?battle-/.test(id) ? 'battle-api' : 'campaign-api'
    router.go(`/reference/tob-${page}#${id}`)
  }
})
</script>

# Thrones of Britannia API Reference

Everything a Lua script can use in Total War Saga: Thrones of Britannia, with arguments, return values and pitfalls.

<div class="api-parts">
<a href="./tob-campaign-api"><strong>Campaign API</strong><span>Factions, characters, armies, regions and diplomacy: read their state and change the campaign.</span></a>
<a href="./tob-battle-api"><strong>Battle API</strong><span>Units and their orders, armies, buildings, camera, weather and timers on the battlefield.</span></a>
<a href="./tob-uicomponent"><strong>UIComponent</strong><span>Buttons, panels and texts: find them, change them, move them and click them.</span></a>
<a href="./tob-events"><strong>Events</strong><span>What the game reports to your script, such as the start of a turn, and the values it passes.</span></a>
</div>

## How to use it

Write your code in a `.lua` file and run it with a click in [Scriptum](../guide/scriptum-manual), without restarting the game.
New to scripting? Read the [Scripting Manual](../guide/scripting-manual) first.

---
title: "Total War: Attila Lua API Reference"
titleTemplate: false
description: "Lua API reference for Total War: Attila mods: every campaign and battle method and every event, with arguments, return values and pitfalls."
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

Everything a Lua script can use in Total War: Attila, with arguments, return values and pitfalls.

<div class="api-parts">
<a href="./attila-campaign-api"><strong>Campaign API</strong><span>Factions, characters, armies, regions and diplomacy: read their state and change the campaign.</span></a>
<a href="./attila-battle-api"><strong>Battle API</strong><span>Units and their orders, armies, buildings, camera, weather and timers on the battlefield.</span></a>
<a href="./attila-events"><strong>Events</strong><span>What the game reports to your script, such as the start of a turn, and the values it passes.</span></a>
</div>

The same page for other games: [Rome II](./rome2-api) · [Thrones of Britannia](./tob-api).

## How to use it

Write your code in a `.lua` file and run it with a click in [Scriptum](../guide/scriptum-manual), without restarting the game.
New to scripting? Read the [Scripting Manual](../guide/scripting-manual) first.

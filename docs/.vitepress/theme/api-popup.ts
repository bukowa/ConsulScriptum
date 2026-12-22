interface ApiType {
  text: string
  use?: [call: string, result: string][]
}

// Only methods that exist in Rome II, Attila and Thrones of Britannia: the three games share this text.
const TYPES: Record<string, ApiType> = {
  'character-script-interface': {
    text: 'A character on the campaign map: a general, an agent or another family member.',
    use: [['faction()', 'who they belong to'], ['region()', 'where they are'], ['military_force()', 'the army they lead']]
  },
  'faction-script-interface': {
    text: 'A faction in the campaign.',
    use: [['name()', 'the faction key'], ['is_human()', 'played by a human?'], ['treasury()', 'its money']]
  },
  'region-script-interface': {
    text: 'A region on the campaign map.',
    use: [['name()', 'the region key'], ['owning_faction()', 'who owns it'], ['settlement()', 'its settlement']]
  },
  'settlement-script-interface': { text: 'A settlement on the campaign map.' },
  'garrison-residence-script-interface': {
    text: 'A place that can hold a garrison: a settlement or another region slot.',
    use: [['region()', 'the region it is in'], ['faction()', 'who owns it'], ['has_army()', 'is an army inside?']]
  },
  'slot-script-interface': {
    text: 'A building slot of a region.',
    use: [['has_building()', 'is anything built?'], ['building()', 'the building'], ['region()', 'the region it is in']]
  },
  'building-script-interface': {
    text: 'A building in a region slot.',
    use: [['name()', 'the building key'], ['region()', 'the region it is in'], ['faction()', 'who owns it']]
  },
  'military-force-script-interface': {
    text: 'An army or a navy on the campaign map.',
    use: [['general_character()', 'its general'], ['unit_list()', 'its units'], ['faction()', 'who owns it']]
  },
  'unit-script-interface': {
    text: 'A unit in an army or a navy on the campaign map.',
    use: [['unit_key()', 'the unit key'], ['faction()', 'who owns it'], ['military_force()', 'the army it is in']]
  },
  'pending-battle-script-interface': {
    text: 'The battle about to be fought, or just fought, on the campaign map.',
    use: [['attacker()', 'the attacking character'], ['defender()', 'the defending character'], ['battle_type()', 'what kind of battle']]
  },
  'model-script-interface': {
    text: 'The whole campaign: its turn, its settings and its world.',
    use: [['turn_number()', 'the current turn'], ['is_player_turn()', 'is it your turn?'], ['world()', 'factions and regions']]
  },
  'world-script-interface': {
    text: 'The campaign world: all factions and regions.',
    use: [['faction_list()', 'all factions'], ['faction_by_key(key)', 'one faction'], ['region_manager()', 'finds regions']]
  },
  'campaign-mission-script-interface': { text: 'A mission issued to a faction.' },
  'estate-script-interface': {
    text: 'An estate that can be given to a character.',
    use: [['owner()', 'who holds it'], ['region()', 'the region it is in']]
  },
  'uicomponent': {
    text: 'An element of the game\'s interface. Wrap it before use: UIComponent(context.component)',
    use: [['Id()', 'its name'], ['Visible()', 'is it shown?'], ['Parent()', 'the element around it']]
  }
}

/** A type described on the open page: the first paragraph of its section. */
function sectionOf(hash: string): ApiType | null {
  const heading = document.getElementById(hash)
  if (heading?.tagName !== 'H2') return null
  let next = heading.nextElementSibling
  while (next && (next.tagName !== 'P' || next.classList.contains('api-meta'))) next = next.nextElementSibling
  return next ? { text: next.textContent ?? '' } : null
}

function fill(popup: HTMLElement, name: string, type: ApiType) {
  const title = document.createElement('div')
  title.className = 'name'
  title.textContent = name
  const text = document.createElement('div')
  text.textContent = type.text
  popup.replaceChildren(title, text)
  if (!type.use) return
  const list = document.createElement('dl')
  for (const [call, result] of type.use) {
    const dt = document.createElement('dt')
    dt.textContent = call
    const dd = document.createElement('dd')
    dd.textContent = result
    list.append(dt, dd)
  }
  popup.append(list)
}

/** Explains the type a link in the API reference points to, on hover and on keyboard focus. */
export function installApiPopup() {
  const popup = document.createElement('div')
  popup.id = 'api-popup'
  popup.className = 'api-popup'
  popup.setAttribute('role', 'tooltip')
  popup.hidden = true
  document.body.append(popup)

  let current: HTMLAnchorElement | null = null

  const hide = () => {
    current?.removeAttribute('aria-describedby')
    current = null
    popup.hidden = true
  }

  const show = (target: EventTarget | null) => {
    const link = (target as Element | null)?.closest?.<HTMLAnchorElement>('.engine-api .api-fields a[href*="#"]') ?? null
    if (link === current) return
    hide()
    if (!link) return
    const hash = decodeURIComponent(link.hash.slice(1))
    const type = TYPES[hash] ?? sectionOf(hash)
    if (!type) return
    fill(popup, (link.querySelector('em') ?? link).textContent ?? '', type)
    popup.hidden = false
    current = link
    link.setAttribute('aria-describedby', popup.id)

    const at = link.getClientRects()[0]
    const below = at.bottom + 6
    const top = below + popup.offsetHeight > window.innerHeight ? at.top - popup.offsetHeight - 6 : below
    const left = Math.min(at.left, window.innerWidth - popup.offsetWidth - 8)
    popup.style.top = `${top}px`
    popup.style.left = `${Math.max(8, left)}px`
  }

  // Touch has no hover: a tap just follows the link.
  document.addEventListener('pointerover', (e) => {
    if (e.pointerType !== 'touch') show(e.target)
  })
  document.addEventListener('focusin', (e) => {
    if ((e.target as Element).matches(':focus-visible')) show(e.target)
  })
  document.addEventListener('focusout', hide)
  document.addEventListener('click', hide)
  document.addEventListener('scroll', hide, { passive: true })
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') hide()
  })
}

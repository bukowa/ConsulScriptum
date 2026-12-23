import { defineConfig } from 'vitepress'
import { tabsMarkdownPlugin } from 'vitepress-plugin-tabs'
import { withMermaid } from 'vitepress-plugin-mermaid'

const SITE = 'https://consulscriptum.com'

// Copies of the home page (generate-aliases.js); only the home page itself should be indexed.
const HOME_ALIASES = ['attila', 'rome2', 'tob']

export default withMermaid(defineConfig({
    markdown: {
        config(md) {
            md.use(tabsMarkdownPlugin)
            // The default label of a heading link repeats the heading's HTML tags as text.
            md.core.ruler.push('plain_anchor_label', (state) => {
                for (const token of state.tokens.flatMap(t => t.children ?? [])) {
                    const label = token.type === 'link_open' && token.attrGet('aria-label')
                    if (label) token.attrSet('aria-label', label.replace(/<[^>]*>| *\{#[^}]*\}/g, ''))
                }
            })
        }
    },

    title: 'Consul Scriptum',
    titleTemplate: 'Total War Rome 2, Attila, ToB - Consul Scriptum',
    description: 'An in-game Lua console and script runner for Total War: Rome II, Attila, and ToB.',
    base: '/',
    appearance: 'force-dark',

    // SEO Optimization
    lastUpdated: true,
    cleanUrls: true,
    sitemap: {
        hostname: `${SITE}/`,
        transformItems: (items) => items.filter(({url}) => !HOME_ALIASES.includes(url))
    },
    srcExclude: ['**/parts/**', 'todo.md'],

    transformPageData(pageData, {siteConfig}) {
        const path = pageData.relativePath.replace(/(^|index)\.md$|\.md$/, '')
        const url = `${SITE}/${HOME_ALIASES.includes(path) ? '' : path}`
        const title = pageData.title || siteConfig.site.title
        const description = pageData.description || siteConfig.site.description
        pageData.frontmatter.head ??= []
        pageData.frontmatter.head.push(
            ['link', {rel: 'canonical', href: url}],
            ['meta', {property: 'og:url', content: url}],
            ['meta', {property: 'og:title', content: title}],
            ['meta', {property: 'og:description', content: description}],
            ['meta', {name: 'twitter:title', content: title}],
            ['meta', {name: 'twitter:description', content: description}]
        )
    },

    head: [
        ['link', {rel: 'icon', type: 'image/png', href: '/logo.png'}],
        ['link', {rel: 'preconnect', href: 'https://fonts.googleapis.com'}],
        ['link', {rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: ''}],
        ['link', {
            rel: 'stylesheet',
            href: 'https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700&family=Crimson+Text:ital,wght@0,400;0,600;1,400&family=JetBrains+Mono:wght@400;500&display=swap'
        }],
        ['meta', {name: 'theme-color', content: '#8B1A1A'}],

        // Open Graph
        ['meta', {property: 'og:type', content: 'website'}],
        ['meta', {property: 'og:image', content: 'https://consulscriptum.com/logo.png'}],

        // Twitter
        ['meta', {name: 'twitter:card', content: 'summary'}],
        ['meta', {name: 'twitter:image', content: 'https://consulscriptum.com/logo.png'}],
    ],

    themeConfig: {
        logo: '/logo.png',
        siteTitle: 'Consul Scriptum',

        nav: [
            { text: 'Getting started', link: '/guide/getting-started' },
            { text: 'Scripting Manual', link: '/guide/scripting-manual' },
            {
                text: 'LUA API',
                activeMatch: '^/reference/(rome2|attila|tob)-',
                items: [
                    { text: 'Rome II', link: '/reference/rome2-api' },
                    { text: 'Attila', link: '/reference/attila-api' },
                    { text: 'Thrones of Britannia', link: '/reference/tob-api' },
                ]
            },
            {
                text: 'DOWNLOAD',
                items: [
                    { text: 'Rome II Workshop', link: 'https://steamcommunity.com/sharedfiles/filedetails/?id=3435375001' },
                    { text: 'Attila Workshop', link: 'https://steamcommunity.com/sharedfiles/filedetails/?id=3717893382' },
                    { text: 'ToB Workshop', link: 'https://steamcommunity.com/sharedfiles/filedetails/?id=3717928343' },
                    { text: 'GitHub Releases', link: 'https://github.com/bukowa/ConsulScriptum/releases' },
                ]
            },
            {
                text: 'v1.2.0',
                items: [
                    {text: 'Changelog', link: '/guide/changelog'},
                    {text: 'GitHub', link: 'https://github.com/bukowa/ConsulScriptum'},
                    {text: 'Credits', link: '/credits'},
                ]
            },
        ],

        sidebar: [
            {
                text: 'First steps',
                items: [
                    {text: 'Getting started', link: '/guide/getting-started'},
                    {text: 'Installation', link: '/guide/installation-guide'},
                    {text: 'Supported Games', link: '/guide/game-compatibility'},
                    {text: 'Limitations', link: '/guide/technical-limitations'},
                ]
            },
            {
                text: 'Using the interface',
                items: [
                    {text: 'One-Click Actions', link: '/guide/consul-manual'},
                    {text: 'Commands and Lua', link: '/guide/console-manual'},
                    {text: 'File-based Scripts', link: '/guide/scriptum-manual'},
                ]
            },
            {
                text: 'Beyond the basics',
                items: [
                    {text: 'Local files and logs', link: '/guide/consul-scriptum-files'},
                    {text: 'Debugging The World', link: '/guide/debugging-the-world'},
                    {text: 'Debugging The UI', link: '/guide/debugging-the-ui'},
                    {text: 'HTML UI Debugger', link: '/guide/html-ui-debugger'},
                    {text: 'Battle mode', link: '/guide/battle-mode-scripting'},
                    {text: 'Tips & Tricks', link: '/guide/tips-and-tricks'},
                ]
            },
            {
                text: 'Extend and customize',
                items: [
                    {text: 'Add Consul scripts', link: '/guide/advanced-consul-scripting'},
                    {text: 'Add console commands', link: '/reference/adding-custom-commands'},
                ]
            },
            {
                text: 'Game Scripting',
                items: [
                    {text: 'Scripting Manual', link: '/guide/scripting-manual'},
                    {text: 'Custom battle scripts', link: '/guide/custom-battle-scripts'},
                ]
            },
            {
                text: 'Lua API',
                items: [
                    {
                        text: 'Rome II',
                        link: '/reference/rome2-api',
                        docFooterText: 'Rome II API',
                        collapsed: true,
                        items: [
                            {text: 'Campaign', link: '/reference/rome2-campaign-api', docFooterText: 'Rome II Campaign API'},
                            {text: 'Battle', link: '/reference/rome2-battle-api', docFooterText: 'Rome II Battle API'},
                            {text: 'UIComponent', link: '/reference/rome2-uicomponent', docFooterText: 'Rome II UIComponent'},
                            {text: 'Events', link: '/reference/rome2-events', docFooterText: 'Rome II Events'},
                        ]
                    },
                    {
                        text: 'Attila',
                        link: '/reference/attila-api',
                        docFooterText: 'Attila API',
                        collapsed: true,
                        items: [
                            {text: 'Campaign', link: '/reference/attila-campaign-api', docFooterText: 'Attila Campaign API'},
                            {text: 'Battle', link: '/reference/attila-battle-api', docFooterText: 'Attila Battle API'},
                            {text: 'UIComponent', link: '/reference/attila-uicomponent', docFooterText: 'Attila UIComponent'},
                            {text: 'Events', link: '/reference/attila-events', docFooterText: 'Attila Events'},
                        ]
                    },
                    {
                        text: 'Thrones of Britannia',
                        link: '/reference/tob-api',
                        docFooterText: 'Thrones of Britannia API',
                        collapsed: true,
                        items: [
                            {text: 'Campaign', link: '/reference/tob-campaign-api', docFooterText: 'Thrones of Britannia Campaign API'},
                            {text: 'Battle', link: '/reference/tob-battle-api', docFooterText: 'Thrones of Britannia Battle API'},
                            {text: 'UIComponent', link: '/reference/tob-uicomponent', docFooterText: 'Thrones of Britannia UIComponent'},
                            {text: 'Events', link: '/reference/tob-events', docFooterText: 'Thrones of Britannia Events'},
                        ]
                    },
                ]
            },
            {
                text: 'Consul Reference',
                items: [
                    {text: 'Consul API', link: '/reference/internal-lua-api'},
                    {text: 'Consul scripts', link: '/reference/consul-scripts-reference'},
                    {text: 'Console commands', link: '/reference/console-commands'},
                ]
            },
            {
                text: 'Development',
                items: [
                    {text: 'Build from source', link: '/guide/building-from-source'},
                    {text: 'Changelog', link: '/guide/changelog'},
                ]
            },
        ],

        socialLinks: [
            {icon: 'github', link: 'https://github.com/bukowa/ConsulScriptum'},
            {icon: 'discord', link: 'https://discord.gg/6vm2M94vhX'}
        ],

        footer: {
            message: 'Released under the GPL-3.0 license.',
            copyright: 'Copyright © 2026 Mateusz Kurowski'
        },

        search: {
            provider: 'local',
            options: {
                detailedView: true,
                miniSearch: {
                    options: {
                        /* Keep the '/' prefix in the index for slash commands */
                        tokenize: (str) => str.split(/[\s,.;:!?"()\[\]{}]+/)
                    },
                    searchOptions: {
                        fuzzy: 0.2,
                        prefix: true,
                        boost: {title: 4, text: 2, headings: 1}
                    }
                }
            }
        },

        editLink: {
            pattern: 'https://github.com/bukowa/ConsulScriptum/edit/master/docs/:path',
            text: 'Edit this page on GitHub'
        }
    }
}, {
    // Mermaid configuration
    mermaid: {
        securityLevel: 'loose'
    }
}))

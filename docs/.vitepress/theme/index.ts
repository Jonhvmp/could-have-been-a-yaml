import type { Theme } from 'vitepress'
import DefaultTheme from 'vitepress/theme-without-fonts'
import Layout from './Layout.vue'
import Home from './components/Home.vue'
import Schema from './components/Schema.vue'
import Tree from './components/Tree.vue'
import './style.css'

export default {
  extends: DefaultTheme,
  Layout,
  enhanceApp({ app }) {
    app.component('Home', Home)
    app.component('Schema', Schema)
    app.component('Tree', Tree)
  }
} satisfies Theme

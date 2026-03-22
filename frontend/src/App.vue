<script setup lang="ts">
import { RouterView } from 'vue-router'
import type { GlobalThemeOverrides } from 'naive-ui'

// Minimalist Cyan/Green Theme
const themeOverrides: GlobalThemeOverrides = {
  common: {
    primaryColor: '#0891B2', // Cyan
    primaryColorHover: '#0E7490',
    primaryColorPressed: '#164E63',
    infoColor: '#22D3EE', // Secondary
    infoColorHover: '#67E8F9',
    infoColorPressed: '#0891B2',
    successColor: '#22C55E', // CTA Green
    successColorHover: '#4ADE80',
    successColorPressed: '#16A34A',
    bodyColor: '#ECFEFF', // Background
    textColor1: '#164E63', // Text
    textColor2: '#0891B2',
    textColor3: '#67E8F9',
  }
}
</script>

<template>
  <n-config-provider :theme-overrides="themeOverrides" class="h-screen w-full bg-[#ECFEFF] text-[#164E63] font-['Space_Grotesk']">
    <n-message-provider>
      <RouterView />
    </n-message-provider>
  </n-config-provider>
</template>

<style>
@import url('https://fonts.googleapis.com/css2?family=Archivo:wght@300;400;500;600;700&family=Space+Grotesk:wght@300;400;500;600;700&display=swap');
h1, h2, h3, h4, h5, h6 {
  font-family: 'Archivo', sans-serif;
}
</style>

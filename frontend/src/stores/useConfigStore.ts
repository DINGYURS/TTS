import { defineStore } from 'pinia'
import { useLocalStorage } from '@vueuse/core'

export const useConfigStore = defineStore('config', () => {
  // Use @vueuse/core's useLocalStorage to automatically sync with localStorage
  const apiKey = useLocalStorage<string>('tts-api-key', '')

  return {
    apiKey
  }
})

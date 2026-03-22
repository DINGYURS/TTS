import { defineStore } from 'pinia'
import { ref } from 'vue'

export type VoiceType = 'male' | 'female' | 'child'
export type EngineStyle = 'expressive' | 'calm'
export type AudioFormat = 'wav' | 'mp3'

export const useAudioStore = defineStore('audio', () => {
  const voice = ref<string>('mimo_default')
  const style = ref<string | null>(null)
  const format = ref<AudioFormat>('mp3')

  const isGenerating = ref(false)
  const currentAudioUrl = ref<string | null>(null)
  const isPlaying = ref(false)
  const currentTime = ref(0)
  const duration = ref(0)

  return {
    voice,
    style,
    format,
    isGenerating,
    currentAudioUrl,
    isPlaying,
    currentTime,
    duration
  }
})

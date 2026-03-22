<script setup lang="ts">
import { useAudioStore } from '@/stores/useAudioStore'
import { ref, watch, onUnmounted } from 'vue'
import { PlayOutline, PauseOutline, DownloadOutline } from '@vicons/ionicons5'

const audioStore = useAudioStore()
const audioRef = ref<HTMLAudioElement | null>(null)

// Sync play state
watch(() => audioStore.isPlaying, (playing) => {
  if (!audioRef.value) return
  if (playing) {
    audioRef.value.play().catch(e => console.error('Audio play error:', e))
  } else {
    audioRef.value.pause()
  }
})

const togglePlay = () => {
  if (!audioStore.currentAudioUrl) return
  audioStore.isPlaying = !audioStore.isPlaying
}

const onTimeUpdate = () => {
  if (audioRef.value) {
    audioStore.currentTime = audioRef.value.currentTime
  }
}

const onLoadedMetadata = () => {
  if (audioRef.value) {
    audioStore.duration = audioRef.value.duration
  }
}

const onEnded = () => {
  audioStore.isPlaying = false
  audioStore.currentTime = 0
}

const handleSeek = (value: number) => {
  if (audioRef.value) {
    audioRef.value.currentTime = value
    audioStore.currentTime = value
  }
}

// Download handler
const downloadAudio = () => {
  if (!audioStore.currentAudioUrl) return
  const a = document.createElement('a')
  a.href = audioStore.currentAudioUrl
  a.download = `tts-output.${audioStore.format}`
  document.body.appendChild(a)
  a.click()
  document.body.removeChild(a)
}

const formatTime = (seconds: number) => {
  const m = Math.floor(seconds / 60)
  const s = Math.floor(seconds % 60)
  return `${m}:${s.toString().padStart(2, '0')}`
}

onUnmounted(() => {
  if (audioRef.value) {
    audioRef.value.pause()
    audioStore.isPlaying = false
  }
})
</script>

<template>
  <div class="w-full h-16 sm:h-20 bg-white/90 backdrop-blur-md rounded-2xl shadow-md flex items-center justify-center px-4 sm:px-8 transition-all border border-[#ECFEFF]/50">
    <div class="w-full flex items-center space-x-3 sm:space-x-8">
      
      <!-- Audio Element hidden -->
      <audio 
        ref="audioRef"
        class="hidden"
        :src="audioStore.currentAudioUrl || undefined"
        @timeupdate="onTimeUpdate"
        @loadedmetadata="onLoadedMetadata"
        @ended="onEnded"
      ></audio>

      <!-- Play Button -->
      <n-button 
        class="shrink-0 shadow-md transition-all hover:scale-105"
        circle 
        type="success" 
        size="medium" 
        :disabled="!audioStore.currentAudioUrl"
        @click="togglePlay"
      >
        <template #icon>
          <n-icon :component="audioStore.isPlaying ? PauseOutline : PlayOutline" class="text-xl sm:text-2xl" />
        </template>
      </n-button>
      
      <!-- Progress Bar -->
      <div class="grow flex items-center space-x-2 sm:space-x-5">
        <span class="text-xs sm:text-sm font-bold text-[#0891B2] w-8 sm:w-10 text-right">
          {{ formatTime(audioStore.currentTime) }}
        </span>
        
        <n-slider 
          class="grow"
          :value="audioStore.currentTime" 
          :max="audioStore.duration || 100" 
          :disabled="!audioStore.currentAudioUrl"
          :step="0.1"
          @update:value="handleSeek"
        />

        <span class="text-xs sm:text-sm font-bold text-[#0891B2] w-8 sm:w-10 text-left">
          {{ formatTime(audioStore.duration) }}
        </span>
      </div>

      <!-- Download Button -->
      <n-button 
        class="shrink-0 font-bold hidden sm:flex"
        ghost
        type="primary" 
        :disabled="!audioStore.currentAudioUrl"
        @click="downloadAudio"
      >
        <template #icon>
          <n-icon :component="DownloadOutline" />
        </template>
        下载音频
      </n-button>
    </div>
  </div>
</template>

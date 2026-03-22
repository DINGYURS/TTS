<script setup lang="ts">
import { ref } from 'vue'
import { useMessage } from 'naive-ui'
import { AxiosError } from 'axios'
import TextEditor from '@/components/TextEditor.vue'
import ConfigPanel from '@/components/ConfigPanel.vue'
import AudioPlayer from '@/components/AudioPlayer.vue'
import { generateTtsAudio } from '@/api/tts'
import { useConfigStore } from '@/stores/useConfigStore'
import { useAudioStore } from '@/stores/useAudioStore'
import { SparklesOutline, SettingsOutline } from '@vicons/ionicons5'

const configStore = useConfigStore()
const audioStore = useAudioStore()
const message = useMessage()

const textContent = ref('')
const showMobileSettings = ref(false)

const resolveErrorMessage = (error: unknown) => {
  if (error instanceof AxiosError) {
    return (
      (error.response?.data as { message?: string } | undefined)?.message ??
      error.message
    )
  }

  if (error instanceof Error) {
    return error.message
  }

  return '语音合成失败，请重试。'
}

const generateAudio = async () => {
  if (!configStore.apiKey) {
    message.warning('请先在右侧面板配置小米 MIMO-v2-tts API 密钥！')
    return
  }

  if (!textContent.value.trim()) {
    message.warning('请输入需要合成的文本内容。')
    return
  }

  audioStore.isGenerating = true

  try {
    const response = await generateTtsAudio({
      apiKey: configStore.apiKey,
      text: textContent.value,
      voice: audioStore.voice,
      style: audioStore.style || undefined,
      format: audioStore.format,
    })

    audioStore.currentAudioUrl = response.audioUrl
    audioStore.currentTime = 0
    audioStore.duration = 0
    audioStore.isPlaying = false
    message.success('语音合成成功！')
  } catch (error) {
    message.error(resolveErrorMessage(error))
  } finally {
    audioStore.isGenerating = false
  }
}
</script>

<template>
  <div class="relative flex h-screen w-full flex-col overflow-hidden bg-[#ECFEFF] text-[#164E63]">
    <header class="z-10 flex h-20 shrink-0 items-center justify-between bg-transparent px-4 sm:px-8">
      <div class="flex items-center space-x-2 sm:space-x-3">
        <div class="flex h-8 w-8 sm:h-10 sm:w-10 shrink-0 items-center justify-center rounded-xl bg-[#0891B2] text-white shadow-md">
          <n-icon :component="SparklesOutline" class="text-base sm:text-xl" />
        </div>
        <h1 class="text-lg sm:text-2xl font-bold tracking-tight truncate">TTS 语音合成工作台</h1>
        <span class="hidden sm:inline-block ml-4 rounded-md bg-[#22D3EE]/20 px-2.5 py-1 text-xs font-semibold text-[#0891B2]">
          MIMO-v2
        </span>
      </div>
      
      <n-button class="lg:hidden shrink-0" circle tertiary type="primary" @click="showMobileSettings = true">
        <template #icon><n-icon :component="SettingsOutline" /></template>
      </n-button>
    </header>

    <main class="flex grow overflow-hidden">
      <div class="flex grow flex-col items-center overflow-y-auto p-4 sm:p-8">
        <div class="w-full max-w-4xl space-y-6 sm:space-y-8">
          <div class="flex flex-col sm:flex-row sm:items-end justify-between space-y-4 sm:space-y-0">
            <div>
              <h2 class="mb-1 sm:mb-2 text-2xl sm:text-3xl font-bold">输入文本</h2>
              <p class="text-xs sm:text-sm font-medium text-[#0891B2]">
                开启沉浸式编辑，试试输入(高兴)等标签控制情感。
              </p>
            </div>
            <n-button
              class="rounded-xl! shadow-md transition-all hover:-translate-y-0.5 hover:shadow-lg"
              type="success"
              size="large"
              :loading="audioStore.isGenerating"
              @click="generateAudio"
            >
              <template #icon>
                <n-icon :component="SparklesOutline" />
              </template>
              <span class="font-bold">立即生成语音</span>
            </n-button>
          </div>

          <TextEditor v-model="textContent" />
          
          <!-- Audio Player is now aligned with the text box -->
          <AudioPlayer />
        </div>
      </div>

      <aside class="relative z-10 hidden w-[340px] shrink-0 pr-8 self-center lg:block">
        <ConfigPanel class="h-fit max-h-[90vh] rounded-2xl shadow-md" />
      </aside>
    </main>

    <!-- Mobile Drawer for ConfigPanel -->
    <n-drawer v-model:show="showMobileSettings" placement="bottom" height="85vh" class="rounded-t-2xl" :trap-focus="false">
      <ConfigPanel />
    </n-drawer>

  </div>
</template>

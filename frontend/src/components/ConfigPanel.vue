<script setup lang="ts">
import { useConfigStore } from '@/stores/useConfigStore'
import { useAudioStore } from '@/stores/useAudioStore'
import { SettingsOutline, KeyOutline } from '@vicons/ionicons5'

const configStore = useConfigStore()
const audioStore = useAudioStore()

const voiceOptions = [
  { label: '默认', value: 'mimo_default' },
  { label: '中文女生', value: 'default_zh' },
  { label: '英文女生', value: 'default_en' }
]

const styleOptions = [
  { label: '富有感情', value: 'expressive' },
  { label: '平静叙述', value: 'calm' },
  { label: '新闻播报', value: 'news' }
]
</script>

<template>
  <div class="w-full h-fit bg-white flex flex-col p-8 space-y-10 overflow-y-auto">
    
    <!-- API Settings -->
    <section>
      <div class="flex items-center space-x-3 mb-5">
        <div class="p-2 bg-[#ECFEFF] rounded-lg text-[#0891B2]">
          <n-icon :component="KeyOutline" size="20" />
        </div>
        <h2 class="text-xl font-bold text-[#164E63]">API 鉴权</h2>
      </div>
      <n-input
        v-model:value="configStore.apiKey"
        type="password"
        size="large"
        show-password-on="click"
        placeholder="输入小米 MIMO-v2.5-tts 密钥"
        class="w-full shadow-sm"
      />
      <p class="text-xs text-[#0891B2] mt-3 font-medium">密钥已安全加密存储于浏览器本地</p>
    </section>

    <!-- Voice Settings -->
    <section>
      <div class="flex items-center space-x-3 mb-5">
        <div class="p-2 bg-[#ECFEFF] rounded-lg text-[#0891B2]">
          <n-icon :component="SettingsOutline" size="20" />
        </div>
        <h2 class="text-xl font-bold text-[#164E63]">合成参数配置</h2>
      </div>
      
      <div class="space-y-6">
        <div>
          <label class="block text-sm font-bold text-[#164E63] mb-2">音色选择</label>
          <n-select v-model:value="audioStore.voice" size="large" :options="voiceOptions" class="shadow-sm" />
        </div>

        <div>
          <label class="block text-sm font-bold text-[#164E63] mb-2">全局风格</label>
          <n-select 
            v-model:value="audioStore.style" 
            size="large" 
            :options="styleOptions" 
            tag
            filterable
            clearable
            placeholder="可选择或手动输入多个风格(逗号分隔)"
            class="shadow-sm" 
          />
        </div>

        <div>
          <label class="block text-sm font-bold text-[#164E63] mb-3">输出格式</label>
          <n-radio-group v-model:value="audioStore.format" name="audioFormat">
            <n-space vertical :size="12">
              <n-radio value="mp3">MP3 格式</n-radio>
              <n-radio value="wav">WAV 格式</n-radio>
            </n-space>
          </n-radio-group>
        </div>
      </div>
    </section>

  </div>
</template>

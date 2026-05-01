<script setup lang="ts">
import { computed, ref } from 'vue'

const props = defineProps<{
  modelValue: string
}>()
const emit = defineEmits<{
  'update:modelValue': [value: string]
}>()

const localText = computed({
  get: () => props.modelValue,
  set: (val) => emit('update:modelValue', val)
})

// Refs for scroll sync
const textareaRef = ref<HTMLTextAreaElement | null>(null)
const visualLayerRef = ref<HTMLDivElement | null>(null)

// Parse the text to split out `(tags)` to show highlighted ones
const parsedSegments = computed(() => {
  const text = localText.value
  if (!text) return []

  // Matches text inside parentheses, e.g. (悲伤), (大声)
  const regex = /(\([^)]+\))/g
  const parts = text.split(regex)

  return parts.map((part, index) => {
    const isTag = regex.test(part)
    regex.lastIndex = 0
    return {
      id: index,
      text: part,
      isTag
    }
  })
})

const handleInput = (e: Event) => {
  const target = e.target as HTMLTextAreaElement
  localText.value = target.value
}

// Sync scroll between textarea and visual layer
const handleScroll = () => {
  if (textareaRef.value && visualLayerRef.value) {
    visualLayerRef.value.scrollTop = textareaRef.value.scrollTop
    visualLayerRef.value.scrollLeft = textareaRef.value.scrollLeft
  }
}
</script>

<template>
  <div class="relative w-full h-full min-h-[280px] sm:min-h-[320px] border-none rounded-2xl overflow-hidden bg-white shadow-md focus-within:ring-4 focus-within:ring-[#22D3EE]/40 transition-all">
    <!-- Visual Layer -->
    <div
      ref="visualLayerRef"
      class="absolute inset-0 p-4 sm:p-6 whitespace-pre-wrap break-words pointer-events-none text-lg sm:text-xl leading-relaxed text-[#164E63] font-medium overflow-hidden"
      aria-hidden="true"
    >
      <template v-for="seg in parsedSegments" :key="seg.id">
        <span v-if="seg.isTag" class="inline-block bg-[#22C55E] text-white px-2 py-0.5 sm:px-2.5 sm:py-0.5 rounded-lg mx-1 sm:mx-1.5 text-sm sm:text-base font-bold shadow-sm transition-all duration-300">
          {{ seg.text }}
        </span>
        <span v-else>{{ seg.text }}</span>
      </template>
      <!-- Ensure the cursor has space to blink at the end -->
      <br v-if="localText.endsWith('\n')" />
    </div>

    <!-- Interaction Layer -->
    <textarea
      ref="textareaRef"
      :value="localText"
      class="absolute inset-0 w-full h-full p-4 sm:p-6 resize-none bg-transparent text-transparent caret-[#0891B2] outline-none text-lg sm:text-xl leading-relaxed font-medium"
      placeholder="输入需要合成的文本，支持使用 (情感) 标签来控制语音效果..."
      spellcheck="false"
      @input="handleInput"
      @scroll="handleScroll"
    ></textarea>
  </div>
</template>

<style scoped>
textarea {
  font-family: inherit;
}
</style>

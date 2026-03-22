import request from '@/utils/request'
import type { AudioFormat } from '@/stores/useAudioStore'

export interface GenerateAudioRequest {
  apiKey: string
  text: string
  voice: string
  style?: string | string[]
  format: AudioFormat
  paragraphPause?: string
  userContext?: string
}

export interface GenerateAudioResponse {
  filename: string
  format: AudioFormat
  audioUrl: string
  downloadUrl: string
  preparedText: string
  styles: string[]
  size: number
}

export const generateTtsAudio = (payload: GenerateAudioRequest) =>
  request.post('/tts/generate', payload) as Promise<GenerateAudioResponse>

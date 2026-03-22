<p align="center">
  <img src="frontend/public/favicon.svg" alt="TTS Web App Logo" width="96" />
</p>

#  TTS Web App

<p>
  <img src="https://img.shields.io/badge/Vue-3.5-42b883.svg" alt="Vue">
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688.svg" alt="FastAPI">
  <img src="https://img.shields.io/badge/TypeScript-Frontend-3178c6.svg" alt="TypeScript">
  <img src="https://img.shields.io/badge/Python-TTS-f7c948.svg" alt="Python">
</p>

## 📖 项目简介

本项目是一个面向文本转语音场景的语音合成工作台，提供从文本输入、参数配置、语音生成到播放下载的一体化使用体验。

系统支持在文本中插入 `(高兴)`、`(悲伤)` 这类情感或语气标签，并通过后端调用小米 MiMo TTS API 生成对应语音，适合用于文案试音、内容打样和语气效果调试。

## ✨ 系统功能

- **文本输入与编辑**  
  支持输入长文本内容，作为语音合成的基础输入。

- **标签识别与高亮**  
  支持识别并高亮 `(高兴)`、`(悲伤)`、`(平静)` 等控制标签，便于区分普通文本与语音提示内容。

- **API Key 配置**  
  支持在前端配置小米 MiMo TTS API Key，并保存在浏览器本地，减少重复输入。

- **音色选择**  
  支持切换不同音色，例如默认音色、中文女声、英文女声等。

- **全局风格控制**  
  支持设置全局朗读风格，例如 `expressive`、`calm`、`news` 等。

- **音频格式切换**  
  支持生成 `mp3` 和 `wav` 两种格式的音频文件。

- **实时语音生成**  
  前端提交文本与参数后，后端会调用小米 MiMo API 生成语音文件。

- **音频试听**  
  生成完成后可直接在页面播放器中播放音频。

- **音频下载**  
  支持将生成后的语音文件下载到本地。

- **Markdown 文本试跑**  
  后端提供 Markdown 文本提取与手动测试脚本，方便测试整段文本的合成效果。

- **请求日志记录**  
  后端会记录系统实际发送给小米 API 的完整文本内容，便于检查文本预处理、风格拼接和最终请求结果。

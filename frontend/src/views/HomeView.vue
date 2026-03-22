<template>
  <div
    class="min-h-screen bg-[radial-gradient(circle_at_top,_#e0f2fe,_transparent_35%),linear-gradient(180deg,_#f8fafc_0%,_#eef2ff_52%,_#f8fafc_100%)]"
  >
    <main
      class="mx-auto flex min-h-screen w-full max-w-6xl items-center px-6 py-16 lg:px-8"
    >
      <div class="grid w-full gap-8 lg:grid-cols-[1.15fr_0.85fr]">
        <section class="space-y-6">
          <span
            class="inline-flex items-center rounded-full border border-slate-200/80 bg-white/75 px-4 py-2 text-sm font-medium text-slate-700 shadow-sm backdrop-blur"
          >
            Reusable Vue Starter Template
          </span>

          <div class="space-y-4">
            <h1
              class="max-w-3xl text-4xl font-semibold tracking-tight text-slate-950 md:text-5xl"
            >
              A clean Vue 3 + TypeScript starter for your next project
            </h1>
            <p class="max-w-2xl text-base leading-7 text-slate-600 md:text-lg">
              The demo state, placeholder components, and unused assets are
              gone. What remains is a reusable base with routing, Pinia, axios,
              Tailwind CSS, Element Plus on-demand imports, and ESLint +
              Prettier.
            </p>
          </div>

          <div class="flex flex-wrap gap-3">
            <el-tag effect="dark" size="large">Vue 3</el-tag>
            <el-tag type="success" size="large">TypeScript</el-tag>
            <el-tag type="info" size="large">Vue Router</el-tag>
            <el-tag type="warning" size="large">Pinia</el-tag>
            <el-tag type="primary" size="large">Tailwind CSS</el-tag>
            <el-tag type="danger" size="large">Element Plus</el-tag>
          </div>

          <div class="grid gap-4 sm:grid-cols-2">
            <article
              class="rounded-3xl border border-white/70 bg-white/80 p-5 shadow-[0_24px_80px_-40px_rgba(15,23,42,0.35)] backdrop-blur"
            >
              <p
                class="text-sm font-medium tracking-[0.24em] text-sky-600 uppercase"
              >
                Keep
              </p>
              <p class="mt-3 text-2xl font-semibold text-slate-950">
                Project skeleton
              </p>
              <p class="mt-2 text-sm leading-6 text-slate-500">
                Use <code>src/router</code>, <code>src/views</code>,
                <code>src/utils/request.ts</code>, and <code>src/main.ts</code>
                as the baseline for feature development.
              </p>
            </article>

            <article
              class="rounded-3xl border border-white/70 bg-slate-950 p-5 text-white shadow-[0_24px_80px_-40px_rgba(15,23,42,0.6)]"
            >
              <p
                class="text-sm font-medium tracking-[0.24em] text-sky-300 uppercase"
              >
                Next
              </p>
              <p class="mt-3 text-2xl font-semibold">
                Build your actual modules
              </p>
              <p class="mt-2 text-sm leading-6 text-slate-300">
                Add real pages, stores, API modules, permissions, and business
                UI on top of this stripped-down starter.
              </p>
            </article>
          </div>
        </section>

        <el-card
          class="rounded-[28px] border-0 bg-white/85 shadow-[0_28px_90px_-48px_rgba(15,23,42,0.45)]"
          shadow="never"
        >
          <template #header>
            <div class="flex items-center justify-between gap-4">
              <div>
                <p
                  class="text-xs font-semibold tracking-[0.24em] text-slate-400 uppercase"
                >
                  Starter Checklist
                </p>
                <h2 class="mt-2 text-2xl font-semibold text-slate-950">
                  Minimal and reusable
                </h2>
              </div>
              <el-tag type="success" effect="dark">Ready</el-tag>
            </div>
          </template>

          <div class="space-y-4">
            <div
              class="flex items-center justify-between rounded-2xl bg-slate-50 px-4 py-3"
            >
              <span class="text-sm font-medium text-slate-700"
                >Demo Vue files removed</span
              >
              <el-tag type="success">Done</el-tag>
            </div>
            <div
              class="flex items-center justify-between rounded-2xl bg-slate-50 px-4 py-3"
            >
              <span class="text-sm font-medium text-slate-700"
                >Router baseline retained</span
              >
              <el-tag type="success">Done</el-tag>
            </div>
            <div
              class="flex items-center justify-between rounded-2xl bg-slate-50 px-4 py-3"
            >
              <span class="text-sm font-medium text-slate-700"
                >Axios request layer retained</span
              >
              <el-tag type="success">Done</el-tag>
            </div>
            <div
              class="flex items-center justify-between rounded-2xl bg-slate-50 px-4 py-3"
            >
              <span class="text-sm font-medium text-slate-700"
                >Element Plus on-demand retained</span
              >
              <el-tag type="success">Done</el-tag>
            </div>

            <el-alert
              title="This template is intentionally minimal. Add only business-specific files from this point forward."
              type="info"
              :closable="false"
              show-icon
            />
          </div>
        </el-card>
      </div>
    </main>
  </div>
</template>

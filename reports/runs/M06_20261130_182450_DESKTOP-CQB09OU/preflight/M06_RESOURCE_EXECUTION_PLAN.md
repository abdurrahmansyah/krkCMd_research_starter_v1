# M06 Conservative Resource & Runtime Plan

- Limits: Max 64 GiB worker RAM (min 16 GiB reserve), max 20 GiB GPU VRAM (min 2.5 GiB reserve), min 100 GiB disk free, max 16 CPU threads, 1 active worker.
- Model-specific timeouts: Classical ML/RF <= 600s/model; Neural/Signal <= 3600s/model; FM03 TabICLv2 <= 3600s total; FM04 TabDPT <= 7200s total.

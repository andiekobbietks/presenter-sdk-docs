import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

out = Path(__file__).resolve().parents[1] / 'public' / 'images'
out.mkdir(parents=True, exist_ok=True)

# Measured 2026-12-16 with ffprobe from files in public/audio/edge/
# source: local Presenter SDK Edge TTS samples
samples = [
    {"label": "Sonia\n24k/96k", "seconds": 27.29, "kbps": 96.0, "kb": 327456/1024},
    {"label": "Sonia long\n24k/48k", "seconds": 34.25, "kbps": 48.0, "kb": 205488/1024},
    {"label": "Aria\n24k/96k", "seconds": 27.29, "kbps": 96.0, "kb": 327456/1024},
    {"label": "Ryan\n24k/48k", "seconds": 25.58, "kbps": 48.0, "kb": 153504/1024},
]

labels = [s['label'] for s in samples]
seconds = [s['seconds'] for s in samples]
kb = [s['kb'] for s in samples]
kbps = [s['kbps'] for s in samples]

fig, axes = plt.subplots(1, 3, figsize=(11, 3.8), constrained_layout=True)
fig.suptitle('Edge TTS sample benchmarks (measured locally, 2026-12-16)', fontsize=11, fontweight='bold')

colors = ['#3558A8', '#5B8DEF', '#3558A8', '#5B8DEF']

ax = axes[0]
bars = ax.bar(labels, seconds, color=colors)
ax.set_title('Duration (seconds)')
ax.set_ylabel('seconds')
ax.bar_label(bars, fmt='%.2f', fontsize=8)
ax.set_ylim(0, max(seconds)*1.25)

ax = axes[1]
bars = ax.bar(labels, kb, color=colors)
ax.set_title('File size (KB)')
ax.set_ylabel('KB')
ax.bar_label(bars, fmt='%.0f', fontsize=8)
ax.set_ylim(0, max(kb)*1.25)

ax = axes[2]
bars = ax.bar(labels, kbps, color=colors)
ax.set_title('Bitrate (kbps)')
ax.set_ylabel('kbps')
ax.bar_label(bars, fmt='%.0f', fontsize=8)
ax.set_ylim(0, 120)

for ax in axes:
    ax.tick_params(axis='x', labelsize=8)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

fig.text(0.5, -0.02, 'Source: ffprobe measurements of files in public/audio/edge/. Generated with Presenter SDK Edge Neural TTS.', ha='center', fontsize=7, color='#444444')
fig.savefig(out / 'edge-sample-benchmarks.svg', format='svg', bbox_inches='tight')
fig.savefig(out / 'edge-sample-benchmarks.png', format='png', dpi=180, bbox_inches='tight')
plt.close(fig)

# Deterministic Gemini planning from observed AI Studio baseline (2026-12-17)
# Source: AI Studio rate-limit page (Free tier), model row: Gemini 3.8 Flash Lite TTS
# Observed limits: RPM 3, TPM 10K, RPD 10 (usage at capture not used as baseline)
rpm, tpm, rpd = 3, 10000, 10
scenarios = ['1 short\nnarration', '10-step\nwalkthrough', '20 demo\nclips/day', '30-voice\naudition', '5-voice\naudition']
requests = [1, 10, 20, 30, 5]
fits = [r <= rpd for r in requests]
minutes = [int(np.ceil(r / rpm)) for r in requests]
colors = ['#2E7D5B' if ok else '#C94A4A' for ok in fits]
notes = [f"{r} req\n{'fits RPD' if ok else 'over RPD'}\n{m} min@RPM" for r, ok, m in zip(requests, fits, minutes)]

fig, ax = plt.subplots(figsize=(9.2, 4.2), constrained_layout=True)
bars = ax.bar(scenarios, requests, color=colors)
ax.axhline(rpd, color='#C97B2A', linestyle='--', linewidth=1.2, label=f'RPD limit = {rpd}')
ax.axhline(rpm, color='#5B8DEF', linestyle=':', linewidth=1.2, label=f'RPM limit = {rpm}')
ax.set_title('Gemini 3.8 Flash Lite TTS capacity (observed baseline: RPM 3, TPM 10K, RPD 10; Free tier, 2026-12-17)', fontsize=10, fontweight='bold')
ax.set_ylabel('TTS requests (count)')
ax.bar_label(bars, labels=notes, fontsize=7.5)
ax.set_ylim(0, 36)
ax.legend(fontsize=8, loc='upper right')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.tick_params(axis='x', labelsize=8)
fig.text(0.5, -0.04, 'Source: AI Studio rate-limit page (Free tier) observed via connected browser session on 2026-12-17. Baseline is account/project/model specific; recheck your own page.', ha='center', fontsize=6.8, color='#444444')
fig.savefig(out / 'gemini-free-tier-planning.svg', format='svg', bbox_inches='tight')
fig.savefig(out / 'gemini-free-tier-planning.png', format='png', dpi=180, bbox_inches='tight')
plt.close(fig)

print('ok')
print(out)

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

# Illustrative Gemini planning (NOT measured account limits)
scenarios = ['1 short\nnarration', '10-step\nwalkthrough', '20 demo\nclips/day', '30-voice\naudition', '5-voice\naudition']
requests = [1, 10, 20, 30, 5]
notes = ['1 req', '10 req', '20 req\n+ retries', '30 req', '5 req']

fig, ax = plt.subplots(figsize=(8.5, 3.8), constrained_layout=True)
bars = ax.bar(scenarios, requests, color=['#2E7D5B', '#3558A8', '#3558A8', '#C97B2A', '#2E7D5B'])
ax.set_title('Gemini TTS request planning by scenario (deterministic counts; apply your RPM/RPD baseline)', fontsize=10.5, fontweight='bold')
ax.set_ylabel('TTS requests (count)')
ax.bar_label(bars, labels=notes, fontsize=8)
ax.set_ylim(0, 36)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.tick_params(axis='x', labelsize=8)
fig.text(0.5, -0.03, 'Request counts are deterministic per scenario. Your actual capacity depends on your project baseline (RPM/TPM/RPD) in AI Studio. Retries/failures may add requests.', ha='center', fontsize=7, color='#444444')
fig.savefig(out / 'gemini-free-tier-planning.svg', format='svg', bbox_inches='tight')
fig.savefig(out / 'gemini-free-tier-planning.png', format='png', dpi=180, bbox_inches='tight')
plt.close(fig)

print('ok')
print(out)

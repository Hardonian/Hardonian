#!/usr/bin/env python3
"""Generate cohesive 1280x640 OpenGraph social preview cards (SVG + PNG)
for Hardonian's 6 pinned repositories and the Interactive Proof Hub.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OG_DIR = ROOT / "assets" / "og"

CARDS = [
    {
        "slug": "hardonia-hub",
        "eyebrow": "HARDONIA // INTERACTIVE PROOF & ARCHITECTURE HUB",
        "title": "Scott Hardie",
        "subtitle": "Deterministic boundaries around probabilistic models: PostgreSQL FORCE RLS, Lean 4.36.0 proofs, OpenXLA/PJRT compilers.",
        "accent": "#38bdf8",
        "accent_soft": "#7dd3fc",
        "pill_bg": "#0b1e30",
        "metrics": [
            ("LEAN 4.36.0", "1,052 thms · 0 sorry"),
            ("ML COMPILERS", "XLAxiom v3.3 · PJRT v0.2"),
            ("LIVE TENANCY", "Settler.dev · FORCE RLS"),
        ],
        "footer": "hardonian.github.io/Hardonian  ·  github.com/Hardonian",
    },
    {
        "slug": "UNIFORM",
        "eyebrow": "04 · PROVE // LEAN 4.36.0 & EXACT ARITHMETIC",
        "title": "UNIFORM",
        "subtitle": "Machine-checked formalization of Cardozo (arXiv:2612.27766v1): uniform equilibrium in finite n-player absorbing & quitting games.",
        "accent": "#c084fc",
        "accent_soft": "#d8b4fe",
        "pill_bg": "#1e1333",
        "metrics": [
            ("CARDOZO PROOF", "19 modules · 30,835 LOC"),
            ("VERIFIED SCOPE", "572 Cardozo · 0 sorry"),
            ("AXIOM GATE", "propext · Choice · Quot"),
        ],
        "footer": "github.com/Hardonian/UNIFORM  ·  Lean 4.36.0 · Python · Rust",
    },
    {
        "slug": "XLAxiom",
        "eyebrow": "03 · VERIFY // BIT-EXACT ML COMPILER FORENSICS",
        "title": "XLAxiom",
        "subtitle": "6-crate zero-dep Rust 0-ULP HLO/Shardy e-graph verifier, FP8/subnormal abstract interpreter, and zero-code pytest forensics.",
        "accent": "#818cf8",
        "accent_soft": "#a5b4fc",
        "pill_bg": "#151936",
        "metrics": [
            ("RUST CORE", "6 crates · 0-dep · Miri"),
            ("PRECISION", "0-ULP · FP8 E4M3/E5M2"),
            ("DISTRIBUTION", "v3.3.0 · PyPI xlaxiom"),
        ],
        "footer": "github.com/Hardonian/XLAxiom  ·  hardonian.github.io/XLAxiom",
    },
    {
        "slug": "pjrt-xdna2-rs",
        "eyebrow": "03 · COMPILE // OPENXLA PJRT & NPU KERNEL",
        "title": "pjrt-xdna2-rs",
        "subtitle": "Miri-verified OpenXLA PJRT v0.56 C-ABI plugin, 6-pass StableHLO-to-MLIR-AIE compiler, and #![no_std] AMD XDNA 2 SRAM kernel.",
        "accent": "#60a5fa",
        "accent_soft": "#93c5fd",
        "pill_bg": "#0f1e36",
        "metrics": [
            ("ABI SAFETY", "PJRT v0.56 · Miri clean"),
            ("KERNEL CORE", "#![no_std] XDNA 2 SRAM"),
            ("ATTESTATION", "v0.2.0 · Ed25519 receipts"),
        ],
        "footer": "github.com/Hardonian/pjrt-xdna2-rs  ·  Rust (no_std) · MLIR-AIE",
    },
    {
        "slug": "Settler",
        "eyebrow": "05 · RECONCILE // KERNEL TENANT ISOLATION",
        "title": "Settler",
        "subtitle": "Multi-tenant reconciliation engine binding session JWT claims directly into PostgreSQL FORCE RLS with SHA-256 replay envelopes.",
        "accent": "#34d399",
        "accent_soft": "#6ee7b7",
        "pill_bg": "#08241c",
        "metrics": [
            ("ISOLATION", "Postgres FORCE RLS"),
            ("PRODUCTION", "Live at Settler.dev"),
            ("ASSURANCE", "v1.6.0 · 20+ CI gates"),
        ],
        "footer": "github.com/Hardonian/Settler  ·  settler.dev",
    },
    {
        "slug": "ReadyLayer",
        "eyebrow": "02 · CONTROL // OUT-OF-BAND MCP POLICY GATEWAY",
        "title": "ReadyLayer",
        "subtitle": "Deterministic authorization outside the model: unprivileged planners emit intent while external gateways mint single-use SHA-256 tokens.",
        "accent": "#38bdf8",
        "accent_soft": "#7dd3fc",
        "pill_bg": "#0b1e30",
        "metrics": [
            ("AUTH MODEL", "Single-use SHA-256"),
            ("BOUNDARY", "Out-of-band MCP proxy"),
            ("DEPLOYMENT", "ready-layer.vercel.app"),
        ],
        "footer": "github.com/Hardonian/ReadyLayer  ·  TypeScript · MCP",
    },
    {
        "slug": "TokenGoblin",
        "eyebrow": "01 · OBSERVE // SUB-MILLISECOND LLM FINOPS",
        "title": "TokenGoblin",
        "subtitle": "High-throughput Go LLM stream ingestion, per-tenant hard spend circuit breakers, and deterministic fallback model routing.",
        "accent": "#2dd4bf",
        "accent_soft": "#5eead4",
        "pill_bg": "#082124",
        "metrics": [
            ("INGESTION", "< 1 ms Go stream path"),
            ("SPEND GUARD", "Hard tenant breakers"),
            ("TELEMETRY", "OpenTelemetry · CI pass"),
        ],
        "footer": "github.com/Hardonian/TokenGoblin  ·  Go · OpenTelemetry",
    },
]


def _wrap_text(text: str, max_chars: int = 62) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur: list[str] = []
    length = 0
    for w in words:
        add = len(w) + (1 if cur else 0)
        if cur and length + add > max_chars:
            lines.append(" ".join(cur))
            cur = [w]
            length = len(w)
        else:
            cur.append(w)
            length += add
    if cur:
        lines.append(" ".join(cur))
    return lines[:3]


def render_og_svg(card: dict) -> str:
    accent = card["accent"]
    accent_soft = card["accent_soft"]
    pill_bg = card["pill_bg"]
    sub_lines = _wrap_text(card["subtitle"], max_chars=64)
    sub_xml = "\n".join(
        f'  <text x="72" y="{268 + i * 38}" class="sans" fill="#cbd5e1" font-size="25" font-weight="500">{escape(line)}</text>'
        for i, line in enumerate(sub_lines)
    )

    metric_boxes: list[str] = []
    for idx, (label, val) in enumerate(card["metrics"]):
        x = 72 + idx * 384
        metric_boxes.append(
            f"""  <g transform="translate({x}, 418)">
    <rect width="360" height="114" rx="14" fill="{pill_bg}" stroke="{accent}" stroke-width="1.8" stroke-opacity="0.75"/>
    <text x="24" y="42" class="mono" fill="{accent_soft}" font-size="14" font-weight="800" letter-spacing="1.6">{escape(label)}</text>
    <text x="24" y="84" class="sans" fill="#f8fafc" font-size="23" font-weight="800">{escape(val)}</text>
  </g>"""
        )

    metrics_xml = "\n".join(metric_boxes)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="640" viewBox="0 0 1280 640" role="img" aria-label="{escape(card['title'])}">
  <defs>
    <style>
      .sans {{ font-family: 'Segoe UI', system-ui, -apple-system, Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: Consolas, 'Cascadia Mono', 'SFMono-Regular', Menlo, monospace; }}
    </style>
    <linearGradient id="og-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#060a12"/>
      <stop offset="55%" stop-color="#0d1422"/>
      <stop offset="100%" stop-color="#070c16"/>
    </linearGradient>
    <radialGradient id="og-glow" cx="84%" cy="18%" r="48%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#060a12" stop-opacity="0"/>
    </radialGradient>
    <pattern id="og-grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#1e293b" stroke-width="1" stroke-opacity="0.5"/>
    </pattern>
  </defs>

  <rect width="1280" height="640" fill="url(#og-bg)"/>
  <rect width="1280" height="640" fill="url(#og-glow)"/>
  <rect width="1280" height="640" fill="url(#og-grid)"/>
  <rect x="0" y="0" width="1280" height="8" fill="{accent}"/>
  <rect x="20" y="20" width="1240" height="600" rx="22" fill="none" stroke="#263348" stroke-width="2"/>

  <!-- Eyebrow -->
  <g transform="translate(72, 92)">
    <circle cx="8" cy="-6" r="6" fill="{accent}"/>
    <text x="28" y="0" class="mono" fill="{accent_soft}" font-size="17" font-weight="800" letter-spacing="2.4">{escape(card['eyebrow'])}</text>
  </g>

  <!-- Corner Mark -->
  <g transform="translate(1062, 62)">
    <rect width="146" height="44" rx="10" fill="#0f172a" stroke="#334155" stroke-width="1.6"/>
    <text x="73" y="29" class="mono" fill="#f8fafc" font-size="18" font-weight="800" text-anchor="middle" letter-spacing="1.6">H&gt;_ LAB</text>
  </g>

  <!-- Main Title -->
  <text x="70" y="200" class="sans" fill="#f8fafc" font-size="78" font-weight="800" letter-spacing="-2.4">{escape(card['title'])}</text>

  <!-- Subtitle -->
{sub_xml}

  <!-- Metrics -->
{metrics_xml}

  <!-- Footer -->
  <line x1="72" y1="564" x2="1208" y2="564" stroke="#1e293b" stroke-width="1.5"/>
  <text x="72" y="596" class="mono" fill="#94a3b8" font-size="16" font-weight="700">{escape(card['footer'])}</text>
  <text x="1208" y="596" class="mono" fill="{accent_soft}" font-size="15" font-weight="700" text-anchor="end">PUBLIC VERIFIED ARTIFACT</text>
</svg>
"""


def find_chrome() -> str | None:
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        shutil.which("chrome"),
        shutil.which("google-chrome"),
        shutil.which("chromium"),
    ]
    for c in candidates:
        if c and Path(c).exists():
            return str(c)
    return None


def rasterize_svg_to_png(chrome: str, svg_path: Path, png_path: Path) -> None:
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".html", encoding="utf-8", delete=False
    ) as tmp:
        tmp.write(
            f'<!DOCTYPE html><html><body style="margin:0;padding:0;overflow:hidden;background:#060a12;">'
            f'<img src="{svg_path.resolve().as_uri()}" width="1280" height="640" style="display:block;"/>'
            f"</body></html>"
        )
        html_path = Path(tmp.name)
    try:
        subprocess.run(
            [
                chrome,
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                "--window-size=1280,640",
                f"--screenshot={png_path.resolve()}",
                html_path.resolve().as_uri(),
            ],
            check=True,
            capture_output=True,
            timeout=30,
        )
    finally:
        html_path.unlink(missing_ok=True)


def main() -> int:
    OG_DIR.mkdir(parents=True, exist_ok=True)
    chrome = find_chrome()
    for card in CARDS:
        svg_path = OG_DIR / f"{card['slug']}.svg"
        svg_path.write_text(render_og_svg(card), encoding="utf-8")
        if chrome:
            png_path = OG_DIR / f"{card['slug']}.png"
            rasterize_svg_to_png(chrome, svg_path, png_path)
            print(f"generated {svg_path.name} + {png_path.name} ({png_path.stat().st_size:,} bytes)")
        else:
            print(f"generated {svg_path.name} (no headless browser found for PNG)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

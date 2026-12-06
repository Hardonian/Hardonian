// SPDX-License-Identifier: MIT
// Non-destructively aggregates ATTRIBUTION.md entries across Hardonian repos into README.md.

import { readFile, writeFile } from 'node:fs/promises';

const OWNER = 'Hardonian';
const REPOS = [
  'Zeo',
  'AgentAxiom',
  'argon-engine',
  'axiom-edge-lab',
  'pjrt-xdna2-rs',
  'XLAxiom',
  'nlu-mobile-masterclass',
  'compliance-passport-engine',
  'hardonia-futureos-intel',
  'hardonian-core',
  'hardonian-forge',
];

const START = '<!-- HARDONIAN-OSS-CREDITS:START -->';
const END = '<!-- HARDONIAN-OSS-CREDITS:END -->';
const token = process.env.GITHUB_TOKEN ?? '';

async function fetchAttributionLines(repo) {
  const url = `https://raw.githubusercontent.com/${OWNER}/${repo}/main/ATTRIBUTION.md`;
  const headers = token ? { Authorization: `Bearer ${token}` } : {};
  try {
    const res = await fetch(url, { headers, signal: AbortSignal.timeout(8_000) });
    if (!res.ok) return [];
    const text = await res.text();
    return text
      .split('\n')
      .map((l) => l.trim())
      .filter((l) => l.startsWith('- **'));
  } catch {
    return [];
  }
}

const allLines = new Set();
for (const repo of REPOS) {
  const lines = await fetchAttributionLines(repo);
  for (const line of lines) allLines.add(line);
}

if (allLines.size === 0) {
  console.log('[INFO] No upstream ATTRIBUTION.md entries fetched; skipping README update.');
  process.exit(0);
}

const sorted = [...allLines].sort((a, b) => a.localeCompare(b));
const block = `${START}
---

## Built With Respect — Upstream Open-Source Credits

Auto-aggregated from \`ATTRIBUTION.md\` across active Hardonian repositories (all SPDX headers and upstream licenses preserved in-repo):

${sorted.join('\n')}
${END}`;

const existing = await readFile('README.md', 'utf8');
if (!existing.includes(START) || !existing.includes(END)) {
  console.error('[FAIL-CLOSED] Marker comments not found in README.md. Aborting to protect custom content.');
  process.exit(1);
}

const updated = existing.replace(new RegExp(`${START}[\\s\\S]*?${END}`, 'm'), block);
if (updated !== existing) {
  await writeFile('README.md', updated, 'utf8');
  console.log(`[OK] Updated README.md with ${sorted.length} deduplicated OSS credits.`);
} else {
  console.log('[INFO] README.md OSS credits already up to date.');
}

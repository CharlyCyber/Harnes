#!/usr/bin/env node
// Harnes adapter: bounded offline renders from a fixed, vendored effect selection.
import { mkdirSync, writeFileSync, copyFileSync, realpathSync } from 'node:fs';
import { dirname, resolve, relative, isAbsolute, basename, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { createFrame, clearFrame, createFx, composite, backdrop, hex } from './vendor/src/core/index.js';
import { encodePNG } from './vendor/tools/lib/png.mjs';
import * as campfire from './vendor/src/fx/fire/campfire.js';
import * as snow from './vendor/src/fx/weather/snow.js';
import * as dissolve from './vendor/src/fx/transitions/pixel-dissolve.js';

const HERE = realpathSync(dirname(fileURLToPath(import.meta.url)));
const CANON = realpathSync(resolve(HERE, '../../../..'));
const EFFECTS = { 'fire/campfire': campfire, 'weather/snow': snow, 'transitions/pixel-dissolve': dissolve };
const UPSTREAM = '5294518ce7c72e48b6100a744596e0acf57f2826';

function integer(value, min, max, name) {
  const n = Number(value);
  if (value === undefined || !String(value).trim() || !Number.isInteger(n) || n < min || n > max) {
    throw new Error(`${name}: expected integer ${min}..${max}`);
  }
  return n;
}
function within(path, parent) {
  const rel = relative(parent, path);
  return rel === '' || (!isAbsolute(rel) && rel !== '..' && !rel.startsWith('..' + (process.platform === 'win32' ? '\\' : '/')));
}
function parse(args) {
  const options = {};
  const allowed = new Set(['effect', 'out', 'format', 'fps', 'seconds', 'seed', 'scale', 'palette', 'background']);
  for (let i = 0; i < args.length; i += 2) {
    const name = args[i].slice(2);
    if (!args[i].startsWith('--') || !allowed.has(name) || name in options || args[i + 1] === undefined) {
      throw new Error(`Invalid or duplicate option: ${args[i]}`);
    }
    options[name] = args[i + 1];
  }
  if (!Object.hasOwn(EFFECTS, options.effect)) throw new Error('Unknown effect; use --list');
  if (!options.out) throw new Error('--out must name a NEW directory outside the canon, with an existing parent');
  const mod = EFFECTS[options.effect];
  const format = options.format ?? 'frames';
  if (!['frames', 'mp4', 'gif'].includes(format)) throw new Error('format: frames, mp4 or gif');
  const fps = integer(options.fps ?? 12, 1, 60, 'fps');
  const seconds = Number(options.seconds ?? mod.meta.duration);
  if (!Number.isFinite(seconds) || seconds <= 0 || seconds > 20 || seconds * fps > 600) {
    throw new Error('seconds: > 0 and <= 20, at most 600 frames');
  }
  if (!mod.meta.loop && seconds > mod.meta.duration) throw new Error('One-shot duration cannot exceed effect duration');
  const scale = integer(options.scale ?? 1, 1, 8, 'scale');
  if (format === 'frames' && scale !== 1) throw new Error('Frame exports use native pixels; apply integer scaling in the compositor');
  const seed = integer(options.seed ?? 1, 0, 2147483647, 'seed');
  const background = options.background ?? (format === 'mp4' ? 'black' : 'transparent');
  if (!['transparent', 'black', 'scene'].includes(background)) throw new Error('background: transparent, black or scene');
  if (format === 'mp4' && background === 'transparent') throw new Error('MP4/H.264 has no alpha; choose black or scene, or export PNG frames');
  let palette;
  if (options.palette !== undefined) {
    palette = options.palette.split(',');
    if (palette.length < 2 || palette.length > 16 || palette.some(c => !/^#(?:[0-9a-f]{3}|[0-9a-f]{6})$/i.test(c))) {
      throw new Error('palette: 2..16 comma-separated #RGB or #RRGGBB colors');
    }
  }
  // Resolve parent symlinks before checking containment; mkdir below refuses existing
  // directories, symlinks and dangling symlinks. This is not an OS security boundary.
  const requested = resolve(options.out);
  const out = join(realpathSync(dirname(requested)), basename(requested));
  if (within(out, CANON)) throw new Error('Output inside the canon is forbidden');
  return { mod, effect: options.effect, format, fps, seconds, scale, seed, background, palette, out };
}
function ffmpeg(args) {
  const result = spawnSync('ffmpeg', args, { encoding: 'utf8', timeout: 120000, maxBuffer: 1024 * 1024, windowsHide: true });
  if (result.error) throw new Error(`FFmpeg unavailable or timed out (${result.error.code}); install separately with permission`);
  if (result.status !== 0) throw new Error(`FFmpeg failed (${result.status}): ${(result.stderr ?? '').slice(-2000)}`);
}
function main() {
  const args = process.argv.slice(2);
  if (args.length === 1 && args[0] === '--list') {
    console.log(Object.keys(EFFECTS).join('\n'));
    return;
  }
  if (args.length === 0 || (args.length === 1 && args[0] === '--help')) {
    console.log('node export.mjs --effect ID --out NEW_DIRECTORY [--format frames|mp4|gif] [--fps 12] [--seconds N] [--seed 1] [--scale 1..8] [--background transparent|black|scene] [--palette "#123,#abcdef"]\nUse --list for the included effects. Node 18+. FFmpeg is optional for MP4/GIF only. No install or network operations.');
    return;
  }
  const o = parse(args);
  // Missing encoder must fail before creating output, never silently omit the video.
  if (o.format !== 'frames') ffmpeg(['-version']);
  mkdirSync(o.out); // Exclusive new output directory. Never use recursive or overwrite.
  const [w, h] = o.mod.meta.size, [x, y] = o.mod.meta.origin;
  const frame = createFrame(w, h), pixels = new Uint8ClampedArray(w * h * 4);
  const fx = createFx(o.mod, { x, y, seed: o.seed, ...(o.palette ? { palette: o.palette } : {}) });
  const bg = o.background === 'transparent' ? null : o.background === 'black' ? hex('#000000') : backdrop(o.mod.meta.bg, w, h, y);
  const n = Math.max(1, Math.round(o.seconds * o.fps));
  const frames = [];
  for (let i = 0; i < n; i++) {
    if (i) fx.update(1 / o.fps);
    clearFrame(frame);
    fx.draw(frame);
    const png = encodePNG(w, h, composite(frame, pixels, bg));
    const file = `frame-${String(i).padStart(4, '0')}.png`;
    writeFileSync(join(o.out, file), png, { flag: 'wx' });
    frames.push({ file, sha256: createHash('sha256').update(png).digest('hex') });
  }
  copyFileSync(join(HERE, 'vendor/LICENSE'), join(o.out, 'LICENSE-pixelfx.txt'));
  copyFileSync(join(HERE, 'vendor/NOTICE.md'), join(o.out, 'NOTICE-pixelfx.md'));
  // A manifest is only written on complete success. Partial output is left for
  // inspection after failure; it is never silently deleted or retried in place.
  if (o.format !== 'frames') {
    const scaledW = w * o.scale, scaledH = h * o.scale;
    const scaleFilter = `scale=${scaledW}:${scaledH}:flags=neighbor`;
    const filter = o.format === 'mp4'
      ? `${scaleFilter},pad=ceil(iw/2)*2:ceil(ih/2)*2:0:0:black,format=yuv420p`
      : `${scaleFilter},split[a][b];[a]palettegen=reserve_transparent=1[p];[b][p]paletteuse=dither=none`;
    const encode = o.format === 'mp4' ? ['-c:v', 'libx264', '-crf', '14', '-movflags', '+faststart'] : ['-loop', '0'];
    ffmpeg(['-v', 'error', '-nostdin', '-n', '-framerate', String(o.fps), '-start_number', '0', '-i',
      join(o.out, 'frame-%04d.png'), '-vf', filter, ...encode, join(o.out, `anim.${o.format}`)]);
  }
  const manifest = { upstream: UPSTREAM, effect: o.effect, width: w, height: h, fps: o.fps,
    duration: n / o.fps, frames, seed: o.seed, palette: o.palette ?? null, background: o.background,
    format: o.format, videoScale: o.format === 'frames' ? null : o.scale,
    video: o.format === 'frames' ? null : `anim.${o.format}`, audio: false };
  writeFileSync(join(o.out, 'render.json'), JSON.stringify(manifest, null, 2) + '\n', { flag: 'wx' });
  console.log(`Rendered ${n} frames: ${o.out}`);
}
try { main(); } catch (error) { console.error(error.message); process.exitCode = 1; }

// Entry for news-image-20261129: copies the bundled entry.png to the output dir,
// after self-checking the PNG signature, IHDR size, and every chunk's CRC32.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const srcPath = join(process.cwd(), "entry.png");
const dstPath = join(outDir, "entry.png");

function warn(msg: string): void {
  process.stderr.write("warning: " + msg + "\n");
}

// CRC32 (PNG polynomial 0xEDB88320), table built once.
const crcTable = new Uint32Array(256);
for (let n = 0; n < 256; n++) {
  let c = n;
  for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  crcTable[n] = c >>> 0;
}
function crc32(buf: Buffer, start: number, end: number): number {
  let c = 0xffffffff;
  for (let i = start; i < end; i++) c = crcTable[(c ^ buf[i]) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}

const data = readFileSync(srcPath);

// PNG signature: 89 50 4E 47 0D 0A 1A 0A
const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
let isPng = data.length >= 8;
for (let i = 0; i < 8 && isPng; i++) {
  if (data[i] !== sig[i]) isPng = false;
}
if (!isPng) {
  warn("entry.png does not start with a PNG signature");
} else {
  const w = data.readUInt32BE(16);
  const h = data.readUInt32BE(20);
  if (w > 1024 || h > 1024) {
    warn(`image is ${w}x${h}, over the 1024x1024 limit`);
  }
  // Walk every chunk: 4-byte length, 4-byte type, data, 4-byte CRC.
  let off = 8;
  let sawIend = false;
  while (off + 12 <= data.length) {
    const len = data.readUInt32BE(off);
    const type = data.toString("ascii", off + 4, off + 8);
    const end = off + 8 + len;
    if (end + 4 > data.length) {
      warn(`chunk ${type} at ${off} runs past end of file`);
      break;
    }
    const stored = data.readUInt32BE(end);
    if (crc32(data, off + 4, end) !== stored) {
      warn(`chunk ${type} at ${off} has a bad CRC32`);
    }
    if (type === "IEND") {
      sawIend = true;
      break;
    }
    off = end + 4;
  }
  if (!sawIend) warn("no IEND chunk found");
}
if (data.length > 1048576) {
  warn(`image is ${data.length} bytes, over the 1 MiB limit`);
}

mkdirSync(outDir, { recursive: true });
writeFileSync(dstPath, data);

# `compat/wav` — card CUSTOM_SOUND WAV shutter sound external adapter

> **Experimental / optional.** Adds card-based custom WAV shutter sounds to a
> z8-extended C 4.71 (`04.71.p3`) build. Off by default; enable with
> `--with-wav <checkout>`.

## What it adds

- Shutter sound type **`Load WAV from card`** in Camera sounds → Type, with up to
  20 WAV files scanned from `CUSTOM_SOUND/` on the card (`CUS` display / M2SND
  persistence), original A–E sounds retained.
- 48 kHz stereo 16-bit PCM RIFF WAV, up to 1.5 s (max 288,000 PCM bytes).
- z8x text chain compatibility: the card-WAV non-WAV label replay branch is
  retargeted to the build's current menu-text handler (`live_ui_menu_text`, or the
  SPAF text gate when `--with-spaf` is also enabled).

## Origin

- Upstream: [PIPA12344/z8-card-wav](https://github.com/PIPA12344/z8-card-wav)
  (`GPL-3.0-only`; derived from `s3lemming/z9-firmware-patch`). The unmodified
  external checkout is read only at build time; no upstream source or binary is
  checked into this repository.

## Usage

```bash
git clone https://github.com/PIPA12344/z8-card-wav.git /tmp/z8-card-wav
python3 -B build.py \
  --stock /path/to/Z_8_0311.bin \
  --output-dir build/z8-extended-wav \
  --profile full \
  --with-wav /tmp/z8-card-wav \
  --version 04.71 --tag p3
```

`--with-wav` may be combined with `--with-spaf`; the card-WAV layer is applied
first and the single-point AF adapter chains to its label hook.  For the
prebuilt D9 Unified Diag package, see [`../d9/`](../d9/README.md), which
composes SPAF + WAV with the D9-specific SPAF bank relocation and grown-EG
re-stamping.

## How it works

- The upstream card-WAV builder appends its ~19 KB adapter at `0x44F6C000` and
  grows the EG module from 81,807,711 B to 81,856,247 B. `compat/wav` temporarily
  restores the stock `0x4032E130` instruction for the upstream preimage check,
  then repoints the non-WAV label branch to the build's text handler.
- The grown EG is packed with a variable-length packer (`pack_grown`) that keeps
  the other four package modules byte-identical.
- The bootguard build id is recomputed over the grown MAIN.
- Requires the external project's LLVM path (`clang`/`lld`); the z8-extended
  build's LLVM bin directory is passed automatically.

## Validation status / limitations

- Built and package-readback tested locally with full-profile builds (WAV only and
  WAV + SPAF): EG grows to 81,856,247 B and all other package modules remain
  unchanged.
- Not validated on a real Z8 or with QEMU audio-path tests. The upstream project
  itself has offline validation only.
- Live Photo custom shutter sound may be limited to about 1.3 s on D6/K5 builds;
  normal photos are not limited. This adapter reuses the upstream source; verify
  the actual limit on hardware.
- `verify.py --check-package` assumes the fixed 81,807,709-byte MAIN; grown
  card-WAV packages need the compat/wav `read_grown` reader (or a future generic
  variable-EG verifier).
- Keep the official stock firmware for rollback.

## License

GPL-3.0-only. Card-WAV upstream and this adapter are GPL-3.0-only; retain the
upstream NOTICE / `s3lemming` attribution. See [NOTICE.md](NOTICE.md).

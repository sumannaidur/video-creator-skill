"""Read-only audio asset profiling; JSON to stdout, no asset modifications.

    python -I profile_audio.py asset.wav

Levels are full-scale sample RMS and sample peak, not LUFS or true peak.
Measure all decoded channels and a separate FFmpeg mono fold for spatial assets.
"""
import argparse
import array
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys


def db(value):
    return round(20 * math.log10(value), 3) if value > 0 else None


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def levels(path, channels, rate, mono=False):
    args = ['ffmpeg', '-nostdin', '-v', 'error', '-i', str(path),
            '-map', '0:a:0', '-vn', '-sn', '-dn']
    if mono:
        args += ['-ac', '1']
    args += ['-c:a', 'pcm_f32le', '-f', 'f32le', '-']
    count = 0
    energy = peak = 0.0
    with subprocess.Popen(args, stdout=subprocess.PIPE) as proc:
        while True:
            raw = proc.stdout.read(65536)
            if not raw:
                break
            samples = array.array('f')
            samples.frombytes(raw)
            if sys.byteorder != 'little':
                samples.byteswap()
            if not all(math.isfinite(x) for x in samples):
                raise ValueError('Non-finite decoded audio sample')
            count += len(samples)
            energy += math.fsum(x*x for x in samples)
            peak = max(peak, max(map(abs, samples)))
        if proc.wait():
            raise RuntimeError('FFmpeg audio decode failed')
    if not count or count % channels:
        raise ValueError('Empty or incomplete decoded audio')
    return dict(rms_dbfs=db(math.sqrt(energy/count)), sample_peak_dbfs=db(peak),
                frames=count//channels, seconds=round(count/channels/rate, 9),
                digitally_silent=peak == 0)


def profile(path):
    path = Path(path).resolve(strict=True)
    before = digest(path)
    info = json.loads(subprocess.check_output([
        'ffprobe', '-v', 'error', '-select_streams', 'a:0',
        '-show_entries', 'stream=sample_rate,channels', '-of', 'json', str(path)]))
    if not info.get('streams'):
        raise ValueError('No audio stream')
    stream = info['streams'][0]
    rate, channels = int(stream['sample_rate']), int(stream['channels'])
    native = levels(path, channels, rate)
    mono = levels(path, 1, rate, mono=True) if channels != 1 else native.copy()
    if digest(path) != before:
        raise ValueError('Source changed during profiling')
    return dict(schema='video-creator.audio-profile', version=1, sha256=before,
                sample_rate=rate, channels=channels, native=native, mono=mono)


def estimated_spatial_rms(mono_rms_dbfs, gain_db, distance):
    """Constant distance, equal-power pan; stereo RMS averaged over channels.

    Excludes fades, trimming, ducking, master processing and other layers.
    Returns None for digital silence. Not a perceptual quality threshold.
    """
    if not math.isfinite(gain_db) or not -80 <= gain_db <= 0:
        raise ValueError('Spatial gain outside -80..0 dB')
    if not math.isfinite(distance) or not 1 <= distance <= 100:
        raise ValueError('Distance outside 1..100')
    if mono_rms_dbfs is None:
        return None
    if not math.isfinite(mono_rms_dbfs):
        raise ValueError('Non-finite source level')
    return round(mono_rms_dbfs + gain_db - 20*math.log10(distance) - 10*math.log10(2), 3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('asset', type=Path)
    args = parser.parse_args()
    print(json.dumps(profile(args.asset), indent=2, allow_nan=False))


if __name__ == '__main__':
    main()

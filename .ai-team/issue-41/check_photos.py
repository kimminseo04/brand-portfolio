"""#41 check: the 20 SLOW SUPPER photos keep name, pixel size and JPEG format, and were actually replaced.

Usage (repo root):  python3 .ai-team/issue-41/check_photos.py [BASE_REV]
BASE_REV defaults to a68e881 (round-1 commit, before any photo change).
Prints one line per file; exit code 1 if any file is missing, resized, not JPEG, or unchanged.
"""
import hashlib
import io
import subprocess
import sys

from PIL import Image

SIZES = {
    'm00_main_still_life': (1254, 1254), 'm01_hero_still_life': (1254, 1254),
    'm02_still_candle': (1254, 1254), 'm07_grid_b': (1254, 1254),
    'm03_supper_banner': (1254, 1254), 'm03_supper_top': (1122, 1402),
    'm11_supper_bright': (1254, 1254), 'm04_plate_macro': (1122, 1402),
    'm04_supper_detail': (1122, 1402),
    'm08_set_dinner': (1400, 1200), 'm08_set_dessert': (1400, 1200), 'm08_set_bowl': (1400, 1200),
    'm08_set_mug': (1400, 1200), 'm08_set_rice': (1400, 1200), 'm08_set_oval': (1400, 1200),
    'm08_set_group': (2000, 1125),
    'm09_glaze_ivory': (460, 460), 'm09_glaze_celadon': (460, 460),
    'm20_studio_after': (1080, 1350), 'm21_supper_after': (1080, 1350),
}


def old_bytes(rev, path):
    try:
        return subprocess.run(['git', 'show', '%s:%s' % (rev, path)], capture_output=True, check=True).stdout
    except subprocess.CalledProcessError:
        return None


def main():
    rev = sys.argv[1] if len(sys.argv) > 1 else 'a68e881'
    bad = 0
    for name, want in SIZES.items():
        path = 'assets/muon/%s.jpg' % name
        try:
            data = open(path, 'rb').read()
        except OSError:
            print('MISSING  %s' % path); bad += 1; continue
        im = Image.open(io.BytesIO(data))
        problems = []
        if im.format != 'JPEG':
            problems.append('format %s' % im.format)
        if im.size != want:
            problems.append('size %dx%d, want %dx%d' % (im.size + want))
        if im.mode != 'RGB':
            problems.append('mode %s' % im.mode)
        old = old_bytes(rev, path)
        if old is not None and hashlib.sha1(old).digest() == hashlib.sha1(data).digest():
            problems.append('unchanged since %s' % rev)
        print(('OK       ' if not problems else 'FAIL     ') + name + ('' if not problems else '  - ' +'; '.join(problems)))
        bad += bool(problems)
    print('\n%d/%d ok' % (len(SIZES) - bad, len(SIZES)))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()

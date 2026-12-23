"""Edits the three ad films into finished files:
  exports/video/final/<key>_60s_16x9.mp4   (letterbox, grade, grain, subtitles, end card, warning, sound)
  exports/video/final/<key>_15s_9x16.mp4   (vertical cut)

Per shot it uses exports/video/clips/<ID>.mp4 (a Google Flow clip) when present, else the rendered
exports/video/shots/<ID>_<aspect>.mp4. Music: exports/video/music/<key>.(mp3|wav|m4a) when present, else
an ambient bed only (rain / room tone / waves).

    python3 generators/video/render.py && node tools/video_captions.js && python3 generators/video/assemble.py
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
V = os.path.join(ROOT, 'exports', 'video')
FPS = 24
XF = .5  # dissolve length

GRADE = {
    'nocturne': 'eq=contrast=1.08:saturation=1.08:gamma=.96,colorbalance=rs=.04:bs=-.02:rh=.03:bh=-.03',
    'muon': 'eq=contrast=1.02:saturation=.92:gamma=1.02,colorbalance=rm=.03:bm=-.03:rh=.02',
    'ranok': 'eq=contrast=1.05:saturation=1.02,colorbalance=bs=.04:rh=.03:bh=-.02',
}
BAR = {'nocturne': 138, 'muon': 21, 'ranok': 138}
BED = {
    'nocturne': 'anoisesrc=color=pink:amplitude=.5:seed=3,highpass=f=900,lowpass=f=7000,volume=.22',
    'muon': 'anoisesrc=color=brown:amplitude=.4:seed=5,lowpass=f=400,volume=.06',
    'ranok': 'anoisesrc=color=brown:amplitude=.9:seed=7,lowpass=f=900,tremolo=f=.11:d=.85,volume=.5',
}



# Gemini app (Veo) clips carry a small sparkle mark near the bottom-right corner; blur it out.
# Box as fractions of the frame, measured on a 1280x720 Veo clip (centre about 1160,600).
WATERMARK = {'gemini': (.875, .79, .065, .115)}


def watermark_off(path):
    try:
        out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                              '-of', 'csv=p=0', path], capture_output=True, text=True).stdout.strip().split(',')
        w, h = int(out[0]), int(out[1])
    except Exception:
        return ''
    if w * 9 != h * 16:   # 9:16 clips (Sora/Veo vertical) are handled when one arrives
        return ''
    x, y, bw, bh = WATERMARK['gemini']
    return 'delogo=x=%d:y=%d:w=%d:h=%d,' % (x * w, y * h, bw * w, bh * h)

def src_for(sid, tag):
    vert = os.path.join(V, 'clips', sid + '_9x16.mp4')   # a clip made in 9:16 for the vertical cut wins there
    if tag == '9x16' and os.path.exists(vert):
        return vert, True
    flow = os.path.join(V, 'clips', sid + '.mp4')
    if os.path.exists(flow):
        return flow, True
    return os.path.join(V, 'shots', '%s_%s.mp4' % (sid, tag)), False


def music_for(key):
    for ext in ('mp3', 'wav', 'm4a', 'aac'):
        p = os.path.join(V, 'music', '%s.%s' % (key, ext))
        if os.path.exists(p):
            return p
    return None


def build(f, tag):
    W, H = (1920, 1080) if tag == '16x9' else (1080, 1920)
    if tag == '16x9':
        seq = [(s, s['end'] - s['start']) for s in f['shots']]
    else:
        by = {s['id']: s for s in f['shots']}
        seq = [(by[i], d) for i, d in f['short']]
    inputs, chains, labels = [], [], []
    durs = []
    for k, (s, d) in enumerate(seq):
        dis = tag == '16x9' and k > 0 and ('디졸브' in s['trans'])
        dd = d + (XF if dis else 0)
        durs.append((dd, dis))
        pre = ''
        if s['frame'] != 'END':
            p, is_clip = src_for(s['id'], tag)
            inputs += ['-i', p]
            if is_clip:
                pre = watermark_off(p)
        else:
            inputs += ['-loop', '1', '-t', '%.3f' % dd, '-i', os.path.join(V, 'cards', '%s_end_%s.png' % (f['key'], tag))]
        chains.append('[%d:v]%strim=0:%.3f,setpts=PTS-STARTPTS,fps=%d,scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,setsar=1,format=yuv420p,settb=1/24[s%d]' % (
            k, pre, dd, FPS, W, H, W, H, k))
    # join: concat for cuts, xfade for dissolves
    cur, t = 's0', durs[0][0]
    end_t = None
    for k in range(1, len(seq)):
        dd, dis = durs[k]
        if seq[k][0]['frame'] == 'END':
            end_t = t - XF if dis else t   # letterbox bars stop here so the end card's notice line shows
        if dis:
            chains.append('[%s][s%d]xfade=transition=fade:duration=%.3f:offset=%.3f,settb=1/24[j%d]' % (cur, k, XF, t - XF, k))
            t += dd - XF
        else:
            chains.append('[%s][s%d]concat=n=2:v=1:a=0,settb=1/24[j%d]' % (cur, k, k))
            t += dd
        cur = 'j%d' % k
    total = t
    look = GRADE[f['key']] + ',noise=alls=7:allf=t+u,vignette=angle=PI/5'
    if tag == '16x9':
        b = BAR[f['key']]
        en = (":enable='lt(t,%.3f)'" % end_t) if end_t is not None else ''
        look += ',drawbox=x=0:y=0:w=iw:h=%d:color=black:t=fill%s,drawbox=x=0:y=ih-%d:w=iw:h=%d:color=black:t=fill%s' % (b, en, b, b, en)
    look += ',fade=t=in:st=0:d=0.6,fade=t=out:st=%.3f:d=0.8' % (total - .8)
    chains.append('[%s]%s[g]' % (cur, look))
    # captions
    cur, n_in = 'g', len(seq)
    t0 = 0
    for k, (s, d) in enumerate(seq):
        start = t0
        t0 += durs[k][0] - (XF if durs[k][1] else 0)
        cap = os.path.join(V, 'caps', '%s_%s.png' % (s['id'], tag))
        if s['frame'] == 'END' or not os.path.exists(cap):
            continue
        a, e = start + .25, t0 - .15
        inputs += ['-loop', '1', '-t', '%.3f' % total, '-i', cap]
        chains.append('[%d:v]format=rgba,fade=t=in:st=%.3f:d=0.35:alpha=1,fade=t=out:st=%.3f:d=0.3:alpha=1[c%d]' % (n_in, a, e - .3, n_in))
        chains.append('[%s][c%d]overlay=0:0:enable=\'between(t,%.3f,%.3f)\'[o%d]' % (cur, n_in, a, e, n_in))
        cur = 'o%d' % n_in
        n_in += 1
    # audio: ambient bed (+ music if present)
    inputs += ['-f', 'lavfi', '-t', '%.3f' % total, '-i', BED[f['key']]]
    bed = n_in; n_in += 1
    mus = music_for(f['key'])
    if mus:
        inputs += ['-i', mus]
        chains.append('[%d:a]volume=.55[bd];[%d:a]atrim=0:%.3f,asetpts=PTS-STARTPTS,volume=.9[mu];[bd][mu]amix=inputs=2:duration=first:normalize=0,afade=t=in:d=0.6,afade=t=out:st=%.3f:d=1[aud]' % (
            bed, n_in, total, total - 1))
    else:
        chains.append('[%d:a]afade=t=in:d=1,afade=t=out:st=%.3f:d=1.2[aud]' % (bed, total - 1.2))
    out = os.path.join(V, 'final', '%s_%s_%s.mp4' % (f['key'], '60s' if tag == '16x9' else '15s', tag))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error'] + inputs + ['-filter_complex', ';'.join(chains), '-map', '[%s]' % cur, '-map', '[aud]',
                                                         '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS),
                                                         '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True)
    return out, total, bool(mus)


if __name__ == '__main__':
    films = json.load(open(os.path.join(ROOT, 'docs', 'video', 'storyboard.json'), encoding='utf-8'))
    only = set(sys.argv[1:])
    for f in films:
        if only and f['key'] not in only:
            continue
        for tag in ('16x9', '9x16'):
            out, total, mus = build(f, tag)
            used = [s['id'] for s in f['shots'] if src_for(s['id'], tag)[1]]
            print('%s  %.1fs  music=%s  flow_clips=%s' % (os.path.relpath(out, ROOT), total, mus, used or '-'))

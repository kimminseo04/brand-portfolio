"""Issue #50 check: names/sizes of the 6 MUON before/after photos + contact sheet for Gemini.

usage: python .ai-team/issue-50/check.py [out.png]
  default out: .ai-team/issue-50/contact-sheet.png
Exit code 1 if a file is missing or not 1080x1350 JPEG.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
A = ROOT / "assets" / "muon"
PAIRS = ["m26_dining", "m27_bedroom", "m25_living"]
REFS = ["m05_afterglow_lamp", "m02_still_candle"]
W, H = 432, 540          # 1080x1350 at 40%
LAB = 34
GAP = 12

def font(size):
    for f in ("C:/Windows/Fonts/malgun.ttf", "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()

def main():
    out = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).with_name("contact-sheet.png")
    ok = True
    cells = []
    for p in PAIRS:
        row = []
        for side in ("before", "after"):
            name = f"{p}_{side}.jpg"
            f = A / name
            if not f.exists():
                print(f"MISSING  {name}"); ok = False; row.append((name, None)); continue
            im = Image.open(f)
            good = im.format == "JPEG" and im.size == (1080, 1350)
            print(f"{'OK  ' if good else 'BAD '}     {name}  {im.format} {im.size[0]}x{im.size[1]}")
            ok &= good
            row.append((name, im.convert("RGB")))
        cells.append(row)
    refs = [(f"{r}.jpg (참고)", Image.open(A / f"{r}.jpg").convert("RGB")) for r in REFS]

    cols = 2
    sheet_w = GAP + cols * (W + GAP) + (W + GAP)          # 2 pair columns + 1 ref column
    sheet_h = GAP + len(PAIRS) * (H + LAB + GAP)
    sheet = Image.new("RGB", (sheet_w, sheet_h), (24, 22, 20))
    d = ImageDraw.Draw(sheet)
    ft = font(20)
    for r, row in enumerate(cells):
        y = GAP + r * (H + LAB + GAP)
        for c, (name, im) in enumerate(row):
            x = GAP + c * (W + GAP)
            d.text((x, y + 6), name, fill=(235, 225, 210), font=ft)
            if im is None:
                d.rectangle([x, y + LAB, x + W, y + LAB + H], outline=(200, 60, 60), width=3)
            else:
                sheet.paste(im.resize((W, H), Image.LANCZOS), (x, y + LAB))
    # reference column: square refs, scaled to W
    x = GAP + cols * (W + GAP)
    for i, (name, im) in enumerate(refs):
        y = GAP + i * (H + LAB + GAP)
        d.text((x, y + 6), name, fill=(235, 225, 210), font=ft)
        sheet.paste(im.resize((W, W), Image.LANCZOS), (x, y + LAB))
    y = GAP + 2 * (H + LAB + GAP)
    notes = ["기준 (FACTS.md)", "AFTERGLOW 높이 57cm", "  갓 지름 28~30cm · 받침 15cm", "STILL 높이 9~10cm",
             "베개 폭 50cm · 협탁 상판 45cm", "책 15×22cm · 머그 9cm", "밥그릇 지름 12cm", "",
             "m26: 조명 없어야 함", "m27: 갓 폭 = 베개 폭의 약 절반", "m25: 캔들 = 조명 높이의 약 1/6"]
    for j, t in enumerate(notes):
        d.text((x, y + 6 + j * 28), t, fill=(235, 225, 210), font=ft)
    sheet.save(out)
    print(f"sheet    {out.relative_to(ROOT)}  {sheet.size[0]}x{sheet.size[1]}")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())

# Kamus bitmap 5x8 khas LCD 1602 (HD44780)
FONT = {
    ' ': ["00000","00000","00000","00000","00000","00000","00000","00000"],
    '*': ["00000","00100","10101","01110","10101","00100","00000","00000"],
    '&': ["01100","10010","10100","01000","10101","10010","01101","00000"],
    '!': ["00100","00100","00100","00100","00100","00000","00100","00000"],
    ':': ["00000","00100","00100","00000","00100","00100","00000","00000"],
    'A': ["01110","10001","10001","11111","10001","10001","10001","00000"],
    'B': ["11110","10001","10001","11110","10001","10001","11110","00000"],
    'C': ["01110","10001","10000","10000","10000","10001","01110","00000"],
    'D': ["11100","10010","10001","10001","10001","10010","11100","00000"],
    'E': ["11111","10000","10000","11110","10000","10000","11111","00000"],
    'F': ["11111","10000","10000","11110","10000","10000","10000","00000"],
    'G': ["01110","10001","10000","10111","10001","10001","01111","00000"],
    'H': ["10001","10001","10001","11111","10001","10001","10001","00000"],
    'I': ["01110","00100","00100","00100","00100","00100","01110","00000"],
    'J': ["00111","00010","00010","00010","10010","10010","01100","00000"],
    'L': ["10000","10000","10000","10000","10000","10000","11111","00000"],
    'M': ["10001","11011","10101","10101","10001","10001","10001","00000"],
    'N': ["10001","10001","11001","10101","10011","10001","10001","00000"],
    'O': ["01110","10001","10001","10001","10001","10001","01110","00000"],
    'R': ["11110","10001","10001","11110","10100","10010","10001","00000"],
    'S': ["01111","10000","10000","01110","00001","00001","11110","00000"],
    'T': ["11111","00100","00100","00100","00100","00100","00100","00000"],
    'U': ["10001","10001","10001","10001","10001","10001","01110","00000"],
    'W': ["10001","10001","10001","10101","10101","11011","10001","00000"],
    'Y': ["10001","10001","01010","00100","00100","00100","00100","00000"],
    '(': ["00010","00100","01000","01000","01000","00100","00010","00000"],
    ')': ["01000","00100","00010","00010","00010","00100","01000","00000"],
    '<': ["00010","00100","01000","10000","01000","00100","00010","00000"],
    '>': ["01000","00100","00010","00001","00010","00100","01000","00000"],
    '-': ["00000","00000","00000","11111","00000","00000","00000","00000"],
    '_': ["00000","00000","00000","00000","00000","00000","00000","11111"],
    '.': ["00000","00000","00000","00000","00000","01100","01100","00000"],
    ',': ["00000","00000","00000","00000","01100","00100","01000","00000"],
    '/': ["00001","00010","00100","00100","01000","10000","00000","00000"],
    '\\': ["10000","01000","00100","00100","00010","00001","00000","00000"],
}

def render_screen(line1, line2):
    rects = []
    # 16 kolom, 2 baris
    for row_idx, text in enumerate([line1.ljust(16)[:16], line2.ljust(16)[:16]]):
        cell_y = 76 + row_idx * 58
        for col_idx, ch in enumerate(text):
            cell_x = 84.6 + col_idx * 40
            bitmap = FONT.get(ch.upper(), FONT[' '])
            for py in range(8):
                for px in range(5):
                    x = cell_x + px * 6.4
                    y = cell_y + py * 6.4
                    if bitmap[py][px] == '1':
                        # Piksel aktif (hitam pekat LCD)
                        rects.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="5.2" height="5.2" fill="#e8f4ff"/>')
                    else:
                        # Ghost pixel (kotak redup khas LCD asli)
                        rects.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="5.2" height="5.2" fill="#091f4d" fill-opacity="0.28"/>')
    return "\n    ".join(rects)

screens = [
    render_screen("*RAYHAN FARANDY*", "*EMBEDDED & IOT*"),
    render_screen("*  WELCOME TO  *", "*  MY GITHUB!  *"),
    render_screen("*    ENJOY!    *", "*   \(>O< )/   *"),
]

svg = f'''<svg fill="none" viewBox="0 0 800 260" width="800" height="260" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="pcb-grad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#1b7a2c" />
      <stop offset="50%" stop-color="#146121" />
      <stop offset="100%" stop-color="#0f4718" />
    </linearGradient>
    <linearGradient id="lcd-bg" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#1e62d0" />
      <stop offset="50%" stop-color="#1549a8" />
      <stop offset="100%" stop-color="#0f357d" />
    </linearGradient>
    <clipPath id="clip1">
      <rect x="80" y="70" height="120" width="0">
        <animate attributeName="width" values="0;640;640;0;0" keyTimes="0;0.14;0.27;0.33;1" calcMode="spline" keySplines="0.42 0 0.58 1; 0 0 1 1; 0.42 0 0.58 1; 0 0 1 1" dur="12s" repeatCount="indefinite" />
      </rect>
    </clipPath>
    <clipPath id="clip2">
      <rect x="80" y="70" height="120" width="0">
        <animate attributeName="width" values="0;0;640;640;0;0" keyTimes="0;0.33;0.47;0.60;0.66;1" calcMode="spline" keySplines="0 0 1 1; 0.42 0 0.58 1; 0 0 1 1; 0.42 0 0.58 1; 0 0 1 1" dur="12s" repeatCount="indefinite" />
      </rect>
    </clipPath>
    <clipPath id="clip3">
      <rect x="80" y="70" height="120" width="0">
        <animate attributeName="width" values="0;0;640;640;0" keyTimes="0;0.66;0.80;0.93;1" calcMode="spline" keySplines="0 0 1 1; 0.42 0 0.58 1; 0 0 1 1; 0.42 0 0.58 1" dur="12s" repeatCount="indefinite" />
      </rect>
    </clipPath>
  </defs>

  <!-- PCB Hijau -->
  <rect x="2" y="2" width="796" height="256" rx="4" fill="url(#pcb-grad)" stroke="#0a3310" stroke-width="3" />
  <!-- 4 Lubang Baut -->
  <g stroke="#c4a747" stroke-width="6" fill="#0d1117">
    <circle cx="28" cy="28" r="12" /><circle cx="772" cy="28" r="12" />
    <circle cx="28" cy="232" r="12" /><circle cx="772" cy="232" r="12" />
  </g>
  <!-- 16 Pin Header -->
  <g fill="#d0d7de" stroke="#6e7681" stroke-width="1.5">
    {"".join(f'<circle cx="{95 + i*27}" cy="18" r="5" />' for i in range(16))}
  </g>
  <!-- Bezel Hitam & Layar Backlight -->
  <rect x="45" y="42" width="710" height="176" rx="3" fill="#0d0d0d" stroke="#222" stroke-width="4" />
  <rect x="75" y="64" width="650" height="132" fill="url(#lcd-bg)" />
  <!-- Modul LED Backlight Putih (Sesuai Sketsa: Trapesium Menimpa Sebagian Pad Emas) -->
  <g>
    <!-- 1. Pad Solder Emas (di layer belakang, menempel di PCB) -->
    <rect x="769" y="76" width="22" height="22" fill="#c4a747" stroke="#8a7228" stroke-width="1.5" />
    <circle cx="780" cy="87" r="5" fill="#0d1117" />
    <rect x="769" y="162" width="22" height="22" fill="#c4a747" stroke="#8a7228" stroke-width="1.5" />
    <circle cx="780" cy="173" r="5" fill="#0d1117" />

    <!-- 2. Trapesium Putih / Diffuser (di layer depan, sisi kiri nempel di x=755) -->
    <polygon points="757.7,77 792,100 792,160 757.7,183" fill="#e6edf3" stroke="#9ea7b0" stroke-width="1.5" />
  </g>

  <!-- 3 Layar Animasi Piksel 5x8 Asli -->
  <g clip-path="url(#clip1)">
    {screens[0]}
  </g>
  <g clip-path="url(#clip2)">
    {screens[1]}
  </g>
  <g clip-path="url(#clip3)">
    {screens[2]}
  </g>
  <!-- <text x="72" y="246" font-family="monospace" font-size="9" fill="#d4e8d4" opacity="0.7">LCD1602A // REV 2.0 // princecloudy</text> -->
</svg>'''

with open("banner.svg", "w", encoding="utf-8") as f:
    f.write(svg)

print("Berhasil dibuat: banner.svg")
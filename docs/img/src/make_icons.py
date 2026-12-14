"""Original SVG illustrations for the shopping list and tools (lvarnavas/lilygo docs/img)."""
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "img"
os.makedirs(OUT, exist_ok=True)

S = "#2b2b2b"  # outline
def svg(body, label=None):
    lab = ""
    if label:
        lab = (f'<text x="60" y="113" text-anchor="middle" font-family="Helvetica,Arial,DejaVu Sans,sans-serif" '
               f'font-size="9" font-weight="700" fill="#555">{label}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120">'
            f'<rect x="1" y="1" width="118" height="118" rx="14" fill="#f4f2ed" stroke="#ddd8cf"/>'
            f'<g stroke="{S}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">{body}</g>{lab}</svg>')

I = {}

# ---------- shopping list ----------
I["stypiothliptis"] = svg("""
<rect x="55" y="98" width="10" height="14" fill="#9a9a9a"/>
<rect x="32" y="84" width="56" height="16" rx="2" fill="#3a3a3a"/>
<path d="M44 84 v16 M76 84 v16" stroke="#666"/>
<rect x="40" y="60" width="40" height="24" fill="#4a4a4a"/>
<path d="M40 66 h40 M40 72 h40 M40 78 h40" stroke="#777" stroke-width="1.5"/>
<rect x="34" y="50" width="52" height="10" rx="2" fill="#3a3a3a"/>
<path d="M36 50 q24 -30 48 0 z" fill="#2f2f2f"/>
<rect x="55" y="8" width="10" height="34" fill="#9a9a9a"/>
""", None)

I["kalodio_synagermou"] = svg("""
<ellipse cx="46" cy="58" rx="32" ry="30" fill="none" stroke="#e9e7e2" stroke-width="10"/>
<ellipse cx="46" cy="58" rx="32" ry="30" fill="none" stroke="#bdb8ad" stroke-width="12" opacity=".35"/>
<ellipse cx="46" cy="58" rx="32" ry="30" fill="none"/>
<ellipse cx="46" cy="58" rx="20" ry="18" fill="none"/>
<path d="M70 78 q14 8 22 4" stroke="#fafafa" stroke-width="9"/>
<path d="M70 78 q14 8 22 4" fill="none"/>
<path d="M92 82 l6 -2" stroke="#c9c9c9" stroke-width="7"/>
<path d="M97 80 l14 -14" stroke="#d33" stroke-width="3"/>
<path d="M97 80 l16 -6" stroke="#222" stroke-width="3"/>
<path d="M97 80 l16 4" stroke="#e8c21a" stroke-width="3"/>
<path d="M97 80 l12 12" stroke="#ffffff" stroke-width="3"/>
<path d="M97 80 l8 18" stroke="#8a8a8a" stroke-width="1.5"/>
""", "4×0,22 θωρακ.")

I["kalodiotainia"] = svg("""
<path d="M10 40 h62 l0 30 h-62 z" fill="#b9b9b9"/>
<path d="M10 43 h62" stroke="#c33" stroke-width="3"/>
<path d="M10 49 h62 M10 55 h62 M10 61 h62 M10 67 h62" stroke="#9a9a9a" stroke-width="1"/>
<path d="M72 42 q16 -4 34 -14" stroke="#c33" stroke-width="5" fill="none"/>
<path d="M72 48 q18 0 36 -6" stroke="#b9b9b9" stroke-width="5" fill="none"/>
<path d="M72 54 q18 4 36 4" stroke="#b9b9b9" stroke-width="5" fill="none"/>
<path d="M72 60 h8 l0 10 h-8" fill="#b9b9b9"/>
<path d="M60 82 v12 M30 82 v12" stroke="#888" stroke-width="1.5"/>
<path d="M30 88 h30" stroke="#888" stroke-width="1.5"/>
<text x="45" y="104" text-anchor="middle" font-family="Helvetica,Arial,DejaVu Sans,sans-serif" font-size="8" stroke="none" fill="#777">ξεκολλάς 3</text>
""", None)

I["vhb"] = svg("""
<ellipse cx="60" cy="62" rx="40" ry="40" fill="#7d7f80"/>
<ellipse cx="60" cy="62" rx="40" ry="40" fill="none" stroke="#c0392b" stroke-width="3"/>
<ellipse cx="60" cy="62" rx="22" ry="22" fill="#d9c9a8"/>
<ellipse cx="60" cy="62" rx="16" ry="16" fill="#f4f2ed"/>
<path d="M98 72 l14 22 h-14" fill="#c0392b"/>
<text x="60" y="30" text-anchor="middle" font-family="Helvetica,Arial,DejaVu Sans,sans-serif" font-size="9" font-weight="700" stroke="none" fill="#fff">VHB</text>
""", "3M VHB")

I["dual_lock"] = svg("""
<rect x="14" y="30" width="92" height="10" fill="#222"/>
<g fill="#222" stroke="none">
""" + "".join(f'<rect x="{18+i*8}" y="40" width="2" height="9"/><circle cx="{19+i*8}" cy="50" r="3"/>' for i in range(11)) + """
</g>
<rect x="14" y="74" width="92" height="10" fill="#222"/>
<g fill="#222" stroke="none">
""" + "".join(f'<rect x="{22+i*8}" y="65" width="2" height="9"/><circle cx="{23+i*8}" cy="64" r="3"/>' for i in range(10)) + """
</g>
<path d="M60 22 v-10 M55 17 l5 -5 l5 5" fill="none"/>
<path d="M60 92 v10 M55 97 l5 5 l5 -5" fill="none"/>
""", "Dual Lock")

I["magnitis"] = svg("""
<ellipse cx="60" cy="50" rx="36" ry="13" fill="#d4d7da"/>
<path d="M24 50 v18 a36 13 0 0 0 72 0 v-18" fill="#b8bcc0"/>
<ellipse cx="60" cy="50" rx="36" ry="13" fill="#e2e5e8"/>
<ellipse cx="60" cy="50" rx="12" ry="4.5" fill="#9aa0a6"/>
<ellipse cx="60" cy="50" rx="6" ry="2.4" fill="#444"/>
<path d="M50 49 a10 3.6 0 0 1 20 0" fill="none" stroke="#666" stroke-width="1"/>
<text x="60" y="90" text-anchor="middle" font-family="Helvetica,Arial,DejaVu Sans,sans-serif" font-size="10" stroke="none" fill="#555">Φ20 · M4</text>
""", None)

I["petg"] = svg("""
<circle cx="60" cy="58" r="44" fill="#333"/>
<circle cx="60" cy="58" r="38" fill="#8fa3b0"/>
""" + "".join(f'<circle cx="60" cy="58" r="{r}" fill="none" stroke="#7a8e9b" stroke-width="1"/>' for r in range(20, 38, 3)) + """
<circle cx="60" cy="58" r="18" fill="#333"/>
<circle cx="60" cy="58" r="8" fill="#f4f2ed"/>
<path d="M97 64 q10 18 -4 34" fill="none" stroke="#8fa3b0" stroke-width="2.5"/>
""", "PETG 1,75")

I["vasi_dematikon"] = svg("""
<rect x="26" y="30" width="44" height="44" rx="4" fill="#eeeeee"/>
<rect x="26" y="74" width="44" height="6" fill="#d9a441"/>
<rect x="40" y="30" width="16" height="44" fill="#dcdcdc"/>
<path d="M30 52 h36" stroke="#888" stroke-width="1"/>
<path d="M14 52 c0 -26 96 -26 96 0 c0 18 -24 22 -40 22" fill="none" stroke="#222" stroke-width="4"/>
<rect x="64" y="66" width="14" height="14" rx="2" fill="#222"/>
""", "βάση δεματικού")

I["thermosystellomena"] = svg("""
<rect x="10" y="22" width="100" height="74" rx="6" fill="#e9e5de"/>
<path d="M10 46 h100 M10 70 h100 M42 22 v74 M76 22 v74" stroke="#b8b1a5" stroke-width="1.5"/>
""" + "".join(
    f'<rect x="{14+c*34+i*7}" y="{26+r*24}" width="{4+r}" height="16" rx="2" fill="{col}"/>'
    for r in range(3) for c, col in enumerate(["#222", "#c0392b", "#2c6fbf"]) for i in range(3)) + """
""", "θερμοσυστελλόμενα")

I["silica_gel"] = svg("""
<g transform="rotate(-10 44 56)"><rect x="18" y="28" width="52" height="58" rx="4" fill="#fff"/>
<path d="M18 34 h52 M18 80 h52" stroke="#bbb" stroke-dasharray="2 2"/>
<text x="44" y="56" text-anchor="middle" font-family="Helvetica,Arial,DejaVu Sans,sans-serif" font-size="7" font-weight="700" stroke="none" fill="#2c6fbf">SILICA</text>
<text x="44" y="66" text-anchor="middle" font-family="Helvetica,Arial,DejaVu Sans,sans-serif" font-size="8" font-weight="700" stroke="none" fill="#2c6fbf">GEL</text></g>
<g transform="rotate(12 80 66)"><rect x="56" y="38" width="48" height="54" rx="4" fill="#fff"/>
<path d="M56 44 h48 M56 86 h48" stroke="#bbb" stroke-dasharray="2 2"/>
<text x="80" y="64" text-anchor="middle" font-family="Helvetica,Arial,DejaVu Sans,sans-serif" font-size="7" font-weight="700" stroke="none" fill="#c0392b">DO NOT</text>
<text x="80" y="73" text-anchor="middle" font-family="Helvetica,Arial,DejaVu Sans,sans-serif" font-size="7" font-weight="700" stroke="none" fill="#c0392b">EAT</text></g>
""", None)

I["isopropyliki"] = svg("""
<rect x="52" y="10" width="16" height="12" rx="2" fill="#2c6fbf"/>
<path d="M50 22 h20 l4 10 h-28 z" fill="#e8eef3"/>
<rect x="36" y="32" width="48" height="68" rx="8" fill="#e8eef3"/>
<rect x="36" y="50" width="48" height="34" fill="#2c6fbf"/>
<text x="60" y="66" text-anchor="middle" font-family="Helvetica,Arial,DejaVu Sans,sans-serif" font-size="11" font-weight="700" stroke="none" fill="#fff">IPA</text>
<text x="60" y="78" text-anchor="middle" font-family="Helvetica,Arial,DejaVu Sans,sans-serif" font-size="8" stroke="none" fill="#fff">99,9%</text>
""", "ισοπροπυλική")

I["wago"] = svg("""
<rect x="24" y="44" width="72" height="34" rx="5" fill="#dfe6ea" opacity=".9"/>
<rect x="24" y="44" width="72" height="34" rx="5" fill="none"/>
<rect x="30" y="34" width="26" height="14" rx="3" fill="#f39c12"/>
<rect x="64" y="34" width="26" height="14" rx="3" fill="#f39c12"/>
<circle cx="43" cy="64" r="5" fill="#fff"/><circle cx="77" cy="64" r="5" fill="#fff"/>
<path d="M6 64 h32" stroke="#c0392b" stroke-width="4"/>
<path d="M82 64 h32" stroke="#c0392b" stroke-width="4"/>
<path d="M38 64 h6 M76 64 h6" stroke="#c87533" stroke-width="2"/>
""", "WAGO 221-412")

I["gainta_g201"] = svg("""
<path d="M24 46 l14 -14 h58 l-14 14 z" fill="#c9cccf"/>
<path d="M82 46 l14 -14 v42 l-14 14 z" fill="#9ea3a8"/>
<rect x="24" y="46" width="58" height="42" fill="#b4b8bc"/>
<path d="M24 56 h58" stroke="#888" stroke-width="1"/>
<circle cx="34" cy="51" r="2" fill="#666" stroke="none"/><circle cx="72" cy="51" r="2" fill="#666" stroke="none"/>
<rect x="46" y="88" width="14" height="6" fill="#333"/>
""", "κουτάκι 64×58")

I["usb_kalodio"] = svg("""
<path d="M24 44 c10 30 62 0 72 30" fill="none" stroke="#222" stroke-width="5"/>
<rect x="8" y="22" width="22" height="16" rx="2" fill="#333"/>
<rect x="12" y="10" width="14" height="13" fill="#c9cccf"/>
<rect x="14.5" y="13" width="9" height="4" fill="#fff" stroke-width="1"/>
<rect x="14" y="38" width="10" height="8" fill="#333"/>
<rect x="88" y="74" width="16" height="22" rx="4" fill="#333"/>
<rect x="91" y="96" width="10" height="10" rx="3" fill="#c9cccf"/>
<text x="19" y="58" text-anchor="middle" font-family="Helvetica,Arial,DejaVu Sans,sans-serif" font-size="8" stroke="none" fill="#555">A</text>
<text x="80" y="104" text-anchor="middle" font-family="Helvetica,Arial,DejaVu Sans,sans-serif" font-size="8" stroke="none" fill="#555">C</text>
<text x="66" y="40" text-anchor="middle" font-family="Helvetica,Arial,DejaVu Sans,sans-serif" font-size="9" stroke="none" fill="#555">2 m</text>
""", None)

I["fortistis"] = svg("""
<rect x="30" y="26" width="60" height="62" rx="10" fill="#fafafa"/>
<rect x="49" y="12" width="5" height="16" rx="2" fill="#c9cccf"/>
<rect x="66" y="12" width="5" height="16" rx="2" fill="#c9cccf"/>
<rect x="46" y="66" width="28" height="10" rx="1" fill="#333"/>
<rect x="49" y="69" width="22" height="3" fill="#2c6fbf" stroke="none"/>
<text x="60" y="52" text-anchor="middle" font-family="Helvetica,Arial,DejaVu Sans,sans-serif" font-size="9" stroke="none" fill="#555">5V 2A</text>
""", "φορτιστής USB")

I["thiki_varous"] = svg("""
<rect x="26" y="82" width="68" height="14" rx="3" fill="#2b2d30"/>
<rect x="22" y="76" width="8" height="20" rx="2" fill="#17191b"/><rect x="90" y="76" width="8" height="20" rx="2" fill="#17191b"/>
<rect x="34" y="74" width="52" height="8" fill="#b7bec6"/>
<rect x="44" y="68" width="32" height="6" fill="#3a3c40"/>
<path d="M44 68 L76 68 L104 40 L104 34 L94 34 L84 46 L36 46 L26 34 L16 34 L16 40 Z" fill="#7d9cac" stroke="#4f6b79"/>
<path d="M94 88 q10 0 20 -4" stroke="#c0392b" stroke-width="2" fill="none"/>
<path d="M94 90 q10 2 20 0" stroke="#222" stroke-width="2" fill="none"/>
""", "θήκη + καπάκι ποδιού")

I["antiolisthitika"] = svg("""
<rect x="14" y="24" width="92" height="70" rx="6" fill="#fff"/>
""" + "".join(f'<circle cx="{34+c*26}" cy="{44+r*28}" r="10" fill="#e6e8ea" stroke="#b9bec3"/>' for r in range(2) for c in range(3)) + """
""", "αντιολισθητικά")

I["tie_wraps"] = svg("""
""" + "".join(
    f'<g transform="rotate({a} 60 60)"><rect x="14" y="57" width="80" height="5" rx="2" fill="#222" stroke="none"/>'
    f'<rect x="92" y="54" width="10" height="11" rx="2" fill="#222" stroke="none"/></g>'
    for a in (-24, -8, 8, 24)) + """
""", "tie-wraps")

I["thermokolla"] = svg("""
""" + "".join(
    f'<g transform="rotate(-30 60 60)"><rect x="12" y="{38+i*14}" width="96" height="10" rx="5" fill="#f3efe4" opacity=".95"/></g>'
    for i in range(3)) + """
""", "στικ θερμόκολλας")

I["kouti_150x110"] = svg("""
<path d="M12 50 l22 -20 h76 l-22 20 z" fill="#cfd2d5"/>
<path d="M88 50 l22 -20 v46 l-22 20 z" fill="#a6abb0"/>
<rect x="12" y="50" width="76" height="46" fill="#babec2"/>
<path d="M12 60 h76" stroke="#888" stroke-width="1"/>
<circle cx="22" cy="55" r="2.5" fill="#666" stroke="none"/><circle cx="78" cy="55" r="2.5" fill="#666" stroke="none"/>
<text x="50" y="82" text-anchor="middle" font-family="Helvetica,Arial,DejaVu Sans,sans-serif" font-size="8" stroke="none" fill="#444">150×110×70</text>
""", "κουτί IP65 (έχεις)")

# ---------- tools ----------
I["t_kollitiri"] = svg("""
<rect x="12" y="62" width="44" height="14" rx="7" fill="#2c6fbf"/>
<rect x="56" y="64" width="22" height="10" fill="#c9cccf"/>
<path d="M78 69 l26 -2" stroke="#9aa0a6" stroke-width="4"/>
<path d="M12 69 h-6" stroke="#222" stroke-width="4"/>
<circle cx="86" cy="34" r="16" fill="#c9cccf"/><circle cx="86" cy="34" r="6" fill="#f4f2ed"/>
<path d="M86 50 q-6 10 4 16" fill="none" stroke="#9aa0a6" stroke-width="2"/>
""", "κολλητήρι + καλάι")

I["t_polymetro"] = svg("""
<rect x="32" y="12" width="56" height="88" rx="8" fill="#f1c40f"/>
<rect x="40" y="20" width="40" height="22" rx="2" fill="#cfe3c9"/>
<text x="60" y="36" text-anchor="middle" font-family="Courier New,monospace" font-size="11" font-weight="700" stroke="none" fill="#333">8.88</text>
<circle cx="60" cy="64" r="13" fill="#333"/>
<path d="M60 64 l7 -8" stroke="#fff"/>
<circle cx="46" cy="90" r="3.5" fill="#c0392b"/><circle cx="60" cy="90" r="3.5" fill="#222"/><circle cx="74" cy="90" r="3.5" fill="#c0392b"/>
""", "πολύμετρο")

I["t_drapano"] = svg("""
<path d="M24 30 h52 a10 10 0 0 1 10 10 v4 a10 10 0 0 1 -10 10 h-52 z" fill="#27ae60"/>
<path d="M36 54 l-6 34 h20 l2 -34 z" fill="#27ae60"/>
<rect x="26" y="86" width="30" height="12" rx="3" fill="#222"/>
<rect x="86" y="38" width="8" height="10" fill="#555"/>
<path d="M94 43 h4" stroke="#9aa0a6" stroke-width="3"/>
<path d="M98 36 h4 v14 h-4 z M102 38 h4 v10 h-4 z M106 40 h4 v6 h-4 z M110 41.5 h4 v3 h-4 z" fill="#c9cccf" stroke-width="1"/>
""", "δράπανο + κλιμακωτό")

I["t_apogymnotiras"] = svg("""
<path d="M20 96 l34 -40" stroke="#c0392b" stroke-width="10"/>
<path d="M44 100 l20 -44" stroke="#c0392b" stroke-width="10"/>
<path d="M54 56 l24 -36 l8 6 l-18 34" fill="#9aa0a6"/>
<path d="M64 56 l30 -26 l6 8 l-24 24" fill="#9aa0a6"/>
<circle cx="62" cy="54" r="4" fill="#555"/>
<path d="M72 40 l6 4 M80 34 l6 4" stroke="#333" stroke-width="1.5"/>
""", "απογυμνωτήρας")

I["t_pistoli"] = svg("""
<path d="M22 34 h56 l14 10 v6 l-14 8 h-56 z" fill="#e67e22"/>
<path d="M92 47 h14" stroke="#555" stroke-width="4"/>
<path d="M40 58 l-8 40 h18 l8 -40 z" fill="#e67e22"/>
<path d="M58 60 q8 10 0 18" fill="none" stroke="#333"/>
<rect x="6" y="42" width="16" height="8" rx="4" fill="#f3efe4"/>
""", "πιστόλι θερμόκολλας")

I["t_lostos"] = svg("""
<path d="M14 92 l70 -58 q10 -8 18 -2" fill="none" stroke="#c0392b" stroke-width="7"/>
<path d="M102 32 l6 -4" stroke="#c0392b" stroke-width="5"/>
<rect x="18" y="82" width="46" height="14" fill="#c8a165" transform="rotate(-6 40 89)"/>
""", "λοστός + ξύλο")

I["t_alfadi"] = svg("""
<rect x="10" y="48" width="100" height="22" rx="3" fill="#f1c40f"/>
<rect x="46" y="52" width="28" height="14" rx="7" fill="#d8f3c8"/>
<circle cx="60" cy="59" r="4" fill="#fff"/>
<path d="M54 52 v14 M66 52 v14" stroke="#333" stroke-width="1.5"/>
<rect x="18" y="55" width="16" height="8" rx="3" fill="#333" stroke="none" opacity=".25"/>
""", "αλφάδι")

I["t_mpoukalia"] = svg("""
""" + "".join(f"""
<g transform="translate({x} 0)">
<rect x="10" y="22" width="12" height="7" rx="2" fill="#2c6fbf"/>
<path d="M4 40 q0 -10 10 -12 h4 q10 2 10 12" fill="#d6eaf8"/>
<rect x="0" y="40" width="32" height="58" rx="6" fill="#d6eaf8"/>
<path d="M0 56 h32" stroke="#a9cce3" stroke-width="1"/>
<text x="16" y="80" text-anchor="middle" font-family="Helvetica,Arial,DejaVu Sans,sans-serif" font-size="10" font-weight="700" stroke="none" fill="#2c6fbf">5 L</text>
</g>""" for x in (22, 66)) + """
""", "2 × 5 L νερό")

for k, v in I.items():
    with open(os.path.join(OUT, k + ".svg"), "w") as f:
        f.write(v)
print(len(I), "icons")

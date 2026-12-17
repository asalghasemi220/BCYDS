# Pilot v2: a modern, glossy robot character. One source of truth for every pose.
# Brand palette only: white/pearl, navy #002E5D, blue #1D64D8, light blue #4C8DF6, sky #BFD9FF.
NAVY, DEEP, BLUE, BLUE4, SKY, ICE, WHITE = "#002E5D", "#001F40", "#1D64D8", "#4C8DF6", "#BFD9FF", "#EEF5FF", "#FFFFFF"

DEFS = f'''<defs>
    <radialGradient id="pearl" cx="35%" cy="28%" r="80%">
      <stop offset="0" stop-color="{WHITE}"/><stop offset=".55" stop-color="#EAF0FA"/><stop offset="1" stop-color="#B7C9E3"/>
    </radialGradient>
    <radialGradient id="pearlBody" cx="38%" cy="25%" r="85%">
      <stop offset="0" stop-color="{WHITE}"/><stop offset=".6" stop-color="#E6EEF9"/><stop offset="1" stop-color="#B4C6E1"/>
    </radialGradient>
    <linearGradient id="visor" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#0B3F7A"/><stop offset=".55" stop-color="{NAVY}"/><stop offset="1" stop-color="{DEEP}"/>
    </linearGradient>
    <radialGradient id="eye" cx="50%" cy="40%" r="65%">
      <stop offset="0" stop-color="{WHITE}"/><stop offset=".35" stop-color="{SKY}"/><stop offset="1" stop-color="{BLUE4}"/>
    </radialGradient>
    <radialGradient id="pod" cx="35%" cy="30%" r="75%">
      <stop offset="0" stop-color="{BLUE4}"/><stop offset="1" stop-color="{BLUE}"/>
    </radialGradient>
    <radialGradient id="orb" cx="35%" cy="30%" r="70%">
      <stop offset="0" stop-color="{WHITE}"/><stop offset=".4" stop-color="{SKY}"/><stop offset="1" stop-color="{BLUE4}"/>
    </radialGradient>
    <linearGradient id="heart" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{BLUE4}"/><stop offset="1" stop-color="{BLUE}"/>
    </linearGradient>
    <filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="5"/></filter>
    <filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="7"/></filter>
    <filter id="lift" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="{NAVY}" flood-opacity=".22"/></filter>
  </defs>'''

def antenna():
    return f'''
    <path d="M150 44 C150 36 151 30 147 25 C141 18 132 22 135 29 C138 36 150 33 153 24 C156 15 160 8 168 4" fill="none" stroke="{NAVY}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
    <circle cx="170" cy="3" r="14" fill="{BLUE4}" opacity=".55" filter="url(#glow)"/>
    <circle cx="170" cy="3" r="9" fill="url(#orb)"/>
    <circle cx="167" cy="0" r="2.6" fill="{WHITE}"/>'''

def head(mood="happy"):
    if mood == "cheer":
        eyes = f'''
    <path d="M110 128 Q123 108 136 128" fill="none" stroke="{BLUE4}" stroke-width="12" stroke-linecap="round" opacity=".7" filter="url(#glow)"/>
    <path d="M164 128 Q177 108 190 128" fill="none" stroke="{BLUE4}" stroke-width="12" stroke-linecap="round" opacity=".7" filter="url(#glow)"/>
    <path d="M110 128 Q123 108 136 128" fill="none" stroke="url(#eye)" stroke-width="8" stroke-linecap="round"/>
    <path d="M164 128 Q177 108 190 128" fill="none" stroke="url(#eye)" stroke-width="8" stroke-linecap="round"/>
    <path d="M132 146 Q150 166 168 146 Q150 156 132 146 Z" fill="{SKY}" stroke="{BLUE4}" stroke-width="3" stroke-linejoin="round"/>'''
    else:
        eyes = f'''
    <rect x="110" y="100" width="26" height="38" rx="13" fill="{BLUE4}" opacity=".75" filter="url(#glow)"/>
    <rect x="164" y="100" width="26" height="38" rx="13" fill="{BLUE4}" opacity=".75" filter="url(#glow)"/>
    <rect x="112" y="102" width="22" height="34" rx="11" fill="url(#eye)"/>
    <rect x="166" y="102" width="22" height="34" rx="11" fill="url(#eye)"/>
    <circle cx="119" cy="110" r="4" fill="{WHITE}"/><circle cx="173" cy="110" r="4" fill="{WHITE}"/>
    <path d="M137 150 Q150 160 163 150" fill="none" stroke="{SKY}" stroke-width="4.5" stroke-linecap="round"/>'''
    return f'''
  <g filter="url(#lift)">
    {antenna()}
    <circle cx="54" cy="118" r="21" fill="url(#pod)"/><circle cx="54" cy="118" r="9" fill="{ICE}" opacity=".9"/>
    <circle cx="246" cy="118" r="21" fill="url(#pod)"/><circle cx="246" cy="118" r="9" fill="{ICE}" opacity=".9"/>
    <rect x="54" y="40" width="192" height="158" rx="66" fill="url(#pearl)" stroke="{NAVY}" stroke-opacity=".12" stroke-width="2"/>
    <rect x="74" y="66" width="152" height="108" rx="48" fill="url(#visor)"/>
    <path d="M96 76 Q120 68 160 70" fill="none" stroke="{WHITE}" stroke-width="5" stroke-linecap="round" opacity=".22"/>
    <ellipse cx="98" cy="152" rx="10" ry="5.5" fill="{BLUE4}" opacity=".45"/>
    <ellipse cx="202" cy="152" rx="10" ry="5.5" fill="{BLUE4}" opacity=".45"/>{eyes}
    <ellipse cx="102" cy="56" rx="30" ry="9" fill="{WHITE}" opacity=".85" transform="rotate(-14 102 56)"/>
  </g>'''

def body():
    return f'''
  <g filter="url(#lift)">
    <rect x="136" y="190" width="28" height="18" rx="9" fill="{NAVY}"/>
    <path d="M150 202 C196 202 214 232 212 262 C210 296 186 314 150 314 C114 314 90 296 88 262 C86 232 104 202 150 202 Z" fill="url(#pearlBody)" stroke="{NAVY}" stroke-opacity=".12" stroke-width="2"/>
    <path d="M150 276 C150 276 130 264 130 250 A10 10 0 0 1 150 245 A10 10 0 0 1 170 250 C170 264 150 276 150 276 Z" fill="{BLUE4}" opacity=".7" filter="url(#glow)"/>
    <path d="M150 276 C150 276 130 264 130 250 A10 10 0 0 1 150 245 A10 10 0 0 1 170 250 C170 264 150 276 150 276 Z" fill="url(#heart)"/>
    <ellipse cx="144" cy="249" rx="4" ry="2.4" fill="{WHITE}" opacity=".8"/>
    <ellipse cx="122" cy="224" rx="16" ry="7" fill="{WHITE}" opacity=".85" transform="rotate(-20 122 224)"/>
  </g>'''

def arm(side, up):
    # side: -1 left, +1 right. Pivot at the shoulder; positive rotation tilts the top to the right.
    sx = 150 + side * 56
    if up:
        angle = 34 * side
        return f'''<g filter="url(#lift)" transform="rotate({angle} {sx} 226)"><rect x="{sx-13}" y="160" width="26" height="70" rx="13" fill="url(#pearlBody)" stroke="{NAVY}" stroke-opacity=".12" stroke-width="2"/><circle cx="{sx}" cy="160" r="15" fill="url(#pearl)" stroke="{NAVY}" stroke-opacity=".12" stroke-width="2"/><circle cx="{sx}" cy="226" r="7" fill="{NAVY}"/></g>'''
    angle = -16 * side
    return f'''<g filter="url(#lift)" transform="rotate({angle} {sx} 226)"><rect x="{sx-13}" y="222" width="26" height="66" rx="13" fill="url(#pearlBody)" stroke="{NAVY}" stroke-opacity=".12" stroke-width="2"/><circle cx="{sx}" cy="290" r="15" fill="url(#pearl)" stroke="{NAVY}" stroke-opacity=".12" stroke-width="2"/><circle cx="{sx}" cy="226" r="7" fill="{NAVY}"/></g>'''

def base():
    return f'''
  <ellipse cx="150" cy="348" rx="62" ry="8" fill="{NAVY}" opacity=".14" filter="url(#soft)"/>
  <ellipse cx="150" cy="332" rx="44" ry="8" fill="{BLUE4}" opacity=".45" filter="url(#glow)"/>'''

def svg(content, vb="0 -24 300 384", title="Pilot, the BC Youth Discovery Society mascot"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{title}">\n  {DEFS}{content}\n</svg>\n'

poses = {
    'pilot-wave.svg': svg(base() + arm(-1, False) + body() + arm(1, True) + head('happy')),
    'pilot-cheer.svg': svg(base() + arm(-1, True) + body() + arm(1, True) + head('cheer')),
    'pilot-head.svg': svg(head('happy'), vb="22 -24 256 236", title="Pilot"),
}
for name, s in poses.items():
    open(name, 'w').write(s)
print('wrote', list(poses))

"""Write README.md (the GitHub profile page) from the Craft apps' launcher.json files and the pictures in shots/."""
import json, os
H = r'C:\Users\raver'; HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = {'3dcraft', 'ataricraft', 'barcodecraft', 'clipartcraft', 'datacraft', 'imagecraft', 'labelcraft', 'logocraft', 'presscraft', 'shiftcraft', 'sitecraft', 'versecraft', 'craftapi', 'craft-models'}
ARTCRAFT_REPO = 'https://github.com/xoxide101/artcraft'
GROUPS = ['Your account and everyday', 'Make and design', 'ArtCraft studio', 'Data, AI and building', 'Play and stories']
BLURB = {'Your account and everyday': 'One Craft account for all of it: mail, files, calendars, schedules and a box of mini tools, kept on your own server.',
         'Make and design': 'Labels, logos, seals, signs, clip art, pictures, barcodes, web sites and 3D titles.',
         'ArtCraft studio': 'Documents, slides, PDF, photos, vector, CAD, film and sound: the ArtCraft apps with the Craft bar round them.',
         'Data, AI and building': 'Databases and the sites made from them, language models on your own machines, and the command layer for people and AI.',
         'Play and stories': 'Atari 8-bit consoles and tools, and a story engine for worlds.'}
apps = []
for a in sorted(os.listdir(H)):
    j = os.path.join(H, a, 'launcher.json')
    if not os.path.isfile(j): continue
    c = json.load(open(j, encoding='utf-8'))
    if c.get('hidden'): continue
    c['id'] = a; c['shot'] = os.path.isfile(os.path.join(HERE, 'shots', a + '.png')); apps.append(c)
total = len(apps)
out = [f'''<div align="center">

<img src="craft-logo.svg" width="128" alt="Craft Suites">

# ✦ Craft Suites

**{total} web apps, one account, your own server.** Made in the browser, kept at home.

<img src="https://img.shields.io/badge/apps-{total}-22d3ee?style=for-the-badge" alt=""> <img src="https://img.shields.io/badge/runs%20on-your%20own%20server-a855f7?style=for-the-badge" alt=""> <img src="https://img.shields.io/badge/HTML-first-f59e0b?style=for-the-badge" alt=""> <img src="https://img.shields.io/badge/people%20%2B%20AI-same%20tools-10b981?style=for-the-badge" alt="">

</div>

---

### 👋 Hi, I'm xoxide101

I started out on Fortran, GFA BASIC and the Atari, and I never stopped wanting to make things. These days I bring the ideas and the direction, and I build them with an AI partner at the keyboard beside me.

Craft Suites is what came out of it: a family of apps that run in any browser from your own server. They share one account and one look, they all open from the **Craft Hub** (a launcher that finds every app by itself), and every tool can be used by a person or by an AI in the same way.

**What matters to me:** familiar, Office-style tools · everything works without an account first · your data stays on your own machines · bigger results from smaller hardware.

---
''']
for g in GROUPS:
    list_ = sorted([x for x in apps if x.get('group') == g], key=lambda x: (x.get('order', 999), x['name']))
    if not list_: continue
    out.append(f'\n## {list_[0]["icon"] if False else ""}{g}\n\n_{BLURB.get(g, "")}_\n\n<table>\n')
    for i in range(0, len(list_), 2):
        out.append('<tr>\n')
        for x in list_[i:i + 2]:
            link = f'https://github.com/xoxide101/{x["id"]}' if x['id'] in PUBLIC else (ARTCRAFT_REPO if g == 'ArtCraft studio' else '')
            name = f'<a href="{link}"><b>{x["icon"]} {x["name"]}</b></a>' if link else f'<b>{x["icon"]} {x["name"]}</b> <sub>(private for now)</sub>'
            pic = f'<img src="shots/{x["id"]}.png" width="420" alt="{x["name"]}"><br>' if x['shot'] else ''
            out.append(f'<td width="50%" valign="top">{pic}{name}<br><sub>{x.get("about", "")}</sub></td>\n')
        out.append('</tr>\n')
    out.append('</table>\n')
out.append('''
---

<div align="center">

<sub>Pictures are each app's start page. ✦ Craft Suites · built by xoxide101 with an AI partner</sub>

</div>
''')
open(os.path.join(HERE, 'README.md'), 'w', encoding='utf-8', newline='\n').write(''.join(out))
print('README.md:', total, 'apps')

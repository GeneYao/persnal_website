"""One-page profile at about/.  Run from the repo root:  python3 _build/build_about.py"""
import os
from shell import ROOT, page_shell, esc, attr, tpl

def both(zh, en):
    if zh == en:
        return esc(zh)
    return f'<span class="lang-zh">{esc(zh)}</span><span class="lang-en">{esc(en)}</span>'

PHOTOS = [('01.jpg', 'GeneYao DJ set at a bar counter'), ('02.jpg', 'GeneYao DJ set under neon light'), ('04.jpg', 'GeneYao DJ set outdoors')]

BIO_ZH = [
    '熱愛有機、富有質地和靈魂的聲響，廣泛遊走在各種不同的音樂類型之間，以敏銳的選曲與細膩的編排，為空間裡的光線與空氣注入各式色彩，讓音樂的能量帶領你回歸本質，踏上一段模糊時間與空間邊界的沉浸式聽覺體驗。',
    '2025 年起在台北、基隆、嘉義、桃園等地演出，場合包含藝術祭、品牌活動、快閃店、咖啡館與派對，也為活動做全日歌單策劃。每週一分享 Five Songs for This Week，並持續撰寫專輯與混音的聆聽筆記。',
]
BIO_EN = [
    'A love for organic, textured, soulful sound that moves freely across genres. Through sharp selection and careful arrangement, music brings color to the light and air of a space, and its energy returns everything to its essence, through an immersive listening experience that blurs the edges of time and space.',
    'Playing in Taipei, Keelung, Chiayi and Taoyuan since 2025, across art festivals, brand events, pop ups, cafés and parties, with full day playlist curation for events. Five Songs for This Week goes out every Monday, alongside ongoing listening notes on albums and mixes.',
]

FACTS = [
    (('服務項目', 'Services'), ('DJ 演出、活動歌單策劃', 'DJ sets, event playlist curation')),
    (('曲風', 'Sounds'), ('French Touch、國臺粵語流行歌、Jazz、House、Disco、Funk / Soul、Balearic、Ambient',
                        'French Touch, Mandarin, Taiwanese and Cantonese Pop, Jazz, House, Disco, Funk / Soul, Balearic, Ambient')),
]

LINKS = [
    ('Instagram', 'https://www.instagram.com/geneyaooo/', '@geneyaooo'),
    ('SoundCloud', 'https://soundcloud.com/geneyao', 'soundcloud.com/geneyao'),
    ('Email', 'mailto:contact@geneyao.com', 'contact@geneyao.com'),
    ('Website', 'https://geneyao.com/', 'geneyao.com'),
]

# (name zh, name en, link, logo key).  A logo is used when photos/partners/<key>.svg/.png/.jpg/.webp exists.
PARTNERS = [
    ('嘉義藝術日常', 'Art Week Chiayi', 'https://www.instagram.com/artweekchiayi2026/', 'art-week-chiayi'),
    ('Oak Room', 'Oak Room', 'https://www.instagram.com/oakroom_tw/', 'oak-room'),
    ('The UNCLES', 'The UNCLES', 'https://www.instagram.com/theuncles_co/', 'the-uncles'),
    ("L'Atelier de Mlle HO", "L'Atelier de Mlle HO", 'https://www.instagram.com/atelier.mho/', 'mlle-ho'),
    ('初見咖啡·藝文委託行', 'Chujian Café', 'https://www.instagram.com/chujian_art_venue/', 'chujian'),
    ('ResonanceXone', 'ResonanceXone', 'https://www.instagram.com/resonance_xone_tw/', 'resonancexone'),
    ('裏山 URAYAMA', 'URAYAMA', 'https://www.instagram.com/urayama.space/', 'urayama'),
]

# round avatars with off-white corners: clipped to a circle on a white tile
WHITE_ROUND = {'art-week-chiayi'}

def partner_li(zh, en, url, key):
    cls = ' class="round"' if key in WHITE_ROUND else ''
    inner = both(zh, en)
    for ext in ('svg', 'png', 'jpg', 'webp'):
        if os.path.exists(os.path.join(ROOT, 'photos', 'partners', f'{key}.{ext}')):
            inner = f'<img src="../photos/partners/{key}.{ext}" alt="{attr(zh)}" loading="lazy">'
            break
    if url:
        return f'<li{cls}><a href="{attr(url)}" target="_blank" rel="noopener" title="{attr(zh)}" aria-label="{attr(zh)}">{inner}</a></li>'
    return f'<li{cls}><div title="{attr(zh)}">{inner}</div></li>'

def s(slug): return ('DJ Set', f'https://geneyao.com/mix/{slug}/')

# (date, (title zh, en), (city zh, en), [(label, href)])
EVENTS = {
    '2026': [
        ('12.13', ('歡唱人生｜基隆の老派午後', 'Karaoke Life｜An Old School Afternoon in Keelung'), ('基隆', 'Keelung'), [s('huanchang-rensheng')]),
        ('11.14–15', ('嘉義藝術日常 2026｜DJ 演出與全日歌單策劃', 'Art Week Chiayi 2026, DJ Set and Full Day Curation'),
         ('嘉義', 'Chiayi'),
         [s('fire-in-motion'), ('歌單', 'https://geneyao.com/playlists/art-week-chiayi-2026/')]),
        ('09.12', ("L'Atelier de Mlle HO｜L'ultimo Tuffo",) * 2, ('台北', 'Taipei'), [s('lultimo-tuffo')]),
        ('07.25', ("Fil's Birthday Party @ 浪漫屋",) * 2, ('台北', 'Taipei'), [s('yes-fil-we-can-boogie')]),
        ('05.16', ('初見咖啡｜雨夜初見', 'Chujian Café｜Rainy Night at Chujian'), ('基隆', 'Keelung'), [s('yu-ye-chu-jian')]),
        ('04.11', ('The UNCLES’ × New Manual 台灣首次快閃', 'The UNCLES’ × New Manual First Taiwan Pop Up'), ('台北', 'Taipei'), [s('the-indigo-blueprint')]),
        ('03.07', ("L'Atelier de Mlle HO 五週年活動", "L'Atelier de Mlle HO 5th Anniversary"), ('台北', 'Taipei'), [s('lheure-doree')]),
        ('01.21', ("Winnie's Birthday Party @ 遊牧計劃", "Winnie's Birthday Party @ Nomad Project"), ('台北', 'Taipei'), [s('winnies-birthday-party')]),
        ('01.10', ('ResonanceXone',) * 2, ('桃園', 'Taoyuan'), [s('organic-dream')]),
    ],
    '2025': [
        ('12.27', ('裏山歲末季', 'URAYAMA Year End Season'), ('台北', 'Taipei'), [s('a-wash-of-verdant-haze')]),
        ('10.31', ('Chato Lufsen MTO Event @ The UNCLES',) * 2, ('台北', 'Taipei'), [s('bonne-soiree')]),
        ('09.06', ('The 7th “Interesting People” Party @ Riviera Hotel',) * 2, ('台北', 'Taipei'), [s('my-first-set')]),
    ],
}

CSS = '''
    .about-head{ text-align:center; padding:38px 0 26px; }
    .about-head h1{ font-size:clamp(40px,8vw,64px); line-height:1.1; margin:8px 0 4px; }
    .about-head .role{ font-family:'IBM Plex Mono', monospace; font-size:12.5px; letter-spacing:.1em; text-transform:uppercase; color:var(--ink-soft); margin:0; }
    .about{ max-width:820px; margin:0 auto; }
    .about-photos{ display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:14px; }
    .about-photos img{ width:100%; aspect-ratio:4/5; object-fit:cover; border-radius:14px; }
    .about-bio{ margin:28px 0 0; }
    .about-bio p{ margin:0 0 14px; font-size:15.5px; line-height:1.9; }
    .facts{ margin:22px 0 0; border-top:1px solid var(--line); }
    .facts div{ display:grid; grid-template-columns:110px 1fr; gap:14px; padding:12px 0; border-bottom:1px solid var(--line); font-size:14px; }
    .facts dt{ color:var(--accent); font-weight:700; }
    .facts dd{ margin:0; min-width:0; overflow-wrap:anywhere; }
    .facts a{ color:inherit; text-underline-offset:3px; }
    .about h2{ font-size:30px; text-align:center; margin:56px 0 20px; }
    .partners{ display:flex; flex-wrap:wrap; justify-content:center; gap:14px; padding:0; margin:0; list-style:none; }
    .partners li{ width:calc((100% - 84px) / 7); }
    .partners li > *{ display:block; border-radius:14px; transition:transform .18s ease; }
    .partners li > a:hover{ transform:translateY(-3px); }
    .partners li.round > *{ background:#fff; border:1px solid var(--line); overflow:hidden; -webkit-print-color-adjust:exact; print-color-adjust:exact; }
    .partners img{ display:block; width:100%; aspect-ratio:1; object-fit:cover; border-radius:14px; border:1px solid var(--line); }
    .partners li.round img{ border:0; border-radius:0; clip-path:circle(48.5%); }
    .year{ font-family:'IBM Plex Mono', monospace; font-size:13px; letter-spacing:.14em; color:var(--accent); margin:26px 0 4px; }
    .exp{ list-style:none; padding:0; margin:0; }
    .exp li{ display:grid; grid-template-columns:86px 1fr auto; gap:14px; align-items:center; padding:13px 0; border-bottom:1px solid var(--line); }
    .exp .d{ font-family:'IBM Plex Mono', monospace; font-size:12.5px; color:var(--ink-soft); }
    .exp .t{ display:block; font-weight:700; font-size:14.5px; line-height:1.5; }
    .exp .v{ display:block; font-size:13px; color:var(--ink-soft); }
    .exp .l{ display:flex; gap:12px; font-size:12.5px; white-space:nowrap; }
    .exp .l a{ color:var(--accent); text-underline-offset:3px; }
    .archive-link{ display:flex; align-items:center; gap:14px; padding:10px 24px 10px 10px; border:1px solid var(--accent); border-radius:999px; text-decoration:none; color:var(--ink); background:var(--surface); font-family:'IBM Plex Mono', monospace; font-size:13px; letter-spacing:.08em; text-transform:uppercase; transition:background .2s ease, transform .18s ease, box-shadow .2s ease; }
    .archive-link:hover{ background:var(--accent-soft); transform:translateY(-2px); box-shadow:var(--shadow); }
    .archive-link .ico{ flex:0 0 auto; width:44px; height:44px; border-radius:50%; background:var(--accent-soft); color:var(--accent); display:flex; align-items:center; justify-content:center; }
    .archive-link .ico svg{ width:44px; height:44px; }
    .archive-link .txt{ flex:1; min-width:0; }
    .archive-link .sub{ display:block; margin-top:2px; color:var(--ink-soft); letter-spacing:.03em; text-transform:none; font-size:12px; }
    .archive-link .arrow{ width:16px; height:16px; flex:0 0 auto; color:var(--accent); transition:transform .2s ease; }
    .archive-link:hover .arrow{ transform:translate(2px,-2px); }
    .about .sub-divider{ margin-top:40px; }
    .about .sub-divider + h2{ margin-top:0; }
    @media (max-width:640px){
      .about-photos{ gap:7px; }
      .about-photos img{ border-radius:10px; }
      .partners{ gap:10px; }
      .partners li{ width:calc((100% - 30px) / 4); }
      .partners li > *, .partners li:not(.round) img{ border-radius:10px; }
      .exp li{ grid-template-columns:70px 1fr; gap:4px 10px; align-items:start; }
      .exp .d{ grid-row:1 / span 2; align-self:center; font-size:11.5px; }
      .exp .l{ grid-column:2; }
      .facts div{ grid-template-columns:84px 1fr; }
    }
    @media print{
      :root, :root:not([data-theme="light"]){ --bg:#fff; --surface:#fff; --ink:#1c1d18; --ink-soft:#55574a; --accent:#4F6142; --line:rgba(0,0,0,.18); }
      @page{ margin:14mm 12mm; }
      body{ background:#fff; }
      body::before, .lang-switch, .back, footer, .ct-block, .archive-link, .about h2.np, .sub-divider, .sub-sec{ display:none !important; }
      .wrap{ padding:0; max-width:none; }
      .about-head{ padding:0 0 16px; }
      .about-head h1{ font-size:38px; }
      .about-photos{ max-width:500px; margin:0 auto; gap:9px; }
      .about-bio{ margin-top:16px; }
      .about-bio p{ font-size:13px; line-height:1.75; margin-bottom:8px; }
      .facts{ margin-top:10px; }
      .facts div{ padding:6px 0; font-size:12.5px; }
      .about-photos img{ -webkit-print-color-adjust:exact; print-color-adjust:exact; }
      .about h2{ margin:18px 0 10px; font-size:21px; break-after:avoid; }
      .partners{ gap:10px; }
      .partners li{ width:68px; break-inside:avoid; }
      .partners img{ -webkit-print-color-adjust:exact; print-color-adjust:exact; }
      .exp li{ padding:4px 0; break-inside:avoid; }
      .exp .t{ font-size:12.5px; }
      .exp .v{ font-size:11.5px; }
      .year{ break-after:avoid; margin-top:14px; }
    }
'''

def build():
    photos = ''.join(f'<div><img src="../photos/{f}" alt="{attr(a)}"></div>' for f, a in PHOTOS)
    bio = ''.join(f'<p class="lang-zh">{esc(z)}</p>' for z in BIO_ZH) + ''.join(f'<p class="lang-en">{esc(e)}</p>' for e in BIO_EN)
    facts = ''.join(f'<div><dt>{both(*k)}</dt><dd>{both(*v)}</dd></div>' for k, v in FACTS)
    facts += ''.join(f'<div><dt>{n}</dt><dd><a href="{attr(h)}"' + (' target="_blank" rel="noopener"' if h.startswith('https') else '') + f'>{esc(t)}</a></dd></div>' for n, h, t in LINKS)
    partners = ''.join(partner_li(*x) for x in PARTNERS)
    exp = ''
    for year, rows in EVENTS.items():
        lis = ''
        for d, t, v, links in rows:
            ls = ''.join(f'<a href="{h}">' + (both('歌單', 'Playlists') if lab == '歌單' else lab) + ' ↗</a>' for lab, h in links)
            lis += f'<li><span class="d">{d}</span><span><span class="t">{both(*t)}</span><span class="v">{both(*v)}</span></span>' + (f'<span class="l">{ls}</span>' if ls else '') + '</li>'
        exp += f'<p class="year">{year}</p><ul class="exp">{lis}</ul>'
    # wave divider + newsletter card, same block as a DJ set page
    NEWSLETTER = tpl[tpl.index('  <div class="sub-divider"'):tpl.index('</section>', tpl.index('<section class="sub-sec">')) + len('</section>')] + '\n'
    WAVE = NEWSLETTER[:NEWSLETTER.index('  <section class="sub-sec">')]
    main = f'''  <main class="about">
    <header class="about-head">
      <p class="eyebrow">Profile</p>
      <h1>About GeneYao</h1>
      <p class="role">Music Lover / Selector / DJ</p>
    </header>
    <div class="about-photos">{photos}</div>
    <div class="about-bio">{bio}</div>
    <dl class="facts">{facts}</dl>
    <h2>{both('合作單位與場地', 'Partners and Venues')}</h2>
    <ul class="partners">{partners}</ul>
    <h2>{both('活動經歷', 'Selected Experience')}</h2>
    {exp}
{WAVE}    <h2 class="np">{both('作品與歌單', 'Mixes and Playlists')}</h2>
    <a class="archive-link" href="../archive/">
      <span class="ico" aria-hidden="true">
        <svg viewBox="0 0 44 44" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12.5 25v-3a9.5 9.5 0 0 1 19 0v3"/><rect x="9.5" y="24" width="6.5" height="10" rx="3"/><rect x="28" y="24" width="6.5" height="10" rx="3"/></svg>
      </span>
      <span class="txt">Archive Mixes/<wbr>Playlists
        <span class="sub">{both('收錄所有 set 與歌單', 'Browse all sets and playlists')}</span>
      </span>
      <svg class="arrow" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M4 12L12 4M6 4h6v6"/></svg>
    </a>
{NEWSLETTER}  </main>'''
    page = page_shell('About', 'GeneYao 的簡介、合作單位與活動經歷', 'about/', main, '../', CSS=CSS, contact=True)
    os.makedirs(os.path.join(ROOT, 'about'), exist_ok=True)
    open(os.path.join(ROOT, 'about', 'index.html'), 'w', encoding='utf-8').write(page)
    print('built about/')

if __name__ == '__main__':
    build()

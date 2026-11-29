# Gera os 4 READMEs (pt, en, es, zh) e as aberturas animadas (assets/crawl-*.svg).
# Uso: python gerar.py
import io, os, random, html
from urllib.parse import quote

AQUI = os.path.dirname(os.path.abspath(__file__))
U = "lucianotadv-svg"
BASE = f"https://github.com/{U}/{U}/blob/main/"
LINKS = {"pt": f"https://github.com/{U}", "en": BASE + "README.en.md", "es": BASE + "README.es.md", "zh": BASE + "README.zh.md"}
NOMES = {"pt": "🇧🇷 Português", "en": "🇺🇸 English", "es": "🇪🇸 Español", "zh": "🇨🇳 中文"}
ARQ = {"pt": "README.md", "en": "README.en.md", "es": "README.es.md", "zh": "README.zh.md"}
IG = "https://www.instagram.com/cintraetorresadvogados/"
FB = "https://www.facebook.com/profile.php?id=61596727305295"
AMARELO, LARANJA, CIANO ="FFE81F", "FF5F1F", "00E5FF"

T = {
"pt": dict(
  ep="EPISÓDIO I", tit="UMA NOVA ADVOCACIA",
  crawl=["É um período de prazos implacáveis. Publicações chegam de todos os tribunais da galáxia, e cada minuto perdido pode custar uma causa.",
         "De uma base secreta em São Paulo, o advogado LUCIANO TORRES ALMEIDA reuniu código, inteligência artificial e o Direito para montar sua própria frota de robôs.",
         "Sua missão: derrotar a burocracia, organizar cada processo e devolver ao advogado o tempo de pensar..."],
  alt_crawl="Abertura animada: Episódio I, Uma nova advocacia",
  alt_hangar="Luciano Torres Almeida em traje de piloto, diante de uma nave no hangar",
  alt_piloto="Retrato de Luciano em traje de piloto, segurando o capacete",
  typing=["Advogado • Empreendedor • Entusiasta de tecnologia", "Execuções • Imobiliário • Usucapião", "Lei + Código + IA = Justiça em velocidade de dobra"],
  b_base="Base", b_base_v="São Paulo/SP", b_status="Status", b_status_v="Em missão",
  h_term="TERMINAL DE BORDO", h_rel="RELATÓRIO DE MISSÃO", h_arm="ARSENAL", h_frota="FROTA", h_freq="FREQUÊNCIAS ABERTAS",
  term=[("whoami", "Luciano Torres Almeida :: advogado · empreendedor · entusiasta de tecnologia"),
        ("cat ./base.txt", "Cintra & Torres Advogados Associados — São Paulo, Brasil"),
        ("ls ./especialidades", "execucoes/  cobranca/  imobiliario/  usucapiao/"),
        ("sudo ./hiperpropulsor --burocracia=0", "[OK] prazos sob controle · robôs online · café no ponto")],
  pil="Piloto em três frentes:",
  bul=[("⚖️", "Advogado", "sócio do <b>Cintra & Torres Advogados Associados</b>, com atuação em <b>execuções e cobrança</b> (pelo credor e na defesa do executado) e em <b>direito imobiliário</b>, com ampla experiência em <b>usucapião</b>."),
       ("🚀", "Empreendedor", "construindo um escritório que trabalha com processos claros, dados organizados e atendimento próximo."),
       ("🤖", "Entusiasta de tecnologia", "automação, inteligência artificial e sistemas próprios para tirar o trabalho repetitivo do caminho e deixar o advogado livre para pensar.")],
  frase="Que a técnica esteja com você.",
  th=("Nave", "Missão"),
  frota=[("Sistema Cintra & Torres", "(privado)", "Gestão do escritório: captura automática das publicações do DJEN, pastas de processos, agenda de prazos, gerador de petições no papel timbrado e robôs especialistas."),
         ("Robô do DJEN", "", "Três vezes por dia, busca as publicações dos advogados do escritório e as arquiva na pasta de cada processo."),
         ("Esquadrão de especialistas", "", "Agentes de IA para Civil, Família, Execuções, Previdenciário, Trabalhista, Criminal e Marketing Jurídico — sempre com revisão do advogado.")],
  freq="Interessado em <b>direito, gestão de escritórios e tecnologia aplicada à advocacia</b>: automação de rotinas, organização de dados processuais e uso responsável de IA no dia a dia jurídico.",
  oab="⚖️ Conteúdo informativo, nos termos do Código de Ética e Disciplina da OAB e do Provimento 205/2021.",
  font="Fira+Code"),
"en": dict(
  ep="EPISODE I", tit="A NEW LAW PRACTICE",
  crawl=["It is a period of relentless deadlines. Notices arrive from every court in the galaxy, and every lost minute may cost a case.",
         "From a secret base in São Paulo, lawyer LUCIANO TORRES ALMEIDA has joined code, artificial intelligence and the Law to build his own fleet of robots.",
         "His mission: defeat bureaucracy, bring order to every case and give lawyers back the time to think..."],
  alt_crawl="Animated opening: Episode I, A new law practice",
  alt_hangar="Luciano Torres Almeida in a pilot suit, in front of a starship in the hangar",
  alt_piloto="Portrait of Luciano in a pilot suit, holding the helmet",
  typing=["Lawyer • Entrepreneur • Tech enthusiast", "Debt enforcement • Real estate • Adverse possession", "Law + Code + AI = Justice at warp speed"],
  b_base="Base", b_base_v="São Paulo, Brazil", b_status="Status", b_status_v="On a mission",
  h_term="ONBOARD TERMINAL", h_rel="MISSION REPORT", h_arm="ARSENAL", h_frota="FLEET", h_freq="OPEN FREQUENCIES",
  term=[("whoami", "Luciano Torres Almeida :: lawyer · entrepreneur · tech enthusiast"),
        ("cat ./base.txt", "Cintra & Torres Advogados Associados — São Paulo, Brazil"),
        ("ls ./practice", "debt-enforcement/  collections/  real-estate/  adverse-possession/"),
        ("sudo ./hyperdrive --bureaucracy=0", "[OK] deadlines under control · robots online · coffee ready")],
  pil="A pilot on three fronts:",
  bul=[("⚖️", "Lawyer", "partner at <b>Cintra & Torres Advogados Associados</b>, working on <b>debt enforcement and collection</b> (for creditors and in the defense of debtors) and <b>real estate law</b>, with broad experience in <b>adverse possession (usucapião)</b>."),
       ("🚀", "Entrepreneur", "building a law firm that runs on clear processes, organized data and close client care."),
       ("🤖", "Technology enthusiast", "automation, artificial intelligence and in-house systems that clear repetitive work out of the way and leave the lawyer free to think.")],
  frase="May the tech be with you.",
  th=("Ship", "Mission"),
  frota=[("Cintra & Torres System", "(private)", "Firm management: automatic capture of court notices (DJEN), case folders, deadline calendar, petition generator on the firm's letterhead and specialist robots."),
         ("DJEN Robot", "", "Three times a day, fetches the notices addressed to the firm's lawyers and files them in each case folder."),
         ("Specialist squadron", "", "AI agents for Civil, Family, Debt Enforcement, Social Security, Labor, Criminal Law and Legal Marketing — always reviewed by a lawyer.")],
  freq="Interested in <b>law, law firm management and legal technology</b>: process automation, organized case data and responsible use of AI in everyday legal work.",
  oab="⚖️ Informational content, in accordance with the Brazilian Bar (OAB) Code of Ethics and Provimento 205/2021.",
  font="Fira+Code"),
"es": dict(
  ep="EPISODIO I", tit="UNA NUEVA ABOGACÍA",
  crawl=["Es una época de plazos implacables. Las notificaciones llegan de todos los tribunales de la galaxia, y cada minuto perdido puede costar un caso.",
         "Desde una base secreta en São Paulo, el abogado LUCIANO TORRES ALMEIDA ha unido código, inteligencia artificial y Derecho para armar su propia flota de robots.",
         "Su misión: derrotar a la burocracia, ordenar cada proceso y devolver al abogado el tiempo para pensar..."],
  alt_crawl="Apertura animada: Episodio I, Una nueva abogacía",
  alt_hangar="Luciano Torres Almeida con traje de piloto, frente a una nave en el hangar",
  alt_piloto="Retrato de Luciano con traje de piloto, sosteniendo el casco",
  typing=["Abogado • Emprendedor • Entusiasta de la tecnología", "Ejecuciones • Inmobiliario • Usucapión", "Ley + Código + IA = Justicia a velocidad warp"],
  b_base="Base", b_base_v="São Paulo, Brasil", b_status="Estado", b_status_v="En misión",
  h_term="TERMINAL DE A BORDO", h_rel="INFORME DE MISIÓN", h_arm="ARSENAL", h_frota="FLOTA", h_freq="FRECUENCIAS ABIERTAS",
  term=[("whoami", "Luciano Torres Almeida :: abogado · emprendedor · entusiasta de la tecnología"),
        ("cat ./base.txt", "Cintra & Torres Advogados Associados — São Paulo, Brasil"),
        ("ls ./especialidades", "ejecuciones/  cobranzas/  inmobiliario/  usucapion/"),
        ("sudo ./hiperimpulsor --burocracia=0", "[OK] plazos bajo control · robots en línea · café listo")],
  pil="Piloto en tres frentes:",
  bul=[("⚖️", "Abogado", "socio de <b>Cintra & Torres Advogados Associados</b>, con actuación en <b>ejecuciones y cobranzas</b> (por el acreedor y en la defensa del ejecutado) y en <b>derecho inmobiliario</b>, con amplia experiencia en <b>usucapión</b>."),
       ("🚀", "Emprendedor", "construyendo un despacho que trabaja con procesos claros, datos organizados y atención cercana."),
       ("🤖", "Entusiasta de la tecnología", "automatización, inteligencia artificial y sistemas propios para sacar del camino el trabajo repetitivo y dejar al abogado libre para pensar.")],
  frase="Que la técnica te acompañe.",
  th=("Nave", "Misión"),
  frota=[("Sistema Cintra & Torres", "(privado)", "Gestión del despacho: captura automática de las notificaciones judiciales (DJEN), carpetas de procesos, agenda de plazos, generador de escritos en el membrete del despacho y robots especialistas."),
         ("Robot del DJEN", "", "Tres veces al día, busca las notificaciones de los abogados del despacho y las archiva en la carpeta de cada proceso."),
         ("Escuadrón de especialistas", "", "Agentes de IA para Civil, Familia, Ejecuciones, Previsión Social, Laboral, Penal y Marketing Jurídico — siempre con revisión del abogado.")],
  freq="Interesado en <b>derecho, gestión de despachos y tecnología aplicada a la abogacía</b>: automatización de rutinas, organización de datos procesales y uso responsable de la IA en el día a día jurídico.",
  oab="⚖️ Contenido informativo, conforme al Código de Ética de la Orden de los Abogados de Brasil (OAB) y al Provimento 205/2021.",
  font="Fira+Code"),
"zh": dict(
  ep="第一集", tit="律政新希望",
  crawl=["这是一个期限无情的时代。来自银河系各个法院的公告纷至沓来，每浪费一分钟，都可能输掉一场官司。",
         "在圣保罗的一座秘密基地里，律师 LUCIANO TORRES ALMEIDA 将代码、人工智能与法律结合，组建了自己的机器人舰队。",
         "他的使命：击败官僚主义，让每一个案件井然有序，把思考的时间还给律师……"],
  alt_crawl="动画开场：第一集，律政新希望",
  alt_hangar="身穿飞行员制服的 Luciano Torres Almeida，站在机库中的飞船前",
  alt_piloto="Luciano 身穿飞行员制服、手持头盔的肖像",
  typing=["律师 • 创业者 • 科技爱好者", "债务执行 • 房地产法 • 时效取得", "法律 + 代码 + AI = 曲速正义"],
  b_base="基地", b_base_v="巴西圣保罗", b_status="状态", b_status_v="执行任务中",
  h_term="机载终端", h_rel="任务报告", h_arm="武器库", h_frota="舰队", h_freq="开放频道",
  term=[("whoami", "Luciano Torres Almeida :: 律师 · 创业者 · 科技爱好者"),
        ("cat ./base.txt", "Cintra & Torres Advogados Associados — 巴西圣保罗"),
        ("ls ./practice", "债务执行/  催收/  房地产/  时效取得/"),
        ("sudo ./hyperdrive --bureaucracy=0", "[OK] 期限尽在掌控 · 机器人已上线 · 咖啡已就绪")],
  pil="三条战线上的飞行员：",
  bul=[("⚖️", "律师", "<b>Cintra & Torres Advogados Associados</b>（巴西圣保罗）合伙人，专注于<b>债务执行与催收</b>（代理债权人，也为被执行人辩护）以及<b>房地产法</b>，在<b>时效取得（usucapião）</b>方面经验丰富。"),
       ("🚀", "创业者", "打造一家以清晰流程、有序数据和贴心服务为基础的律师事务所。"),
       ("🤖", "科技爱好者", "借助自动化、人工智能和自研系统，把重复性工作清出跑道，让律师专注于思考。")],
  frase="愿技术与你同在。",
  th=("飞船", "任务"),
  frota=[("Cintra & Torres 系统", "（私有）", "律所管理系统：自动获取法院电子公告（DJEN）、案件文件夹、期限日程、使用律所信笺的诉状生成器，以及各领域的专家机器人。"),
         ("DJEN 机器人", "", "每天三次检索发给本所律师的公告，并归档到对应案件的文件夹中。"),
         ("专家中队", "", "覆盖民法、家事法、债务执行、社会保障法、劳动法、刑法和法律营销的 AI 助手——所有成果均经律师审核。")],
  freq="关注<b>法律、律所管理与法律科技</b>：流程自动化、案件数据整理，以及在日常法律工作中负责任地使用人工智能。",
  oab="⚖️ 本页内容仅供参考，符合巴西律师协会（OAB）职业道德守则及第 205/2021 号规定。",
  font="Noto+Sans+SC"),
}


def crawl_svg(t, lang):
    """Abertura animada: campo de estrelas e texto amarelo subindo em perspectiva."""
    rnd = random.Random(42)
    W, H = 900, 420
    stars = []
    for i in range(170):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        r = rnd.choice([0.6, 0.8, 1, 1.2, 1.6])
        d = rnd.uniform(1.5, 4.5)
        stars.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" style="animation:tw {d:.1f}s ease-in-out {rnd.uniform(0, 4):.1f}s infinite"/>')
    paras = "".join(f"<p>{html.escape(p)}</p>" for p in t["crawl"])
    fam = "'Noto Sans SC','Microsoft YaHei','PingFang SC',sans-serif" if lang == "zh" else "'Franklin Gothic Medium','Arial Narrow',Arial,sans-serif"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(t['alt_crawl'])}">
<style>
@keyframes tw{{0%,100%{{opacity:.25}}50%{{opacity:1}}}}
@keyframes crawl{{0%{{transform:rotateX(26deg) translateY(430px)}}100%{{transform:rotateX(26deg) translateY(-1250px)}}}}
.vp{{width:{W}px;height:{H}px;perspective:330px;perspective-origin:50% 0%;overflow:hidden;position:relative}}
.cr{{position:absolute;left:150px;width:600px;top:0;transform-origin:50% 0%;animation:crawl 38s linear infinite;color:#{AMARELO};font-family:{fam};font-weight:700;font-size:25px;line-height:1.45;text-align:justify}}
.cr h3{{margin:0;text-align:center;font-size:22px;letter-spacing:4px}}
.cr h2{{margin:0 0 26px;text-align:center;font-size:40px;letter-spacing:3px}}
.cr p{{margin:0 0 22px}}
</style>
<rect width="{W}" height="{H}" fill="#000"/>
{''.join(stars)}
<foreignObject x="0" y="0" width="{W}" height="{H}">
<div xmlns="http://www.w3.org/1999/xhtml" class="vp"><div class="cr"><h3>{html.escape(t['ep'])}</h3><h2>{html.escape(t['tit'])}</h2>{paras}</div></div>
</foreignObject>
<defs><linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset=".45" stop-color="#000" stop-opacity="0"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#f)"/>
</svg>
'''


def badge(label, value, color, logo=None, lc="000000"):
    q = lambda s: quote(s.replace("-", "--").replace("_", "__"), safe="")
    extra = f"&logo={logo}&logoColor={color}" if logo else ""
    return f'<img src="https://img.shields.io/badge/{q(label)}-{q(value)}-{color}?style=for-the-badge&labelColor={lc}{extra}" alt="{html.escape(label)}: {html.escape(value)}">'


def readme(lang):
    t = T[lang]
    sw = " · ".join(f"<b>{NOMES[l]}</b>" if l == lang else f'<a href="{LINKS[l]}">{NOMES[l]}</a>' for l in NOMES)
    typing = ("https://readme-typing-svg.demolab.com?font=" + t["font"] + "&weight=700&size=22&duration=3200&pause=900"
              f"&color={AMARELO}&center=true&vCenter=true&width=760&lines=" + ";".join(quote(x) for x in t["typing"]))
    term = "\n".join(f"luciano@cintra-torres:~$ {c}\n{o}" for c, o in t["term"])
    bul = "\n".join(f"- {e} <b>{n}</b> — {d}" for e, n, d in t["bul"])
    frota = "\n".join(f"| 🛸 <b>{n}</b> {p} | {d} |" for n, p, d in t["frota"])
    footer = ("https://capsule-render.vercel.app/api?type=waving&section=footer&height=130&color=0:000000,50:" + LARANJA + ",100:" + AMARELO
              + "&text=" + quote(t["frase"]) + "&fontSize=26&fontColor=000000&fontAlignY=72")
    return f'''<p align="center">{sw}</p>

<p align="center">
  <img src="assets/crawl-{lang}.svg" alt="{html.escape(t['alt_crawl'])}" width="100%">
</p>

<p align="center">
  <img src="imagens/hangar.jpg" alt="{html.escape(t['alt_hangar'])}" width="100%">
</p>

<h1 align="center">⟪ LUCIANO TORRES ALMEIDA ⟫</h1>

<p align="center">
  <a href="{LINKS[lang]}"><img src="{typing}" alt="{html.escape(' · '.join(t['typing']))}"></a>
</p>

<p align="center">
  {badge("OAB/SP", "358.951", AMARELO)}
  {badge(t["b_base"], t["b_base_v"], CIANO)}
  {badge(t["b_status"], t["b_status_v"], LARANJA)}
  <img src="https://komarev.com/ghpvc/?username={U}&label=VISITORS&color=000000&style=for-the-badge" alt="visitors">
</p>

## `>_` {t["h_term"]}

```console
{term}
luciano@cintra-torres:~$ █
```

## 🛰️ {t["h_rel"]}

<img src="imagens/piloto.jpg" alt="{html.escape(t['alt_piloto'])}" width="290" align="right">

<b>{t["pil"]}</b>

{bul}

> <i>⟢ {t["frase"]}</i>

<br clear="right">

## ⚙️ {t["h_arm"]}

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,js,html,css,git,github,vscode,windows&theme=dark" alt="Python, JavaScript, HTML, CSS, Git, GitHub, VS Code, Windows"><br><br>
  <img src="https://img.shields.io/badge/Claude-AI%20copilot-D97757?style=for-the-badge&labelColor=000000&logo=anthropic&logoColor=D97757" alt="Claude">
</p>

## 🛩️ {t["h_frota"]}

| {t["th"][0]} | {t["th"][1]} |
|---|---|
{frota}

## 📡 {t["h_freq"]}

{t["freq"]}

<p align="center">
  <a href="{IG}"><img src="https://img.shields.io/badge/Instagram-@cintraetorresadvogados-E4405F?style=for-the-badge&labelColor=000000&logo=instagram&logoColor=E4405F" alt="Instagram @cintraetorresadvogados"></a>
  <a href="{FB}"><img src="https://img.shields.io/badge/Facebook-Cintra%20%26%20Torres-1877F2?style=for-the-badge&labelColor=000000&logo=facebook&logoColor=1877F2" alt="Facebook Cintra & Torres"></a>
</p>

<img src="{footer}" alt="{html.escape(t['frase'])}" width="100%">

<p align="center"><sub>{t["oab"]}</sub></p>
'''


os.makedirs(os.path.join(AQUI, "assets"), exist_ok=True)
for lang in T:
    io.open(os.path.join(AQUI, "assets", f"crawl-{lang}.svg"), "w", encoding="utf8", newline="\n").write(crawl_svg(T[lang], lang))
    io.open(os.path.join(AQUI, ARQ[lang]), "w", encoding="utf8", newline="\n").write(readme(lang))
print("ok")

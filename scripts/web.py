#!/usr/bin/env python3
"""Build the website into _site/ from the same data as the Markdown pages.

python3 scripts/web.py          build
python3 scripts/web.py --serve  build, then preview on http://127.0.0.1:8765
python3 scripts/web.py --release  build for the public site; stops if the legal notice is missing

The legal notice is never committed. It comes from the OPERATOR_JSON variable or from operator.json:
{"name": "", "address": ["", ""], "email": ""}
"""
import functools, hashlib, html, http.server, json, os, re, shutil, sys
from build import CATS, KIND, LANGS, LEVEL, NAME, ROOT, SCOPE, STATUS, TAGLINE, USE, gains, load, status

SITE = "https://embodiedaimap.dev"
REPO = "https://github.com/weijt606/embodied-ai-map"
OUT = ROOT / "_site"
LEGAL_DATE = "2027-01-01"  # change together with the text of terms() or privacy()


def operator():
    """Who runs the site, for the legal notice. Errors never print the values."""
    f = ROOT / "operator.json"; raw = os.environ.get("OPERATOR_JSON") or (f.read_text("utf-8") if f.exists() else "")
    if not raw: return None
    try: o = json.loads(raw)
    except ValueError: sys.exit("Legal notice: not valid JSON")
    text = lambda x: isinstance(x, str) and bool(x.strip())
    if not (isinstance(o, dict) and text(o.get("name")) and text(o.get("email")) and re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", o["email"]) and isinstance(o.get("address"), list) and o["address"] and all(map(text, o["address"]))):
        sys.exit("Legal notice: needs name, email and address (a list of lines), none of them empty")
    return o


OPERATOR = operator()
e = functools.partial(html.escape, quote=True)
JOINTS = {"model": (15.1, 55.19, 8.71), "dataset": (30.41, 37.33, 7.91), "simulator": (45.09, 53.2, 7.05), "framework": (58.67, 37.04, 6.4), "hardware": (71.52, 50.63, 5.76)}  # left, top and width in percent of the stage, rest pose
ZH_LICENCE = {"Not stated": "未说明", "Varies by model": "各模型不同", "BSD-3-Clause (package metadata only)": "BSD-3-Clause（仅包元数据）", "Per package": "各软件包分别声明", "See model LICENSE": "见模型附带的 LICENSE"}


class Lang:
    def __init__(self, lang):
        self.lang, self.i, self.pre = lang, LANGS.index(lang), "/zh" if lang == "zh" else ""

    def __call__(self, zh, en): return zh if self.lang == "zh" else en


def asset(name):
    return f"/{name}?v={hashlib.sha256((OUT / name).read_bytes()).hexdigest()[:8]}"


def page(t, path, title, desc, body, kind="page", crumbs=()):
    """Shared frame. path is the English path, such as /projects/lerobot/."""
    url = SITE + t.pre + path
    data = [{"@context": "https://schema.org", "@type": "WebSite", "name": NAME[t.i], "alternateName": NAME[1 - t.i], "url": SITE + t.pre + "/", "description": TAGLINE[t.i], "inLanguage": t("zh-Hans", "en"), "sameAs": [REPO]}] if kind == "home" else []
    if crumbs:
        data.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": n, "name": a, "item": SITE + b} for n, (a, b) in enumerate([(NAME[t.i], t.pre + "/"), *crumbs], 1)]})
    ld = "".join('<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False).replace("<", "\\u003c") + "</script>" for d in data)
    nav = [(t.pre + "/#projects", t("项目", "Projects")), (t.pre + "/#robots", t("机器人", "Robots")), (t.pre + "/stars/", t("星标榜", "Star gains")), (t.pre + "/about/", t("说明", "About"))]
    here = ' aria-current="page"'; part = {"projects": "/#projects", "robots": "/#robots"}.get(path.split("/")[1], path)
    items = "".join(f'<a href="{h}"{here if h == t.pre + part else ""}>{n}</a>' for h, n in nav)
    switch = f'<a class="lang" href="{"" if t.pre else "/zh"}{path}" lang="{t("en", "zh-Hans")}" hreflang="{t("en", "zh-Hans")}" aria-label="{t("Switch to English", "切换到中文")}">{t("EN", "中文")}</a>'
    links = lambda title, rows: f'<nav aria-label="{title}">' + "".join(f'<a href="{h}">{n}</a>' for h, n in rows) + "</nav>"
    legal = [(t.pre + "/terms/", t("使用条款", "Terms")), (t.pre + "/privacy/", t("隐私说明", "Privacy"))] + ([(t.pre + "/imprint/", t("法律声明（Impressum）", "Legal notice (Impressum)"))] if OPERATOR else [])
    foot = links(t("浏览", "Browse"), nav[:-1]) + links(t("参与", "Contribute"), [(REPO + "/issues/new?template=suggest-project.yml", t("推荐项目", "Suggest a project")), (REPO + "/issues/new?template=correction.yml", t("纠错", "Send a correction")), (REPO, "GitHub")]) + links(t("关于本站", "This site"), [nav[-1], *legal])
    return f"""<!DOCTYPE html>
<html lang="{t('zh-Hans', 'en')}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}{path}">
<link rel="alternate" hreflang="zh-Hans" href="{SITE}/zh{path}">
<link rel="alternate" hreflang="x-default" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME[t.i]}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og-{t.lang}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f1f1ef">
<link rel="icon" href="{asset('icon.svg')}" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/hanken-grotesk.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{asset('style.css')}">
<script src="{asset('site.js')}" defer></script>
{ld}
</head>
<body>
<a class="skip" href="#main">{t('跳到正文', 'Skip to content')}</a>
<header class="bar">
<a class="brand" href="{t.pre}/">{ICON}<span>{NAME[t.i]}</span></a>
<nav class="links" aria-label="{t('主导航', 'Main')}">{items}</nav>
<a class="find" href="{t.pre}/#projects" data-index="{asset(t('search-zh.json', 'search-en.json'))}" aria-label="{t('搜索', 'Search')}">{FIND}<span>{t('搜索', 'Search')}</span><kbd>⌘K</kbd></a>
<a class="ib gh" href="{REPO}" aria-label="GitHub" title="GitHub">{GITHUB}</a>
{switch}
<button type="button" class="ib burger" popovertarget="menu" aria-label="{t('菜单', 'Menu')}">{BURGER}</button>
<nav id="menu" popover aria-label="{t('菜单', 'Menu')}">{items}<div>{switch}<a href="{REPO}">GitHub</a></div></nav>
</header>
<dialog class="palette" aria-label="{t('搜索', 'Search')}"><label>{FIND}<input type="text" role="combobox" aria-expanded="true" aria-controls="hits" aria-autocomplete="list" autocomplete="off" spellcheck="false" autofocus aria-label="{t('搜索', 'Search')}" placeholder="{t('搜索项目、厂商或机器人', 'Search projects, makers or robots')}"></label><ul id="hits" role="listbox" aria-label="{t('结果', 'Results')}"></ul><p hidden>{t('没有找到，换个词试试。', 'Nothing found. Try another word.')}</p><span class="sr" role="status" data-text="{t('{n} 个结果', 'Results: {n}')}"></span></dialog>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<div><a class="brand" href="{t.pre}/">{ICON}<span>{NAME[t.i]}</span></a>
<p>{t('许可证摘要是我们的理解，不是法律意见。兼容情况来自官方文档，我们没有实测。名称和商标归其所有者。', 'Licence summaries are our reading, not legal advice. Compatibility comes from official documentation; we have not tested it. Names and trademarks belong to their owners.')}</p></div>
{foot}
</div></footer>
</body>
</html>
"""


# web/logo.svg is the full logo. ICON has the same proportions without the joints, for sizes below 48 px.
ICON = '<svg viewBox="0 0 128 128" width="32" height="32" aria-hidden="true"><rect width="128" height="128" rx="33" fill="#141517"/><g fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round"><path stroke-width="10.5" d="M18.8 43.2 27.5 60.9 50 49.75 69.5 49.5 80.5 31.7"/><path stroke-width="12.6" d="M50 51 63.5 73.25M67.9 114.8 50.4 95.7 63.5 73.25 86.6 61.3 104 42"/></g><rect x="25" y="10" width="36.6" height="27.4" rx="12.5" fill="#fff"/><rect x="36.3" y="18.5" width="25.3" height="10.4" rx="5.2" fill="#ff5b0a"/></svg>'

FIND = '<svg viewBox="0 0 16 16" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><circle cx="7" cy="7" r="4.5"/><path d="m10.5 10.5 3.5 3.5"/></svg>'
BURGER = '<svg viewBox="0 0 16 16" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><path d="M2.5 5h11M2.5 11h11"/></svg>'
GITHUB = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></svg>'  # Simple Icons, CC0


def verdict(t, k): return f'<span class="g {k}">{USE[k][t.i]}</span>'


def picture(c):
    src = asset(f'img/{c}.webp')
    return f'<img class="obj" src="{src}" alt="" width="800" height="800" loading="lazy">'


def row(t, p):
    have = {l["scope"]: l["commercial"] for l in p["licenses"]}; tags = " ".join(f"{k}-{v}" for k, v in have.items())
    if all(v == "yes" for v in have.values()): tags += " all-yes"
    s = status(p)
    cells = "".join(f'<li class="g {have[k]}">{v[t.i]}<span class="sr">{t("：", ": ")}{USE[have[k]][t.i]}</span></li>' for k, v in SCOPE.items() if k in have)
    old = f' <span class="st {s}">{STATUS[s][t.i]}</span>' if s != "active" else ""
    return f"""<li class="row" data-cat="{p['category']}" data-use="{tags}" data-status="{s}" data-text="{e((p['name'] + ' ' + p['repo'] + ' ' + ' '.join(p['summary'].values()) + ' ' + ' '.join(p['who'])).lower())}">
<div class="what"><h4><a href="{t.pre}/projects/{p['id']}/">{e(p['name'])}</a></h4><p>{e(p['summary'][t.lang])}{old}</p></div>
<ul class="marks">{cells}</ul><p class="meta">{p['snapshot']['stars']:,} <span class="u">{t('星', 'stars')}</span></p>
</li>"""


def board_html(t, ps, history):
    g, by = gains(history), {p["id"]: p for p in ps}
    if not g:
        start = history[0]["date"]
        return '<p class="wait">' + t(f"从 {start} 开始记录星数，约一周后公布第一期。", f"We started recording stars on {start}. The first ranking follows about a week later.") + "</p>"
    top = [(i, n) for i, n in g[2] if i in by and n > 0][:10]; most = max((n for _, n in top), default=1)
    rows = "".join(f'<li><a href="{t.pre}/projects/{i}/">{e(by[i]["name"])}</a><span class="gauge"><i style="width:{n / most * 100:.1f}%"></i></span><b>+{n:,}</b><span class="tot">★ {by[i]["snapshot"]["stars"]:,}</span></li>' for i, n in top)
    return f'<p>{t(f"{g[0]} 到 {g[1]} 的净新增星数，前 10 名。", f"Net stars gained from {g[0]} to {g[1]}, top 10.")}</p><ol class="board">{rows}</ol>'


def home(t, ps, cs):
    n = {c: sum(p["category"] == c for p in ps) for c, *_ in CATS}
    joints = "".join(f'<a class="joint" href="#{c}" style="left:{JOINTS[c][0]}%;top:{JOINTS[c][1]}%;width:{JOINTS[c][2]}%"><b>{n[c]}</b><span>{t({"framework": "框架工具", "hardware": "硬件"}.get(c, zh), {"framework": "Frameworks", "hardware": "Hardware"}.get(c, en))}</span></a>' for c, zh, en in CATS)
    robots = ""
    for c in cs:
        ready = [m["item"] for m in c["models"] if m["level"] == "ready"]
        robots += f'<a class="robot" href="{t.pre}/robots/{c["id"]}/"><h3>{e(c["name"])}</h3><p>{e(c["kind"][t.lang])}</p><p class="big">{len(ready)}</p><p class="cap">{t("个模型有现成权重", "models with a ready checkpoint")}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in ready)}</ul><span class="more">{t("查看兼容表", "See the full table")}</span></a>'
    opt = lambda v, s: f'<option value="{v}">{s}</option>'
    yes = lambda k: t(f"{SCOPE[k][0]}可商用", f"{SCOPE[k][1]}: yes")
    filters = f"""<form class="filters" role="search" hidden>
<fieldset><legend>{t('类别', 'Category')}</legend>{''.join(f'<label><input type="radio" name="cat" value="{v}"{" checked" if not v else ""}><span>{s}</span></label>' for v, s in [("", t("全部", "All")), *((c, t({"framework": "框架工具"}.get(c, zh), {"framework": "Frameworks", "hardware": "Hardware"}.get(c, en))) for c, zh, en in CATS)])}</fieldset>
<label>{t('搜索', 'Search')}<input type="search" name="q" autocomplete="off" placeholder="{t('名称、厂商或用途', 'Name, maker or purpose')}"></label>
<label>{t('能否商用', 'Commercial use')}<select name="use">{opt('', t('不限', 'Any'))}{opt('all-yes', t('所列部分都可商用', 'Every listed part: yes'))}{''.join(opt(k + '-yes', yes(k)) for k in ('code', 'weights', 'data', 'hardware'))}</select></label>
<label>{t('维护状态', 'Maintenance')}<select name="status">{opt('', t('不限', 'Any'))}{''.join(opt(k, v[t.i]) for k, v in STATUS.items())}</select></label>
<p class="count" aria-live="polite" data-one="{t('{n} 个项目', '{n} project')}" data-many="{t('{n} 个项目', '{n} projects')}"></p>
<button type="reset">{t('清除', 'Clear')}</button>
</form>"""
    groups = "".join(f'<section class="group" id="{c}"><div class="side"><h3>{t(zh, en)} <small>{n[c]}</small></h3>{picture(c)}</div><div><ul class="rows">{"".join(row(t, p) for p in sorted((p for p in ps if p["category"] == c), key=lambda p: -p["snapshot"]["stars"]))}</ul><button type="button" class="btn all" data-text="{t("展开其余 {n} 个", "Show {n} more")}" hidden></button></div></section>' for c, zh, en in CATS)
    body = f"""<section class="hero"><div class="wrap">
<h1>{NAME[t.i]}</h1>
<div class="say"><p>{t('每个项目的代码、权重、数据和硬件能不能商用，能配哪些机器人，一处查清。', 'See whether the code, weights, data and hardware of each project allow commercial use, and which robots they work with.')}</p>
<p class="go"><a class="btn main" href="#projects">{t('浏览项目', 'Browse projects')}</a><a class="btn" href="#robots">{t('从机器人找模型', 'Start from a robot')}</a></p></div>
<div class="arm"><img class="pic" src="{asset('arm.webp')}" alt="" width="1600" height="960"><nav aria-label="{t('按类别浏览', 'Browse by category')}">{joints}</nav></div>
</div></section>
<section class="dark" id="robots"><div class="wrap"><h2>{t('你的机器人能跑什么模型？', 'What runs on your robot?')}</h2><img class="reach" src="{asset('img/dark.webp')}" alt="" width="1481" height="894" loading="lazy"><div class="two">{robots}</div></div></section>
<section class="wrap" id="projects"><h2>{t('项目', 'Projects')}</h2>
{filters}
<div class="key"><ul>{''.join(f'<li>{verdict(t, k)}</li>' for k in ('yes', 'conditional', 'no', 'unclear'))}</ul><p>{t('符号表示各部分能否商用；可商用也要遵守署名等条款。按星数排列，不是质量排名。', 'Marks show commercial use of each part; terms such as attribution still apply. Sorted by stars, not by quality.')}</p></div>
{groups}<p class="empty" hidden>{t('没有符合条件的项目，试试放宽筛选。', 'No project matches. Try fewer filters.')}</p></section>
<script src="{asset('app.js')}" defer></script>
<script src="{asset('arm.js')}" type="module"></script>"""
    return page(t, "/", t(f"{NAME[0]}：具身智能项目、许可证与机器人兼容", f"{NAME[1]}: projects, licences and robot compatibility"), TAGLINE[t.i], body, "home")


def project(t, p, cs, ms):
    i = t.i; s = status(p); cat = {c[0]: t(c[1], c[2]) for c in CATS}[p["category"]]
    who = t("、", ", ").join(f'<a href="{e(ms[m]["url"])}">{e(ms[m]["name"][t.lang])}</a>' for m in p["maintainers"])
    lic = "".join(f"""<li><h3>{SCOPE[l['scope']][i]}</h3><p class="is">{verdict(t, l['commercial'])}</p><div><p class="name">{e(ZH_LICENCE.get(l['license'], l['license']) if t.lang == 'zh' else l['license'])}</p>{f"<p>{e(l['note'][t.lang])}</p>" if l['note'][t.lang] else ''}<p><a href="{e(l['source'])}">{t('查看依据', 'View source')}</a></p></div></li>""" for l in p["licenses"])
    uses = [(c, r) for c in cs for r in c["models"] + c["simulators"] if r["project"] == p["id"]]
    fit = "".join(f'<li><a href="{t.pre}/robots/{c["id"]}/">{e(c["name"])}</a><span>{e(r["item"])}</span><span class="lv {r["level"]}">{LEVEL[r["level"]][i].split(" ", 1)[1]}</span></li>' for c, r in uses)
    note = f'<p class="alert">{e(p["notice"][t.lang])} <a href="{e(p["notice"]["source"])}">{t("来源", "Source")}</a></p>' if p.get("notice") else ""
    body = f"""<article class="wrap detail"><p class="crumb"><a href="{t.pre}/#{p['category']}">{cat}</a></p>
<div class="top"><div><h1>{e(p['name'])}</h1><p class="lead">{e(p['summary'][t.lang])}</p>{note}</div>{picture(p['category'])}</div>
<dl class="spec"><div><dt>{t('维护方', 'Maintainer')}</dt><dd>{who}</dd></div><div><dt>{t('状态', 'Status')}</dt><dd><span class="st {s}">{STATUS[s][i]}</span></dd></div><div><dt>{t('最近提交', 'Last commit')}</dt><dd>{p['snapshot']['last_commit']}</dd></div><div><dt>{t('GitHub 星数', 'GitHub stars')}</dt><dd>{p['snapshot']['stars']:,}</dd></div></dl>
<p class="go"><a class="btn main" href="https://github.com/{e(p['repo'])}">{t('打开 GitHub 仓库', 'Open on GitHub')}</a></p>
<h2>{t('能否商用', 'Commercial use')}</h2><ul class="lics">{lic}</ul>
{f'<h2>{t("机器人兼容", "Robot compatibility")}</h2><ul class="fit">{fit}</ul>' if fit else ''}
<p class="fine">{t(f'许可证核实日期：{p["checked"]}。这是我们的理解，不是法律意见，以原文为准。', f'Licences checked on {p["checked"]}. This is our reading, not legal advice; the original text prevails.')} <a href="{REPO}/issues/new/choose">{t('报告错误', 'Report a mistake')}</a></p></article>"""
    return page(t, f"/projects/{p['id']}/", t(f"{p['name']} 能商用吗？许可证与兼容 | {NAME[0]}", f"{p['name']}: licence and commercial use | {NAME[1]}"), p["summary"][t.lang], body, crumbs=[(p["name"], f"{t.pre}/projects/{p['id']}/")])


def robot(t, c, ids):
    def table(rows):  # one block per level, so the level is not repeated on every line
        item = lambda r: f"""<li><h4>{f'<a href="{t.pre}/projects/{r["project"]}/">{e(r["item"])}</a>' if r["project"] in ids else e(r["item"])}</h4><p>{e(r['note'][t.lang])} <a href="{e(r['source'])}">{t('依据', 'Source')}</a></p></li>"""
        return "".join(f'<section class="tier"><h3 class="lv {k}">{v[t.i].split(" ", 1)[1]}</h3><ul>{"".join(item(r) for r in rows if r["level"] == k)}</ul></section>' for k, v in LEVEL.items() if any(r["level"] == k for r in rows))
    ready = [m["item"] for m in c["models"] if m["level"] == "ready"]
    title = t(f"{c['name']} 能运行哪些模型？", f"Which models run on {c['name']}?")
    body = f"""<article class="wrap detail"><p class="crumb"><a href="{t.pre}/#robots">{t('机器人', 'Robots')}</a></p><h1>{e(title)}</h1>
<p class="lead">{t(f'{len(ready)} 个模型有现成权重：', f'{len(ready)} have a ready checkpoint: ')}{e(t('、', ', ').join(ready))}{t('。', '.')}</p>
<p>{t('“有现成权重”指已公开用这款机器人（或同系列）的数据训练的权重，官方文档或脚本也写了怎么运行；不保证在你的任务上有效。', '“Checkpoint available” means weights trained on data from this robot (or its series) are public, and official docs or scripts show how to run them. It does not mean they will work on your task.')}</p>
<h2>{t('模型', 'Models')}</h2>{table(c['models'])}<h2>{t('仿真器', 'Simulators')}</h2>{table(c['simulators'])}
<p class="alert">{t('机器人可能伤人或损坏物品。实机运行前先仿真，准备好急停，并遵守厂商的安全要求。', "Robots can injure people and damage property. Simulate first, keep an emergency stop ready and follow the maker's safety instructions.")}</p>
<p class="fine">{t(f'核实日期：{c["checked"]}。依据官方代码和文档，我们没有实测。“未找到资料”不等于不能用。', f'Checked on {c["checked"]} against official code and documentation; not tested by us. “Nothing found” does not mean it cannot work.')}</p></article>"""
    return page(t, f"/robots/{c['id']}/", f"{title} | {NAME[t.i]}", t(f"{c['name']} 的模型和仿真器兼容情况。有现成权重：{'、'.join(ready)}。", f"Model and simulator compatibility for {c['name']}. Ready checkpoints: {', '.join(ready)}."), body, crumbs=[(c["name"], f"{t.pre}/robots/{c['id']}/")])


def about(t, ps, ms, history):
    who = ""
    for m in sorted(ms.values(), key=lambda m: m["name"]["en"].lower()):
        own = [p for p in ps if m["id"] in p["maintainers"]]
        links = t("、", ", ").join(f'<a href="{t.pre}/projects/{p["id"]}/">{e(p["name"])}</a>' for p in own)
        who += f'<li><a href="{e(m["url"])}">{e(m["name"][t.lang])}</a> <small>{KIND[m["type"]][t.i]}</small><span>{links}</span></li>'
    body = f"""<article class="wrap detail"><img class="logo" src="/logo.svg" alt="" width="112" height="112"><h1>{t('说明', 'About')}</h1><p class="lead">{TAGLINE[t.i]}</p>
<h2>{t('怎么收录', 'What is listed')}</h2><p>{t('代码、权重、数据或硬件设计至少有一项公开的项目。公开不等于开源：有些项目禁止商用，有些没写许可证。个人和公司用同一标准。', 'Projects that publish at least one of these: code, weights, data or hardware designs. Public does not always mean open source: some forbid commercial use and some state no licence. Individuals and companies follow the same standard.')}</p>
<p>{t('全部数据和依据都在', 'All data and sources are on')} <a href="{REPO}">GitHub</a>{t('，采用 MIT 许可。', ' under the MIT licence.')}</p>
<h2 id="gains">{t('新增星标榜', 'Star gains')}</h2><div class="gains">{board_html(t, ps, history)}<p class="fine">{t('星标反映关注度，不代表质量、安全或适用性。', 'Stars show attention, not quality, safety or fit.')}</p></div>
<h2 id="maintainers">{t('维护方', 'Maintainers')}</h2><p>{t('按英文名排序，不是排名，也不代表认可。', 'In alphabetical order. Not a ranking or an endorsement.')}</p><ul class="who">{who}</ul></article>"""
    return page(t, "/about/", f"{t('说明', 'About')} | {NAME[t.i]}", t("收录标准和维护方目录。", "What is listed and who maintains it."), body)


def law(t, path, title, lead, rows):
    body = "".join(f"<section><h2>{h}</h2><div>{''.join(f'<p>{x}</p>' for x in ps)}</div></section>" for h, *ps in rows)
    return page(t, path, f"{title} | {NAME[t.i]}", lead, f'<article class="wrap detail"><h1>{title}</h1><p class="lead">{lead}</p><p class="fine">{t("更新日期：", "Updated ")}{LEGAL_DATE}</p><div class="law">{body}</div></article>')


def reach(t):
    mail = f'<a href="mailto:{e(OPERATOR["email"])}">{e(OPERATOR["email"])}</a>' if OPERATOR else ""
    issue = f'<a href="{REPO}/issues/new/choose">GitHub issue</a>'
    return t(f"请提交 {issue}（公开可见，不要写个人信息）", f"Open a {issue} (public, so leave out personal data)") + (t(f"，或写信到 {mail}", f" or write to {mail}") if mail else "") + t("。", ".")


def terms(t):
    md = (ROOT / t("zh/DISCLAIMER.md", "DISCLAIMER.md")).read_text("utf-8")  # the disclaimer has one source
    rows = [(e(h.rstrip("。.")), e(x)) for h, x in re.findall(r"^- [*][*](.+?)[*][*] *(.+)$", md, re.M)]
    return law(t, "/terms/", t("使用条款与免责声明", "Terms and disclaimer"), t("使用本站内容前请了解这些。", "What to know before you rely on this site."), rows + [
        (t("AI 辅助", "Use of AI tools"), t("部分文字、代码和配图借助 AI 工具制作，可能有错。请以所附的来源为准，发现错误请告诉我们。", "Some text, code and images were made with the help of AI tools and may contain mistakes. Rely on the linked sources, and please tell us about errors.")),
        (t("使用本站内容", "Using this content"), t(f'本项目自己编写的文字、数据、代码和配图采用 <a href="{REPO}/blob/main/LICENSE">MIT 许可</a>，可以商用，但要保留版权和许可声明。', f'Text, data, code and images made for this project are under the <a href="{REPO}/blob/main/LICENSE">MIT licence</a>. Commercial use is allowed if you keep the copyright and licence notice.'),
         t('第三方的名称、商标和引用内容不在此许可范围内。网站使用的 <a href="/licenses/three.txt">three.js</a>（MIT）和 <a href="/fonts/OFL.txt">Hanken Grotesk 字体</a>（SIL OFL 1.1）适用各自的许可。', 'Third-party names, trademarks and quotations are not covered. The site uses <a href="/licenses/three.txt">three.js</a> (MIT) and the <a href="/fonts/OFL.txt">Hanken Grotesk font</a> (SIL OFL 1.1) under their own licences.'),
         t("插图是通用造型，不代表任何真实产品。自动抓取请控制频率，不要影响网站运行。", "Illustrations are generic designs and do not show real products. If you crawl the site, keep the rate low enough not to disrupt it.")),
        (t("责任范围", "Liability"), t("本站免费提供一般信息。因故意或重大过失造成的损害、对生命、身体或健康的伤害，以及法律规定不得排除的责任，我们依法承担。", "This site offers general information free of charge. We are liable under the law for intent and gross negligence, for harm to life, body or health, and wherever liability cannot be excluded by law."),
         t("一般过失时，只有违反了使用本站所必需的基本义务，我们才承担责任，并以可预见的典型损失为限。除此之外，对依赖本站内容或第三方项目造成的损失，我们不承担责任。", "In cases of slight negligence we are liable only for breach of a duty that is essential to using the site, and only up to the foreseeable, typical loss. Beyond that we are not liable for losses from relying on this content or on third-party projects.")),
        (t("联系", "Contact"), reach(t))])


def privacy(t):
    cf = lambda text: f'<a href="https://www.cloudflare.com/privacypolicy/">{text}</a>'
    rows = [
        (t("我们不做什么", "What we do not do"), t("不需要注册，我们不设置 Cookie，不做访问统计，不投广告，也不在你的浏览器里存储数据。字体、图片和程序都由本站提供，打开页面不会请求其他网站。", "No accounts, no cookies set by us, no analytics and no advertising, and we store nothing in your browser. Fonts, images and scripts come from this site, so opening a page contacts no other website.")),
        (t("访问日志", "Access logs"), t("网站托管在 Cloudflare。为了传送页面和防范攻击，它会处理 IP 地址、浏览器类型、访问时间和所访问的网址。流量可疑时，它可能设置安全所需的 Cookie。", "The site is hosted by Cloudflare. To deliver pages and stop attacks, it processes your IP address, browser type, time of visit and the address you open. It may set a cookie needed for security when traffic looks suspicious."),
         t("连接失败时，浏览器可能向 Cloudflare 发送网络错误报告。Cloudflare 说明，它只用 IP 地址判断大致位置和网络，不会保存。", "If a connection fails, your browser may send Cloudflare a network error report. Cloudflare says it uses the IP address only to find the rough location and network, and does not store it."),
         t("法律依据是 GDPR 第 6 条第 1 款 (f) 项：安全、稳定地运行网站。", "The legal basis is GDPR Article 6(1)(f): running the site safely and reliably.")),
        (t("数据传输到欧盟以外", "Transfers outside the EU"), t("Cloudflare 是美国公司，数据可能在欧盟以外处理。它声明依据欧盟-美国数据隐私框架的认证传输数据，认证失效时改用标准合同条款。详见 ", "Cloudflare is a US company, so data may be processed outside the EU. It states that it relies on its EU-US Data Privacy Framework certification and, if that lapses, on standard contractual clauses. See the ") + cf(t("Cloudflare 隐私政策", "Cloudflare privacy policy")) + t("。", ".")),
        (t("保存时间", "How long data is kept"), t("我们自己不另存访问日志。Cloudflare 保存多久，以它的隐私政策为准。", "We keep no access logs of our own. How long Cloudflare keeps its data is set out in its privacy policy.")),
        (t("搜索和筛选", "Search and filters"), t("筛选在你的浏览器里完成。条件会写进网址，方便分享；再次加载这个网址时，例如刷新、返回、切换语言或打开分享的链接，它会随请求发给 Cloudflare。请不要在搜索框里填写个人信息。", "Filtering happens in your browser. Your choices are added to the page address so you can share it; whenever that address is loaded again, for example when you reload, go back, switch language or open such a link, it reaches Cloudflare. Please do not type personal data into the search box.")),
        (t("外部链接", "Links to other sites"), t("打开 GitHub、Hugging Face 等链接后，适用对方的隐私政策。在 GitHub 提交的内容是公开的。", "Once you open a link to GitHub, Hugging Face or another site, its own policy applies. Anything you submit on GitHub is public.")),
        (t("你的权利", "Your rights"), t("根据 GDPR，你可以要求查阅、更正、删除或限制处理你的个人数据，也可以向数据保护机构投诉。", "Under the GDPR you can ask for access, correction, deletion or restriction of your personal data, and you can complain to a data protection authority."),
         t("<b>你有权基于自身情况，随时反对依据第 6 条第 1 款 (f) 项进行的处理。</b>", "<b>You can object at any time, on grounds relating to your situation, to processing based on Article 6(1)(f).</b>"))]
    if OPERATOR: rows.append((t("给我们写邮件", "If you email us"), t("我们只用你的邮箱地址和来信内容来处理你的事项，依据是 GDPR 第 6 条第 1 款 (f) 项，即回复来信；行使数据权利的请求依据 (c) 项。处理完不再需要时就删除，法律要求保留的除外。", "We use your address and message only to deal with your request, under Article 6(1)(f) GDPR (answering enquiries), or 6(1)(c) for data rights requests. We delete them once they are no longer needed, unless the law requires us to keep them.")))
    if OPERATOR: rows.append((t("负责人", "Controller"), t(f'负责人见<a href="/zh/imprint/">法律声明</a>。', f'The controller is named in the <a href="/imprint/">legal notice</a>.'), t("行使权利请写信到 ", "To use your rights, write to ") + f'<a href="mailto:{e(OPERATOR["email"])}">{e(OPERATOR["email"])}</a>' + t("。", ".")))
    return law(t, "/privacy/", t("隐私说明", "Privacy"), t("本站不跟踪你，也不收集账号信息。", "This site does not track you and needs no account."), rows)


def imprint(t):
    o = OPERATOR
    return law(t, "/imprint/", t("法律声明（Impressum）", "Legal notice (Impressum)"), t("网站运营者和联系方式。", "Who runs this site and how to reach them."), [
        (t("运营者", "Operator"), "<br>".join(e(x) for x in [o["name"], *o["address"]])), (t("联系", "Contact"), f'<a href="mailto:{e(o["email"])}">{e(o["email"])}</a>'), (t("内容负责人", "Responsible for content"), e(o["name"]))])


def main():
    if "--release" in sys.argv and not OPERATOR: sys.exit("No legal notice: set OPERATOR_JSON or add operator.json")
    ps, cs = load(); history = json.loads((ROOT / "data/stars.json").read_text("utf-8"))
    ms = {m["id"]: m for m in json.loads((ROOT / "data/maintainers.json").read_text("utf-8"))}; ids = {p["id"] for p in ps}
    for p in ps: p["who"] = [n for m in p["maintainers"] for n in ms[m]["name"].values()]
    if OUT.exists(): shutil.rmtree(OUT)
    shutil.copytree(ROOT / "web", OUT, ignore=shutil.ignore_patterns("src"))
    (OUT / "icon.svg").write_text(ICON.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1), "utf-8")
    for t in (Lang("en"), Lang("zh")):  # search index, loaded when the search opens
        low = lambda *x: " ".join(x).lower(); cat = {c[0]: t(c[1], c[2]) for c in CATS}
        rows = [{"name": p["name"], "kind": cat[p["category"]], "url": f"{t.pre}/projects/{p['id']}/", "text": low(p["name"], p["repo"], *p["summary"].values(), *p["who"], cat[p["category"]])} for p in sorted(ps, key=lambda p: -p["snapshot"]["stars"])]
        rows += [{"name": c["name"], "kind": t("机器人兼容表", "Robot compatibility"), "url": f"{t.pre}/robots/{c['id']}/", "text": low(c["name"], *c["kind"].values())} for c in cs]
        (OUT / f"search-{t.lang}.json").write_text(json.dumps(rows, ensure_ascii=False), "utf-8")
    paths = []
    def put(t, path, text):
        f = OUT / (t.pre + path).lstrip("/") / "index.html"; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(text, "utf-8"); paths.append(path)
    for t in (Lang("en"), Lang("zh")):
        put(t, "/", home(t, ps, cs)); put(t, "/about/", about(t, ps, ms, history)); put(t, "/terms/", terms(t)); put(t, "/privacy/", privacy(t))
        if OPERATOR: put(t, "/imprint/", imprint(t))
        put(t, "/stars/", page(t, "/stars/", f"{t('新增星标榜', 'Star gains')} | {NAME[t.i]}", t("具身智能项目每周净新增的 GitHub 星数。", "Net GitHub stars gained each week by embodied AI projects."),
            f'<article class="wrap detail"><h1>{t("新增星标榜", "Star gains")}</h1><div>{board_html(t, ps, history)}</div><p class="fine">{t("每周自动更新。星标反映关注度，不代表质量、安全或适用性。有的仓库还包含与机器人无关的内容，星数按整个仓库计。", "Updated automatically every week. Stars show attention, not quality, safety or fit. Some repositories also hold work unrelated to robots; stars cover the whole repository.")}</p></article>'))
        for p in ps: put(t, f"/projects/{p['id']}/", project(t, p, cs, ms))
        for c in cs: put(t, f"/robots/{c['id']}/", robot(t, c, ids))
    t = Lang("en"); (OUT / "404.html").write_text(re.sub(r'<link rel="(canonical|alternate)"[^>]*>\n', "", page(t, "/", "Page not found | " + NAME[1], "Page not found.", '<article class="wrap detail"><h1>Page not found</h1><p class="lead">找不到页面</p><p class="go"><a class="btn main" href="/">Home</a><a class="btn" href="/zh/">中文首页</a></p></article>')).replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1), "utf-8")
    alt = lambda p: "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{x}{p}"/>' for h, x in (("en", ""), ("zh-Hans", "/zh")))
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "".join(f"<url><loc>{SITE}{x}{p}</loc>{alt(p)}</url>\n" for p in dict.fromkeys(paths) for x in ("", "/zh")) + "</urlset>\n", "utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", "utf-8")
    print(f"built {len(paths)} pages" + ("" if OPERATOR else ", without a legal notice"))


if __name__ == "__main__":
    main()
    if "--serve" in sys.argv:
        print("http://127.0.0.1:8765", flush=True)
        http.server.ThreadingHTTPServer.request_queue_size = 128
        http.server.ThreadingHTTPServer(("127.0.0.1", 8765), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))).serve_forever()

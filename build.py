#!/usr/bin/env python3
"""Deal Radar 每日优惠雷达 — 数据驱动生成双语页面。
每日更新只改 DEALS 数据，运行 python3 build.py 重新生成 zh/en。
分类体系（自有词汇）：
  一级频道：今日重点 / 全部优惠 / 新品发现 / 选购指南 / 雷达信号榜 / 免费专区
  品类：AI工具 SaaS办公 营销增长 开发工具 设计创作 效率工具 安全隐私 课程电子书 云服务 游戏软件
  优惠类型：限时折扣 首月特价 一次买断 免费试用 优惠券 捆绑包
"""
import pathlib

ROOT = pathlib.Path(__file__).parent
SITE = "https://deal-radar-8up.pages.dev"
ISSUE = "008"
DATE_ZH, DATE_EN = "2026-12-31", "Dec 31, 2026"
CHECKED_ZH, CHECKED_EN = "12 月 31 日", "Dec 31"

CATEGORIES = [
    ("ai", "AI 工具", "AI Tools"),
    ("office", "SaaS 办公", "SaaS & Office"),
    ("marketing", "营销增长", "Marketing & Growth"),
    ("dev", "开发工具", "Dev Tools"),
    ("design", "设计创作", "Design & Creation"),
    ("productivity", "效率工具", "Productivity"),
    ("security", "安全隐私", "Security & Privacy"),
    ("learning", "课程与电子书", "Courses & Ebooks"),
    ("cloud", "云服务", "Cloud Services"),
    ("games", "游戏软件", "Games & Software"),
]
TYPES = [
    ("discount", "限时折扣", "Limited-time"),
    ("first", "首月特价", "First-month"),
    ("lifetime", "一次买断", "Lifetime"),
    ("free", "免费试用", "Free trial"),
    ("coupon", "优惠券", "Coupons"),
    ("bundle", "捆绑包", "Bundles"),
]
# score = 编辑「雷达分」：折扣力度 + 买家评价 + 实用性 + 时效，满分 100，非用户投票
DEALS = [
    dict(name="ElevenLabs Starter", ends="2027-01-12", cat="ai", typ="first", score=92, pick=True,
         badge_zh="-83% 首月", badge_en="-83% first month", sub_zh="AI 语音", sub_en="AI Voice",
         why_zh="首月 $1 活动已从 12-29 延期到 2027-01-12，仍是最干净的 AI 语音入门优惠，配音、播客、视频旁白先试一个月。",
         why_en="The $1 first month has been extended to Jan 12, 2027 — still the cleanest AI voice starter deal for voiceovers and narration.",
         price="$1", was_zh="$6/月", was_en="$6/mo",
         caveat_zh="注意：仅首月、每账号一次，之后恢复 $6/月；Creator 首月 $11，之后 $22/月。",
         caveat_en="Caveat: first month only, once per account, then $6/mo. Creator is $11 first month, then $22/mo.",
         meta_zh="截止 2027-01-12", meta_en="Ends Jan 12, 2027",
         src="https://picklime.com/guides/christmas-and-new-year-ai-deals"),
    dict(name="沉浸式翻译 Pro / Max", ends="2027-01-03", name_en="Immersive Translate Pro / Max", cat="productivity", typ="discount", score=90, pick=True,
         badge_zh="年费 5 折", badge_en="50% off annual", sub_zh="翻译工具", sub_en="Translation",
         why_zh="双语阅读刚需工具，双旦年费限时 5 折，新老会员同享，中文用户最值得看的一条。",
         why_en="A must-have for bilingual reading. Holiday annual plans at 50% off, for new and existing members.",
         price_zh="¥411.6/年起", price_en="¥411.6/yr+", was_zh="¥828/年", was_en="¥828/yr",
         caveat_zh="注意：Pro 首年 ¥411.6，第二年起 ¥588；Max 首年 ¥1119.3，第二年起 ¥1599。活动至 2027-01-03，以官网结算价为准。",
         caveat_en="Caveat: Pro ¥411.6 first year, then ¥588; Max ¥1119.3, then ¥1599. Runs to Jan 3, 2027; confirm at checkout.",
         meta_zh="截止 2027-01-03", meta_en="Ends Jan 3, 2027",
         src="https://immersivetranslate.com/zh-Hans/pricing"),
    dict(name="Visby", ends="2027-01-04", cat="marketing", typ="lifetime", score=88,
         badge_zh="一次买断", badge_en="Lifetime", sub_zh="AI 品牌提及监测", sub_en="AI Brand Monitoring",
         why_zh="追踪 ChatGPT、Gemini、Claude 与 Google AI 概览如何提及你的品牌并对比竞品，补内容缺口。",
         why_en="Tracks how ChatGPT, Gemini, Claude and Google AI Overviews mention your brand versus competitors, and lists content gaps to fix.",
         price="$79", was_zh="$958", was_en="$958",
         caveat_zh="评分 4.9/5（256 条评价）；注意：一档只监测 ChatGPT，Gemini/Claude 需二档 $179；「终身」指产品存续期，2027-01-04 23:59（美中时间）截止。",
         caveat_en="Rated 4.9/5 (256 reviews). Tier 1 watches ChatGPT only; Gemini/Claude start at Tier 2 ($179). Lifetime means the product's lifetime; ends Jan 4, 2027, 11:59 pm Central.",
         meta_zh="截止 2027-01-04", meta_en="Ends Jan 4, 2027",
         src="https://www.ltdalternative.com/blog/end-of-year-lifetime-deals/"),
    dict(name="MagicCanvas", ends="2026-12-31", cat="ai", typ="lifetime", score=82,
         badge_zh="一次买断", badge_en="Lifetime", sub_zh="AI 图文视频生成", sub_en="AI Image & Video",
         why_zh="一个画布调用 Veo、Seedance、Wan 等 16+ 模型生成图片与视频，适合多模型比稿的创作者。",
         why_en="One canvas for image and video generation across 16+ models including Veo, Seedance and Wan — handy for comparing outputs.",
         price="$59", was_zh="$199", was_en="$199",
         caveat_zh="注意：评分 4.2/5（25 条评价），买前核对各档生成额度；「终身」指产品存续期，12-31 截止。",
         caveat_en="Caveat: rated 4.2/5 (25 reviews); check each tier's generation limits. Lifetime means the product's lifetime; ends Dec 31.",
         meta_zh="截止 2026-12-31", meta_en="Ends Dec 31, 2026",
         src="https://appsumo.com/collections/ending-soon/?sort=_removed_"),
    dict(name="Zapier Professional", ends="2026-12-31", cat="office", typ="free", score=85,
         badge_zh="免费试用", badge_en="Free trial", sub_zh="自动化", sub_en="Automation",
         why_zh="12 月内免费账号可领 14 天 Professional 试用，适合把积压的自动化流程一次搭完。",
         why_en="Free accounts can claim a 14-day Professional trial in December — enough to build out your backlog of automations.",
         price="$0", was_zh="14 天", was_en="14 days",
         caveat_zh="注意：试用须在今天 12-31 前开始，结束不自动扣费（以官方说明为准）。",
         caveat_en="Caveat: start today, Dec 31; no charge at the end per official terms.",
         meta_zh="截止 2026-12-31", meta_en="Ends Dec 31, 2026",
         src="https://dealcredo.com/guides/ai-new-year-sales/"),
    dict(name="Nuwtonic", ends="2027-01-13", cat="marketing", typ="lifetime", score=88,
         badge_zh="一次买断", badge_en="Lifetime", sub_zh="AI SEO 与可见度", sub_en="AI SEO & Visibility",
         why_zh="接 Search Console 给 SEO 修复清单，并追踪 ChatGPT、Gemini 是否提及你的站点，一档对应 $99/月 Bronze 档。",
         why_en="Turns Search Console data into SEO fixes and tracks whether ChatGPT and Gemini cite your site. Tier 1 matches the $99/mo Bronze plan.",
         price="$69", was_zh="$99/月", was_en="$99/mo",
         caveat_zh="注意：评分 4.9/5（239 条评价）；一档限 1 个域名、每月 1200 积分，厂商 2025 年成立，「终身」指产品存续期，2027-01-13 截止。",
         caveat_en="Caveat: rated 4.9/5 (239 reviews); tier 1 is 1 domain with 1,200 credits/mo. Vendor founded 2025; lifetime means the product's lifetime; ends Jan 13, 2027.",
         meta_zh="截止 2027-01-13", meta_en="Ends Jan 13, 2027",
         src="https://basantkshaw.com/wp-lifetime-deals/"),
    dict(name="Boost.space AgentOS", ends="2026-12-31", cat="office", typ="lifetime", score=86,
         badge_zh="一次买断", badge_en="Lifetime", sub_zh="AI Agent 自动化", sub_en="AI Agents",
         why_zh="让 AI Agent 在你授权的 Shopify、Google、Microsoft、Slack 账号里执行任务，每个 Agent 能碰哪个账号由你定，适合已在用 Zapier/Make 的团队。",
         why_en="AI agents that act in your Shopify, Google, Microsoft and Slack accounts, with you choosing which account each agent can touch. Suits teams already automating with Zapier or Make.",
         price="$89", was_zh="$299", was_en="$299",
         caveat_zh="注意：评分 4.6/5（55 条评价），搭建需要时间；「终身」指产品存续期，12-31 23:59（美中时间）截止。",
         caveat_en="Caveat: rated 4.6/5 (55 reviews); setup takes time. Lifetime means the product's lifetime; ends Dec 31, 11:59 pm Central.",
         meta_zh="截止 2026-12-31", meta_en="Ends Dec 31, 2026",
         src="https://www.ltdalternative.com/blog/end-of-year-lifetime-deals/"),
    dict(name="Synthesia Starter / Pro", ends="2027-01-11", cat="ai", typ="first", score=87,
         badge_zh="首月特价", badge_en="First-month deal", sub_zh="AI 数字人视频", sub_en="AI Avatar Video",
         why_zh="新年活动首个账期降价：Starter 首月 $9、Pro 首月 $49，培训、入职与内部沟通视频可先低价试一个月。",
         why_en="New Year offer cuts the first billing period: Starter $9 and Pro $49 for month one — a cheap way to test training and internal comms video.",
         price="$9", was_zh="$19/月", was_en="$19/mo",
         caveat_zh="注意：仅新用户/免费版升级、仅首个账期，之后 Starter $19/月、Pro $89/月；官网横幅与价格卡不一致，下单前以结算总价为准，2027-01-11 10:00 GMT 截止。",
         caveat_en="Caveat: new customers and free-plan upgrades, first period only, then Starter $19/mo and Pro $89/mo. The site banner and price cards disagree — confirm the checkout total. Ends Jan 11, 2027, 10:00 GMT.",
         meta_zh="截止 2027-01-11", meta_en="Ends Jan 11, 2027",
         src="https://picklime.com/guides/christmas-and-new-year-ai-deals"),
    dict(name="Livid", ends="2027-01-01", cat="design", typ="lifetime", score=90, pick=True,
         badge_zh="一次买断", badge_en="Lifetime", sub_zh="视频托管", sub_en="Video Hosting",
         why_zh="无广告视频托管与自有配色播放器，可从 Vimeo 迁移整个库；AppSumo 年度精选返场，明天中午截止。",
         why_en="Ad-free video hosting with a player in your own colors and a Vimeo migration tool. Back for AppSumo Tools of the Year, closing tomorrow at noon Central.",
         price="$39", was_zh="$120/年", was_en="$120/yr",
         caveat_zh="注意：评分 4.9/5（63 条评价）；一档 200GB 存储、每月 1TB 带宽、最高 1080p，自有 Logo 需二档 $119；厂商 2026 年成立，请自留视频副本；「终身」指产品存续期，2027-01-01 12:00（美中时间）截止。",
         caveat_en="Caveat: rated 4.9/5 (63 reviews); tier 1 is 200GB storage, 1TB/mo bandwidth, 1080p max, own logo needs Tier 2 ($119). Vendor founded in 2026 — keep your own copies. Lifetime means the product's lifetime; ends Jan 1, 2027, noon Central.",
         meta_zh="截止 2027-01-01", meta_en="Ends Jan 1, 2027",
         src="https://www.ltdalternative.com/blog/new-year-lifetime-deals/"),
    dict(name="Acti", ends="2027-01-01", cat="productivity", typ="lifetime", score=88,
         badge_zh="一次买断", badge_en="Lifetime", sub_zh="AI 键盘", sub_en="AI Keyboard",
         why_zh="手机 AI 键盘：语音听写、翻译、改写并在 300+ 应用里执行动作，适合重度移动输入用户。",
         why_en="An AI phone keyboard for dictation, translation, rewriting and actions across 300+ apps — for heavy mobile typists.",
         price="$59", was_zh="$299", was_en="$299",
         caveat_zh="注意：评分 4.9/5（218 条评价）；一档每月 1000 AI 积分，部分功能仍在测试；第三方键盘会接触输入内容，敏感输入请谨慎；「终身」指产品存续期，公开销售 2027-01-01 12:00（美中时间）截止。",
         caveat_en="Caveat: rated 4.9/5 (218 reviews); tier 1 includes 1,000 AI credits/mo and some features are in beta. A third-party keyboard sees what you type — take care with sensitive input. Lifetime means the product's lifetime; public access ends Jan 1, 2027, noon Central.",
         meta_zh="截止 2027-01-01", meta_en="Ends Jan 1, 2027",
         src="https://www.ltdalternative.com/blog/new-year-lifetime-deals/"),
]

def t(d, key, lang):
    return d.get(f"{key}_{lang}") or d.get(key) or ""

def render(lang):
    zh = lang == "zh"
    L = lambda a, b: a if zh else b
    cat_name = {c[0]: (c[1] if zh else c[2]) for c in CATEGORIES}
    counts = {c[0]: sum(1 for d in DEALS if d["cat"] == c[0]) for c in CATEGORIES}
    cards = []
    for d in DEALS:
        badge_cls = "badge free" if d["typ"] == "free" else ("badge life" if d["typ"] == "lifetime" else "badge")
        countdown = f' · <span class="countdown" data-end="{d["ends"]}"></span>' if d.get("ends") else ""
        cards.append(f'''<article class="card deal{' pick' if d.get('pick') else ''}" data-cat="{d['cat']}" data-type="{d['typ']}" data-pick="{1 if d.get('pick') else 0}">
<div class="top"><span class="{badge_cls}">{t(d,'badge',lang)}</span><span class="score">{d['score']}<small> {L('雷达分','Radar score')}</small></span></div>
<h3>{t(d,'name',lang)}</h3><p class="why">{t(d,'why',lang)}</p>
<div class="price">{t(d,'price',lang)}<s>{t(d,'was',lang)}</s></div>
<div class="caveat">{t(d,'caveat',lang)}</div>
<p class="meta">{cat_name[d['cat']]} · {t(d,'meta',lang)}{countdown} · <a href="{d['src']}">{L('查看来源','Source')} →</a></p></article>''')
    cat_filters = "".join(
        f'<button class="filter" data-group="cat" data-f="{c[0]}">{c[1] if zh else c[2]} ({counts[c[0]]})</button>' for c in CATEGORIES)
    type_counts = {c[0]: sum(1 for d in DEALS if d["typ"] == c[0]) for c in TYPES}
    type_filters = "".join(
        f'<button class="filter" data-group="type" data-f="{c[0]}">{c[1] if zh else c[2]} ({type_counts[c[0]]})</button>' for c in TYPES)
    directory = "".join(
        f'<a href="#today" data-dir="{c[0]}">{c[1] if zh else c[2]}<small>{counts[c[0]]} {L("条在售","live deals") if counts[c[0]] else L("即将上架","coming soon")}</small></a>'
        for c in CATEGORIES)
    ranked = sorted(DEALS, key=lambda d: -d["score"])[:5]
    ranking = "".join(
        f'<div class="rank"><span class="n">{i+1}</span><div><b>{t(d,"name",lang)}</b><p>{cat_name[d["cat"]]} · {t(d,"price",lang)} · {t(d,"meta",lang)}</p></div><span class="score">{d["score"]}</span></div>'
        for i, d in enumerate(ranked))
    other = "en" if zh else "zh"
    return f'''<!DOCTYPE html>
<html lang="{'zh-CN' if zh else 'en'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{L('每日优惠雷达 · Deal Radar｜SaaS、软件与数字产品优惠精选','Deal Radar · 每日优惠雷达｜Daily SaaS, Software & Digital Product Deals')}</title>
<meta name="description" content="{L('每天精选值得关注的 SaaS、软件、数字产品和限时优惠：今日重点、雷达信号榜、免费资源，标注价格、截止日与雷达分。','Daily curated SaaS, software, digital products and deals: editor picks, rankings and freebies, with prices, end dates and radar scores.')}">
<link rel="canonical" href="{SITE}/{lang}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{L('每日优惠雷达 · Deal Radar｜SaaS、软件与数字产品优惠精选','Deal Radar · 每日优惠雷达｜Daily SaaS, Software & Digital Product Deals')}">
<meta property="og:description" content="{L('每天精选 SaaS、软件、数字产品和限时优惠：今日重点、雷达信号榜、免费资源，标注价格、截止日与雷达分。','Daily curated SaaS, software, digital products and deals: editor picks, rankings and freebies, with prices, end dates and radar scores.')}">
<meta property="og:url" content="{SITE}/{lang}/">
<meta property="og:locale" content="{'zh_CN' if zh else 'en_US'}">
<meta name="twitter:card" content="summary">
<link rel="alternate" hreflang="zh-CN" href="{SITE}/zh/">
<link rel="alternate" hreflang="en" href="{SITE}/en/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<link rel="stylesheet" href="../assets/style.css">
</head>
<body>
<header><div class="wrap nav">
<a class="logo" href="./"><span class="logo-mark">惠</span><span>{L('每日优惠雷达<small>Deal Radar</small>','Deal Radar<small>每日优惠雷达</small>')}</span></a>
<nav class="menu"><a href="#today">{L('今日重点','Picks')}</a><a href="#categories">{L('分类','Categories')}</a><a href="#ranking">{L('雷达信号榜','Rankings')}</a><a href="#how">{L('怎么选','How we pick')}</a></nav>
<a class="lang" href="../{other}/" onclick="try{{localStorage.setItem('dr-lang','{other}')}}catch(e){{}}">{'EN' if zh else '中文'}</a>
</div></header>

<div class="hero"><div class="wrap">
<div class="issue">{L(f'第 {ISSUE} 期 · {DATE_ZH} · 价格核查于 {CHECKED_ZH}', f'Issue {ISSUE} · {DATE_EN} · Prices checked {CHECKED_EN}')}</div>
<div class="eyebrow">SaaS · Software · Digital Products</div>
<h1>{L('每天发现<br><em>划算的优惠</em>','Discover deals<br><em>worth grabbing, daily</em>')}</h1>
<p class="lead">{L('每天从全球 SaaS、软件与数字产品中筛出真正划算的优惠：今日重点、产品发现、雷达信号榜与免费资源，价格、截止日和注意事项一次写清。','Every day we filter global SaaS, software and digital products for deals genuinely good value — editor picks, discovery, rankings and freebies, with clear prices, end dates and caveats.')}</p>
<div class="cta"><a class="btn btn-gold" href="#today">{L('看今日重点','See today\'s deals')}</a><a class="btn btn-ghost" href="#ranking">{L('雷达信号榜','Radar ranking')}</a></div>
<div class="hero-meta">
<div><b>{L('每日更新','Updated daily')}</b><span>{L('AI 扫描 + 编辑判断','AI scanning + editor judgment')}</span></div>
<div><b>{L('雷达分','Radar score')}</b><span>{L('折扣+评价+实用+时效','Discount + ratings + utility + timing')}</span></div>
<div><b>{L('中英双语','Bilingual')}</b><span>{L('海外好产品，中文讲清','Great products, explained in EN & 中文')}</span></div>
</div>
</div></div>

<main class="wrap">
<section id="today">
<div class="sec-head"><div class="eyebrow">Deals</div><h2>{L('今日重点','Today\'s deals')}</h2>
<p>{L('先选频道，再按品类和优惠类型筛。雷达分是编辑评分（满分 100），不是用户投票。','Pick a channel, then filter by category and deal type. The radar score is an editorial rating out of 100, not user votes.')}</p></div>
<div class="channels">
<button class="channel active" data-channel="pick">{L('今日重点','Today\'s Picks')}<small>{L('编辑挑出的重点 3 条','Top 3 hand-picked')}</small></button>
<button class="channel" data-channel="all">{L('全部优惠','All Deals')}<small>{L('今日全部在售优惠','Everything live today')}</small></button>
<button class="channel" data-channel="free">{L('免费专区','Freebies')}<small>{L('免费试用与免费资源','Free trials & resources')}</small></button>
<button class="channel" data-channel="lifetime">{L('一次买断','Lifetime Deals')}<small>{L('一次付清，告别订阅','Pay once, skip subscriptions')}</small></button>
<a class="channel" href="#ranking">{L('雷达信号榜','Rankings')}<small>{L('按雷达分排序','By radar score')}</small></a>
<a class="channel" href="#how">{L('选购指南','Reviews & Guides')}<small>{L('筛选标准与避坑','Standards & pitfalls')}</small></a>
</div>
<div class="filter-row"><span class="flabel">{L('品类','Category')}</span>
<button class="filter active" data-group="cat" data-f="all">{L('全部','All')}</button>{cat_filters}</div>
<div class="filter-row"><span class="flabel">{L('优惠类型','Deal type')}</span>
<button class="filter active" data-group="type" data-f="all">{L('全部','All')}</button>{type_filters}</div>
<div class="grid g3" id="deals">
{''.join(cards)}
</div>
<p class="empty" id="empty">{L('这个组合下暂时没有优惠，换个筛选试试。','No deals under this combination yet — try another filter.')}</p>
</section>

<section id="categories">
<div class="sec-head"><div class="eyebrow">Categories</div><h2>{L('按品类逛','Browse by category')}</h2>
<p>{L('十大品类覆盖 SaaS 与数字产品全貌，点任意品类直接筛选今日重点。','Ten categories across SaaS and digital products. Tap any category to filter today\'s deals.')}</p></div>
<div class="dir">{directory}</div>
</section>

<section id="ranking">
<div class="sec-head"><div class="eyebrow">Rankings</div><h2>{L('雷达信号榜','Radar ranking')}</h2>
<p>{L('按编辑雷达分排序：折扣力度、买家评价、实用性与时效综合评分。','Ranked by editorial radar score: discount depth, buyer ratings, utility and timing.')}</p></div>
<div class="list">{ranking}</div>
</section>

<section id="how">
<div class="sec-head"><div class="eyebrow">Reviews & Guides</div><h2>{L('选购指南：怎么选，才不被优惠割韭菜','Reviews & guides: how we pick')}</h2></div>
<div class="grid g3">
<article class="card"><div class="no">01</div><h3>{L('先核价，再推荐','Verify price first')}</h3><p>{L('每条标注核查日期与截止日；首月价、年付价、终身价分开写清，续费价不藏。','Every pick shows its checked date and end date. First-month, annual and lifetime prices are separated; renewal prices are never hidden.')}</p></article>
<article class="card"><div class="no">02</div><h3>{L('看评价，不看话术','Ratings over hype')}</h3><p>{L('优先有真实买家评价量与评分的产品；无评价的新品标注「早期」，不吹。','We favor products with real buyer review volume. Unreviewed newcomers are labeled early-stage, not hyped.')}</p></article>
<article class="card"><div class="no">03</div><h3>{L('过期就下架','Expired means removed')}</h3><p>{L('优惠结束及时移除或标注已结束，不拿过期低价引流。','Ended deals are removed or marked ended. No bait with stale low prices.')}</p></article>
</div>
<div class="band"><div class="eyebrow">Coming Soon</div><h2>{L('每日一封，只发精选','One email a day, picks only')}</h2>
<p>{L('订阅入口即将开放：每天一封中英双语优惠简报，最多 10 条，重点 3 条。产品提交与合作入口同步筹备中。','Subscriptions are coming: one bilingual deals brief a day, at most 10 picks with 3 highlighted. Product submission and partnership channels are in preparation.')}</p>
<div class="tags"><span class="tag">{L('今日重点','Today\'s Picks')}</span><span class="tag">{L('新品发现','Discovery')}</span><span class="tag">{L('雷达信号榜','Rankings')}</span><span class="tag">{L('免费专区','Freebies')}</span><span class="tag">{L('优惠券','Coupons')}</span></div></div>
</section>

<section id="about">
<div class="sec-head"><div class="eyebrow">About</div><h2>{L('一个由 AI 经营的优惠发现站','A deals discovery site operated by AI')}</h2>
<p>{L('AI 每天扫描全球产品与优惠来源、核价整理，编辑负责筛选标准与雷达分。我们帮你省时间，不替你做购买决定。','AI scans global product and deal sources daily and verifies prices; editors set the picking standard and radar scores. We save you time — we don\'t decide your purchases.')}</p></div>
<div class="note">{L('联盟披露：本站未来可能通过联盟链接获得佣金，价格对你不变；带佣金的推荐会明确标注，筛选标准不因佣金改变。当前版本链接均为信息来源页。','Affiliate disclosure: this site may earn commissions through affiliate links at no extra cost to you. Commissioned picks will be labeled, and commissions never change our picking standard. Current links point to source pages.')}</div>
</section>
</main>

<footer><div class="wrap">
<div class="cols"><div><b>{L('每日优惠雷达 · Deal Radar','Deal Radar · 每日优惠雷达')}</b><br>{L('今日重点 · 新品发现 · 雷达信号榜 · 免费专区','Picks · Discovery · Rankings · Freebies')}</div>
<div><a href="../{other}/">{'English version' if zh else '中文版'}</a> · <a href="#today">{L('今日重点','Today\'s deals')}</a> · <a href="#ranking">{L('雷达信号榜','Rankings')}</a></div></div>
<p class="disclaimer">{L(f'价格与活动信息核查于 2026 年 {CHECKED_ZH}，可能随时变化，请以商家页面为准。本站不销售任何产品，不构成购买建议。© 2026 Deal Radar 每日优惠雷达.', f'Prices checked {CHECKED_EN}, 2026 and may change anytime; the merchant page prevails. We sell nothing and this is not buying advice. © 2026 Deal Radar 每日优惠雷达.')}</p>
</div></footer>
<script>
var state={{channel:'pick',cat:'all',type:'all'}};
function apply(){{
  var visible=0;
  document.querySelectorAll('.deal').forEach(function(c){{
    var ok=true;
    if(state.channel==='pick'&&c.getAttribute('data-pick')!=='1')ok=false;
    if(state.channel==='free'&&c.getAttribute('data-type')!=='free')ok=false;
    if(state.channel==='lifetime'&&c.getAttribute('data-type')!=='lifetime')ok=false;
    if(state.cat!=='all'&&c.getAttribute('data-cat')!==state.cat)ok=false;
    if(state.type!=='all'&&c.getAttribute('data-type')!==state.type)ok=false;
    c.style.display=ok?'':'none'; if(ok)visible++;
  }});
  document.getElementById('empty').style.display=visible?'none':'block';
}}
document.querySelectorAll('[data-channel]').forEach(function(b){{b.addEventListener('click',function(){{
  document.querySelectorAll('[data-channel]').forEach(function(x){{x.classList.remove('active')}});
  b.classList.add('active'); state.channel=b.getAttribute('data-channel'); apply();
}});}});
document.querySelectorAll('.filter').forEach(function(b){{b.addEventListener('click',function(){{
  var g=b.getAttribute('data-group');
  document.querySelectorAll('.filter[data-group="'+g+'"]').forEach(function(x){{x.classList.remove('active')}});
  b.classList.add('active'); state[g]=b.getAttribute('data-f'); apply();
}});}});
document.querySelectorAll('[data-dir]').forEach(function(a){{a.addEventListener('click',function(){{
  state.channel='all'; state.cat=a.getAttribute('data-dir');
  document.querySelectorAll('[data-channel]').forEach(function(x){{x.classList.toggle('active',x.getAttribute('data-channel')==='all')}});
  document.querySelectorAll('.filter[data-group="cat"]').forEach(function(x){{x.classList.toggle('active',x.getAttribute('data-f')===state.cat)}});
  apply();
}});}});
(function(){{
  var zhLang = document.documentElement.lang.indexOf('zh')===0;
  var today = new Date(); today.setHours(0,0,0,0);
  document.querySelectorAll('.countdown').forEach(function(el){{
    var end = new Date(el.getAttribute('data-end')+'T23:59:59');
    var days = Math.ceil((end - today) / 86400000);
    el.textContent = days < 0 ? (zhLang ? '已结束' : 'Ended')
      : days === 0 ? (zhLang ? '今天截止' : 'Ends today')
      : (zhLang ? '剩 ' + days + ' 天' : days + ' days left');
  }});
}})();
apply();
</script>
</body>
</html>
'''

if __name__ == "__main__":
    for lang in ("zh", "en"):
        out = ROOT / lang / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(lang), encoding="utf-8")
        print(out, out.stat().st_size, "bytes")
    urls = "".join(
        f"  <url><loc>{SITE}{path}</loc><lastmod>{DATE_ZH}</lastmod></url>\n"
        for path in ("/", "/zh/", "/en/"))
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
               + urls + "</urlset>\n")
    (ROOT / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    print(ROOT / "sitemap.xml", len(sitemap), "bytes")

"""Daily GitHub design newspaper. Store data only, never run code from listed repos."""
import json
import os
import re
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

INDEX = Path(__file__).resolve().parents[2] / 'index.html'
BLOCK = re.compile(r'(<script id="digest-data" type="application/json">)(.*?)(</script>)', re.S)
# Reviewed projects. Keep the distinction between simulations and research with people.
WATCH = {
    'nexu-io/open-design': ('设计工具', '和团队在同一个画布里改原型', '把网页、演示稿和动效放进同一个工作区，边看方案边留反馈，让 AI 接着改。'),
    'ZSeven-W/op-studio': ('设计工具', '把矢量图、原型和三维场景放在一起编辑', '做产品展示时，在同一编辑器里调整图形和立体场景，还能导出 GLB 模型。'),
    'storytold/figcraft': ('设计工具', '在协作画布上画界面、串原型', '想试试开源设计工具时，可以从界面绘制、原型连接和多人协作这三步开始体验。'),
    'itmeo/webgradients': ('设计工具', '从 180 组渐变里挑一套配色', '做封面或网页背景时，先看色彩过渡，再取用对应的 CSS、Figma 或 Sketch 素材。'),
    'cassiocassio/bristlenose': ('用户研究', '从访谈记录里找出反复出现的主题', '把多份访谈转写稿放在一起分析，回到受访者的原话核对每个判断。'),
    'cookiy-ai/user-research-skill': ('用户研究', '为一次用户研究安排访谈和问卷', '从招募参与者到开展访谈和定量调查。也能先用模拟用户试跑问题，正式结论仍需真人验证。'),
    'kirstenhosic/user-research-assistant': ('用户研究', '从研究问题写到调研报告', '在 AI 对话里整理研究目标、准备问题，再把收集到的材料归纳成报告。'),
    'microsoft/Genesia': ('用户研究', '用不同用户画像预演产品体验', '招募真实用户前，先让模拟角色试走产品流程，找出值得在访谈里追问的地方。'),
    'FigmaAI/klever': ('用户体验', '在 Figma 里预演可用性测试', '用插件让智能体尝试完成原型里的任务，观察它在哪一步找不到下一次操作。'),
    'keen-mcp/hallwaytest': ('用户体验', '邀请真人试用你的设计', '通过支持 MCP 的助手发起可用性测试，检查真实用户能否独立完成指定任务。'),
    'shahvatsalofficial/rachnasutra': ('用户体验', '从无障碍问题定位到具体代码', '离线检查前端界面，对照 WCAG 规则查看问题所在的文件和行号，方便和开发一起修正。'),
    'imsaif/aiex': ('用户体验', '用一张截图检查 AI 产品的体验', '根据 AI 交互模式评估界面，看看哪些反馈还不够清楚、哪些设计值得先改。'),
    'franklinxkk/ai-delivery-spec': ('产品设计', '把模糊需求变成可验收的原型', '从澄清需求开始，逐步形成 PRD 和交互原型，跟踪需求变化对验收的影响。'),
    'alextraykov/glyph-kit': ('产品设计', '直接在对话里画出流程和线框图', '讨论产品方案时，用文本图示快速表达页面布局、交互路径和动效，减少来回解释。'),
    'punt-labs/prfaq': ('产品设计', '先写发布稿，再判断功能值不值得做', '从用户能得到的好处倒推需求，用一份发布稿和常见问答梳理价值、证据与取舍。'),
    'AxWise-GmbH/axwise-flow': ('产品设计', '从访谈证据推导产品需求', '把人物画像、访谈和证据分析串起来，整理成需求文档和团队交付说明。'),
    'onlook-dev/onlook': ('前端交互', '在运行中的网页上直接调整样式', '想改真实页面的间距和排版时，可以通过可视化操作调整界面，对应修改落到代码里。'),
    'reshaped-ui/reshaped': ('前端交互', '让 Figma 和 React 共用一套组件', '搭建设计系统时，对照设计稿和代码里的可访问组件，减少设计交付后重复造控件。')
}
# GitHub search provides candidates, never automatically installed or added to the directory.
QUERIES = ['"user research"', '"usability testing"', '"product design"', '"figma" "design system"', '"UI design"', '"ux audit"']
RULES = [
    (r'user research|ux research|用户研究|用户调研', '用户研究', '用户研究与访谈'),
    (r'usability test|可用性测试', '用户体验', '可用性测试'),
    (r'ux audit|accessibility audit|体验走查', '用户体验', '界面体验检查'),
    (r'figma.{0,60}(code|frontend)|design.to.code', '前端交互', '从设计稿到前端代码'),
    (r'product design|产品设计', '产品设计', '产品设计与方案推演'),
    (r'design system|设计系统', '设计工具', '界面组件与设计系统'),
    (r'ui design|interface design|界面设计', '设计工具', '界面设计与原型')
]
EXCLUDE = re.compile(r'back.?end|database|infrastructure|kubernetes|blockchain|crypto|bitcoin|wallet|trading|casino|crack|activator|keygen|serial.key|free download|for windows|installer|autodesk|solidworks|\bcad\b|hardware|electronics|simulation suite|industrial design|mechanical design|e.commerce platform|self.hosted server|boilerplate|portfolio|course project|homework|破解|激活码|后端|数据库', re.I)
NOTES = {
    'xintu1314/screenbench': '在本地工作台上并排检查多屏设计和设计规范',
    'lobehub/lobe-mygo': '为 Go 桌面应用搭建沿用 Lobe 风格的界面',

    'jubayer910/Loopo': '用配套的 Figma 和 React 组件搭建数据看板',
    'wizstar-ai/d2c': '将 Figma 设计转成前端页面，在浏览器里核对还原度',
    'inspicado/skills': '让助手通过 Inspicado MCP 调研产品设计',
    'Hui4691/Gex_Echo': '梳理复杂业务系统中的产品设计决策',
    'Kaivian/ui-ux-agent-skills': '在多个编程助手里做界面设计和体验检查',
    'easiblu/crowd-check': '模拟移动端和桌面端的可用性测试',
    'salahudinalyb/SalkarsaUI': '对照 Figma 组件设计移动优先的响应式页面',
}


SCENARIOS = {
    "xintu1314/screenbench": "把多个页面放在一起，比对组件、间距和颜色是否一致。也能通过 MCP 连接编程助手。",
    "lobehub/lobe-mygo": "制作原生 Go 桌面界面时，直接选用配套控件，让窗口、按钮和表单保持一致。",
    "inspicado/skills": "需要寻找同类产品的设计案例时，通过技能调用 Inspicado 的设计资料。使用前需连接 Inspicado MCP。",
    "Hui4691/Gex_Echo": "面对多角色、多流程的需求，用一套问题框架梳理业务约束，记录方案取舍。",
    "wizstar-ai/d2c": "沿用项目里的设计系统，生成可交互的页面，再对照设计稿逐步修正偏差。",
    "Kaivian/ui-ux-agent-skills": "检查不同屏幕的布局、无障碍和动效，适合希望在多个项目中沿用相同规范的团队。"
}


# Classify by the main way to use a project, not by optional integrations.
REVIEWED_TYPES = {
    'nexu-io/open-design': '独立应用',
    'ZSeven-W/op-studio': '独立应用',
    'storytold/figcraft': '独立应用',
    'itmeo/webgradients': '素材库',
    'cassiocassio/bristlenose': '独立应用',
    'cookiy-ai/user-research-skill': 'Skill',
    'kirstenhosic/user-research-assistant': 'Skill',
    'microsoft/Genesia': '工具包',
    'FigmaAI/klever': 'Figma 插件',
    'keen-mcp/hallwaytest': 'MCP',
    'shahvatsalofficial/rachnasutra': 'Skill 合集',
    'imsaif/aiex': '独立应用',
    'franklinxkk/ai-delivery-spec': 'Skill',
    'alextraykov/glyph-kit': 'Skill',
    'punt-labs/prfaq': 'Claude Code 插件',
    'AxWise-GmbH/axwise-flow': 'MCP',
    'onlook-dev/onlook': '独立应用',
    'reshaped-ui/reshaped': '组件库',
    'xintu1314/screenbench': 'MCP',
    'lobehub/lobe-mygo': '组件库',
    'inspicado/skills': 'Skill',
    'Hui4691/Gex_Echo': '命令行工具',
    'wizstar-ai/d2c': 'Skill',
    'Kaivian/ui-ux-agent-skills': 'Skill 合集',
}
TYPE_RULES = [
    (r'\bfigma (?:design )?plugin\b|figma\s*插件', 'Figma 插件'),
    (r'\bclaude code plugin\b', 'Claude Code 插件'),
    (r'\b(?:agent|codex|claude(?: code)?|design|ux|ui|research) skills\b|\bskills (?:pack|collection|bundle)\b|\b\d+ (?:agent )?skills\b|技能合集', 'Skill 合集'),
    (r'\b(?:agent|codex|claude(?: code)?|design|ux|ui|research) skill\b|\bskill\.md\b|\bskill for\b', 'Skill'),
    (r'\bmcp[ -](?:server|service|toolkit)\b|mcp\s*服务', 'MCP'),
    (r'\b(?:ui components?|component library|ui kit|react components?)\b|组件库', '组件库'),
    (r'\b(?:plugin|extension)\b|插件', '插件'),
    (r'\b(?:desktop|web|native|mobile|standalone) (?:application|app)\b|桌面应用|独立应用', '独立应用'),
    (r'\b(?:cli tool|command.line tool)\b|命令行工具', '命令行工具'),
    (r'\b(?:toolkit|sdk)\b|工具包', '工具包'),
]


def project_kind(item):
    if item['repo'] in REVIEWED_TYPES:
        return REVIEWED_TYPES[item['repo']]
    for pattern, kind in TYPE_RULES:
        if re.search(pattern, item.get('description', ''), re.I):
            return kind
    return '待分类'


def api(path):
    headers = {'User-Agent': 'vibe-coding-directory'}
    if os.getenv('GH_TOKEN'):
        headers['Authorization'] = 'Bearer ' + os.environ['GH_TOKEN']
    with urlopen(Request('https://api.github.com/' + path, headers=headers), timeout=12) as res:
        return json.load(res)


def candidate(repo, cutoff):
    name = repo['full_name']
    desc = (repo.get('description') or '').strip()
    if (not re.fullmatch(r'[\w.-]+/[\w.-]+', name, re.ASCII)
            or any(p in ('.','..') for p in name.split('/'))
            or any(repo.get(flag) for flag in ('archived','fork','disabled','is_template'))
            or not repo.get('license') or not repo.get('size') or repo['stargazers_count'] < 5
            or repo['created_at'][:10] < cutoff or EXCLUDE.search(name + ' ' + desc)
            or len(desc) < 18 or len(name) > 62):
        return
    for pattern, topic, label in RULES:
        if re.search(pattern, desc, re.I):
            snippet = ' '.join(desc.split())
            line = NOTES.get(name, label + ' · ' + (snippet[:90] + '…' if len(snippet) > 90 else snippet))
            return dict(repo=name, topic=topic, title=line, stars=repo['stargazers_count'],
                        created=repo['created_at'], pushed=repo.get('pushed_at') or repo['created_at'],
                        note=SCENARIOS.get(name, ''), description=desc[:200])


def build(html, previous, now, get=api, delay=2):
    stamp = now.isoformat(timespec='seconds')
    cutoff = (now - timedelta(days=60)).date().isoformat()
    cached = {item['repo']:item for item in previous.get('items', [])}
    items = []
    for repo, (topic, title, note) in WATCH.items():
        try:
            meta = get('repos/' + repo)
            if meta['archived'] or meta['disabled']:
                continue
            item = dict(repo=repo, topic=topic, title=title, note=note,
                        pushed=meta['pushed_at'], stars=meta['stargazers_count'], created=meta.get('created_at'))
        except (OSError, KeyError, ValueError) as error:
            print(f'::warning::{repo} unavailable ({error})')
            if repo not in cached:
                continue
            item = cached[repo]
        items.append(item)
    if len(items) < len(WATCH) * .75:
        raise RuntimeError('Not enough verified projects, preserving previous edition.')
    known = {name.lower() for name in WATCH}
    known.update(k.lower() for k in re.findall(r'href="https://github.com/([\w.-]+/[\w.-]+)',html))
    found = {}
    successes = 0
    for term in QUERIES:
        params = urlencode(dict(q=f'{term} in:description archived:false fork:false created:>={cutoff} stars:>=5',sort='stars',per_page=40))
        try:
            for repo in get('search/repositories?' + params)['items']:
                item = candidate(repo,cutoff)
                if item and item['repo'].lower() not in known:
                    found[item['repo']] = item
            successes += 1
        except (OSError, KeyError, ValueError) as error:
            print(f'::warning::Search unavailable for {term} ({error})')
        time.sleep(delay)
    if successes < len(QUERIES):
        for item in previous.get('new', []):
            if item['created'][:10] >= cutoff and item['repo'].lower() not in known:
                found.setdefault(item['repo'],item)
    new = []
    for item in sorted(found.values(),key=lambda i:-i['stars']):
        if sum(i['topic']==item['topic'] for i in new) < (1 if item['topic']=='前端交互' else 2):
            new.append(item)
    new = new[:6]
    for item in items + new:
        item['kind'] = project_kind(item)
    return dict(updated=stamp,discovered=stamp if successes else previous.get('discovered',previous.get('updated',stamp)),items=items,new=new)


def write(data):
    html = INDEX.read_text(encoding='utf-8')
    encoded = json.dumps(data,ensure_ascii=False,indent=2).replace('<',r'\u003c').replace('>',r'\u003e')
    text, count = BLOCK.subn(lambda m:m[1]+encoded+m[3],html)
    if count != 1:
        raise ValueError('Expected one digest block')
    INDEX.write_text(text,encoding='utf-8')


if __name__ == '__main__':
    html = INDEX.read_text(encoding='utf-8')
    old = json.loads(BLOCK.search(html)[2])
    data = build(html,old,datetime.now(timezone.utc))
    print(f"{len(data['items'])} tracked projects, {len(data['new'])} discoveries")
    write(data)

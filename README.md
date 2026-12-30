# Vibe Coding 设计资源目录

[打开在线目录](https://ouruiyi66.github.io/vibe-coding-directory/) 或下载 [index.html](index.html) 在浏览器打开。目录无需安装依赖，访问外部资源需要联网。

## 设计资源

首页默认打开「按任务找」。设计资源和灵感与参考共用搜索。原有任务链接仍可使用，旧的 `#digest` 链接会打开「最近更新」。

- **[按任务找](https://ouruiyi66.github.io/vibe-coding-directory/#work/all)** 优先显示已收录的 27 条提示词、关键词和命令，以及 53 项技能和工具。首页先展示需求、页面布局、设计还原三个例子。选择「全部任务」或左侧领域进一步筛选。
- **[热门排行](https://ouruiyi66.github.io/vibe-coding-directory/#work/all?view=popular)** 先列出有星数的已收录技能与工具，再按领域单列 GitHub 项目，两组分别按星数降序排列。
- **[最近更新](https://ouruiyi66.github.io/vibe-coding-directory/#work/all?view=updates)** 查看所选领域的 GitHub 动态，可按最近推送、星数或新项目优先排序。点时间查看提交记录。

## GitHub 自动更新

自动筛选仅刷新 GitHub 项目区，保留人工整理的目录、文案和任务归属。已收录的技能与工具另行同步仓库星数。

在线版先展示内置快照。[Sync design activity](https://github.com/ouruiyi66/vibe-coding-directory/actions/workflows/digest-live.yml) 在每小时第 47 分钟读取当期项目的推送时间和星数，只将 live.json 发布到独立的 digest-data 分支。打开 GitHub 项目区时尝试同步，保持可见时每小时检查一次，也可以点「刷新动态」直接查询 GitHub。遇到限流或断网时保留已有数据。离线打开 HTML 时只读取快照。

「新项目」与跟踪项目共用一份列表。每日任务筛选近 60 天内创建的项目，按主题、许可信息、星数和重复性过滤，控制各领域数量。选择「新项目优先」可将它们排在前面。点「复制」获取 Codex 接入指令，或点 ＋ 与技能一起收集。项目本身不会自动安装。维护跟踪清单和筛选规则请查看 [.github/scripts/refresh_digest.py](.github/scripts/refresh_digest.py)。

## 按任务找资源

三种浏览方式共用五个领域。领域总览会在已收录内容之后列出同领域的 GitHub 项目。

- **设计工具** 包括界面设计、视觉风格、三维制作、演示与视频。
- **用户研究** 提供访谈提纲、访谈分析提示词和研究项目。
- **用户体验** 包括体验走查和测试验收。
- **产品设计** 包括需求梳理和方案推演。
- **前端交互** 包括交互动效、设计还原和开发协作。

每个步骤先展示配套提示词，再列出该步骤的全部技能与工具。没有配套提示词时省略该区。同一资源可出现在多个步骤。点「怎么选」按场景比较，在「全部资源」中可点「随便逛逛」。按 `/` 搜索名称和用途，例如「按钮动效」「界面优化」「设计验收」。按 Esc 退出搜索。

技能与工具按所属 GitHub 仓库的星数降序排列，具体任务、全部资源、筛选和搜索结果采用相同规则。同一仓库的条目共用星数，同分保留原有顺序。没有仓库星数的条目排在末尾。页面内置星数快照，可离线排序。提示词和灵感网站不参与星数排序。

## 每日更新星数

[Refresh GitHub stars](https://github.com/ouruiyi66/vibe-coding-directory/actions/workflows/refresh-stars.yml) 计划于北京时间每天 08:17 运行，也可在 Actions 中手动运行。它读取已收录技能与工具的仓库链接，更新星数和日期，提交到 main，检查 GitHub Pages 是否已发布相同版本。不会自动将 GitHub 项目加入固定技能目录、修改提示词或安装技能。

个别仓库暂不可用时保留原有星数，并在运行记录中提示。超过五分之一的仓库不可用、授权出错或遇到限流时，保留上一版并报告失败。在本地编辑前请先同步 main 分支。

## 使用目录

- **37 项 Skill** 可按触发方式筛选。「复制」生成包含技能标识、来源、安装和验证步骤的指令。点击标题查看详情或复制示例提示词。实际调用取决于安装和客户端。
- **[10 个 Skill 合集](https://ouruiyi66.github.io/vibe-coding-directory/#work/all?mode=pack)** 包含 211 个子项，点击卡片打开明细。合集上的「复制」会生成整套安装指令，包含全部技能标识与 SKILL.md 链接。搜索和筛选只影响显示，也可以单独复制某一项。
- **6 项其他资源** 各自提供适用于 Codex 的插件安装、服务连接、模板初始化、组件接入或故障排查指令。
- **27 条提示词、关键词和命令** 可点标题打开预览，或直接复制。
- **13 个灵感与参考入口** 在同一页按「网页与交互」「影像与三维」「创作工具」分组。点击整张卡片，直接在新标签页打开对应网站。
- **技能篮** 点加号收集，点减号移出。使用当前浏览器的本地存储保存所选条目的编号。禁止存储时仅在当前页面有效。清空后可撤销。
- **复制清单** 包含所有所选项的名称、用途和链接。**复制** 将技能篮里的全部资源整理成分项指令，包含合集的所有子项。粘贴到 Codex 后执行，登录、授权或部分插件安装仍可能需要手动确认。

[Figma to HTML](https://github.com/ouruiyi66/figma-to-html-skill) 支持[下载公开版 ZIP](https://github.com/ouruiyi66/figma-to-html-skill/archive/refs/heads/main.zip)。

页面内嵌的 Lucide 图标许可信息见 HTML 文件末尾。


## 合集明细

| 合集 | 收录项 | 需主动调用 |
| --- | ---: | ---: |
| [Stitch Skills](https://github.com/google-labs-code/stitch-skills/tree/5f0a59a4b58fd4e1eac60b95447bfb8005412902/plugins) | 16 | 0 |
| [Jakub’s Skills](https://github.com/jakubkrehel/skills/tree/0c1a63218beb7600046ab5e8b5bd6b6518468a36/skills) | 17 | 8 |
| [GSAP](https://github.com/greensock/gsap-skills/tree/aed9cfd3277740755f6bfc1155c7aa645403b760/skills) | 8 | 0 |
| [Blender Skills](https://github.com/arjun988/blender-skills/tree/7738b6a02d974a4c6c40ae071ac9e5976b104f26/.claude/skills) | 95 | 0 |
| [Matt Pocock Skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581/skills) | 39 | 24 |
| [Emil Skills](https://github.com/emilkowalski/skills/tree/3ee2f065beba5b627beba0217d79d17b9c2a8423/skills) | 16 | 4 |
| [Transitions.dev](https://github.com/Jakubantalik/transitions.dev/tree/cc33d357f8b58122b30d722fd08468a16ca30716/skills) | 4 | 0 |
| [Oil UI](https://github.com/oil-oil/oil-ui/tree/5c8578209764900df93fba6762cd74ba88e23cab) | 3 | 0 |
| [Web Quality Skills](https://github.com/addyosmani/web-quality-skills/tree/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills) | 6 | 0 |
| [Craft](https://github.com/diego3g/craft/tree/a61231f83f6c299663858a25369681643aa14a6e/skills) | 7 | 0 |

Stitch 需要先[连接 Stitch MCP](https://stitch.withgoogle.com/docs/mcp/setup/)。合集内有不同触发方式时，列表标注「部分需主动调用」。

子项来自上表所列仓库快照，Blender 只计算一套同名技能，Matt Pocock 的开发中条目单独分组。部分子项也有独立入口。更新时请同步检查名称、路径与调用配置。若 SKILL.md 设置了 `disable-model-invocation: true` 或 agents/openai.yaml 设置了 `allow_implicit_invocation: false`，目录会标注「需主动调用」。Grill with UI 按作者说明需点名启动本地问答页。实际触发行为取决于客户端。

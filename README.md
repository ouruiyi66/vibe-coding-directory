# Vibe Coding 设计资源目录

[打开在线目录](https://ouruiyi66.github.io/vibe-coding-directory/) 或下载 [index.html](index.html) 在浏览器打开。目录无需安装依赖，访问外部资源需要联网。

## 外观

默认跟随系统，系统切换浅色或深色时页面同步更新。点导航栏右上角的「外观」可固定浅色或深色，也可以恢复「跟随系统」。窄屏只显示当前模式的图标。选择保存在当前浏览器中，禁用本地存储时仅本次有效。

## 设计资源

直接选择任务，再选择排序。已收录的 53 项技能和工具排在前面，GitHub 动态单独列在后面。单列与双列布局适用于两个分组，浏览器会保存布局偏好。

- **[星标最多](https://ouruiyi66.github.io/vibe-coding-directory/#work/all)** 默认按仓库星数降序排列，同一仓库的技能共用星数。无星数的资源排在末尾。
- **[最近更新](https://ouruiyi66.github.io/vibe-coding-directory/#work/all?sort=recent)** 将星数换为日期。技能和工具按本站首次收录时间排序，以资源首次出现在目录的 Git 提交时间为准。GitHub 项目按最近推送时间排序，可在详情弹窗里查看提交记录。时间使用北京时间。

新增人工收录条目时，请在 index.html 的 `published` 日期表中登记资源编号和上线时间。自动筛选保留原有主题配额，页面优先按 `projectTasks` 中的人工归属显示，未指定的项目按 `defaultTask` 归类。

## GitHub 自动更新

自动筛选仅刷新 GitHub 项目区，保留人工整理的目录、文案和任务归属。已收录的技能与工具另行同步仓库星数。

在线版先展示内置快照。[Sync design activity](https://github.com/ouruiyi66/vibe-coding-directory/actions/workflows/digest-live.yml) 在每小时第 47 分钟读取当期项目的推送时间和星数，只将 live.json 发布到独立的 digest-data 分支。打开 GitHub 项目区时尝试同步，保持可见时每小时检查一次，也可以点「刷新动态」直接查询 GitHub。遇到限流或断网时保留已有数据。离线打开 HTML 时只读取快照。

项目按主要使用方式标注类型，如 Skill、Skill 合集、MCP、插件、组件库和独立应用。已核对的类型保存在 `REVIEWED_TYPES`。每日新增项目按仓库简介识别，信息不足时显示「待分类」。类型可搜索，也会参与「全部资源」中的类型筛选。「新」单独标记近 60 天内创建的仓库。每日任务筛选近 60 天内创建的项目，按主题、许可信息、星数和重复性过滤，控制各领域数量。点击项目先在站内查看用途和接入方式，从详情中打开 GitHub 仓库或提交记录。点「复制」获取 Codex 接入指令，或点 ＋ 与技能一起收集。项目本身不会自动安装。维护跟踪清单和筛选规则请查看 [.github/scripts/refresh_digest.py](.github/scripts/refresh_digest.py)。

## 按任务找资源

桌面侧栏直接列出十个任务，手机端可横滑或展开查看。各任务均可按星标或最近更新排序。

| 任务 | 适用场景 |
| --- | --- |
| [需求梳理](https://ouruiyi66.github.io/vibe-coding-directory/#work/brief) | 梳理业务流程，明确需求和验收条件 |
| [用户研究](https://ouruiyi66.github.io/vibe-coding-directory/#work/research) | 调研竞品、准备访谈、从反馈中提炼需求 |
| [页面设计](https://ouruiyi66.github.io/vibe-coding-directory/#work/ui) | 安排页面布局，补齐加载、空白和报错状态 |
| [视觉设计](https://ouruiyi66.github.io/vibe-coding-directory/#work/style) | 定风格，搭配颜色和字体，精修图标与组件 |
| [交互动效](https://ouruiyi66.github.io/vibe-coding-directory/#work/motion) | 设计点击反馈、页面转场和滚动动画 |
| [三维制作](https://ouruiyi66.github.io/vibe-coding-directory/#work/model) | 建模、布光，制作三维场景 |
| [演示视频](https://ouruiyi66.github.io/vibe-coding-directory/#work/demo) | 制作演示文稿、产品短片和操作演示 |
| [设计还原](https://ouruiyi66.github.io/vibe-coding-directory/#work/build) | 把设计稿做成网页，对照原稿检查还原效果 |
| [设计走查](https://ouruiyi66.github.io/vibe-coding-directory/#work/audit) | 检查操作是否顺畅、哪里容易误触，以及无障碍体验 |
| [开发协作](https://ouruiyi66.github.io/vibe-coding-directory/#work/dev) | 看懂架构、排查故障、编写自动化测试 |

原「用户体验」链接会打开「设计走查」。原「方案推演」链接会打开「需求梳理」，搜索「方案推演」可找回原有七项资源。

每个步骤直接展示相关技能、工具和 GitHub 项目。同一资源可出现在多个步骤。点「怎么选」按场景比较，在「全部资源」中可点「随便逛逛」。按 `/` 搜索名称和用途，例如「按钮动效」「界面优化」「设计验收」。按 Esc 退出搜索。

## 每日更新星数

[Refresh GitHub stars](https://github.com/ouruiyi66/vibe-coding-directory/actions/workflows/refresh-stars.yml) 计划于北京时间每天 08:17 运行，也可在 Actions 中手动运行。它读取已收录技能与工具的仓库链接，更新星数和日期，提交到 main，检查 GitHub Pages 是否已发布相同版本。不会自动将 GitHub 项目加入固定技能目录或安装技能。

个别仓库暂不可用时保留原有星数，并在运行记录中提示。超过五分之一的仓库不可用、授权出错或遇到限流时，保留上一版并报告失败。在本地编辑前请先同步 main 分支。

## 使用目录

- **37 项 Skill** 可按触发方式筛选。「复制」生成包含技能标识、来源、安装和验证步骤的指令。点击标题查看详情与来源。实际调用取决于安装和客户端。
- **[10 个 Skill 合集](https://ouruiyi66.github.io/vibe-coding-directory/#work/all?mode=pack)** 包含 211 个子项，点击卡片打开明细。合集上的「复制」会生成整套安装指令，包含全部技能标识与 SKILL.md 链接。搜索和筛选只影响显示，也可以单独复制某一项。
- **6 项其他资源** 各自提供适用于 Codex 的插件安装、服务连接、模板初始化、组件接入或故障排查指令。
- **13 个灵感与参考入口** 在同一页按「网页与交互」「影像与三维」「创作工具」分组。点击整张卡片，直接在新标签页打开对应网站。
- **技能篮** 点加号收集，点减号移出。使用当前浏览器的本地存储保存所选条目的编号。禁止存储时仅在当前页面有效。清空后可撤销。
- **复制清单** 包含所有所选项的名称、用途和链接。**复制** 将技能篮里的全部资源整理成分项指令，包含合集的所有子项。粘贴到 Codex 后执行，登录、授权或部分插件安装仍可能需要手动确认。

[Figma to HTML](https://github.com/ouruiyi66/figma-to-html-skill) 支持[下载公开版 ZIP](https://github.com/ouruiyi66/figma-to-html-skill/archive/refs/heads/main.zip)。

浅色使用 Lucide 线框图标，深色使用 IBM Carbon 图标。两套 SVG 均内嵌，许可信息见 HTML 文件末尾。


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

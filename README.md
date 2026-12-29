# Vibe Coding 设计资源目录

[打开在线目录](https://ouruiyi66.github.io/vibe-coding-directory/) 或下载 [index.html](index.html) 在浏览器打开。目录无需安装依赖，访问外部资源需要联网。

## 按任务找资源

- **设计过程** 包括需求梳理、界面设计、视觉风格。
- **专项创作** 包括交互动效、三维制作、演示与视频。
- **开发交付** 包括设计还原、测试验收、开发协作。

按工作步骤依次展示推荐资源、该步骤的全部提示词和其他技能与工具。没有配套提示词时省略该区。同一资源可出现在多个步骤。点「怎么选」按场景比较，在「全部资源」中可点「随便逛逛」。按 `/` 搜索名称和用途，例如「按钮动效」「界面优化」「设计验收」。按 Esc 退出搜索。

## 推荐规则

按当前步骤内资源所属的 GitHub 仓库星数选择首项。共用仓库的技能使用同一星数，同分优先单项 Skill，再按该步骤的原有顺序选取。没有公开仓库的资源保留在列表。星数链接指向原仓库，悬停可查看统计日期。

星数随发布版本保存在 index.html，无需访客请求 GitHub。重新发布前可运行 `python3 scripts/refresh-stars.py` 更新数据，抓取失败时保留上次快照。

## 使用目录

- **30 项 Skill** 可按触发方式筛选。「复制」生成包含技能标识、来源、安装和验证步骤的指令。点击标题查看详情或复制示例提示词。实际调用取决于安装和客户端。
- **[5 个 Skill 合集](https://ouruiyi66.github.io/vibe-coding-directory/#work/all?mode=pack)** 包含 175 个子项，点击卡片打开明细。合集上的「复制」会生成整套安装指令，包含全部技能标识与 SKILL.md 链接。搜索和筛选只影响显示，也可以单独复制某一项。
- **6 项其他资源** 各自提供适用于 Codex 的插件安装、服务连接、模板初始化、组件接入或故障排查指令。
- **25 条提示词、关键词和命令** 可点标题打开预览，或直接复制。
- **12 个灵感与参考入口** 在同一页按「网页与交互」「影像与三维」「创作工具」分组。点击整张卡片，直接在新标签页打开对应网站。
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

Stitch 需要先[连接 Stitch MCP](https://stitch.withgoogle.com/docs/mcp/setup/)。合集内有不同触发方式时，列表标注「部分需主动调用」。

子项来自上表所列仓库快照，Blender 只计算一套同名技能，Matt Pocock 的开发中条目单独分组。部分子项也有独立入口。更新时请同步检查名称、路径与调用配置。若 SKILL.md 设置了 `disable-model-invocation: true` 或 agents/openai.yaml 设置了 `allow_implicit_invocation: false`，目录会标注「需主动调用」。实际触发行为取决于客户端。

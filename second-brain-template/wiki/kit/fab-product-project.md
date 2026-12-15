---
tags: [kit, manual]
created: kit-1.124.70
updated: kit-1.124.70
sources: [docs/manual/fab-product-project.md]
type: kit
status: current
---
# Fab 产品项目

**Fab 产品**是一个小型 UEFN 项目，客户会把其中的组件加入自己的项目。这会改变工具包可以放入其中的内容。

## 规则：工具包不安装任何东西

工具包自己的文件（`Claude/`、`.opencode/`、`AGENTS.md`）绝不能出现在 Fab 产品中。Epic 对“UEFN Source”上传的规定不允许归档中包含 Python 脚本（`.py`），而工具包的钩子是 Python 写的。即使没有这条规定，客户也应该收到你的组件，而不是我们的工具。

因此，在新项目中，当工具包询问时回答 **Fab 产品**。它不会安装任何东西，并在你的电脑上（项目之外）记住答案，所以只会问一次。

## 哪些仍然有效，哪些无效

有效：智能体、技能以及与当前打开编辑器的连接，因为它们位于用户 profile 中，而不是项目里。

同样有效：**学习**。文件夹名称中包含 FAB 作为单词（例如 `root_FAB_rainbow`）本身就是 Fab 产品，无需询问。在知识页按*从此产品学习*：智能体会提出经验（主要是做法，不只是错误）并准备设备和机制配方，你在*待批准*中确认。Fab 配方会立即算作已确认，因为你在编辑器中检查过它们。工具包不在项目中安装任何东西，因此会把编辑器工作记录在 profile 中（`~/.config/opencode/fab-lab/<Product>/`）：每次 MCP 调用，无论成功或失败，和地图项目一样。`fab_lab.py status <project>` 显示记录了哪些内容；`fab_lab.py card <project>` 为完成的材质或机制写一张草稿收尾卡（改了什么、失败什么、最终配方和第三方资源的 TODO）；`fab_lab.py console <project> --foreground` 基于这些数据打开 Agent Console（端口 8766，避免与地图控制台冲突；在你自己的 PowerShell 窗口中运行并保持窗口打开，关闭即停止控制台）。控制台还会显示智能体（例如 `materials-expert`）在工作时运行。卡片只有得到你的同意才会变成技能或配方。在 Fab 控制台知识页的 **FAB LAB** 区域有一个“从此产品学习”按钮：它从失败调用中收集候选，并请求智能体（在下一条回答末尾）给出经验；你在那里编辑、批准或拒绝，批准后的内容会被每个 Fab 产品在启动时读取。从 Fab 产品保存的配方立即算作已确认。除了材质，还有用于独立设备、游戏机制和整张地图模板的**机制**配方类型：`fab_lab.py draft-recipe <project> "<name>"` 从产品中起草（Verse 文件及其代码、成功的编辑器调用），智能体填写设备、设置、连线、资源和验证方式，并用 `skills_lib.py recipe-add mechanics` 保存。要重建配方，可按名称请求或运行 `skills_lib.py recipes mechanics <keyword>`。工具包会自行从 Verse 代码准备这些配方（Fab 产品在控制台读取时，地图在每次会话开始时）。在知识页，每个学到的配方都有**分享到工具包**或**保持私密**：只有你分享的配方会由 `publish.ps1` 收集（`tools/collect_recipes.py`，经过隐私检查）到工具包官方配方中，让所有用户在下一次更新时获得。分享的配方是公开的，包含其 Verse 代码，采用工具包的 MIT 许可证。配方也会像经验一样通过社区传播：**发送到社区**会打开一个 GitHub 提案，由你自己完成；其他人分享的内容会在工具包更新时进入知识页的收件箱，再次检查，并且只有你批准后才会使用。需要更新 profile（`update-my-profile.cmd`）并打开新会话。

无效：随项目脚手架提供的命令（`/verse-check`、`/handoff`、`/devlog`、`/jam-check`、`/concept-card`）以及跨会话的 `Claude/docs/` 记忆。它们属于地图项目。

## 资源文件里的名称

编辑器会记住文件从何处导入，因此贴图可能带有 Windows 用户名或你另一个项目的名称。每次 `check` 和 `zip` 之前，工具包会把这些名称替换为同长度的星号（文件大小不变），把原件保存在项目外的 profile 中，并说明清理了什么；在它自己的报告中，名称写作 `***anonymized***`。资源中的其他内容不会被改动。

**隐私规则（GDPR）。** 欧盟法规 (EU) 2016/679（GDPR）要求只处理所需的个人数据（数据最小化，第 5(1)(c) 条）；你分享的文件中的 Windows 用户名、电子邮件地址或用户目录路径属于个人数据。在工具包编写的所有文本（报告、上架文案、文档、日志、提交信息）中，个人标识写作 `***anonymized***`。在你自己的二进制资源中，文本长度不能改变，因此名称会被同长度星号覆盖（文件大小保持不变）。规则只适用于你自己的文件：Epic 创建的资源（库、模板、Fortnite 和引擎内容）绝不触碰，以避免编辑器与 Epic 验证出现问题。匿名化数据不在 GDPR 适用范围内（Recital 26）。这不是法律建议。

## Epic 对 Fab 上传的要求

根据 Epic 的 Fab 文档：归档中不能有 Python 脚本；资源和文件夹名称只能包含字母、数字和下划线；路径不超过 140 个字符（计算项目顶层文件夹）；不能有 `Saved` 或 `Intermediate` 文件夹；在干净项目中测试包；在 listing 中声明第三方软件和资源；标题约 30 个字符或更短。Epic 没有给出 listing 图片尺寸，制作图片前请检查当前 Fab 页面。

## 智能体必须遵循的文件夹布局

在 `Content/<Product>/` 内，每种资源类型都有自己的文件夹，工具包会自行检查（检查站 1，无需手工勾选）。已完成产品的示例：

```
CurrencySystem/
  Documentation/  FabListing/
  Material/  (CustomizableMaterial, Glint, MaterialInstance, UI_C, ui_Font)
  Texture/  Widget_ui/  Player_ui/  Verse_device/  custom_popups/  Custom_mat/
```

- **资源不能散放**在产品文件夹中，**文件夹不能混放类型**（材质文件夹里出现控件）。类型从 Epic 前缀读取：`M_`、`MI_`、`MF_` 为材质，`WBP_` 为控件，`T_` 为贴图，`SM_` 为网格，`BP_` 为蓝图。没有已知前缀的名称不做判断。
- **每次移动或重命名都会留下重定向器。** 智能体会立即对产品文件夹运行 *Fix Up Redirectors*。工具包会在文件中发现残留并让“No redirectors left in the folders”失败，逐一列出名称。
- 这两条规则也写在智能体的会话开始文本和 `fab-product` 技能中（规则 12 和 13）。

## 文档：地图与 Fab 对比

| | 地图项目 | Fab 产品 |
|---|---|---|
| 项目中安装工具包 | 是 | **否，绝不** |
| 项目文档 | `Claude/docs/`（规格、状态、路线图、缺陷、地图、交接、开发日志） | 目前没有 |
| 文档给谁看 | 你和智能体 | 客户和 Fab listing |
| Verse 头注释 | 摘要、日期、版本；改动写在日志 | 你写的代码遵循同样规则 |
| 包中的 Python 和工具包文件 | 无害 | **禁止** |

## Fab 产品的状态页（1.123）

在 Fab 产品中，文档页不显示地图旅程，而是显示下方检查清单的八个检查站箭头，每个箭头显示绿色检查数量；下方横条是结论（百分比、通过、失败、待办、你的检查）；点击检查站会列出其检查项、状态、负责人、证据和要做的事。失败的检查会让对应检查站变红。要勾选你的检查项或粘贴 UEFN 验证结果，使用检查清单页。

## 检查清单页

在 Fab 产品的控制台中会显示**检查清单**标签页（其他项目没有）。它把全部检查分为八个检查站：项目、内容、构建（Verse 构建、UEFN 验证，以及在游玩会话中用 `/performance` 测得的性能）、上架、文档（README、AUTHOR、SETTINGS、listing 和第三方声明，每个都有 TODO 数量）、额外（内存计算和私有发布，再进行一轮验证）、Zip 和提交。贴图由工具包从当前打开的编辑器读取；不适用的检查（没有声音的音频、没有 Verse 代码的设备和游玩循环）会自动跳过。每一行说明工具包看了什么以及要做什么；标签表示谁检查：工具包、编辑器（来自 UEFN 的记录）、你，或“额外”（被拒后增加的检查）。只要还有项目阻碍上传，结论就显示 NOT READY，并附进度条和通过检查百分比。

只有你能判断的行带有复选框：完成检查后勾选。对于 UEFN 验证，在 UEFN 中用 **Skip Fix-up** 运行，复制输出并粘贴到第 3 检查站的框中；工具包会统计错误和警告并保留记录。像经验一样，用 `fab_lab.py console <project>` 启动页面。项目里不会写入任何内容。

## Fab 辅助工具（1.109 版）

在对话中请求 **fab-product** 技能，或自己运行辅助脚本。它位于你的 profile 中（`~/.config/opencode/hooks/fab_pack.py`），绝不在项目里，项目也不需要安装工具包。

| 命令 | 作用 |
|---|---|
| `python fab_pack.py check "<project>"` | 按 Epic 规则检查包，列出阻碍上传的问题、警告和提示。路径按 `<ProjectName>/Content/<path>` 计数。 |
| `python fab_pack.py docs "<project>"` | 显示会创建哪些文档。加上 `--apply` 才写入。 |
| `python fab_pack.py grid "<images folder>" [out.png]` | 把文件夹中的图片（listing 截图）排成纯色背景的全景网格。选项：`--cols`、`--size`、`--bg`。需要 Pillow。 |
| `python fab_pack.py zip "<project>"` | 在项目旁写出 `<ProjectName>.zip`，只有一个顶层文件夹，不含 `.py`、`Saved`、`Intermediate` 或工具包文件。名称或路径不符合规则时会拒绝打包。 |

### Verse 文件风格

在 Fab 产品中，每个 Verse 文件开头都有人工编写的头注释（作用、好处、快速设置、注意事项、版本和日期），并以你的签名块结尾：作者、ASCII 艺术和链接。完成一个文件后用 `python fab_pack.py signature save <file>` 保存一次签名块（保存在你的 profile 中，绝不在项目里）；`python fab_pack.py header <Name>` 会打印带签名的新头注释，`check` 会在头注释缺少部分内容或签名时警告。这只适用于 Fab 产品，不适用于地图。

### 文件放在哪里

Fab 要求压缩**整个项目**，因此所有生成文件都放在 `Content` 内、包含产品资源的文件夹下（`Content/<Product>/`）。辅助脚本会选择文件最多的 Content 文件夹（不会选 `Collections`、`Developers` 或 `VerseUIKit` 等第三方库）；用 `--product NAME` 选择别的文件夹。如果旧版本把 `Documentation/` 或 `FabListing/` 留在了 `Content` 旁边，`docs --apply` 会把它们移进去（不覆盖任何文件），并把 `third-party.md` 改名为 `third_party.md`，因为归档中的名称不能包含连字符。

### 两个文件夹

- **`Documentation/`**（位于 `Content/<Product>/` 内，随产品一起走）：`README.md`（设置与用法，带你的 TODO 字段）、`SETTINGS.md`（由 `@editable` 设置、默认值和每个设置上方的 `#` 注释生成，并包含每个 Verse 文件的 Summary；只有仍带生成标记时才会重新生成，因此你的手工修改会保留）。
- **`FabListing/`**（同样位于 `Content/<Product>/` 内：Fab 接收整个项目，所以 listing 文本会随归档一起走；再把它们复制到 Creator Portal）：`listing.md`（标题、描述、标签、技术细节）、`third_party.md`（需要声明的资源和库，例如 Epic 的 Verse UI Kit）。listing 图片需要手工制作。

已有文档绝不覆盖。没有 `--apply` 不会写入任何内容。

### 上架图片

在编辑器中截图（技能使用经过验证的配方和实验室守卫），保存为 PNG 放到 `FabListing/images/`，然后运行 `grid` 生成全景图。Epic 没有给出图片尺寸：选择 `--size` 前请查看当前 Fab 页面。

### 不属于工具包的部分

缩短过长路径和检查第三方许可证需要手动完成：`check` 会列出超长路径和第三方内容，由你决定重命名或声明什么。

## Sources
- The kit manual, chapter "Fab 产品项目" (docs/manual/fab-product-project.md), kit v1.124.70. Rebuilt on every kit release: do not edit this page, edit the manual.

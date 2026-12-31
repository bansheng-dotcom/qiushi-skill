# 毛选教练 GitHub 发布设计

## 目标

将现有 `mao-situation-coach` 项目发布到 GitHub 私有仓库 `jingshao1992/mao-situation-coach`，并提供一份面向使用者和维护者的完整中文说明。仓库未来转为公开后，获得仓库地址的人应能理解 Skill 的用途、边界并完成安装。

## 发布结构

保留当前开发仓库结构，不复制或移动 Skill 源文件：

```text
mao-situation-coach/
├── README.md
├── LICENSE
├── skill/mao-situation-coach/   # 可安装 Skill
├── tests/                        # 确定性验证与行为案例
└── docs/                         # 设计与实施记录
```

Skill 安装包仍以 `skill/mao-situation-coach/` 为唯一来源。README、测试和设计文档不进入安装目录。

## README 内容

README 使用中文为主，包含：

1. 项目定位：帮助使用者看清复杂现实局面，而不是代替使用者给答案；
2. 适用问题与不适用边界；
3. 31 个模型、四个模型族和 10 条路由的结构概览；
4. 5 个核心问题、最多 2 个针对性问题、多轮分析和动态局面图；
5. A/B/C 证据等级与逐字引文、来源释义、现代转译的区分；
6. 典型调用方式与简短示例；
7. 安装、验证、更新和卸载步骤；
8. 仓库结构、测试方式和贡献说明；
9. 独立运行、非敌我化表达、专业风险边界等重要限制；
10. 许可证与当前成熟度说明。

说明文档不复制全部模型卡内容，只介绍结构并链接到相应源文件，避免 README 与 Skill 内容形成两套事实来源。

## 安装设计

提供两种可验证方式：

### Codex 请求安装

公开仓库可让用户把仓库 URL 和子目录 `skill/mao-situation-coach` 交给 Codex，请其安装该 Skill。私有阶段要求使用者拥有仓库访问权限并已完成 GitHub 认证。

### 手动安装

用户克隆仓库后，将 `skill/mao-situation-coach` 复制到 `~/.codex/skills/mao-situation-coach`。安装前必须检查目标是否已经存在；README 不提供静默覆盖命令。更新时先备份或明确移除旧版本，再复制并运行两类验证器。

## GitHub 发布

1. 在本地完成 README 与 MIT License；
2. 运行 Skill 验证器、单元测试、链接和占位符检查；
3. 提交文档；
4. 使用已登录的 GitHub 账号创建私有仓库 `jingshao1992/mao-situation-coach`；
5. 添加 `origin` 并推送 `main`；
6. 核对远程仓库可见性、默认分支和提交 SHA；
7. 未来由仓库所有者测试后手动改为公开，不在本次任务中自动公开。

## 许可证

使用 MIT License，版权年份为 2026，版权所有者标记为 `jingshao1992`。许可证允许未来公开后的使用、复制、修改与分发，同时保留免责声明。

## 验收标准

- README 能让未参与开发的人理解用途、边界、运行机制与安装方法；
- 安装命令指向唯一 Skill 源目录，不要求复制开发文档；
- README 中的模型数、路由数、测试数与当前实现一致；
- 所有本地验证通过，工作树干净；
- GitHub 仓库为 private，默认分支为 `main`；
- 远程 `main` 与本地 `main` HEAD 一致；
- 未自动将仓库改为公开。

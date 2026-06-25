# detail-page-designer — 电商详情页设计 Skill

中文电商详情页自动设计助手。输入产品信息 → 规划 10 屏结构 → 用户确认 → Lovart AI 逐屏生图。

## 安装

```bash
git clone <repo-url> ~/.claude/skills/detail-page-designer
```

重启 Claude Code 后生效，可通过 `/detail-page-designer` 调用。

## 环境配置

```bash
export LOVART_ACCESS_KEY="ak_xxx"
export LOVART_SECRET_KEY="sk_xxx"
export LOVART_INSECURE_SSL=1  # 公司代理/VPN 环境
```

## 使用

### 方式一：斜杠命令（安装后）

```
/detail-page-designer
```

### 方式二：中文直接描述

```
帮我做 WoodWick 白茶茉莉蜡烛的详情页
品牌记忆点：会唱歌的蜡烛（木芯噼啪声）
```

### 方式三：命令行脚本

```bash
# 创建项目
python3 scripts/generate.py create-project

# 测试单张（确认方向用）
python3 scripts/generate.py generate \
  --project-id PID \
  --prompt "...生图提示词..." \
  --output output/01-封面主视觉.png \
  --mode thinking

# 批量生成 10 屏（确认规划后用）
python3 scripts/generate.py batch \
  --project-id PID \
  --prompts-file prompts.json \
  --output-dir output/
```

## 核心流程

```
Step 0: 品牌关键信息 → 「这个品牌最核心的记忆点是什么？」
Step 1: 产品信息提取 → 品牌/品类/规格/成分/包装特征
Step 2: 10 屏结构规划 → 每屏主题+方向+文案
Step 3: 视觉风格统一 → 色彩系统+摄影风格+氛围
  ⚠️  确认门 → 用户确认无误后才继续
Step 4: Lovart 逐屏生图 → 3:4 独立图片
```

## 10 屏结构

```
1. 封面主视觉 → 第一印象
2. 成分/品质 → 只展示自己的好，不拉踩
3. 香调/口味/配置 → 层次化展示
4. 核心记忆点 → 品牌最特别的地方
5. 使用体验/品质 → 微距/特写/效果
6. 使用场景 → 3 格杂志式生活场景
7. 包装/外观细节 → 瓶身/包装设计亮点
8. 规格选择 → 不同规格对比决策
9. 品牌故事 → 溯源+价值观
10. 行动引导 → 全家福+参数+CTA
```

## 支持品类

食品 / 美妆 / 电子 / 家居 / **家居香薰** / 服饰 / 宠物用品 / 其他

## 关键设计原则

- **不对比、不拉踩、不制造焦虑** — 只讲自己的好
- **品牌记忆点优先** — Step 0 先搞清楚品牌最核心的特征
- **包装特征决定生图准确度** — 瓶身形状/盖子/标签风格必须确认
- **确认门不可跳过** — 用户确认规划后才生成

## 文件结构

```
detail-page-designer/
├── SKILL.md                         # 主入口，完整工作流
├── README.md                        # 本文件
├── prompts/
│   ├── detail-page-planner.md       # 10屏结构规划
│   ├── detail-page-style.md         # 视觉风格（6大品类）
│   └── detail-page-generate.md      # 逐屏生成规则
├── rules/
│   ├── global-rules.md              # 全局图片生成规则
│   └── variable-schema.md           # 变量提取规范
├── scripts/
│   └── generate.py                  # Lovart API 生图脚本
└── examples/
    └── example-pringles.md          # 品客薯片完整案例
```

## 推荐模型

| 模型 | 特点 |
|---|---|
| GPT Image 2 High | 中文文字最优，排版感强 |
| Seedream 5.0 | 中文优化，亚洲审美 |
| Flux.2 Pro | 画质最高 |

## License

MIT

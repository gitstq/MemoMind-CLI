<div align="center">

# 🧠 MemoMind-CLI

**轻量级本地AI记忆管理引擎 | Lightweight Local AI Memory Management Engine | 輕量級本地AI記憶管理引擎**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen.svg)]()
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)]()

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

</div>

---

<a name="english"></a>
## 🇺🇸 English

### 🎉 Introduction

MemoMind-CLI is a **lightweight, zero-dependency, privacy-first** AI memory management engine designed for developers who want to keep their AI conversation memories locally without relying on cloud services.

**Inspiration**: While tools like [Supermemory](https://github.com/supermemoryai/supermemory) provide excellent cloud-based AI memory solutions, we noticed a gap for a simple, local-first alternative that works entirely offline with zero setup complexity.

**Differentiation**: Unlike existing memory solutions in your ecosystem (AgentMemory, AgentRecall, etc.), MemoMind focuses on **simplicity and zero dependencies** - no vector DB, no ML models, no external APIs. Just pure Python and SQLite.

### ✨ Core Features

- 🧠 **Semantic Search** - TF-IDF based intelligent search with Chinese language support
- 🏷️ **Auto-Tagging** - Automatic content categorization (code, AI, database, API, etc.)
- 🔒 **Privacy-First** - All data stored locally in SQLite, no cloud dependency
- 🚀 **Zero Dependencies** - Pure Python standard library, no pip install required
- 📊 **Memory Statistics** - Track usage patterns and memory insights
- 📤 **Export/Import** - JSON and Markdown export formats
- 💻 **Dual Mode** - Interactive TUI and command-line interface
- 🌐 **Multi-language** - Full Chinese and English support

### 🚀 Quick Start

#### Requirements
- Python 3.8 or higher
- No external dependencies!

#### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/MemoMind-CLI.git
cd MemoMind-CLI

# Install (optional, for command alias)
pip install -e .

# Or simply run directly
python memomind.py
```

#### Usage

**Interactive Mode:**
```bash
python memomind.py
```

**Command Mode:**
```bash
# Add a memory
python memomind.py add "Meeting with team about API design #work @john"

# Search memories
python memomind.py search "API design"

# List all memories
python memomind.py list

# Show statistics
python memomind.py stats
```

### 📖 Detailed Usage

#### Interactive Commands

| Command | Description | Example |
|---------|-------------|---------|
| `add <content>` | Add new memory | `add Reviewed PR #234, found bug in auth module #code #bug` |
| `search <query>` | Search memories | `search authentication bug` |
| `list [tag]` | List memories | `list code` or `list` |
| `show <id>` | Show memory details | `show abc123def456` |
| `delete <id>` | Delete memory | `delete abc123def456` |
| `stats` | Show statistics | `stats` |
| `export <file>` | Export memories | `export memories.json` or `export backup.md` |
| `import <file>` | Import memories | `import memories.json` |
| `help` | Show help | `help` |
| `quit` | Exit | `quit` |

#### Auto-Tagging Categories

MemoMind automatically detects and tags content:

- **code** - Programming code snippets
- **ai** - AI/ML related content
- **database** - Database queries and schemas
- **api** - API endpoints and requests
- **devops** - Docker, K8s, deployment
- **design** - UI/UX, CSS, frontend
- **bug** - Errors and issues
- **feature** - New features and implementations
- **meeting** - Meeting notes
- **idea** - Ideas and thoughts

### 💡 Design Philosophy

1. **Simplicity** - No complex setup, works out of the box
2. **Privacy** - Your data stays on your machine
3. **Efficiency** - Fast TF-IDF search without heavy ML models
4. **Extensibility** - Clean architecture for easy customization

### 📦 Project Type

This is a **CLI tool/library** - install via pip or run directly as a Python script.

### 🚀 Deployment

No deployment needed - this is a standalone CLI tool. Simply:
1. Clone the repository
2. Run `python memomind.py`

### 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### 📄 License

MIT License - see [LICENSE](LICENSE) file.

---

<a name="简体中文"></a>
## 🇨🇳 简体中文

### 🎉 项目介绍

MemoMind-CLI 是一个**轻量级、零依赖、隐私优先**的 AI 记忆管理引擎，专为希望将 AI 对话记忆保存在本地而不依赖云服务的开发者设计。

**灵感来源**：虽然像 [Supermemory](https://github.com/supermemoryai/supermemory) 这样的工具提供了优秀的云端 AI 记忆解决方案，但我们注意到市场上缺少一个简单、本地优先的替代方案，能够完全离线工作且无需复杂的设置。

**差异化亮点**：与您生态系统中现有的记忆解决方案（AgentMemory、AgentRecall 等）不同，MemoMind 专注于**简洁性和零依赖** - 无需向量数据库、无需 ML 模型、无需外部 API。只有纯 Python 和 SQLite。

### ✨ 核心特性

- 🧠 **语义搜索** - 基于 TF-IDF 的智能搜索，支持中文
- 🏷️ **自动标签** - 自动内容分类（代码、AI、数据库、API 等）
- 🔒 **隐私优先** - 所有数据存储在本地 SQLite，无需云端
- 🚀 **零依赖** - 纯 Python 标准库，无需 pip 安装
- 📊 **记忆统计** - 追踪使用模式和记忆洞察
- 📤 **导出/导入** - 支持 JSON 和 Markdown 格式
- 💻 **双模式** - 交互式 TUI 和命令行界面
- 🌐 **多语言** - 完整支持中文和英文

### 🚀 快速开始

#### 环境要求
- Python 3.8 或更高版本
- 无需外部依赖！

#### 安装

```bash
# 克隆仓库
git clone https://github.com/yourusername/MemoMind-CLI.git
cd MemoMind-CLI

# 安装（可选，用于命令别名）
pip install -e .

# 或直接运行
python memomind.py
```

#### 使用方法

**交互模式：**
```bash
python memomind.py
```

**命令模式：**
```bash
# 添加记忆
python memomind.py add "与团队讨论API设计 #工作 @john"

# 搜索记忆
python memomind.py search "API设计"

# 列出所有记忆
python memomind.py list

# 显示统计
python memomind.py stats
```

### 📖 详细使用指南

#### 交互式命令

| 命令 | 描述 | 示例 |
|---------|-------------|---------|
| `add <内容>` | 添加新记忆 | `add 审查了PR #234，在认证模块发现bug #代码 #bug` |
| `search <查询>` | 搜索记忆 | `search 认证 bug` |
| `list [标签]` | 列出记忆 | `list 代码` 或 `list` |
| `show <id>` | 显示记忆详情 | `show abc123def456` |
| `delete <id>` | 删除记忆 | `delete abc123def456` |
| `stats` | 显示统计 | `stats` |
| `export <文件>` | 导出记忆 | `export memories.json` 或 `export backup.md` |
| `import <文件>` | 导入记忆 | `import memories.json` |
| `help` | 显示帮助 | `help` |
| `quit` | 退出 | `quit` |

#### 自动标签分类

MemoMind 自动检测并标记内容：

- **code** - 编程代码片段
- **ai** - AI/ML 相关内容
- **database** - 数据库查询和架构
- **api** - API 端点和请求
- **devops** - Docker、K8s、部署
- **design** - UI/UX、CSS、前端
- **bug** - 错误和问题
- **feature** - 新功能和实现
- **meeting** - 会议记录
- **idea** - 想法和思路

### 💡 设计理念

1. **简洁性** - 无需复杂设置，开箱即用
2. **隐私性** - 您的数据保存在您的机器上
3. **高效性** - 无需重型 ML 模型的快速 TF-IDF 搜索
4. **可扩展性** - 清晰的架构便于定制

### 📦 项目类型

这是一个 **CLI 工具/库** - 可通过 pip 安装或直接作为 Python 脚本运行。

### 🚀 部署指南

无需部署 - 这是一个独立的 CLI 工具。只需：
1. 克隆仓库
2. 运行 `python memomind.py`

### 🤝 贡献指南

请参阅 [CONTRIBUTING.md](CONTRIBUTING.md)。

### 📄 开源协议

MIT 协议 - 详见 [LICENSE](LICENSE) 文件。

---

<a name="繁體中文"></a>
## 🇹
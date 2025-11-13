# 环境变量配置指南

## 📝 快速开始

### 1. 复制模板文件

```bash
cp .env.example .env
```

### 2. 编辑 .env 文件

使用您喜欢的编辑器打开 `.env` 文件：

```bash
# macOS/Linux
nano .env
# 或
vim .env
# 或
code .env

# Windows
notepad .env
```

### 3. 填入您的 API 密钥

```env
# Anthropic API 密钥
ANTHROPIC_API_KEY=sk-ant-api03-your-actual-key-here
```

### 4. 保存并测试

```bash
# 测试配置是否正确
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('✅' if os.getenv('ANTHROPIC_API_KEY') else '❌')"
```

## 🔐 安全提示

### ✅ 做到这些

- ✅ 将 `.env` 文件添加到 `.gitignore`（已自动添加）
- ✅ 不要将 `.env` 文件提交到 Git
- ✅ 不要在代码中硬编码 API 密钥
- ✅ 不要分享您的 `.env` 文件
- ✅ 定期轮换 API 密钥

### ❌ 避免这些

- ❌ 不要将 `.env` 提交到公开仓库
- ❌ 不要在截图中包含 API 密钥
- ❌ 不要通过聊天/邮件发送 API 密钥
- ❌ 不要在日志中打印完整的 API 密钥

## 🔑 获取 API 密钥

### Anthropic (Claude)

1. 访问 https://console.anthropic.com/settings/keys
2. 登录您的账号
3. 点击 "Create Key"
4. 复制密钥并保存到 `.env` 文件

### OpenAI (可选)

1. 访问 https://platform.openai.com/api-keys
2. 登录您的账号
3. 点击 "Create new secret key"
4. 复制密钥并保存到 `.env` 文件

## 📦 依赖包

确保已安装 `python-dotenv`：

```bash
pip install python-dotenv
```

或从 requirements.txt 安装：

```bash
pip install -r requirements.txt
```

## 🔄 在不同项目中使用

### 方法 1: 每个项目独立的 .env

```
project1/
  ├── .env          # 项目1的配置
  └── app.py

project2/
  ├── .env          # 项目2的配置
  └── app.py
```

### 方法 2: 全局 .env（不推荐）

```bash
# 设置系统环境变量
export ANTHROPIC_API_KEY=your-key
```

## 🧪 验证配置

运行任何项目文件，您应该看到：

```
✅ 已加载环境变量从: /path/to/.env
✅ API 密钥已加载: sk-ant-api...sAAA
```

如果看到错误：

```
❌ 错误: ANTHROPIC_API_KEY 未设置
```

请检查：
1. `.env` 文件是否存在
2. 密钥格式是否正确
3. 文件路径是否正确

## 📝 .env 文件示例

```env
# ====================================
# LangGraph 学习项目环境变量
# ====================================

# Anthropic API
ANTHROPIC_API_KEY=sk-ant-api03-xxxx

# OpenAI API (可选)
# OPENAI_API_KEY=sk-proj-xxxx

# LangSmith (可选 - 用于监控)
# LANGSMITH_API_KEY=ls_xxxx
# LANGSMITH_PROJECT=my-project
# LANGSMITH_TRACING=true

# 其他配置
# MODEL_NAME=claude-sonnet-4-5-20250929
# TEMPERATURE=0
# MAX_TOKENS=4096
```

## 🐛 常见问题

### Q: 为什么看到 "python-dotenv 未安装" 警告？

A: 运行 `pip install python-dotenv`

### Q: .env 文件在哪里？

A: 应该在项目根目录，与 `project_1_1.py` 同级

### Q: 如何在生产环境使用？

A: 使用环境变量而非 .env 文件：
```bash
export ANTHROPIC_API_KEY=your-key
```

### Q: 密钥泄露了怎么办？

A:
1. 立即访问 API 提供商控制台
2. 删除/撤销泄露的密钥
3. 生成新密钥
4. 更新 .env 文件

## 🔗 相关资源

- [python-dotenv 文档](https://pypi.org/project/python-dotenv/)
- [Anthropic API 文档](https://docs.anthropic.com/claude/reference/getting-started-with-the-api)
- [环境变量最佳实践](https://12factor.net/config)

---

**提示**: 如果遇到问题，请检查 `.gitignore` 确保 `.env` 已被忽略！

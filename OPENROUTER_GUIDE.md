# OpenRouter 使用指南

## 🌟 为什么选择 OpenRouter？

OpenRouter 是一个统一的 API 网关，提供以下优势：

### ✅ 优势

1. **统一接口** - 一个 API 密钥访问多个模型提供商
   - Anthropic (Claude)
   - OpenAI (GPT-4)
   - Google (Gemini)
   - Meta (Llama)
   - 更多...

2. **成本优化** - 智能路由到最便宜的可用模型
3. **高可用性** - 自动故障转移
4. **简单计费** - 统一的按量付费
5. **无需多个账号** - 只需一个 OpenRouter 账号

## 🚀 快速开始

### 1. 获取 OpenRouter API 密钥

访问 https://openrouter.ai/keys 并创建账号：

```
1. 注册账号
2. 点击 "Create Key"
3. 复制 API 密钥（格式: sk-or-v1-...）
```

### 2. 配置 .env 文件

```bash
# 编辑 .env 文件
nano .env
```

添加以下配置：

```env
# 切换到 OpenRouter
LLM_PROVIDER=openrouter

# OpenRouter API 密钥
OPENROUTER_API_KEY=sk-or-v1-your-actual-key-here

# 选择模型（可选）
OPENROUTER_MODEL=anthropic/claude-3.5-sonnet

# 应用名称（可选）
OPENROUTER_APP_NAME=LangGraph-Learning
```

### 3. 运行测试

```bash
python project_1_1.py
```

你应该看到：

```
✅ 已加载环境变量从: /path/to/.env

🤖 正在初始化 LLM 提供者: openrouter
============================================================
✅ OpenRouter API 密钥: sk-or-v1-...xxxx
📦 使用模型: anthropic/claude-3.5-sonnet
🌐 Base URL: https://openrouter.ai/api/v1
📱 应用名称: LangGraph-Learning
============================================================
✅ 模型初始化成功！
```

## 📦 支持的模型

### 推荐模型（按用途）

#### 1. 通用任务（平衡性能和成本）

```env
OPENROUTER_MODEL=anthropic/claude-3.5-sonnet
```

- **优点**: 强大、快速、支持工具调用
- **成本**: 中等
- **适用**: 大部分场景

#### 2. 复杂推理（最强性能）

```env
OPENROUTER_MODEL=anthropic/claude-3-opus
```

- **优点**: 最强推理能力
- **成本**: 较高
- **适用**: 复杂任务、长文本

#### 3. 快速响应（低成本）

```env
OPENROUTER_MODEL=anthropic/claude-3-haiku
```

- **优点**: 快速、便宜
- **成本**: 很低
- **适用**: 简单任务、高频调用

#### 4. OpenAI 模型

```env
OPENROUTER_MODEL=openai/gpt-4-turbo
# 或
OPENROUTER_MODEL=openai/gpt-3.5-turbo
```

#### 5. Google 模型

```env
OPENROUTER_MODEL=google/gemini-pro
# 或
OPENROUTER_MODEL=google/gemini-pro-1.5
```

#### 6. 开源模型（最便宜）

```env
OPENROUTER_MODEL=meta-llama/llama-3-70b-instruct
# 或
OPENROUTER_MODEL=mistralai/mixtral-8x7b-instruct
```

### 完整模型列表

访问 https://openrouter.ai/models 查看所有可用模型和定价。

## 💰 费用对比

| 模型 | 提供商 | 输入价格 ($/M tokens) | 输出价格 ($/M tokens) |
|------|--------|---------------------|---------------------|
| Claude 3.5 Sonnet | Anthropic | $3.00 | $15.00 |
| Claude 3 Opus | Anthropic | $15.00 | $75.00 |
| Claude 3 Haiku | Anthropic | $0.25 | $1.25 |
| GPT-4 Turbo | OpenAI | $10.00 | $30.00 |
| GPT-3.5 Turbo | OpenAI | $0.50 | $1.50 |
| Gemini Pro | Google | $0.50 | $1.50 |
| Llama 3 70B | Meta | $0.50 | $0.75 |

**注意**: 价格可能变动，请访问 OpenRouter 网站查看最新价格。

## 🔄 切换提供者

### 在 Anthropic 和 OpenRouter 之间切换

只需修改 `.env` 文件中的 `LLM_PROVIDER`：

#### 使用 Anthropic

```env
LLM_PROVIDER=anthropic
ANTHROPIC_API_KEY=sk-ant-api03-...
```

#### 使用 OpenRouter

```env
LLM_PROVIDER=openrouter
OPENROUTER_API_KEY=sk-or-v1-...
OPENROUTER_MODEL=anthropic/claude-3.5-sonnet
```

#### 使用 OpenAI

```env
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-...
```

无需修改代码，只需修改配置！

## 📊 使用统计

OpenRouter 提供详细的使用统计：

1. 访问 https://openrouter.ai/activity
2. 查看每个请求的详细信息
3. 监控成本和使用量
4. 分析模型性能

## 🔧 高级配置

### 1. 自定义请求头

```env
# 在 .env 文件中
OPENROUTER_APP_NAME=My-Awesome-App
```

这会在请求中添加自定义头，帮助您在 OpenRouter 控制台中识别流量来源。

### 2. 模型回退

OpenRouter 支持模型回退。如果主模型不可用，会自动切换到备用模型。

### 3. 成本限制

在 OpenRouter 控制台中设置每日/每月成本限制：

1. 访问 https://openrouter.ai/settings
2. 设置 "Spending Limits"
3. 配置警报

## 🐛 常见问题

### Q: OpenRouter 和直接使用 Anthropic 有什么区别？

A:
- **OpenRouter**: 统一接口、多模型选择、智能路由、统一计费
- **Anthropic**: 直接访问、可能有更新的功能、官方支持

### Q: 我需要 Anthropic API 密钥吗？

A: 不需要！只需 OpenRouter API 密钥即可访问 Claude 模型。

### Q: 成本会更高吗？

A: OpenRouter 的价格与官方价格相同或更低（由于智能路由）。

### Q: 支持流式输出吗？

A: 是的，OpenRouter 完全支持流式输出（streaming）。

### Q: 如何切换回 Anthropic？

A: 修改 `.env` 文件：
```env
LLM_PROVIDER=anthropic
```

### Q: OpenRouter 稳定吗？

A: 是的，OpenRouter 有良好的可用性和自动故障转移机制。

## 🔐 安全提示

- ✅ OpenRouter API 密钥同样敏感，不要泄露
- ✅ 设置成本限制防止意外高额费用
- ✅ 定期轮换 API 密钥
- ✅ 使用环境变量或 .env 文件，不要硬编码

## 📚 更多资源

- **OpenRouter 官网**: https://openrouter.ai/
- **API 文档**: https://openrouter.ai/docs
- **模型列表**: https://openrouter.ai/models
- **定价**: https://openrouter.ai/models#pricing
- **Discord 社区**: https://discord.gg/openrouter

## 💡 最佳实践

### 1. 开发环境

使用便宜的模型进行开发和测试：

```env
OPENROUTER_MODEL=anthropic/claude-3-haiku
```

### 2. 生产环境

使用性能更好的模型：

```env
OPENROUTER_MODEL=anthropic/claude-3.5-sonnet
```

### 3. 成本优化

- 使用缓存减少重复请求
- 选择合适的模型（不要过度使用 Opus）
- 优化 prompt 长度
- 设置 max_tokens 限制

### 4. 监控

定期检查 OpenRouter 控制台：
- 跟踪使用量
- 分析成本
- 优化模型选择

---

**提示**: 如果遇到问题，请查看 OpenRouter 文档或在 Discord 社区提问！

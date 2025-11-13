# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

这是一个 LangChain 和 LangGraph 的学习/演示项目，展示如何构建基于 LLM 的工具调用 agent。

## 项目文件

### 核心文件
- **quickstart.py** - 原始实现（教学版本，存在一些问题）
- **quickstart_fix.py** - 生产就绪版本（修复了所有问题，推荐使用）
- **test_quickstart_fix.py** - 单元测试套件
- **test_error_handling.py** - 错误处理专项测试
- **hello_world.py** - 空文件（占位）

### 学习资源
- **LEARNING_PLAN.md** - LangGraph 系统学习计划（10个阶段，6个月）
- **PROJECT_1_1.md** - 第一个实践项目指南

## 依赖要求

项目使用以下核心库：
- `langchain` - LLM 框架
- `langgraph` - 状态图构建
- `langchain-anthropic` - Anthropic provider for LangChain
- `ipython` - 用于可视化图形（可选）

安装命令：
```bash
pip install langchain langchain-anthropic langgraph ipython
```

## 运行代码

### 设置 API 密钥
```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

### 运行生产版本（推荐）
```bash
python quickstart_fix.py
```

包含 5 个测试案例，展示各种场景（简单运算、多步骤、除零处理等）。

### 运行原始版本
```bash
python quickstart.py
```

**注意**：原始版本存在错误处理问题，仅供学习参考。

### 运行测试
```bash
# 运行单元测试
python test_quickstart_fix.py

# 运行错误处理测试
python test_error_handling.py
```

### 在 Jupyter/IPython 环境运行
建议在 Jupyter Notebook 或 IPython 环境中运行以查看图形可视化：
```bash
ipython
# 或
jupyter notebook
```

## 代码架构

### LangGraph Agent 的标准结构

两个版本都遵循 LangGraph agent 的标准实现模式：

1. **工具定义**
   - 使用 `@tool` 装饰器定义工具函数
   - 每个工具都有明确的类型注解和文档字符串
   - 工具集合：add、multiply、divide

2. **状态定义**
   - `MessagesState`：包含消息列表、LLM 调用计数、最大迭代次数
   - 使用 `TypedDict` 和 `Annotated` 实现状态合并

3. **节点函数**
   - `llm_call`：LLM 决策节点，决定是否调用工具
   - `tool_node`：工具执行节点，执行 LLM 选择的工具

4. **控制流**
   - `should_continue`：条件边函数，根据 LLM 是否产生工具调用决定流向

5. **图构建**
   - 使用 `StateGraph` 构建状态图
   - 添加节点和边（包括条件边）
   - 编译成可执行的 agent

6. **执行**
   - 可视化图结构（如果有 IPython）
   - 调用 agent 并处理结果

### 关键设计模式

- **状态驱动**：所有节点通过共享状态 `MessagesState` 通信
- **工具绑定**：使用 `model.bind_tools()` 让 LLM 知道可用工具
- **循环执行**：tool_node → llm_call 形成循环，直到 LLM 决定结束
- **消息累积**：使用 `operator.add` 注解确保消息列表正确合并

### 模型配置

项目使用 Claude Sonnet 4.5 (`claude-sonnet-4-5-20250929`)，temperature 设置为 0 以获得确定性输出。

## quickstart.py vs quickstart_fix.py

### quickstart.py（原始版本）的问题

经过代码审查，原始版本存在以下问题：

#### 🔴 严重问题
1. **除零错误** - `divide()` 函数没有检查除数是否为零
2. **类型错误** - `ToolMessage.content` 需要字符串，但传入了 int/float
3. **边界检查缺失** - 访问 `messages[-1]` 前没有检查列表是否为空

#### 🟡 中等问题
4. **类型注解不准确** - 节点函数使用 `dict` 而非 `MessagesState`
5. **工具查找可能失败** - 没有处理工具名称不存在的情况
6. **IPython 依赖未处理** - 在非 Jupyter 环境会失败

#### 🟠 轻微问题
7. **导入语句分散** - 不符合 PEP 8 规范
8. **缺少防护措施** - 没有最大迭代次数限制，可能无限循环
9. **缺少配置说明** - 没有说明如何设置 API 密钥

### quickstart_fix.py（修复版本）的改进

#### ✅ 错误处理
- 除零检查：`if b == 0: raise ValueError("Cannot divide by zero")`
- 边界检查：验证 messages 列表不为空
- 工具存在性检查：捕获工具不存在的情况
- 完整的 try-except 块：区分预期错误和意外错误
- 类型转换：`str(observation)` 确保 ToolMessage 内容为字符串

#### ✅ 代码质量
- 完整的类型注解：所有函数使用 `MessagesState`
- 完整的文档字符串：所有函数和模块都有详细说明
- PEP 8 规范：导入语句按标准组织
- 环境检查：检查 `ANTHROPIC_API_KEY` 并给出友好提示

#### ✅ 健壮性
- 最大迭代限制：`max_iterations` 防止无限循环
- 优雅降级：IPython 不可用时跳过可视化
- 多测试案例：包含 5 个测试场景，包括边界情况

#### ✅ 可维护性
- 清晰的代码结构分段注释
- 详细的错误消息
- 可扩展的架构

## 调试和开发建议

### 调试工具调用问题

1. **查看 LLM 调用次数**：检查 `result.get('llm_calls')` 确认迭代次数
2. **检查工具调用链**：使用 `m.pretty_print()` 查看每条消息
3. **验证工具参数**：检查 `tool_call["args"]` 是否正确
4. **查看错误消息**：ToolMessage 中包含错误详情

### 添加新工具

在 quickstart_fix.py 中添加新工具的步骤：

```python
# 1. 定义工具函数
@tool
def subtract(a: int, b: int) -> int:
    """Subtract `b` from `a`.

    Args:
        a: First int
        b: Second int (to subtract)

    Returns:
        The difference of a minus b
    """
    return a - b

# 2. 添加到工具列表
tools = [add, multiply, divide, subtract]

# 3. 重新构建 tools_by_name（自动完成）
tools_by_name = {tool.name: tool for tool in tools}
```

### 修改 System Prompt

修改 `llm_call()` 函数中的 SystemMessage：

```python
SystemMessage(
    content="You are a helpful assistant tasked with performing arithmetic on a set of inputs. "
            "Always show your work step by step."
)
```

### 调整迭代限制

在调用 agent 时设置 `max_iterations`：

```python
result = agent.invoke({
    "messages": messages,
    "llm_calls": 0,
    "max_iterations": 20  # 增加到 20 次
})
```

## 测试策略

### 单元测试（test_quickstart_fix.py）
- 测试每个工具的基本功能
- 测试边界情况（大数、负数、零）
- 验证工具注册和元数据

### 错误处理测试（test_error_handling.py）
- 直接测试异常抛出
- 模拟 tool_node 的错误处理
- 验证错误消息格式

### 集成测试（quickstart_fix.py 主函数）
- 简单单步工具调用
- 复杂多步工具链
- 边界情况（除零）
- LLM 推理能力验证

---

## LangGraph 系统学习计划

本项目包含一个完整的 LangGraph 学习计划，帮助您从零开始系统掌握构建复杂 AI Agent。

### 学习路径概览

**完整学习计划详见** `LEARNING_PLAN.md`

学习计划包含 **10 个阶段**，预计 **6 个月**完成（每周 10-15 小时）：

1. **阶段一（1-2周）** - 基础概念：Nodes、State、Edges、StateGraph
2. **阶段二（3-4周）** - 状态管理与控制流：Reducers、条件边、循环控制
3. **阶段三（5-6周）** - 持久化与记忆：Checkpointer、Thread、长期记忆
4. **阶段四（7-8周）** - Human-in-the-Loop：中断、审批流程、状态修改
5. **阶段五（9-10周）** - 流式输出与实时反馈：Streaming、Token streaming
6. **阶段六（11-12周）** - 工具集成：API、数据库、文件系统、重试机制
7. **阶段七（13-15周）** - 子图与多 Agent：Subgraphs、Orchestrator-Worker
8. **阶段八（16-18周）** - 高级模式：Map-Reduce、Planning、Reflection、RAG
9. **阶段九（19-20周）** - 部署与监控：LangSmith、LangGraph CLI、生产部署
10. **阶段十（21-24周）** - 综合项目：客服系统/代码审查/内容创作/数据分析

### 当前进度

✅ **已完成**：
- 环境搭建
- 基本工具调用 Agent
- StateGraph 基础结构
- 错误处理和代码健壮性

🎯 **下一步**：
- 开始实践项目 1.1：改进工具调用 Agent
- 详见 `PROJECT_1_1.md`

### 快速开始

1. **查看完整计划**
   ```bash
   cat LEARNING_PLAN.md
   ```

2. **开始第一个项目**
   ```bash
   cat PROJECT_1_1.md
   ```

3. **跟踪学习进度**
   - 使用 Todo List 追踪 16 个学习任务
   - 每完成一个项目，标记相应任务

### 学习建议

- **边学边练**：每个概念都通过实践项目巩固
- **循序渐进**：不要跳过基础阶段
- **记录总结**：为每个项目写学习笔记
- **提问求助**：遇到问题及时在社区提问
- **定期复习**：回顾之前的项目，寻找改进空间

### 关键里程碑

- **1个月后**：能独立构建简单 Agent
- **3个月后**：掌握持久化、人机交互、流式输出
- **5个月后**：能构建多 Agent 协作系统
- **6个月后**：完成综合项目，具备生产部署能力

### 学习资源

- **官方文档**：https://docs.langchain.com/oss/python/langgraph/overview
- **社区支持**：LangChain Discord
- **代码示例**：LangGraph GitHub 仓库
- **本地项目**：通过本仓库的实践项目学习

---

祝您学习顺利！记住：实践是最好的老师。

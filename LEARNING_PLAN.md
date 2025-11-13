# LangGraph 学习计划

从零开始系统掌握 LangGraph 构建复杂 AI Agent 的完整路径

---

## 🎯 学习目标

通过本计划，您将能够：
- 理解 LangGraph 的核心概念和设计思想
- 独立构建简单到复杂的 Agent 系统
- 掌握状态管理、持久化、流式输出等高级特性
- 构建多 Agent 协作系统
- 部署和监控生产级 Agent 应用

---

## 📚 阶段一：基础概念（第 1-2 周）

### ✅ 已完成
- [x] 环境搭建和依赖安装
- [x] 理解基本的工具调用 Agent（quickstart.py）
- [x] 掌握 StateGraph 的基本结构
- [x] 理解节点（nodes）和边（edges）的概念
- [x] 学习错误处理和代码健壮性

### 🎓 学习目标
**核心概念**：
- **Nodes（节点）**：独立的处理单元，执行特定任务
- **State（状态）**：节点之间共享的数据结构
- **Edges（边）**：定义节点之间的转换关系
- **StateGraph**：组织节点和边的容器

**实践项目 1.1：改进工具调用 Agent**
```
任务：在 quickstart_fix.py 基础上添加新功能
- 添加减法（subtract）和幂运算（power）工具
- 实现计算历史记录功能
- 添加单元测试
```

**实践项目 1.2：构建简单的问答 Agent**
```
任务：创建一个可以回答问题的 Agent
- 定义问题分类节点（classify_question）
- 实现不同类型问题的处理节点
- 使用条件边根据问题类型路由
```

**推荐资源**：
- 官方文档：[Thinking in LangGraph](https://docs.langchain.com/oss/python/langgraph/thinking-in-langgraph)
- 官方文档：[LangGraph Overview](https://docs.langchain.com/oss/python/langgraph/overview)

---

## 📚 阶段二：状态管理与控制流（第 3-4 周）

### 🎓 学习目标
**核心概念**：
- **TypedDict 和 Annotated**：定义类型安全的状态
- **Reducers**：控制状态如何合并（`operator.add`、自定义 reducer）
- **条件边（Conditional Edges）**：动态路由决策
- **循环检测与限制**：防止无限循环

**实践项目 2.1：构建客户服务邮件 Agent**
```
任务：处理客户邮件并自动回复
节点设计：
- email_classifier：分类邮件（投诉、咨询、建议）
- sentiment_analyzer：分析情感
- draft_response：起草回复
- review_response：审核回复
- send_response：发送回复

状态设计：
class EmailState(TypedDict):
    email_content: str
    email_type: str
    sentiment: str
    draft: str
    approved: bool
    response: str
```

**实践项目 2.2：实现复杂的条件路由**
```
任务：根据多个条件决定执行路径
- 实现优先级路由（高/中/低优先级不同处理）
- 实现重试机制（失败后重试，最多 3 次）
- 实现并行分支（同时执行多个任务）
```

**关键代码模式**：
```python
# 自定义 reducer
def merge_metadata(left: dict, right: dict) -> dict:
    """合并元数据，右边覆盖左边"""
    return {**left, **right}

class State(TypedDict):
    messages: Annotated[list, operator.add]  # 消息累加
    metadata: Annotated[dict, merge_metadata]  # 元数据合并
    retry_count: int  # 简单值替换
```

**推荐资源**：
- 搜索官方文档：state management, reducers, conditional edges

---

## 📚 阶段三：持久化与记忆（第 5-6 周）

### 🎓 学习目标
**核心概念**：
- **Checkpointer**：保存和恢复 Agent 状态
- **Thread（线程）**：对话会话管理
- **短期记忆**：当前对话的上下文
- **长期记忆**：跨会话的持久化存储

**实践项目 3.1：构建有记忆的聊天 Agent**
```
任务：创建可以记住对话历史的 Agent
- 使用 MemorySaver 实现基本持久化
- 实现对话恢复功能
- 添加对话总结功能（summarize long conversations）
- 实现用户偏好记忆
```

**实践项目 3.2：实现任务断点续传**
```
任务：Agent 可以从中断处恢复
场景：
- 处理长时间运行的任务
- 系统崩溃后恢复
- 暂停/恢复功能
```

**关键代码模式**：
```python
from langgraph.checkpoint.memory import MemorySaver

# 创建 checkpointer
checkpointer = MemorySaver()

# 编译时添加 checkpointer
agent = agent_builder.compile(checkpointer=checkpointer)

# 使用 thread_id 管理会话
config = {"configurable": {"thread_id": "user_123"}}
result = agent.invoke(input_data, config)
```

**推荐资源**：
- 搜索官方文档：persistence, checkpointer, memory

---

## 📚 阶段四：Human-in-the-Loop（第 7-8 周）

### 🎓 学习目标
**核心概念**：
- **Interrupts（中断）**：在特定节点暂停等待人工输入
- **Approval 工作流**：工具调用前需要批准
- **State 修改**：人工修改 Agent 状态
- **多轮交互**：复杂的人机协作流程

**实践项目 4.1：工具调用审批系统**
```
任务：敏感操作需要人工批准
功能：
- 调用敏感工具前暂停（如删除、支付）
- 显示工具调用详情给用户
- 用户批准/拒绝/修改后继续
- 记录所有审批操作
```

**实践项目 4.2：协同写作 Agent**
```
任务：与用户协同完成写作任务
流程：
1. Agent 生成大纲 → 等待用户确认
2. 按章节生成内容 → 每章等待用户审核
3. 用户可以修改、增加要求
4. 最终生成完整文档
```

**关键代码模式**：
```python
from langgraph.types import interrupt

def tool_approval_node(state):
    """在工具调用前中断，等待批准"""
    tool_call = state["pending_tool_call"]

    # 中断并等待人工决策
    approval = interrupt({
        "type": "tool_approval",
        "tool_name": tool_call["name"],
        "tool_args": tool_call["args"]
    })

    if approval == "approved":
        # 执行工具
        return {"result": execute_tool(tool_call)}
    else:
        return {"result": "Tool call rejected by user"}
```

**推荐资源**：
- 搜索官方文档：human-in-the-loop, interrupts, approval patterns

---

## 📚 阶段五：流式输出与实时反馈（第 9-10 周）

### 🎓 学习目标
**核心概念**：
- **Streaming Modes**：不同的流式模式（values, updates, messages）
- **Token Streaming**：实时显示 LLM 生成的文本
- **Progress Updates**：向用户展示进度
- **Event-driven UI**：构建响应式用户界面

**实践项目 5.1：实时进度反馈 Agent**
```
任务：显示 Agent 执行进度
功能：
- 流式输出每个节点的执行状态
- 实时显示 LLM 生成的内容
- 显示工具调用和结果
- 进度条和状态指示器
```

**实践项目 5.2：构建 CLI 交互界面**
```
任务：创建命令行聊天界面
功能：
- 流式显示 Agent 回复
- 彩色输出不同类型的消息
- 显示思考过程（reasoning traces）
- 支持中断和恢复
```

**关键代码模式**：
```python
# 流式执行
for chunk in agent.stream(input_data, config):
    # 处理不同类型的输出
    if "messages" in chunk:
        for msg in chunk["messages"]:
            print(msg.content, end="", flush=True)
    elif "node" in chunk:
        print(f"\n[正在执行: {chunk['node']}]")

# Token 级别的流式
async for event in agent.astream_events(input_data, config):
    if event["event"] == "on_chat_model_stream":
        print(event["data"]["chunk"].content, end="", flush=True)
```

**推荐资源**：
- 搜索官方文档：streaming, astream, astream_events

---

## 📚 阶段六：工具集成与外部系统（第 11-12 周）

### 🎓 学习目标
**核心概念**：
- **Tool Definition**：定义各种类型的工具
- **API 集成**：调用外部 API
- **数据库操作**：读写数据库
- **文件系统操作**：处理文件
- **错误重试**：实现指数退避重试

**实践项目 6.1：多功能研究 Agent**
```
任务：集成多种工具进行研究
工具集成：
- Web 搜索（Tavily/SerpAPI）
- 网页抓取和解析
- 文档生成（PDF/Word）
- 数据库存储（SQLite/PostgreSQL）
- 电子邮件发送
```

**实践项目 6.2：代码分析 Agent**
```
任务：分析代码库并生成报告
工具：
- 文件读取工具
- Git 操作工具
- 代码解析工具（AST）
- 静态分析工具
- 报告生成工具
```

**关键代码模式**：
```python
import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

@tool
async def web_search(query: str) -> str:
    """搜索网络并返回结果"""
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "https://api.tavily.com/search",
            params={"q": query, "api_key": os.getenv("TAVILY_API_KEY")}
        )
        return response.json()

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10)
)
def call_external_api(endpoint: str, data: dict):
    """带重试的 API 调用"""
    response = requests.post(endpoint, json=data)
    response.raise_for_status()
    return response.json()
```

**推荐资源**：
- LangChain 工具文档
- 搜索：tool integration, web search, database tools

---

## 📚 阶段七：子图与多 Agent 系统（第 13-15 周）

### 🎓 学习目标
**核心概念**：
- **Subgraphs**：将图作为节点嵌入
- **Multi-Agent 架构**：多个专门 Agent 协作
- **Orchestrator-Worker 模式**：编排者-工作者模式
- **Send API**：动态创建并发任务
- **Agent 通信**：Agent 之间的消息传递

**实践项目 7.1：软件开发团队 Agent**
```
任务：模拟软件开发团队协作
Agent 角色：
- Product Manager Agent：需求分析和任务分配
- Developer Agent：编写代码
- QA Agent：测试和质量保证
- DevOps Agent：部署和监控

工作流：
1. PM 分析需求并创建任务
2. Developer 并行开发各个模块
3. QA 测试每个模块
4. DevOps 部署通过测试的模块
```

**实践项目 7.2：内容创作工作流**
```
任务：协同创作内容
Agent 组成：
- Research Agent：收集资料（子图）
  - Web 搜索节点
  - 内容抓取节点
  - 信息提取节点
- Writing Agent：撰写内容（子图）
  - 大纲生成节点
  - 内容创作节点
  - 润色节点
- Review Agent：审核和优化（子图）
  - 事实检查节点
  - SEO 优化节点
  - 格式化节点
```

**关键代码模式**：
```python
from langgraph.graph import StateGraph, START, END
from langgraph.types import Send

# 创建子图
def create_worker_graph():
    worker = StateGraph(WorkerState)
    worker.add_node("process", process_task)
    worker.add_edge(START, "process")
    worker.add_edge("process", END)
    return worker.compile()

# 在父图中使用子图
parent = StateGraph(ParentState)
parent.add_node("worker", create_worker_graph())

# 使用 Send API 动态创建并发任务
def fan_out(state):
    """为每个任务创建一个 worker"""
    return [
        Send("worker", {"task": task})
        for task in state["tasks"]
    ]

parent.add_conditional_edges(START, fan_out)
```

**推荐资源**：
- 搜索官方文档：subgraphs, multi-agent, Send API, orchestrator-worker

---

## 📚 阶段八：高级模式与优化（第 16-18 周）

### 🎓 学习目标
**核心概念**：
- **Map-Reduce 模式**：并行处理后汇总
- **Planning & Execution**：先规划再执行
- **Reflection & Self-Critique**：自我反思和改进
- **RAG Agents**：检索增强生成
- **并发控制**：处理 double-texting
- **性能优化**：缓存、批处理、异步

**实践项目 8.1：智能研究助手**
```
任务：深度研究并生成报告
架构：Planning-Execution-Reflection
1. Planning：生成研究计划
2. Execution：执行研究任务（Map-Reduce）
   - 并行搜索多个主题
   - 提取关键信息
   - 汇总结果
3. Reflection：评估结果质量
4. Iteration：如果不满意，重新规划

特性：
- 支持复杂的多步骤任务
- 自动质量评估和改进
- 并行处理提高效率
```

**实践项目 8.2：RAG 问答系统**
```
任务：基于文档库的问答
组件：
- Document Ingestion：文档导入和向量化
- Query Analysis：查询理解和改写
- Retrieval：相关文档检索
- Re-ranking：重排序
- Generation：生成答案
- Citation：添加引用

高级功能：
- 混合检索（向量 + 关键词）
- 查询重写和扩展
- 上下文压缩
- 答案验证
```

**关键代码模式**：
```python
# Map-Reduce 模式
from langgraph.types import Send

def map_node(state):
    """分发任务给多个 worker"""
    return [
        Send("process_chunk", {"chunk": chunk})
        for chunk in state["chunks"]
    ]

def reduce_node(state):
    """汇总所有 worker 的结果"""
    return {
        "final_result": synthesize(state["worker_results"])
    }

# Planning-Execution 模式
def planning_node(state):
    """生成执行计划"""
    plan = llm.invoke("Create a plan to: " + state["goal"])
    return {"plan": parse_plan(plan)}

def execution_node(state):
    """执行计划步骤"""
    results = []
    for step in state["plan"]:
        result = execute_step(step)
        results.append(result)
    return {"results": results}

def reflection_node(state):
    """评估结果质量"""
    evaluation = llm.invoke(
        "Evaluate the quality of these results: " + str(state["results"])
    )
    if evaluation["quality"] < 0.7:
        return {"should_retry": True}
    return {"should_retry": False}
```

**推荐资源**：
- 搜索：map-reduce, planning, reflection, RAG
- LangChain RAG 教程

---

## 📚 阶段九：部署与监控（第 19-20 周）

### 🎓 学习目标
**核心概念**：
- **LangSmith 集成**：可观察性和调试
- **LangGraph CLI**：本地开发和部署
- **Agent Server**：REST API 服务
- **Docker 部署**：容器化部署
- **监控和日志**：生产环境监控
- **A/B 测试**：不同版本对比

**实践项目 9.1：生产级 Agent 部署**
```
任务：将 Agent 部署到生产环境
步骤：
1. 使用 LangGraph CLI 本地测试
2. 配置 langgraph.json
3. 使用 Docker 容器化
4. 部署到 LangSmith Cloud（或自托管）
5. 配置监控和告警
6. 实现日志收集
```

**实践项目 9.2：Agent 评估系统**
```
任务：评估 Agent 性能
指标：
- 响应时间
- Token 使用量
- 任务成功率
- 用户满意度

功能：
- 自动化测试套件
- 性能基准测试
- 回归测试
- A/B 测试框架
```

**关键配置**：
```json
// langgraph.json
{
  "dependencies": [
    "langchain",
    "langchain-anthropic",
    "langgraph"
  ],
  "graphs": {
    "agent": "./agent.py:graph"
  },
  "env": {
    "ANTHROPIC_API_KEY": ""
  }
}
```

```bash
# 本地开发
langgraph dev

# 构建和部署
langgraph up --port 8000
```

**推荐资源**：
- LangSmith 文档
- LangGraph CLI 文档
- 搜索：deployment, observability, monitoring

---

## 📚 阶段十：综合项目（第 21-24 周）

### 🎓 最终项目选择

选择一个复杂项目进行实战：

**选项 1：智能客服系统**
```
功能：
- 多渠道接入（Web、邮件、聊天）
- 意图识别和路由
- 知识库问答（RAG）
- 工单创建和跟踪
- 人工接管机制
- 多语言支持
- 情感分析
- 性能监控
```

**选项 2：代码审查助手**
```
功能：
- GitHub 集成
- PR 自动审查
- 代码质量分析
- 安全漏洞检测
- 最佳实践建议
- 自动生成测试
- 文档生成
- 性能优化建议
```

**选项 3：内容创作平台**
```
功能：
- 主题研究和规划
- 多格式内容生成（博客、社交媒体、视频脚本）
- SEO 优化
- 事实检查
- 多版本生成和 A/B 测试
- 内容日历管理
- 性能分析
```

**选项 4：数据分析 Agent**
```
功能：
- 自然语言查询
- 自动数据清洗
- 探索性数据分析
- 可视化生成
- 洞察提取
- 报告生成
- 异常检测
- 预测分析
```

---

## 📖 推荐学习资源

### 官方文档
- [LangGraph 官方文档](https://docs.langchain.com/oss/python/langgraph/overview)
- [LangChain 文档](https://python.langchain.com/docs/get_started/introduction)
- [LangSmith 文档](https://docs.smith.langchain.com/)

### 视频教程
- LangChain YouTube 频道
- LangGraph 系列教程

### 社区资源
- LangChain Discord 社区
- GitHub 示例仓库
- LangGraph Cookbook

### 相关书籍
- 《Building LLM Applications》
- 《Prompt Engineering Guide》

---

## 🎯 每周学习建议

### 时间分配
- **理论学习**：30%（阅读文档、观看视频）
- **实践编码**：50%（动手实现项目）
- **代码审查**：10%（阅读优秀开源项目）
- **总结反思**：10%（写学习笔记、博客）

### 学习方法
1. **边学边练**：不要只看文档，立即实践
2. **从简到繁**：先实现简单版本，再逐步增加复杂度
3. **代码审查**：阅读 LangGraph 官方示例代码
4. **提问求助**：遇到问题在社区提问
5. **记录总结**：写技术博客或学习笔记
6. **定期复习**：回顾之前的项目，看能否改进

### 每日安排（建议）
- 每天 2-3 小时学习时间
- 周一至周五：理论 + 小练习
- 周末：完整项目实践

---

## ✅ 学习检查清单

每个阶段完成后，检查是否掌握以下内容：

### 基础阶段
- [ ] 能独立创建 StateGraph
- [ ] 理解节点、边、状态的概念
- [ ] 能实现基本的工具调用
- [ ] 能处理常见错误

### 中级阶段
- [ ] 能设计复杂的状态结构
- [ ] 能实现条件路由
- [ ] 能添加持久化功能
- [ ] 能实现 human-in-the-loop
- [ ] 能实现流式输出

### 高级阶段
- [ ] 能集成多种外部工具
- [ ] 能构建多 Agent 系统
- [ ] 能实现高级架构模式
- [ ] 能优化性能和成本
- [ ] 能部署到生产环境

---

## 🚀 下一步行动

1. **立即开始**：从阶段一的实践项目 1.1 开始
2. **设置环境**：确保开发环境配置正确
3. **创建笔记**：建立学习笔记系统
4. **加入社区**：参与 LangChain Discord
5. **设定目标**：选择一个最终项目作为长期目标

---

## 📝 学习笔记模板

为每个项目创建以下文档：

```markdown
# 项目名称

## 目标
描述项目要实现的功能

## 架构设计
- 状态结构
- 节点列表
- 边的定义
- 流程图

## 实现细节
- 关键代码片段
- 遇到的问题
- 解决方案

## 测试结果
- 测试用例
- 性能数据
- 改进方向

## 学到的知识
- 新概念
- 最佳实践
- 注意事项
```

---

**预计总学习时间**：6 个月（每周 10-15 小时）
**适合人群**：有 Python 基础，了解 LLM 基本概念
**难度等级**：中级到高级

祝您学习顺利！记住：实践是最好的老师，不要怕犯错，从错误中学习。

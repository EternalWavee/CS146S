# Week 3: The AI IDE

## 学习资源摘要

### 1. Specs Are the New Source Code

Sean Grove 在 Y Combinator 演讲中提出：
- 当前的 "vibe coding" 方式是错误的——和 AI 聊两小时后丢弃所有 prompt，只保留最终代码
- 就像 Java 开发者只提交编译后的 JAR 而丢弃源码
- **未来：specs 将成为真正的代码**——两年后你打开 Python 文件的频率可能像今天打开汇编文件一样低
- Specs 应该包含：目标、约束、期望行为，成为开发过程的真实来源

### 2. How Long Contexts Fail

LLM 的上下文窗口是有限的资源，需要优化：
- 上下文窗口质量决定输出质量
- 应优化的维度：Correctness（正确性）> Completeness（完整性）> Size（大小）> Trajectory（轨迹）
- 最坏情况：1. 错误信息 2. 缺失信息 3. 太多噪声
- Geoffrey Huntley："你只有大约 170k 上下文窗口可用，越少用越好"

### 3. Devin: Coding Agents 101

AI 编码 agent 的核心能力：
- 自动化代码生成和修改
- 多步骤任务执行
- 代码调试和修复
- 在大型代码库中导航

### 4. Getting AI to Work In Complex Codebases (ACE)

**核心观点**：今天的模型已经能做很多事，关键是 context engineering

**Stanford 研究发现**：
1. AI 工具产生的"额外代码"很多只是重新处理上周产生的劣质代码
2. AI 在新项目或小改动上表现好，但在大型已有代码库中可能降低开发者效率

**Frequent Intentional Compaction（频繁意图压缩）**

不要像聊天机器人一样使用 coding agent。正确的做法是：
1. **Intentional Compaction**：当 context 快满时，暂停并整理到 progress.md
2. **SubAgents 用于 context 控制**：用 fresh context 做搜索/总结，不污染主 context
3. **Research → Plan → Implement 工作流**

**Agent context 消耗来源**：
- 文件搜索
- 理解代码流程
- 应用编辑
- Test/build logs
- 巨大的 JSON blobs

**好的 compaction 输出应包含**：
- 目标
- 当前方法
- 已完成步骤
- 当前失败点

### 5. Writing Effective Tools for Agents

来自 Anthropic 的最佳实践（详见原文）：
- 工具设计要简洁明确
- 参数要类型清晰
- 错误处理要健壮
- 工具应该做一件事并做好

---

## Week 3 作业：构建 MCP Server

### 任务要求
设计实现一个 MCP Server，包装真实外部 API

### MCP 核心能力
- **Tools**：工具调用
- **Resources**：资源访问
- **Prompts**：提示模板

### 部署模式
1. **本地 (STDIO)**：Claude Desktop 集成
2. **远程 (HTTP)**：可被 agent 调用（额外加分）

### 可选加分项
- API Key 认证
- OAuth2 Bearer Token

### 参考
- MCP Quickstart: modelcontextprotocol.io/quickstart/server
- MCP Authorization: modelcontextprotocol.io/specification/2025-06-18/basic/authorization
- Remote MCP on Cloudflare: developers.cloudflare.com/agents/guides/remote-mcp-server/

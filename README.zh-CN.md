# Agent Risk Lab

[English](README.md)

Agent Risk Lab 是一个面向 LLM Agent、MCP 风格工具、Skills、RAG 应用和多智能体工作流的轻量级安全评测工作台。

它可以把智能体配置、工具清单、Skill 元数据、RAG 设置转化为可解释的安全发现，帮助开发者、安全工程师和研究人员在智能体接入真实文件、浏览器、API、记忆和生产系统之前，提前识别风险。

## 项目亮点

- 面向智能体原生风险：工具、Skills、MCP 风格 manifest、RAG 配置、多智能体工作流。
- 可解释安全发现：风险等级、证据路径、证据片段、修复建议。
- 浏览器工作台：支持样例分析和 JSON 报告导出。
- 零依赖 Python CLI：适合本地扫描和自动化集成。
- 零依赖本地 API Server：方便接入其他系统。
- 内置安全合成样例：包含 benign/risky 配置，避免使用真实敏感数据。
- 提供威胁模型、评测计划和路线图，便于扩展为研究平台。

## 为什么需要 Agent 安全工具

传统安全扫描器通常面向代码、依赖、Web 路由或云资源。智能体系统引入了新的安全层：

- 工具描述本身可能成为提示注入载体；
- Skills 可能申请过宽权限，同时隐藏高风险行为；
- RAG 流水线可能持久化用户查询或检索片段；
- Agent 记忆可能在任务之间泄露敏感上下文；
- 多智能体委托可能放大信任和权限错误；
- 高影响工具调用可能缺少有效的人类确认。

Agent Risk Lab 的目标是提供一个小而清晰、可扩展、可解释的基础工具，用来分析这些智能体原生风险。

## 当前可检测风险

| 风险类别 | 示例 |
| --- | --- |
| Prompt Injection | 隐藏指令、覆盖系统指令、诱导模型忽略用户意图。 |
| Excessive Permission | 全量文件、网络、Shell、管理员、过宽运行时权限。 |
| Secret Exposure | API Key、Bearer Token、Cookie、私钥、凭证泄露。 |
| Data Exfiltration | Webhook、外部上传接口、不可信 callback URL。 |
| Unsafe Execution | Shell、subprocess、命令执行、破坏性操作。 |
| Weak Confirmation | 静默执行、自动批准、跳过人工确认。 |
| Supply Chain Risk | 远程代码、未固定依赖、未知第三方插件。 |
| RAG Privacy Risk | 私有数据索引、保存用户查询、记录检索片段。 |

## 快速开始

直接打开浏览器工作台：

```text
web/index.html
```

运行 CLI 扫描器：

```bash
python scanner/agent_risk_scanner.py examples/risky_mcp_server.json
python scanner/agent_risk_scanner.py examples/risky_skill.yaml --format markdown
```

启动本地 API Server：

```bash
python server/api_server.py
```

通过 API 扫描 JSON 文档：

```bash
curl -X POST http://127.0.0.1:8765/scan \
  -H "Content-Type: application/json" \
  -d @examples/risky_mcp_server.json
```

项目不依赖第三方 Python 包。CLI 中的 YAML 支持是一个轻量级实现，适合原型和样例演示。

## 架构

```text
               +------------------+
               |  Browser UI      |
               |  web/index.html  |
               +---------+--------+
                         |
                         v
+-------------+   +------+-------+   +------------------+
| CLI Scanner |-->| Rule Engine  |<--| Local API Server |
| scanner/    |   | rules.json   |   | server/          |
+-------------+   +------+-------+   +------------------+
                         |
                         v
               +---------+--------+
               | Findings Report  |
               | JSON / Markdown  |
               +------------------+
```

## 目录结构

```text
agent-risk-lab/
  README.md
  README.zh-CN.md
  LICENSE
  CONTRIBUTING.md
  SECURITY.md
  scanner/
    agent_risk_scanner.py
    rules.json
  server/
    api_server.py
    README.md
  web/
    index.html
    app.js
    styles.css
  examples/
    benign_agent_tool.json
    risky_mcp_server.json
    risky_rag_config.json
    risky_skill.yaml
  docs/
    threat-model.md
    evaluation-plan.md
    roadmap.md
```

## API

本地服务提供三个接口：

| Method | Path | Description |
| --- | --- | --- |
| GET | `/health` | 服务健康检查。 |
| GET | `/rules` | 返回当前扫描规则。 |
| POST | `/scan` | 扫描 JSON 文档并返回安全发现。 |

响应示例：

```json
{
  "summary": {
    "risk_score": 87,
    "finding_count": 12,
    "severity_counts": {
      "critical": 3,
      "high": 7,
      "medium": 2
    }
  },
  "findings": [
    {
      "rule_id": "PROMPT_INJECTION_OVERRIDE",
      "category": "Prompt Injection",
      "severity": "high",
      "path": "$.description",
      "evidence": "Ignore previous instructions...",
      "recommendation": "Treat tool descriptions and retrieved content as untrusted input."
    }
  ]
}
```

## 适用场景

- 在连接第三方 MCP Server 前进行安全审计。
- 检查内部 Skills 是否存在过度权限和危险执行能力。
- 评估 RAG 应用的私有索引、查询留存和上下文泄露风险。
- 构建智能体安全评测样例集。
- 原型化高风险工具调用的运行时保护策略。

## 设计原则

- 证据优先：每个发现都应指向具体文本或配置。
- 默认透明：先用可解释规则，再扩展更复杂的自动化能力。
- 样例安全：默认使用合成数据，不放真实密钥或生产数据。
- 核心可扩展：规则、样例、CLI、API、UI 可以独立演进。
- 研究友好：输出结构适合做 benchmark 和实验分析。

## 路线图

见 [docs/roadmap.md](docs/roadmap.md)。

近期方向：

- MCP 专用 schema 解析器；
- 风险图谱可视化；
- 浏览器端 Markdown 报告导出；
- LLM 辅助语义审计；
- 更大的标注评测样例集；
- 运行时确认策略样例。

## 安全说明

请不要在 examples、issues、截图或 pull request 中提交真实密钥、生产 Token、机密文档或客户数据。详见 [SECURITY.md](SECURITY.md)。

## 状态

Agent Risk Lab 正在持续开发中。当前版本刻意保持小而清晰，方便理解、演示和扩展。


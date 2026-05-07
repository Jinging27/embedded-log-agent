
# Embedded Log Analysis Agent

一个用于分析嵌入式 DSP / I2S / DMA / ADC 调试日志的 AI Agent 示例。

## 功能

- 自动识别 DMA Timeout
- 自动识别 I2S 初始化失败
- 自动识别 ADC 错误
- 自动识别空指针风险
- 输出修复建议

---

# 安装

```bash
pip install fastapi uvicorn pydantic
```

---

# 启动

```bash
uvicorn main:app --reload
```

---

# 接口测试

POST:

```bash
curl -X POST http://127.0.0.1:8000/analyze \
-H "Content-Type: application/json" \
-d "{\"log\":\"[DSP] i2s init failed dma timeout\"}"
```

---

# 示例返回

```json
{
  "summary": [
    {
      "issue": "DMA Timeout",
      "reason": "DMA 传输异常",
      "suggestion": [
        "检查 dma_channel_enable 是否执行"
      ]
    }
  ]
}
```

---

# 可扩展方向

- 接入 OpenAI / Claude API
- 自动关联源码
- 自动生成 Markdown 报告
- Web UI
- GitHub CI 自动日志分析
- 多 Agent 协同分析



import re
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Embedded Log Analysis Agent")

class LogRequest(BaseModel):
    log: str

RULES = [
    {
        "name": "DMA Timeout",
        "pattern": r"dma timeout|dma fail|dma error",
        "reason": "DMA 传输异常，可能是 DMA 未初始化、缓冲区错误或时钟异常。",
        "suggestion": [
            "检查 dma_channel_enable 是否执行",
            "检查 DMA buffer 是否越界",
            "确认音频时钟是否开启",
            "检查中断优先级配置"
        ]
    },
    {
        "name": "I2S Init Failed",
        "pattern": r"i2s.*failed|i2s init fail",
        "reason": "I2S 初始化失败。",
        "suggestion": [
            "检查 I2S 时钟",
            "确认 GPIO 复用配置",
            "检查采样率参数",
            "确认 DMA 与 I2S 配套初始化"
        ]
    },
    {
        "name": "ADC Error",
        "pattern": r"adc.*failed|adc error",
        "reason": "ADC 初始化或采样异常。",
        "suggestion": [
            "检查 ADC 通道",
            "确认电源与参考电压",
            "检查采样频率配置"
        ]
    },
    {
        "name": "Null Pointer Risk",
        "pattern": r"null|nullptr",
        "reason": "日志中存在空指针风险。",
        "suggestion": [
            "检查 malloc 返回值",
            "增加空指针判断",
            "检查资源释放时序"
        ]
    }
]

def analyze_log(log_text: str):
    results = []

    for rule in RULES:
        if re.search(rule["pattern"], log_text, re.IGNORECASE):
            results.append({
                "issue": rule["name"],
                "reason": rule["reason"],
                "suggestion": rule["suggestion"]
            })

    if not results:
        results.append({
            "issue": "Unknown",
            "reason": "未匹配到已知问题。",
            "suggestion": [
                "增加日志级别",
                "检查任务调度",
                "确认外设初始化顺序"
            ]
        })

    return results

@app.post("/analyze")
def analyze(req: LogRequest):
    return {
        "summary": analyze_log(req.log)
    }

@app.get("/")
def home():
    return {
        "message": "Embedded Log Analysis Agent Running"
    }

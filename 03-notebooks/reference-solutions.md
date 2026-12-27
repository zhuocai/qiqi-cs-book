# Notebooks 参考解答与验证要点

先在 Notebook 中独立完成，再对照本文件。解答以“能运行 + 能解释 + 知道局限”为标准；示例规则不是生产模型，也不能用示例输出证明真实准确率。

## Notebook 01：JSON

### 练习 1-1：读取字段

```python
print("产品名称:", user_feedback["product"])
print("反馈内容:", user_feedback["content"])
print("第二个标签:", user_feedback["tags"][1])
```

边界检查：如果字段可能缺失，产品契约必须说明是报错、返回 `null`，还是用 `.get()` 提供默认值；不要在不了解业务含义时统一吞掉错误。

### 练习 1-2：解析响应

```python
ai_answer = api_response["output"]["content"]
total_tokens = api_response["usage"]["total_tokens"]
model_name = api_response["model"]

print("AI 回答:", ai_answer)
print("总 tokens:", total_tokens)
print("模型:", model_name)
```

这里的 `api_response` 是教学用模拟数据。真实响应字段会随 API/供应商变化，必须以对应版本的官方文档和实际响应为准。

### 练习 1-3：规则分类

```python
def classify_feedback(content):
    tech_keywords = ["App", "连接", "断"]
    quality_keywords = ["坏", "售后", "退"]

    if any(keyword in content for keyword in tech_keywords):
        return "技术问题"
    if any(keyword in content for keyword in quality_keywords):
        return "质量问题"
    return "使用体验"
```

这段规则有顺序效应：一句话同时含“App 断连”和“售后不处理”时只返回技术问题。生产设计可使用多标签、优先级或人工复核，并用标注集衡量而不是凭几个例子判断。

### 练习 1-4：菜谱输出结构

Notebook 的参考单元格给出 3 个推荐项。检查：

- 最外层是对象，`recommendations` 是数组；
- 每项字段名和类型一致；
- 时间是数字、单位写在字段名中；
- 难度使用固定枚举；
- `generated_at` 是带时区的时间；
- 个性化理由若来自用户历史，必须有授权和可解释来源。

若把该示例升级为严格 JSON Schema，还需声明 `required`、枚举、数值范围、数组长度和 `additionalProperties: false`。

## Notebook 02：Python

### 练习 2-1：高分评论正向词

```python
high_rating_reviews = [review for review in reviews if review["stars"] >= 4]
word_counts = Counter()

for review in high_rating_reviews:
    for word in positive_words:
        if word in review["content"]:
            word_counts[word] += 1

print("高分评论正向词 TOP 3：")
for word, count in word_counts.most_common(3):
    print(f"  {word}: {count} 条评论")
```

这里按“出现于多少条评论”计数，同一词在单条评论出现多次仍只加 1。若要统计总词频，需要另写口径。字符包含规则会把“好”匹配到“好用”，是否合理取决于标签定义。

### 练习 2-2：风险预警

```python
def generate_alert(data):
    total = data["total_conversations"]
    if total <= 0:
        return "[注意] 数据异常：总对话数必须大于 0"

    scores = data.get("satisfaction_scores", [])
    if not scores:
        return "[注意] 数据不完整：缺少满意度样本"

    ai_rate = data["ai_resolved"] / total * 100
    avg_sat = sum(scores) / len(scores)
    alerts = []

    if ai_rate < 70:
        alerts.append("[紧急] P1 预警：AI 自动处理率严重下滑，请立即排查")
    if data["avg_response_time_sec"] > 45:
        alerts.append("[注意] P2 预警：响应时间超标，可能影响用户体验")
    if avg_sat < 3.5:
        alerts.append("[注意] P2 预警：满意度偏低，建议今日重点分析失败案例")

    return "\n".join(alerts) if alerts else "[通过] 今日指标均在正常范围内"
```

阈值是题目给定的练习规则，不应直接复制到生产。生产阈值需要指标定义、历史基线、样本量、告警去重、责任人和处置 SLA。

### 脚本 3：评估记录汇总检查

运行示例后，应能解释 `records_received` 与 `valid_denominator` 为什么不同、失败记录为什么必须有错误类型，以及为什么 4 条教学数据的通过数不能证明发布质量。生产版本还应验证 ID 唯一性、量表/标注版本、评分人资格与重叠标注，并按关键分群和不确定性报告。

## Notebook 03：API

### 练习 3-1：请求结构

概念设计可写成：

```python
my_api_call = {
    "model": "${OPENAI_MODEL}",
    "input": [
        {
            "role": "system",
            "content": "你是产品数据分析师。只根据原文分类；信息不足时不要猜测。"
        },
        {
            "role": "user",
            "content": "App 在烹饪中途断连，设备也停止了。"
        }
    ],
    "text_format": "FeedbackClassification"
}
```

可执行的官方 Python SDK 示例已在 Notebook Part 3 中使用 Pydantic 模型和 `client.responses.parse(...)`。模型由 `OPENAI_MODEL` 注入；运行前核对：

- <https://developers.openai.com/api/docs/guides/structured-outputs>
- <https://developers.openai.com/api/docs/models>

### 练习 3-2：成本比较

```python
candidates = [
    # 用运行当天从官方价格页核验的数据替换下面占位符
    {"name": "候选 A", "input": 0.0, "output": 0.0, "verified_on": "YYYY-MM-DD"},
    {"name": "候选 B", "input": 0.0, "output": 0.0, "verified_on": "YYYY-MM-DD"},
    {"name": "候选 C", "input": 0.0, "output": 0.0, "verified_on": "YYYY-MM-DD"},
]

for candidate in candidates:
    print(f"\n{candidate['name']}（核验：{candidate['verified_on']}）")
    estimate_monthly_cost(
        daily_requests=2000,
        avg_input_tokens=300,
        avg_output_tokens=200,
        input_usd_per_million=candidate["input"],
        output_usd_per_million=candidate["output"],
    )
```

不能只比较 token 单价。至少补：缓存/批处理/工具调用计费、重试和失败请求、峰值限流、P95 延迟、结构化输出通过率、任务质量、安全、数据保留/地区、工程迁移和人工复核成本。

### 重试代码评审

Notebook 的模拟重试用于理解指数退避。真实系统还必须：

- 只重试明确的暂时性错误；认证、请求格式和安全拒绝通常不应原样重试；
- 设置总超时、最大尝试和随机抖动；
- 对会产生副作用的请求使用幂等键；
- 记录错误类型、尝试次数和最终降级；
- 降级回复不能提供未经验证的安全指导。

## 三本 Notebook 结业检查

运行学习版后，能够完成以下口头解释才算通过：

1. JSON 中“缺字段”“`null`”“空数组”分别意味着什么？
2. 关键词规则为什么不是情感模型？怎样建立验证集？
3. API 的 400、401、429、500 对产品交互分别意味着什么？
4. 为什么结构化输出通过不代表业务内容正确？
5. 哪些请求能重试，哪些不能？为什么？
6. 模型价格变化时，如何更新估算而不改业务逻辑？

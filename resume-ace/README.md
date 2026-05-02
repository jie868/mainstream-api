# 简历优化+面试话术

春招求职必备神器，HR视角专业优化。

## 功能特性

- 📄 简历优化：STAR法则改写、量化成果、关键词匹配
- 🎤 面试话术：结构化回答、避坑提醒、追问预判
- 👔 HR视角：10年+招聘经验，懂企业要什么
- 🎯 ATS优化：精准匹配招聘系统关键词

## 快速开始

```bash
pip install -r requirements.txt
export DEEPSEEK_API_KEY="your-key"
python app.py
```

## API调用

### 简历优化
```bash
curl -X POST http://localhost:5000/api/resume/optimize \
  -H "Content-Type: application/json" \
  -d '{
    "resume": "负责用户增长工作",
    "position": "用户增长经理"
  }'
```

### 面试话术
```bash
curl -X POST http://localhost:5000/api/interview/script \
  -H "Content-Type: application/json" \
  -d '{
    "position": "产品经理",
    "question": "介绍一下你最有成就感的项目"
  }'
```

## 定价

- 价格：0.10元/次
- 首充：5次免费

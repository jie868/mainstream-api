# 周报/工作汇报生成器

打工人的每周刚需，3秒生成领导爱看的汇报。

## 功能特性

- 📅 支持多种汇报：周报、月报、述职、项目汇报
- 📊 量化思维：把模糊描述变具体数字
- 🎯 成果前置：领导最关心的先说
- 💼 向上管理：站在领导视角写汇报

## 快速开始

```bash
pip install -r requirements.txt
export DEEPSEEK_API_KEY="your-key"
python app.py
```

## API调用

```bash
curl -X POST http://localhost:5000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "work_content": "完成了用户调研、跟进了产品迭代、处理了客户反馈",
    "report_type": "weekly"
  }'
```

## 定价

- 价格：0.02元/次
- 首充：5次免费

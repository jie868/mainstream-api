# 社媒文案生成器

小红书、抖音、微博、朋友圈爆款文案一键生成。

## 功能特性

- ✨ 支持4大平台：小红书、抖音、微博、朋友圈
- 🎨 4种风格：种草、干货、情感、搞笑
- 🚀 去AI味：口语化、有情绪、拿过来直接发
- 📱 移动端优先：暗色渐变UI，粉橙色调

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# 设置环境变量
export DEEPSEEK_API_KEY="your-api-key"

# 运行
python app.py
```

## API调用

```bash
curl -X POST http://localhost:5000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "分享一款好用的咖啡机",
    "platform": "小红书",
    "style": "种草",
    "word_count": 500
  }'
```

## 定价

- 价格：0.05元/次
- 首充：5次免费

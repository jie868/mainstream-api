# 电商商品文案生成器

淘宝、拼多多、京东爆款文案一键生成。

## 功能特性

- 🛒 支持全平台：淘宝/天猫、拼多多、京东、抖音小店
- 📦 完整文案包：标题+五点描述+详情页+追评引导
- 🎯 电商SEO：关键词堆叠，提升搜索排名
- 💰 超低价格：每次仅需0.03元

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
    "product_name": "韩版宽松显瘦连衣裙",
    "category": "服装",
    "selling_points": "面料柔软、显瘦遮肉、做工精细",
    "price_range": "100-300",
    "target_audience": "18-25岁学生党"
  }'
```

## 定价

- 价格：0.03元/次
- 首充：5次免费

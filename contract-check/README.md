# 合同风险审查

租房、劳动合同、购房等合同风险一键识别。

## 功能特性

- ⚖️ 支持多类型：租房、劳动合同、购房、服务、贷款合同
- 🔍 风险分级：🟢低/🟡中/🔴高风险一目了然
- 📜 法律依据：引用具体法条，准确无误
- 💡 修改建议：具体可操作的修改方案
- ⚠️ 维权提示：维权渠道和时效提醒

## 快速开始

```bash
pip install -r requirements.txt
export DEEPSEEK_API_KEY="your-key"
python app.py
```

## API调用

```bash
curl -X POST http://localhost:5000/api/check \
  -H "Content-Type: application/json" \
  -d '{
    "contract_text": "租金3000元每月，押一付三...",
    "contract_type": "租房合同"
  }'
```

## 定价

- 价格：0.10元/次
- 首充：3次免费

## 免责声明

本工具仅供参考，不构成法律意见。重大合同建议咨询专业律师。

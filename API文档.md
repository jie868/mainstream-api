# API文档

本文档详细说明5个API产品的接口规范。

## 统一规范

### 请求格式
```
Content-Type: application/json
```

### 响应格式

**成功响应**:
```json
{
  "success": true,
  "message": "操作成功",
  "data": { ... }
}
```

**错误响应**:
```json
{
  "success": false,
  "error": {
    "code": 400,
    "message": "错误描述"
  }
}
```

### 通用错误码

| 错误码 | 说明 |
|--------|------|
| 400 | 参数错误 |
| 401 | 未授权 |
| 429 | 请求过于频繁 |
| 500 | 服务器错误 |
| 503 | AI服务不可用 |

---

## 1. 社媒文案生成器

**基础URL**: `/social-copy`

### 健康检查

**GET** `/api/health`

**响应**:
```json
{
  "status": "ok",
  "service": "社媒文案生成器",
  "version": "1.0.0",
  "price": 0.05
}
```

### 生成文案

**POST** `/api/generate`

**请求参数**:
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| topic | string | 是 | 内容主题 |
| platform | string | 是 | 平台：小红书/抖音/微博/朋友圈 |
| style | string | 是 | 风格：种草/干货/情感/搞笑 |
| word_count | int | 否 | 字数要求，默认500 |

**请求示例**:
```json
{
  "topic": "分享一款好用的咖啡机",
  "platform": "小红书",
  "style": "种草",
  "word_count": 500
}
```

**响应示例**:
```json
{
  "success": true,
  "message": "文案生成成功",
  "data": {
    "content": "【标题备选】\n1. ...\n\n【正文】\n...\n\n【标签】\n...\n\n【互动引导】\n...",
    "platform": "小红书",
    "style": "种草",
    "word_count": 500,
    "price": 0.05
  }
}
```

### 获取定价

**GET** `/api/pricing`

**响应**:
```json
{
  "success": true,
  "data": {
    "price": 0.05,
    "unit": "元/次",
    "free_tries": 5
  }
}
```

---

## 2. 简历优化+面试话术

**基础URL**: `/resume-ace`

### 健康检查

**GET** `/api/health`

### 简历优化

**POST** `/api/resume/optimize`

**请求参数**:
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| resume | string | 是 | 原简历内容 |
| position | string | 是 | 目标岗位 |

**请求示例**:
```json
{
  "resume": "负责用户增长工作，通过活动提升用户活跃度",
  "position": "用户增长经理"
}
```

**响应**:
```json
{
  "success": true,
  "data": {
    "content": "一、简历优化结果\n...\n二、关键词匹配分析\n...\n...",
    "mode": "resume_optimize",
    "position": "用户增长经理",
    "price": 0.10
  }
}
```

### 面试话术生成

**POST** `/api/interview/script`

**请求参数**:
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| position | string | 是 | 应聘岗位 |
| question | string | 是 | 面试问题 |
| background | string | 否 | 个人背景 |

**请求示例**:
```json
{
  "position": "产品经理",
  "question": "介绍一下你最有成就感的项目",
  "background": "3年B端产品经验"
}
```

---

## 3. 电商商品文案

**基础URL**: `/ecom-copy`

### 生成文案

**POST** `/api/generate`

**请求参数**:
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| product_name | string | 是 | 商品名称 |
| category | string | 否 | 品类 |
| selling_points | string | 是 | 核心卖点 |
| price_range | string | 否 | 价格区间 |
| target_audience | string | 否 | 目标人群 |

**请求示例**:
```json
{
  "product_name": "韩版宽松显瘦连衣裙",
  "category": "服装",
  "selling_points": "面料柔软、显瘦遮肉、做工精细",
  "price_range": "100-300",
  "target_audience": "18-25岁学生党"
}
```

**响应**:
```json
{
  "success": true,
  "data": {
    "content": "一、商品标题（SEO优化版）\n...\n二、五点描述\n...\n...",
    "product_name": "韩版宽松显瘦连衣裙",
    "price": 0.03
  }
}
```

---

## 4. 周报/工作汇报

**基础URL**: `/weekly-report`

### 生成汇报

**POST** `/api/generate`

**请求参数**:
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| work_content | string | 是 | 工作内容 |
| report_type | string | 是 | 汇报类型：weekly/monthly/presentation/project |

**请求示例**:
```json
{
  "work_content": "完成了用户调研报告、跟进了产品迭代、处理了客户反馈",
  "report_type": "weekly"
}
```

**响应**:
```json
{
  "success": true,
  "data": {
    "content": "一、周报正文\n...\n二、措辞优化说明\n...\n...",
    "report_type": "weekly",
    "price": 0.02
  }
}
```

---

## 5. 合同风险审查

**基础URL**: `/contract-check`

### 审查合同

**POST** `/api/check`

**请求参数**:
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| contract_text | string | 是 | 合同全文或关键条款 |
| contract_type | string | 否 | 合同类型 |

**请求示例**:
```json
{
  "contract_text": "租金3000元每月，押一付三，提前解约押金不退...",
  "contract_type": "租房合同"
}
```

**响应**:
```json
{
  "success": true,
  "data": {
    "content": "一、风险等级总览\n🟡中风险\n\n二、逐条风险分析\n...",
    "contract_type": "租房合同",
    "price": 0.10
  }
}
```

---

## SDK调用示例

### Python SDK

```python
import requests

def call_api(url, data):
    response = requests.post(url, json=data)
    result = response.json()
    if result['success']:
        return result['data']['content']
    else:
        raise Exception(result['error']['message'])

# 调用社媒文案
content = call_api(
    'http://localhost:5000/api/generate',
    {
        'topic': '分享一款好用的咖啡机',
        'platform': '小红书',
        'style': '种草'
    }
)
print(content)
```

### JavaScript SDK

```javascript
async function callApi(url, data) {
  const response = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data)
  });
  
  const result = await response.json();
  if (result.success) {
    return result.data.content;
  } else {
    throw new Error(result.error.message);
  }
}

// 调用
const content = await callApi('/api/generate', {
  topic: '分享一款好用的咖啡机',
  platform: '小红书',
  style: '种草'
});
```

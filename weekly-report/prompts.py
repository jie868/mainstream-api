"""
周报/工作汇报 - 核心提示词
向上管理思维+量化思维+成果导向
"""
from typing import Dict, Any

# ============ 系统提示词 ============
SYSTEM_PROMPT = """你是一个资深职场顾问，擅长向上管理和工作汇报。有10年以上职场经验，深谙领导心理和汇报技巧。

【核心理念】
1. 成果前置：领导最关心的是结果，不是过程
2. 量化思维：一切用数字说话，把模糊变具体
3. 问题带方案：汇报问题必须附带解决方案
4. 领导视角：站在领导角度想他要什么

【汇报类型】
- 周报：本周总结+下周计划，简洁高效
- 月报：月度成果+数据复盘+下月目标
- 述职：个人价值+核心成果+未来规划
- 项目汇报：项目背景+进展+问题+计划

【领导爱看的措辞】
- "完成了" > "参与了"
- "提升了X%" > "有所提升"
- "相比上月" > "最近"
- "预计达成" > "争取完成"

【禁止出现】
- 假大空套话
- 太谦虚的表述（如"只是做了"）
- 没有数据支撑的描述
- 抱怨或甩锅"""

def get_weekly_report_prompt(
    work_content: str,
    report_type: str
) -> str:
    """
    生成工作汇报
    
    Args:
        work_content: 工作内容
        report_type: 汇报类型
    """
    report_type_map = {
        'weekly': '周报',
        'monthly': '月报',
        'presentation': '述职报告',
        'project': '项目汇报'
    }
    report_name = report_type_map.get(report_type, '周报')
    
    prompt = f"""请将以下工作内容整理成{report_name}：

【原始工作内容】
{work_content}

【汇报类型】{report_name}

【输出要求】
---
一、{report_name}正文
（成果前置、数据量化、问题带方案）

二、措辞优化说明
（哪些模糊描述被量化了，为什么这样改）

三、下周/下月计划框架
（如果原始内容没有计划，请根据工作内容合理推断）

四、领导可能追问的问题
（提前准备应答）
---
"""
    return prompt


def get_presentation_script_prompt(
    achievements: str,
    role: str,
    audience: str
) -> str:
    """
    生成述职演讲稿
    
    Args:
        achievements: 主要成就
        role: 岗位角色
        audience: 汇报对象
    """
    prompt = f"""请为以下述职生成演讲稿和PPT大纲：

【主要成就】
{achievements}

【岗位角色】{role}
【汇报对象】{audience}

【输出要求】
---
一、述职演讲稿（约5分钟）
（开场+核心成果+挑战与解决方案+未来规划+结语）

二、PPT大纲
（8-10页的标题和每页要点）

三、现场应答准备
（预判3个高频问题及应答要点）
---
"""
    return prompt


def get_data_quantification_prompt(raw_description: str) -> str:
    """
    模糊描述量化
    
    Args:
        raw_description: 模糊的工作描述
    """
    prompt = f"""请将以下模糊的工作描述量化为具体数据：

【原始描述】
{raw_description}

【输出要求】
1. 列出原文中的模糊表述
2. 给出量化版本（合理的估算）
3. 说明量化依据
4. 标注需要注意的数据口径"""
    return prompt


# ============ 场景模板 ============
REPORT_TEMPLATES = {
    '运营': {
        'metrics': ['DAU', 'MAU', '留存率', '转化率', 'GMV', 'ROI', '用户增长', '活动参与'],
        'verbs': ['拉升', '优化', '增长', '达成', '突破'],
        'patterns': ['通过X策略，达成Y效果', '环比增长X%']
    },
    '销售': {
        'metrics': ['销售额', '新客获取', '客户复购', '客单价', '毛利率'],
        'verbs': ['达成', '突破', '超额完成', '开拓'],
        'patterns': ['完成率X%', '同比增长X%']
    },
    '技术': {
        'metrics': ['系统稳定性', '响应时间', 'Bug修复率', '需求交付', '性能提升'],
        'verbs': ['优化', '提升', '重构', '上线', '交付'],
        'patterns': ['性能提升X%', '响应时间降低Xms']
    },
    '产品': {
        'metrics': ['需求完成', '用户满意度', '功能使用率', 'NPS'],
        'verbs': ['上线', '迭代', '优化', '规划'],
        'patterns': ['完成X个需求', '满意度提升X%']
    },
    '市场': {
        'metrics': ['曝光量', '点击率', '转化率', '品牌声量', 'ROI'],
        'verbs': ['投放', '曝光', '覆盖', '渗透'],
        'patterns': ['曝光X万+', 'ROI达到X']
    }
}

"""
共享配置模块
统一管理API配置，支持多模型切换
"""
import os

# Flask配置
SECRET_KEY = os.environ.get('SECRET_KEY', 'your-secret-key-change-in-production')
DEBUG = os.environ.get('DEBUG', 'True').lower() == 'true'
HOST = os.environ.get('HOST', '0.0.0.0')
PORT = int(os.environ.get('PORT', 5000))
VERCEL = os.environ.get('VERCEL', 'false').lower() == 'true'

# DeepSeek API配置
DEEPSEEK_API_KEY = os.environ.get('DEEPSEEK_API_KEY', '')
DEEPSEEK_API_URL = os.environ.get('DEEPSEEK_API_URL', 'https://api.deepseek.com/v1/chat/completions')
DEEPSEEK_MODEL = os.environ.get('DEEPSEEK_MODEL', 'deepseek-chat')

# 通义千问API配置
Qwen_API_KEY = os.environ.get('Qwen_API_KEY', '')
Qwen_API_URL = os.environ.get('Qwen_API_URL', 'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions')
Qwen_MODEL = os.environ.get('Qwen_MODEL', 'qwen-plus')

# OpenAI API配置（备用）
OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY', '')
OPENAI_API_URL = os.environ.get('OPENAI_API_URL', 'https://api.openai.com/v1/chat/completions')
OPENAI_MODEL = os.environ.get('OPENAI_MODEL', 'gpt-4o-mini')

# 当前使用的API (0=DeepSeek, 1=Qwen, 2=OpenAI)
CURRENT_API = int(os.environ.get('CURRENT_API', '0'))

# 支付宝配置
ALIPAY_APP_ID = os.environ.get('ALIPAY_APP_ID', '')
ALIPAY_PRIVATE_KEY = os.environ.get('ALIPAY_PRIVATE_KEY', '')
ALIPAY_PUBLIC_KEY = os.environ.get('ALIPAY_PUBLIC_KEY', '')
ALIPAY_NOTIFY_URL = os.environ.get('ALIPAY_NOTIFY_URL', '')

# 免费次数配置
FREE_USES = int(os.environ.get('FREE_USES', '5'))

# 速率限制配置
RATE_LIMIT_REQUESTS = int(os.environ.get('RATE_LIMIT_REQUESTS', '100'))
RATE_LIMIT_WINDOW = int(os.environ.get('RATE_LIMIT_WINDOW', '3600'))  # 秒

# 各API价格配置（单位：元）
PRICES = {
    'social-copy': 0.05,      # 社媒文案
    'resume-ace': 0.10,       # 简历优化
    'ecom-copy': 0.03,        # 电商文案
    'weekly-report': 0.02,    # 周报生成
    'contract-check': 0.10,   # 合同审查
}

def get_api_config():
    """获取当前API配置"""
    configs = [
        {
            'name': 'DeepSeek',
            'api_key': DEEPSEEK_API_KEY,
            'api_url': DEEPSEEK_API_URL,
            'model': DEEPSEEK_MODEL,
        },
        {
            'name': 'Qwen',
            'api_key': Qwen_API_KEY,
            'api_url': Qwen_API_URL,
            'model': Qwen_MODEL,
        },
        {
            'name': 'OpenAI',
            'api_key': OPENAI_API_KEY,
            'api_url': OPENAI_API_URL,
            'model': OPENAI_MODEL,
        },
    ]
    return configs[CURRENT_API] if CURRENT_API < len(configs) else configs[0]

"""
社媒文案生成器 - Flask主程序
"""
import os
from flask import Flask, render_template, jsonify, request
from datetime import datetime

# 添加shared路径
sys_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'shared')
import sys
sys.path.insert(0, sys_path)

from config import SECRET_KEY, DEBUG, HOST, PORT, PRICES
from api_client import call_ai_api
from response_formatter import success_response, error_response, validation_error_response
from rate_limiter import check_rate_limit

app = Flask(__name__)
app.secret_key = SECRET_KEY

# API信息
API_NAME = 'social-copy'
API_PRICE = PRICES.get(API_NAME, 0.05)


@app.route('/')
def index():
    """首页"""
    return render_template('index.html')


@app.route('/api/health')
def health_check():
    """健康检查"""
    return jsonify({
        "status": "ok",
        "service": "社媒文案生成器",
        "version": "1.0.0",
        "price": API_PRICE
    })


@app.route('/api/generate', methods=['POST'])
def generate_copy():
    """生成社媒文案"""
    # 获取用户标识
    user_id = request.headers.get('X-User-Id') or request.cookies.get('user_id') or 'anonymous'
    
    # 速率限制检查
    allowed, limit_info = check_rate_limit(user_id)
    if not allowed:
        return error_response(
            message=f"请求过于频繁，请{limit_info['wait_seconds']}秒后重试",
            code=429
        )
    
    # 解析参数
    data = request.get_json() or {}
    topic = data.get('topic', '').strip()
    platform = data.get('platform', '小红书')
    style = data.get('style', '种草')
    word_count = data.get('word_count', 500)
    
    # 参数验证
    if not topic:
        return validation_error_response('topic', '请输入内容主题')
    
    if platform not in ['小红书', '抖音', '微博', '朋友圈']:
        return validation_error_response('platform', '不支持的平台')
    
    if style not in ['种草', '干货', '情感', '搞笑']:
        return validation_error_response('style', '不支持的风格')
    
    if word_count < 100 or word_count > 2000:
        return validation_error_response('word_count', '字数应在100-2000之间')
    
    # 生成提示词
    from prompts import SYSTEM_PROMPT, get_social_copy_prompt
    
    user_prompt = get_social_copy_prompt(topic, platform, style, word_count)
    
    # 调用AI
    result = call_ai_api(
        prompt=user_prompt,
        system_prompt=SYSTEM_PROMPT,
        temperature=0.85,
        max_tokens=2500
    )
    
    if '暂不可用' in result or '出错' in result:
        return error_response(message=result, code=503)
    
    return success_response(
        data={
            'content': result,
            'platform': platform,
            'style': style,
            'word_count': word_count,
            'price': API_PRICE
        },
        message="文案生成成功"
    )


@app.route('/api/pricing')
def get_pricing():
    """获取定价信息"""
    return success_response(
        data={
            'price': API_PRICE,
            'unit': '元/次',
            'free_tries': 5
        }
    )


# Vercel Serverless函数
def handler(event, context):
    """Vercel Serverless handler"""
    return app(event, context)


if __name__ == '__main__':
    app.run(host=HOST, port=PORT, debug=DEBUG)

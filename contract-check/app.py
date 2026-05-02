"""
合同风险审查 - Flask主程序
"""
import os
import sys
from flask import Flask, render_template, jsonify, request

# 添加shared路径
sys_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'shared')
sys.path.insert(0, sys_path)

from config import SECRET_KEY, DEBUG, HOST, PORT, PRICES
from api_client import call_ai_api
from response_formatter import success_response, error_response, validation_error_response
from rate_limiter import check_rate_limit

app = Flask(__name__)
app.secret_key = SECRET_KEY

API_NAME = 'contract-check'
API_PRICE = PRICES.get(API_NAME, 0.10)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/health')
def health_check():
    return jsonify({
        "status": "ok",
        "service": "合同风险审查",
        "version": "1.0.0",
        "price": API_PRICE
    })


@app.route('/api/check', methods=['POST'])
def check_contract():
    user_id = request.headers.get('X-User-Id') or request.cookies.get('user_id') or 'anonymous'
    
    allowed, limit_info = check_rate_limit(user_id)
    if not allowed:
        return error_response(f"请求过于频繁，请{limit_info['wait_seconds']}秒后重试", 429)
    
    data = request.get_json() or {}
    contract_text = data.get('contract_text', '').strip()
    contract_type = data.get('contract_type', '').strip()
    
    # 验证
    if not contract_text:
        return validation_error_response('contract_text', '请输入合同文本')
    
    if len(contract_text) < 50:
        return validation_error_response('contract_text', '合同内容太短，至少50字')
    
    if len(contract_text) > 50000:
        return validation_error_response('contract_text', '合同内容过长，请控制在5万字以内')
    
    # 生成提示词
    from prompts import SYSTEM_PROMPT, get_contract_check_prompt
    
    user_prompt = get_contract_check_prompt(contract_text, contract_type)
    
    result = call_ai_api(
        prompt=user_prompt,
        system_prompt=SYSTEM_PROMPT,
        temperature=0.3,  # 较低温度，确保准确性
        max_tokens=4000
    )
    
    if '暂不可用' in result or '出错' in result:
        return error_response(result, 503)
    
    return success_response(
        data={
            'content': result,
            'contract_type': contract_type,
            'price': API_PRICE
        },
        message="合同审查完成"
    )


@app.route('/api/pricing')
def get_pricing():
    return success_response(data={
        'price': API_PRICE,
        'unit': '元/次',
        'free_tries': 3
    })


def handler(event, context):
    return app(event, context)


if __name__ == '__main__':
    app.run(host=HOST, port=PORT, debug=DEBUG)

"""
电商商品文案 - Flask主程序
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

API_NAME = 'ecom-copy'
API_PRICE = PRICES.get(API_NAME, 0.03)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/health')
def health_check():
    return jsonify({
        "status": "ok",
        "service": "电商商品文案",
        "version": "1.0.0",
        "price": API_PRICE
    })


@app.route('/api/generate', methods=['POST'])
def generate_copy():
    user_id = request.headers.get('X-User-Id') or request.cookies.get('user_id') or 'anonymous'
    
    allowed, limit_info = check_rate_limit(user_id)
    if not allowed:
        return error_response(f"请求过于频繁，请{limit_info['wait_seconds']}秒后重试", 429)
    
    data = request.get_json() or {}
    product_name = data.get('product_name', '').strip()
    category = data.get('category', '').strip()
    selling_points = data.get('selling_points', '').strip()
    price_range = data.get('price_range', '').strip()
    target_audience = data.get('target_audience', '').strip()
    
    # 验证
    if not product_name:
        return validation_error_response('product_name', '请输入商品名称')
    
    if not selling_points:
        return validation_error_response('selling_points', '请输入核心卖点')
    
    # 生成提示词
    from prompts import SYSTEM_PROMPT, get_product_copy_prompt
    
    user_prompt = get_product_copy_prompt(
        product_name, category, selling_points, price_range, target_audience
    )
    
    result = call_ai_api(
        prompt=user_prompt,
        system_prompt=SYSTEM_PROMPT,
        temperature=0.8,
        max_tokens=2500
    )
    
    if '暂不可用' in result or '出错' in result:
        return error_response(result, 503)
    
    return success_response(
        data={
            'content': result,
            'product_name': product_name,
            'price': API_PRICE
        },
        message="文案生成成功"
    )


@app.route('/api/pricing')
def get_pricing():
    return success_response(data={
        'price': API_PRICE,
        'unit': '元/次',
        'free_tries': 5
    })


def handler(event, context):
    return app(event, context)


if __name__ == '__main__':
    app.run(host=HOST, port=PORT, debug=DEBUG)

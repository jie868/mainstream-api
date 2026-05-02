"""
周报/工作汇报生成器 - Flask主程序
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

API_NAME = 'weekly-report'
API_PRICE = PRICES.get(API_NAME, 0.02)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/health')
def health_check():
    return jsonify({
        "status": "ok",
        "service": "周报/工作汇报生成器",
        "version": "1.0.0",
        "price": API_PRICE
    })


@app.route('/api/generate', methods=['POST'])
def generate_report():
    user_id = request.headers.get('X-User-Id') or request.cookies.get('user_id') or 'anonymous'
    
    allowed, limit_info = check_rate_limit(user_id)
    if not allowed:
        return error_response(f"请求过于频繁，请{limit_info['wait_seconds']}秒后重试", 429)
    
    data = request.get_json() or {}
    work_content = data.get('work_content', '').strip()
    report_type = data.get('report_type', 'weekly')
    
    # 验证
    if not work_content:
        return validation_error_response('work_content', '请输入工作内容')
    
    if len(work_content) < 10:
        return validation_error_response('work_content', '工作内容太短，至少10字')
    
    if report_type not in ['weekly', 'monthly', 'presentation', 'project']:
        return validation_error_response('report_type', '不支持的汇报类型')
    
    # 生成提示词
    from prompts import SYSTEM_PROMPT, get_weekly_report_prompt
    
    user_prompt = get_weekly_report_prompt(work_content, report_type)
    
    result = call_ai_api(
        prompt=user_prompt,
        system_prompt=SYSTEM_PROMPT,
        temperature=0.7,
        max_tokens=2500
    )
    
    if '暂不可用' in result or '出错' in result:
        return error_response(result, 503)
    
    return success_response(
        data={
            'content': result,
            'report_type': report_type,
            'price': API_PRICE
        },
        message="汇报生成成功"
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

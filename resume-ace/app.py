"""
简历优化+面试话术 - Flask主程序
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

# API信息
API_NAME = 'resume-ace'
API_PRICE = PRICES.get(API_NAME, 0.10)


@app.route('/')
def index():
    """首页"""
    return render_template('index.html')


@app.route('/api/health')
def health_check():
    """健康检查"""
    return jsonify({
        "status": "ok",
        "service": "简历优化+面试话术",
        "version": "1.0.0",
        "price": API_PRICE
    })


@app.route('/api/resume/optimize', methods=['POST'])
def optimize_resume():
    """优化简历"""
    # 获取用户标识
    user_id = request.headers.get('X-User-Id') or request.cookies.get('user_id') or 'anonymous'
    
    # 速率限制
    allowed, limit_info = check_rate_limit(user_id)
    if not allowed:
        return error_response(f"请求过于频繁，请{limit_info['wait_seconds']}秒后重试", 429)
    
    # 解析参数
    data = request.get_json() or {}
    resume_content = data.get('resume', '').strip()
    target_position = data.get('position', '').strip()
    
    # 参数验证
    if not resume_content:
        return validation_error_response('resume', '请输入简历内容')
    
    if len(resume_content) < 50:
        return validation_error_response('resume', '简历内容太短，至少50字')
    
    if not target_position:
        return validation_error_response('position', '请输入目标岗位')
    
    # 生成提示词
    from prompts import SYSTEM_PROMPT, get_resume_optimize_prompt
    
    user_prompt = get_resume_optimize_prompt(resume_content, target_position)
    
    # 调用AI
    result = call_ai_api(
        prompt=user_prompt,
        system_prompt=SYSTEM_PROMPT,
        temperature=0.7,
        max_tokens=3000
    )
    
    if '暂不可用' in result or '出错' in result:
        return error_response(result, 503)
    
    return success_response(
        data={
            'content': result,
            'mode': 'resume_optimize',
            'position': target_position,
            'price': API_PRICE
        },
        message="简历优化完成"
    )


@app.route('/api/interview/script', methods=['POST'])
def get_interview_script():
    """生成面试话术"""
    user_id = request.headers.get('X-User-Id') or request.cookies.get('user_id') or 'anonymous'
    
    allowed, limit_info = check_rate_limit(user_id)
    if not allowed:
        return error_response(f"请求过于频繁，请{limit_info['wait_seconds']}秒后重试", 429)
    
    data = request.get_json() or {}
    position = data.get('position', '').strip()
    question = data.get('question', '').strip()
    background = data.get('background', '').strip()
    
    # 验证
    if not position:
        return validation_error_response('position', '请输入应聘岗位')
    
    if not question:
        return validation_error_response('question', '请输入面试问题')
    
    # 生成提示词
    from prompts import SYSTEM_PROMPT, get_interview_script_prompt
    
    user_prompt = get_interview_script_prompt(position, question, background)
    
    result = call_ai_api(
        prompt=user_prompt,
        system_prompt=SYSTEM_PROMPT,
        temperature=0.75,
        max_tokens=2500
    )
    
    if '暂不可用' in result or '出错' in result:
        return error_response(result, 503)
    
    return success_response(
        data={
            'content': result,
            'mode': 'interview_script',
            'position': position,
            'question': question,
            'price': API_PRICE
        },
        message="面试话术生成完成"
    )


@app.route('/api/pricing')
def get_pricing():
    """获取定价"""
    return success_response(data={
        'price': API_PRICE,
        'unit': '元/次',
        'free_tries': 5
    })


def handler(event, context):
    return app(event, context)


if __name__ == '__main__':
    app.run(host=HOST, port=PORT, debug=DEBUG)

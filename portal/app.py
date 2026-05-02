"""
统一入口页面 - Flask主程序
"""
import os
import sys
from flask import Flask, render_template, jsonify

# 添加shared路径
sys_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'shared')
sys.path.insert(0, sys_path)

from config import SECRET_KEY, DEBUG, HOST, PORT

app = Flask(__name__)
app.secret_key = SECRET_KEY


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/health')
def health_check():
    return jsonify({
        "status": "ok",
        "service": "AI工具集入口",
        "version": "1.0.0",
        "products": [
            {"name": "社媒文案生成器", "path": "/social-copy", "price": 0.05},
            {"name": "简历优化+面试话术", "path": "/resume-ace", "price": 0.10},
            {"name": "电商商品文案", "path": "/ecom-copy", "price": 0.03},
            {"name": "周报/工作汇报", "path": "/weekly-report", "price": 0.02},
            {"name": "合同风险审查", "path": "/contract-check", "price": 0.10},
        ]
    })


def handler(event, context):
    return app(event, context)


if __name__ == '__main__':
    app.run(host=HOST, port=PORT, debug=DEBUG)

"""
社媒文案生成器 - Serverless API
"""
from app import app

def handler(event, context):
    return app(event, context)

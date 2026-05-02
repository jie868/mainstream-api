"""
周报/工作汇报 - Serverless API
"""
from app import app

def handler(event, context):
    return app(event, context)

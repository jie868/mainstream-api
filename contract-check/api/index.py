"""
合同风险审查 - Serverless API
"""
from app import app

def handler(event, context):
    return app(event, context)

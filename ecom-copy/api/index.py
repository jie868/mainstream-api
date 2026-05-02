"""
电商商品文案 - Serverless API
"""
from app import app

def handler(event, context):
    return app(event, context)

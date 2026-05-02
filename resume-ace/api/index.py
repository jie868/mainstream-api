"""
简历优化+面试话术 - Serverless API
"""
from app import app

def handler(event, context):
    return app(event, context)

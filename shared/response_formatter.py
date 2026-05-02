"""
统一响应格式模块
所有API使用统一的响应格式
"""
from typing import Any, Optional, Dict, List
from flask import jsonify

class ResponseFormatter:
    """响应格式化工具"""
    
    @staticmethod
    def success(data: Any = None, message: str = "操作成功", **kwargs) -> Dict:
        """
        成功响应
        
        Args:
            data: 返回数据
            message: 成功消息
            **kwargs: 其他字段
        
        Returns:
            响应字典
        """
        response = {
            "success": True,
            "message": message,
        }
        if data is not None:
            response["data"] = data
        response.update(kwargs)
        return response
    
    @staticmethod
    def error(message: str = "操作失败", code: int = 400, details: Any = None, **kwargs) -> Dict:
        """
        错误响应
        
        Args:
            message: 错误消息
            code: 错误码
            details: 详细信息
            **kwargs: 其他字段
        
        Returns:
            响应字典
        """
        response = {
            "success": False,
            "error": {
                "code": code,
                "message": message,
            }
        }
        if details is not None:
            response["error"]["details"] = details
        response.update(kwargs)
        return response
    
    @staticmethod
    def validation_error(field: str, message: str) -> Dict:
        """
        参数验证错误响应
        
        Args:
            field: 字段名
            message: 错误消息
        
        Returns:
            响应字典
        """
        return ResponseFormatter.error(
            message=f"参数验证失败: {field}",
            code=422,
            details={"field": field, "message": message}
        )
    
    @staticmethod
    def to_json_response(data: Dict, status: int = 200):
        """
        转换为Flask JSON响应
        
        Args:
            data: 响应数据
            status: HTTP状态码
        
        Returns:
            Flask Response
        """
        return jsonify(data), status


def success_response(data: Any = None, message: str = "操作成功", **kwargs):
    """成功响应的便捷函数"""
    return ResponseFormatter.to_json_response(
        ResponseFormatter.success(data, message, **kwargs)
    )


def error_response(message: str = "操作失败", code: int = 400, details: Any = None, **kwargs):
    """错误响应的便捷函数"""
    return ResponseFormatter.to_json_response(
        ResponseFormatter.error(message, code, details, **kwargs),
        code if isinstance(code, int) else 400
    )


def validation_error_response(field: str, message: str):
    """验证错误响应的便捷函数"""
    return ResponseFormatter.to_json_response(
        ResponseFormatter.validation_error(field, message),
        422
    )


def paginated_response(
    items: List,
    page: int = 1,
    page_size: int = 20,
    total: int = 0,
    message: str = "查询成功"
):
    """
    分页响应
    
    Args:
        items: 数据列表
        page: 当前页
        page_size: 每页数量
        total: 总数
        message: 消息
    
    Returns:
        Flask Response
    """
    total_pages = (total + page_size - 1) // page_size
    
    return success_response(
        data={
            "items": items,
            "pagination": {
                "page": page,
                "page_size": page_size,
                "total": total,
                "total_pages": total_pages,
                "has_next": page < total_pages,
                "has_prev": page > 1
            }
        },
        message=message
    )

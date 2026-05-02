"""
AI API调用封装
支持DeepSeek/通义千问/OpenAI，自动降级
"""
import requests
import time
from typing import Optional, Dict, Any, List

def call_ai_api(
    prompt: str,
    system_prompt: str = "",
    temperature: float = 0.8,
    max_tokens: int = 2000,
    model_override: Optional[str] = None
) -> str:
    """
    调用AI API生成内容
    
    Args:
        prompt: 用户输入的提示
        system_prompt: 系统提示（可选）
        temperature: 温度参数（0-1）
        max_tokens: 最大token数
        model_override: 覆盖默认模型
    
    Returns:
        AI生成的内容
    """
    from .config import (
        DEEPSEEK_API_KEY, DEEPSEEK_API_URL, DEEPSEEK_MODEL,
        QWEN_API_KEY, QWEN_API_URL, QWEN_MODEL,
        OPENAI_API_KEY, OPENAI_API_URL, OPENAI_MODEL,
        CURRENT_API
    )
    
    # 尝试顺序：当前配置 -> 备用1 -> 备用2
    attempts = [
        {
            'name': 'DeepSeek',
            'api_key': DEEPSEEK_API_KEY,
            'api_url': DEEPSEEK_API_URL,
            'model': model_override or DEEPSEEK_MODEL,
        },
        {
            'name': 'Qwen',
            'api_key': QWEN_API_KEY,
            'api_url': QWEN_API_URL,
            'model': model_override or QWEN_MODEL,
        },
        {
            'name': 'OpenAI',
            'api_key': OPENAI_API_KEY,
            'api_url': OPENAI_API_URL,
            'model': model_override or OPENAI_MODEL,
        },
    ]
    
    # 按优先级排序
    ordered_attempts = attempts[CURRENT_API:] + attempts[:CURRENT_API]
    
    for api_config in ordered_attempts:
        if not api_config['api_key']:
            continue
            
        try:
            result = _call_api(
                api_key=api_config['api_key'],
                api_url=api_config['api_url'],
                model=api_config['model'],
                prompt=prompt,
                system_prompt=system_prompt,
                temperature=temperature,
                max_tokens=max_tokens,
                api_name=api_config['name']
            )
            if result:
                return result
        except Exception as e:
            print(f"{api_config['name']} API调用失败: {e}")
            continue
    
    return "⚠️ AI服务暂不可用，请稍后重试或联系管理员"


def _call_api(
    api_key: str,
    api_url: str,
    model: str,
    prompt: str,
    system_prompt: str,
    temperature: float,
    max_tokens: int,
    api_name: str
) -> Optional[str]:
    """内部API调用"""
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})
    
    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "stream": False
    }
    
    # 通义千问特殊header
    if 'aliyuncs.com' in api_url:
        headers["Authorization"] = f"Bearer {api_key}"
    
    try:
        response = requests.post(api_url, headers=headers, json=payload, timeout=60)
        response.raise_for_status()
        
        result = response.json()
        
        # 兼容不同API返回格式
        if 'choices' in result:
            return result['choices'][0]['message']['content']
        elif 'output' in result:  # 通义千问格式
            return result['output']['choices'][0]['message']['content']
        elif 'text' in result:  # OpenAI格式
            return result['text']
        else:
            return str(result)
    
    except requests.exceptions.Timeout:
        raise Exception("请求超时")
    except requests.exceptions.RequestException as e:
        raise Exception(f"请求失败: {e}")
    except KeyError as e:
        raise Exception(f"响应格式异常: {e}")


def batch_call_ai(prompts: List[Dict[str, str]], system_prompt: str = "") -> List[str]:
    """
    批量调用AI API
    
    Args:
        prompts: [{'role': 'user', 'content': 'xxx'}, ...]
        system_prompt: 系统提示
    
    Returns:
        AI生成的内容列表
    """
    from .config import get_api_config
    
    config = get_api_config()
    
    headers = {
        "Authorization": f"Bearer {config['api_key']}",
        "Content-Type": "application/json"
    }
    
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.extend(prompts)
    
    payload = {
        "model": config['model'],
        "messages": messages,
        "temperature": 0.8,
        "max_tokens": 2000,
        "stream": False
    }
    
    try:
        response = requests.post(config['api_url'], headers=headers, json=payload, timeout=120)
        response.raise_for_status()
        
        result = response.json()
        if 'choices' in result:
            return [choice['message']['content'] for choice in result['choices']]
        
    except Exception as e:
        print(f"批量API调用失败: {e}")
    
    return []

/**
 * 社媒文案生成器 - 前端逻辑
 */

// ============ 状态管理 ============
let isGenerating = false;

// ============ DOM元素 ============
const topicInput = document.getElementById('topic');
const platformSelect = document.getElementById('platform');
const styleSelect = document.getElementById('style');
const wordCountSelect = document.getElementById('word_count');
const generateBtn = document.getElementById('generateBtn');
const outputSection = document.getElementById('outputSection');
const outputContent = document.getElementById('outputContent');
const loadingState = document.getElementById('loadingState');
const errorState = document.getElementById('errorState');
const errorMessage = document.getElementById('errorMessage');
const copyBtn = document.getElementById('copyBtn');

// ============ 事件绑定 ============
document.addEventListener('DOMContentLoaded', () => {
    // 生成按钮
    generateBtn.addEventListener('click', generateCopy);
    
    // 复制按钮
    copyBtn.addEventListener('click', copyContent);
    
    // 回车提交（Shift+Enter换行）
    topicInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            generateCopy();
        }
    });
});

// ============ 生成文案 ============
async function generateCopy() {
    if (isGenerating) return;
    
    const topic = topicInput.value.trim();
    if (!topic) {
        showError('请输入内容主题');
        topicInput.focus();
        return;
    }
    
    const platform = platformSelect.value;
    const style = styleSelect.value;
    const wordCount = parseInt(wordCountSelect.value);
    
    // 开始生成
    isGenerating = true;
    showLoading();
    
    try {
        const response = await fetch('/api/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                topic,
                platform,
                style,
                word_count: wordCount
            })
        });
        
        const result = await response.json();
        
        if (result.success) {
            showOutput(result.data.content);
        } else {
            showError(result.error?.message || '生成失败，请重试');
        }
    } catch (error) {
        console.error('生成失败:', error);
        showError('网络错误，请检查网络连接后重试');
    } finally {
        isGenerating = false;
        hideLoading();
    }
}

// ============ 显示状态 ============
function showLoading() {
    generateBtn.disabled = true;
    generateBtn.querySelector('.btn-text').style.display = 'none';
    generateBtn.querySelector('.btn-loading').style.display = 'flex';
    outputSection.style.display = 'none';
    errorState.style.display = 'none';
    loadingState.style.display = 'block';
}

function hideLoading() {
    generateBtn.disabled = false;
    generateBtn.querySelector('.btn-text').style.display = 'block';
    generateBtn.querySelector('.btn-loading').style.display = 'none';
    loadingState.style.display = 'none';
}

function showOutput(content) {
    outputContent.textContent = content;
    outputSection.style.display = 'block';
    errorState.style.display = 'none';
    
    // 滚动到输出区域
    outputSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function showError(message) {
    errorMessage.textContent = message;
    errorState.style.display = 'block';
    outputSection.style.display = 'none';
    
    // 滚动到错误区域
    errorState.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function retry() {
    errorState.style.display = 'none';
    topicInput.focus();
}

// ============ 复制内容 ============
async function copyContent() {
    const content = outputContent.textContent;
    if (!content) return;
    
    try {
        await navigator.clipboard.writeText(content);
        
        // 视觉反馈
        const originalText = copyBtn.textContent;
        copyBtn.textContent = '✅ 已复制';
        copyBtn.style.color = '#4ade80';
        copyBtn.style.borderColor = '#4ade80';
        
        setTimeout(() => {
            copyBtn.textContent = originalText;
            copyBtn.style.color = '';
            copyBtn.style.borderColor = '';
        }, 2000);
    } catch (error) {
        // 降级方案
        const textarea = document.createElement('textarea');
        textarea.value = content;
        textarea.style.position = 'fixed';
        textarea.style.opacity = '0';
        document.body.appendChild(textarea);
        textarea.select();
        document.execCommand('copy');
        document.body.removeChild(textarea);
        
        alert('已复制到剪贴板');
    }
}

// ============ 工具函数 ============
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

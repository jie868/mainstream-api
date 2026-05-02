/**
 * 周报/工作汇报 - 前端逻辑
 */

let isGenerating = false;

const workContent = document.getElementById('workContent');
const generateBtn = document.getElementById('generateBtn');
const outputSection = document.getElementById('outputSection');
const outputContent = document.getElementById('outputContent');
const loadingState = document.getElementById('loadingState');
const errorState = document.getElementById('errorState');
const errorMessage = document.getElementById('errorMessage');
const copyBtn = document.getElementById('copyBtn');

document.addEventListener('DOMContentLoaded', () => {
    generateBtn.addEventListener('click', generateReport);
    copyBtn.addEventListener('click', copyContent);
});

async function generateReport() {
    if (isGenerating) return;
    
    const content = workContent.value.trim();
    
    if (!content) {
        showError('请输入工作内容');
        return;
    }
    
    // 获取选中的汇报类型
    const reportType = document.querySelector('input[name="reportType"]:checked').value;
    
    isGenerating = true;
    showLoading();
    
    try {
        const response = await fetch('/api/generate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                work_content: content,
                report_type: reportType
            })
        });
        
        const result = await response.json();
        
        if (result.success) {
            showOutput(result.data.content);
        } else {
            showError(result.error?.message || '生成失败');
        }
    } catch (error) {
        showError('网络错误，请重试');
    } finally {
        isGenerating = false;
        hideLoading();
    }
}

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
    outputSection.scrollIntoView({ behavior: 'smooth' });
}

function showError(msg) {
    errorMessage.textContent = msg;
    errorState.style.display = 'block';
    outputSection.style.display = 'none';
    errorState.scrollIntoView({ behavior: 'smooth' });
}

function retry() {
    errorState.style.display = 'none';
}

async function copyContent() {
    const content = outputContent.textContent;
    if (!content) return;
    
    try {
        await navigator.clipboard.writeText(content);
        copyBtn.textContent = '✅ 已复制';
        setTimeout(() => copyBtn.textContent = '📋 复制全文', 2000);
    } catch {
        const ta = document.createElement('textarea');
        ta.value = content;
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        document.body.removeChild(ta);
        alert('已复制');
    }
}

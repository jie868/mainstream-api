/**
 * 合同风险审查 - 前端逻辑
 */

let isChecking = false;

const contractType = document.getElementById('contractType');
const contractText = document.getElementById('contractText');
const checkBtn = document.getElementById('checkBtn');
const outputSection = document.getElementById('outputSection');
const outputContent = document.getElementById('outputContent');
const loadingState = document.getElementById('loadingState');
const errorState = document.getElementById('errorState');
const errorMessage = document.getElementById('errorMessage');
const copyBtn = document.getElementById('copyBtn');

document.addEventListener('DOMContentLoaded', () => {
    checkBtn.addEventListener('click', checkContract);
    copyBtn.addEventListener('click', copyContent);
});

async function checkContract() {
    if (isChecking) return;
    
    const text = contractText.value.trim();
    
    if (!text) {
        showError('请输入合同文本');
        return;
    }
    
    if (text.length < 50) {
        showError('合同内容太短，至少50字');
        return;
    }
    
    if (text.length > 50000) {
        showError('合同内容过长，请控制在5万字以内');
        return;
    }
    
    isChecking = true;
    showLoading();
    
    try {
        const response = await fetch('/api/check', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                contract_text: text,
                contract_type: contractType.value
            })
        });
        
        const result = await response.json();
        
        if (result.success) {
            showOutput(result.data.content);
        } else {
            showError(result.error?.message || '审查失败');
        }
    } catch (error) {
        showError('网络错误，请重试');
    } finally {
        isChecking = false;
        hideLoading();
    }
}

function showLoading() {
    checkBtn.disabled = true;
    checkBtn.querySelector('.btn-text').style.display = 'none';
    checkBtn.querySelector('.btn-loading').style.display = 'flex';
    outputSection.style.display = 'none';
    errorState.style.display = 'none';
    loadingState.style.display = 'block';
}

function hideLoading() {
    checkBtn.disabled = false;
    checkBtn.querySelector('.btn-text').style.display = 'block';
    checkBtn.querySelector('.btn-loading').style.display = 'none';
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

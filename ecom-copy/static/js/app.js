/**
 * 电商商品文案 - 前端逻辑
 */

let isGenerating = false;

const productName = document.getElementById('productName');
const category = document.getElementById('category');
const priceRange = document.getElementById('priceRange');
const sellingPoints = document.getElementById('sellingPoints');
const targetAudience = document.getElementById('targetAudience');
const generateBtn = document.getElementById('generateBtn');
const outputSection = document.getElementById('outputSection');
const outputContent = document.getElementById('outputContent');
const loadingState = document.getElementById('loadingState');
const errorState = document.getElementById('errorState');
const errorMessage = document.getElementById('errorMessage');
const copyBtn = document.getElementById('copyBtn');

document.addEventListener('DOMContentLoaded', () => {
    generateBtn.addEventListener('click', generateCopy);
    copyBtn.addEventListener('click', copyContent);
});

async function generateCopy() {
    if (isGenerating) return;
    
    const name = productName.value.trim();
    const points = sellingPoints.value.trim();
    
    if (!name) {
        showError('请输入商品名称');
        return;
    }
    
    if (!points) {
        showError('请输入核心卖点');
        return;
    }
    
    isGenerating = true;
    showLoading();
    
    try {
        const response = await fetch('/api/generate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                product_name: name,
                category: category.value,
                selling_points: points,
                price_range: priceRange.value,
                target_audience: targetAudience.value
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

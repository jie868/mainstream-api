/**
 * 简历优化+面试话术 - 前端逻辑
 */

// ============ 状态 ============
let currentMode = 'resume';
let isGenerating = false;

// ============ DOM ============
const modeTabs = document.querySelectorAll('.mode-tab');
const resumeForm = document.getElementById('resumeForm');
const interviewForm = document.getElementById('interviewForm');
const optimizeBtn = document.getElementById('optimizeBtn');
const scriptBtn = document.getElementById('scriptBtn');
const outputSection = document.getElementById('outputSection');
const outputContent = document.getElementById('outputContent');
const loadingState = document.getElementById('loadingState');
const errorState = document.getElementById('errorState');
const errorMessage = document.getElementById('errorMessage');
const copyBtn = document.getElementById('copyBtn');

// ============ 事件绑定 ============
document.addEventListener('DOMContentLoaded', () => {
    // 模式切换
    modeTabs.forEach(tab => {
        tab.addEventListener('click', () => switchMode(tab.dataset.mode));
    });
    
    // 简历优化
    optimizeBtn.addEventListener('click', optimizeResume);
    
    // 面试话术
    scriptBtn.addEventListener('click', getInterviewScript);
    
    // 复制
    copyBtn.addEventListener('click', copyContent);
});

// ============ 模式切换 ============
function switchMode(mode) {
    currentMode = mode;
    
    modeTabs.forEach(tab => {
        tab.classList.toggle('active', tab.dataset.mode === mode);
    });
    
    if (mode === 'resume') {
        resumeForm.style.display = 'block';
        interviewForm.style.display = 'none';
    } else {
        resumeForm.style.display = 'none';
        interviewForm.style.display = 'block';
    }
    
    // 隐藏输出
    outputSection.style.display = 'none';
    errorState.style.display = 'none';
}

// ============ 简历优化 ============
async function optimizeResume() {
    if (isGenerating) return;
    
    const resume = document.getElementById('resumeInput').value.trim();
    const position = document.getElementById('positionInput').value.trim();
    
    if (!resume) {
        showError('请输入简历内容');
        return;
    }
    
    if (!position) {
        showError('请输入目标岗位');
        return;
    }
    
    isGenerating = true;
    showLoading(optimizeBtn);
    
    try {
        const response = await fetch('/api/resume/optimize', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ resume, position })
        });
        
        const result = await response.json();
        
        if (result.success) {
            showOutput(result.data.content);
        } else {
            showError(result.error?.message || '优化失败');
        }
    } catch (error) {
        showError('网络错误，请重试');
    } finally {
        isGenerating = false;
        hideLoading(optimizeBtn);
    }
}

// ============ 面试话术 ============
async function getInterviewScript() {
    if (isGenerating) return;
    
    const position = document.getElementById('interviewPosition').value.trim();
    const question = document.getElementById('interviewQuestion').value.trim();
    const background = document.getElementById('userBackground').value.trim();
    
    if (!position) {
        showError('请输入应聘岗位');
        return;
    }
    
    if (!question) {
        showError('请输入面试问题');
        return;
    }
    
    isGenerating = true;
    showLoading(scriptBtn);
    
    try {
        const response = await fetch('/api/interview/script', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ position, question, background })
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
        hideLoading(scriptBtn);
    }
}

// ============ 状态显示 ============
function showLoading(btn) {
    btn.disabled = true;
    btn.querySelector('.btn-text').style.display = 'none';
    btn.querySelector('.btn-loading').style.display = 'flex';
    outputSection.style.display = 'none';
    errorState.style.display = 'none';
    loadingState.style.display = 'block';
}

function hideLoading(btn) {
    btn.disabled = false;
    btn.querySelector('.btn-text').style.display = 'block';
    btn.querySelector('.btn-loading').style.display = 'none';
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

// ============ 复制 ============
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

// BlockGuard Chrome Extension - Popup Script

const API_BASE = 'http://localhost:5001';

document.addEventListener('DOMContentLoaded', function() {
  const addressInput = document.getElementById('addressInput');
  const checkButton = document.getElementById('checkButton');
  const loadingSection = document.getElementById('loadingSection');
  const resultSection = document.getElementById('resultSection');
  const errorSection = document.getElementById('errorSection');
  const dashboardLink = document.getElementById('dashboardLink');
  
  // Load protected count
  chrome.storage.local.get(['protectedCount'], function(result) {
    document.getElementById('protectedCount').textContent = result.protectedCount || 0;
  });
  
  // Check button click
  checkButton.addEventListener('click', function() {
    const address = addressInput.value.trim();
    if (!address) {
      showError('请输入有效的地址或ENS域名');
      return;
    }
    checkAddressRisk(address);
  });
  
  // Enter key support
  addressInput.addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
      checkButton.click();
    }
  });
  
  // Dashboard link
  dashboardLink.addEventListener('click', function(e) {
    e.preventDefault();
    chrome.tabs.create({ url: `${API_BASE}` });
  });
  
  // View details button
  document.getElementById('viewDetailsButton').addEventListener('click', function() {
    const address = addressInput.value.trim();
    chrome.tabs.create({ url: `${API_BASE}?address=${address}` });
  });
  
  // Add to watchlist button
  document.getElementById('addWatchlistButton').addEventListener('click', function() {
    const address = addressInput.value.trim();
    addToWatchlist(address);
  });
  
  // Auto-fill if address in clipboard
  checkClipboardForAddress();
});

async function checkAddressRisk(address) {
  showLoading();
  
  try {
    // Call risk API
    const response = await fetch(`${API_BASE}/api/check-risk`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ address: address })
    });
    
    if (!response.ok) {
      throw new Error('API请求失败');
    }
    
    const data = await response.json();
    displayRiskResult(data);
    
    // Update protected count
    chrome.storage.local.get(['protectedCount'], function(result) {
      const newCount = (result.protectedCount || 0) + 1;
      chrome.storage.local.set({ protectedCount: newCount });
      document.getElementById('protectedCount').textContent = newCount;
    });
    
  } catch (error) {
    console.error('Risk check error:', error);
    showError('风险检查失败，请稍后重试');
  }
}

function displayRiskResult(data) {
  hideAll();
  resultSection.classList.remove('hidden');
  
  // Risk score
  const riskScore = data.risk_score || 0;
  const riskLevel = data.risk_level || 'low';
  
  document.getElementById('riskScore').textContent = riskScore;
  document.getElementById('riskScore').className = `risk-score ${riskLevel}`;
  
  // Risk level text
  const levelText = {
    'low': '✅ 低风险',
    'medium': '⚡ 中等风险',
    'high': '⚠️ 高风险',
    'critical': '⛔ 极高风险'
  };
  document.getElementById('riskLevel').textContent = levelText[riskLevel] || '未知';
  
  // Risk reasons
  const reasonsList = document.getElementById('riskReasons');
  reasonsList.innerHTML = '';
  
  if (data.reasons && data.reasons.length > 0) {
    data.reasons.forEach(reason => {
      const li = document.createElement('li');
      li.textContent = reason;
      reasonsList.appendChild(li);
    });
  } else {
    const li = document.createElement('li');
    li.textContent = '未发现明显风险';
    reasonsList.appendChild(li);
  }
  
  // Recommendation
  const recommendation = data.recommendation || '请谨慎处理此地址的交易';
  document.getElementById('recommendation').textContent = recommendation;
}

function addToWatchlist(address) {
  chrome.storage.local.get(['watchlist'], function(result) {
    const watchlist = result.watchlist || [];
    if (!watchlist.includes(address)) {
      watchlist.push(address);
      chrome.storage.local.set({ watchlist: watchlist });
      alert('已添加到监控列表！');
    } else {
      alert('该地址已在监控列表中');
    }
  });
}

async function checkClipboardForAddress() {
  try {
    const text = await navigator.clipboard.readText();
    if (text && (text.startsWith('0x') || text.endsWith('.eth'))) {
      document.getElementById('addressInput').value = text;
    }
  } catch (err) {
    // Clipboard access denied
    console.log('Clipboard access not available');
  }
}

function showLoading() {
  hideAll();
  document.getElementById('loadingSection').classList.remove('hidden');
}

function showError(message) {
  hideAll();
  document.getElementById('errorSection').classList.remove('hidden');
  document.getElementById('errorMessage').textContent = message;
}

function hideAll() {
  document.getElementById('loadingSection').classList.add('hidden');
  document.getElementById('resultSection').classList.add('hidden');
  document.getElementById('errorSection').classList.add('hidden');
}

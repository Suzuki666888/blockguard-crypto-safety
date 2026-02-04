// BlockGuard Chrome Extension - Background Service Worker

const API_BASE = 'http://localhost:5001';

// Listen for messages from content scripts
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === 'checkAddress') {
    checkAddressRisk(request.address).then(result => {
      sendResponse(result);
    });
    return true; // Keep channel open for async response
  }
  
  if (request.action === 'showNotification') {
    showRiskNotification(request.data);
  }
  
  if (request.action === 'getWatchlist') {
    chrome.storage.local.get(['watchlist'], function(result) {
      sendResponse(result.watchlist || []);
    });
    return true;
  }
});

// Check address risk via API
async function checkAddressRisk(address) {
  try {
    const response = await fetch(`${API_BASE}/api/check-risk`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ address: address })
    });
    
    if (!response.ok) {
      throw new Error('API request failed');
    }
    
    return await response.json();
  } catch (error) {
    console.error('Risk check error:', error);
    return {
      error: true,
      message: 'Risk check failed',
      risk_score: 0,
      risk_level: 'unknown'
    };
  }
}

// Show browser notification
function showRiskNotification(data) {
  const { address, risk_score, risk_level } = data;
  
  let title, message, iconUrl;
  
  if (risk_score >= 70) {
    title = '⛔ 高危警告！';
    message = `地址 ${address.substring(0, 10)}... 风险分数: ${risk_score}/100\n强烈建议不要转账！`;
    iconUrl = 'icons/warning.png';
  } else if (risk_score >= 50) {
    title = '⚠️ 风险警告';
    message = `地址 ${address.substring(0, 10)}... 风险分数: ${risk_score}/100\n请谨慎处理`;
    iconUrl = 'icons/caution.png';
  } else {
    return; // Don't notify for low risk
  }
  
  chrome.notifications.create({
    type: 'basic',
    iconUrl: iconUrl || 'icons/icon128.png',
    title: title,
    message: message,
    priority: 2
  });
}

// Periodic watchlist monitoring (for paid users)
chrome.alarms.create('watchlistMonitor', { periodInMinutes: 60 });

chrome.alarms.onAlarm.addListener((alarm) => {
  if (alarm.name === 'watchlistMonitor') {
    monitorWatchlist();
  }
});

async function monitorWatchlist() {
  chrome.storage.local.get(['watchlist'], async function(result) {
    const watchlist = result.watchlist || [];
    
    for (const address of watchlist) {
      const riskData = await checkAddressRisk(address);
      
      if (riskData.risk_score >= 70) {
        chrome.notifications.create({
          type: 'basic',
          iconUrl: 'icons/icon128.png',
          title: '监控地址风险警报',
          message: `监控地址 ${address.substring(0, 10)}... 风险分数上升至 ${riskData.risk_score}/100`,
          priority: 2
        });
      }
    }
  });
}

// Installation handler
chrome.runtime.onInstalled.addListener((details) => {
  if (details.reason === 'install') {
    // First install
    chrome.storage.local.set({
      protectedCount: 0,
      watchlist: [],
      installedAt: new Date().toISOString()
    });
    
    // Open onboarding page
    chrome.tabs.create({ url: `${API_BASE}?welcome=true` });
  }
});

// BlockGuard Chrome Extension - Content Script
// Detects wallet transactions and provides real-time risk warnings

(function() {
  'use strict';
  
  console.log('BlockGuard content script loaded');
  
  // Inject our script into the page context to intercept wallet calls
  const script = document.createElement('script');
  script.src = chrome.runtime.getURL('injected.js');
  script.onload = function() {
    this.remove();
  };
  (document.head || document.documentElement).appendChild(script);
  
  // Listen for transaction events from injected script
  window.addEventListener('blockguard-transaction-detected', async function(event) {
    const { to, value, from } = event.detail;
    
    console.log('Transaction detected:', { to, value, from });
    
    // Check recipient address risk
    if (to) {
      const riskData = await checkAddressWithBackground(to);
      
      if (riskData && riskData.risk_score >= 50) {
        // Show warning overlay
        showRiskWarningOverlay(riskData, to);
      }
    }
  });
  
  // Check if page contains wallet UI
  const walletSelectors = [
    '.metamask-confirm-page',
    '[data-testid="confirmation-page"]',
    '.transaction-confirm',
    '.send-v2__form'
  ];
  
  function detectWalletUI() {
    for (const selector of walletSelectors) {
      const element = document.querySelector(selector);
      if (element) {
        console.log('Wallet UI detected:', selector);
        monitorTransactionFields();
        break;
      }
    }
  }
  
  // Monitor transaction input fields
  function monitorTransactionFields() {
    const addressInputs = document.querySelectorAll(
      'input[placeholder*="address"], input[placeholder*="地址"], [data-testid="ens-input"]'
    );
    
    addressInputs.forEach(input => {
      input.addEventListener('blur', async function() {
        const address = this.value.trim();
        if (address && (address.startsWith('0x') || address.endsWith('.eth'))) {
          const riskData = await checkAddressWithBackground(address);
          if (riskData && riskData.risk_score >= 30) {
            showInlineWarning(this, riskData);
          }
        }
      });
    });
  }
  
  // Check address risk via background script
  async function checkAddressWithBackground(address) {
    return new Promise((resolve) => {
      chrome.runtime.sendMessage(
        { action: 'checkAddress', address: address },
        response => resolve(response)
      );
    });
  }
  
  // Show inline warning next to input field
  function showInlineWarning(inputElement, riskData) {
    // Remove existing warning
    const existingWarning = inputElement.parentElement.querySelector('.blockguard-inline-warning');
    if (existingWarning) {
      existingWarning.remove();
    }
    
    const warning = document.createElement('div');
    warning.className = 'blockguard-inline-warning';
    warning.style.cssText = `
      margin-top: 8px;
      padding: 10px;
      background: ${riskData.risk_score >= 70 ? '#fee2e2' : '#fef3c7'};
      border-left: 4px solid ${riskData.risk_score >= 70 ? '#ef4444' : '#f59e0b'};
      border-radius: 4px;
      font-size: 13px;
      color: #333;
    `;
    
    warning.innerHTML = `
      <strong>⚠️ BlockGuard警告</strong><br>
      风险分数: ${riskData.risk_score}/100<br>
      ${riskData.reasons && riskData.reasons[0] ? riskData.reasons[0] : ''}
    `;
    
    inputElement.parentElement.insertBefore(warning, inputElement.nextSibling);
  }
  
  // Show full-page warning overlay for high-risk transactions
  function showRiskWarningOverlay(riskData, address) {
    // Check if overlay already exists
    if (document.getElementById('blockguard-overlay')) {
      return;
    }
    
    const overlay = document.createElement('div');
    overlay.id = 'blockguard-overlay';
    overlay.style.cssText = `
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: rgba(0, 0, 0, 0.85);
      z-index: 999999;
      display: flex;
      align-items: center;
      justify-content: center;
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
    `;
    
    const modal = document.createElement('div');
    modal.style.cssText = `
      background: white;
      padding: 30px;
      border-radius: 12px;
      max-width: 500px;
      width: 90%;
      box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
    `;
    
    const levelEmoji = riskData.risk_score >= 70 ? '⛔' : '⚠️';
    const levelColor = riskData.risk_score >= 70 ? '#ef4444' : '#f59e0b';
    
    modal.innerHTML = `
      <div style="text-align: center;">
        <div style="font-size: 64px; margin-bottom: 15px;">${levelEmoji}</div>
        <h2 style="color: ${levelColor}; margin-bottom: 10px;">风险警告</h2>
        <div style="font-size: 36px; font-weight: 700; color: ${levelColor}; margin: 20px 0;">
          ${riskData.risk_score}/100
        </div>
        <p style="color: #666; margin-bottom: 20px;">
          您即将向一个高风险地址转账
        </p>
        
        <div style="background: #f3f4f6; padding: 15px; border-radius: 8px; margin: 20px 0; text-align: left;">
          <strong>风险原因：</strong>
          <ul style="margin: 10px 0; padding-left: 20px;">
            ${(riskData.reasons && riskData.reasons.length > 0) ? riskData.reasons.map(r => `<li>${r}</li>`).join('') : '<li>检测到可疑风险模式</li>'}
          </ul>
        </div>
        
        <p style="color: #666; margin-bottom: 25px;">
          <strong>建议：</strong>${riskData.recommendation || '请仔细核实目标地址'}
        </p>
        
        <div style="display: flex; gap: 10px;">
          <button id="blockguard-cancel" style="
            flex: 1;
            padding: 12px;
            background: ${levelColor};
            color: white;
            border: none;
            border-radius: 6px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
          ">取消转账</button>
          <button id="blockguard-continue" style="
            flex: 1;
            padding: 12px;
            background: #e5e7eb;
            color: #374151;
            border: none;
            border-radius: 6px;
            font-size: 16px;
            cursor: pointer;
          ">我理解风险，继续</button>
        </div>
      </div>
    `;
    
    overlay.appendChild(modal);
    document.body.appendChild(overlay);
    
    // Event listeners
    document.getElementById('blockguard-cancel').addEventListener('click', () => {
      overlay.remove();
      // Try to close wallet modal
      const closeButtons = document.querySelectorAll('[aria-label="Close"], .popover-close, .modal-close');
      if (closeButtons.length > 0) {
        closeButtons[0].click();
      }
    });
    
    document.getElementById('blockguard-continue').addEventListener('click', () => {
      overlay.remove();
    });
    
    // Send notification to background
    chrome.runtime.sendMessage({
      action: 'showNotification',
      data: { address, ...riskData }
    });
  }
  
  // Start monitoring
  detectWalletUI();
  
  // Re-check on DOM changes
  const observer = new MutationObserver(() => {
    detectWalletUI();
  });
  
  observer.observe(document.body, {
    childList: true,
    subtree: true
  });
})();

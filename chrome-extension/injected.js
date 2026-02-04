// BlockGuard - Injected Script
// Runs in page context to intercept Web3 calls

(function() {
  'use strict';
  
  // Intercept ethereum.request calls
  if (window.ethereum) {
    const originalRequest = window.ethereum.request;
    
    window.ethereum.request = function(args) {
      // Detect transaction requests
      if (args.method === 'eth_sendTransaction' || 
          args.method === 'eth_signTransaction') {
        
        const params = args.params[0];
        
        // Emit event to content script
        window.dispatchEvent(new CustomEvent('blockguard-transaction-detected', {
          detail: {
            to: params.to,
            value: params.value,
            from: params.from,
            data: params.data
          }
        }));
      }
      
      return originalRequest.apply(this, arguments);
    };
  }
  
  // Intercept web3.js if present
  if (window.web3 && window.web3.eth) {
    const originalSendTransaction = window.web3.eth.sendTransaction;
    
    window.web3.eth.sendTransaction = function(txObject) {
      window.dispatchEvent(new CustomEvent('blockguard-transaction-detected', {
        detail: {
          to: txObject.to,
          value: txObject.value,
          from: txObject.from,
          data: txObject.data
        }
      }));
      
      return originalSendTransaction.apply(this, arguments);
    };
  }
  
  console.log('BlockGuard injected script active');
})();

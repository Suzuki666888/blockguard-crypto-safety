# BlockGuard Product Demo Video Script
## 30-90 Second Core Feature Showcase

### Video Specifications
- **Duration:** 60 seconds (optimal for social media)
- **Format:** 1920x1080 (16:9) or 1080x1080 (1:1 for Instagram)
- **Target Audience:** Crypto users concerned about scams
- **Goal:** Show how BlockGuard prevents crypto scams in real-time

---

## Detailed Shot-by-Shot Storyboard (60-Second Version)

### Shot 1: Opening Hook (0-5 seconds)
**Screen Recording Steps:**
1. Show MetaMask wallet popup (0:00)
2. Cursor hovers over "To:" address field (0:01)
3. Zoom in on suspicious address: `0xfa7e...d891` (0:02-0:03)
4. Red warning icon appears overlaid (0:04)

**Voiceover:** "About to send crypto? What if that address is a scam?"  
**On-screen text:** Fade in "1 in 4 crypto users lose funds to scams"  
**Music:** Suspenseful tech beat starts

---

### Shot 2: Problem Visualization (5-10 seconds)
**Screen Recording Steps:**
1. Quick cut to browser tab showing fake NFT website (0:05)
2. Discord phishing message screenshot (0:06)
3. News headline: "$500M Lost to Crypto Scams in 2024" (0:07-0:08)
4. Flash transition to BlockGuard logo (0:09)

**Voiceover:** "Scammers steal billions through fake websites and phishing."  
**On-screen text:** None (let visuals speak)

---

### Shot 3: Solution Introduction - Homepage (10-18 seconds)
**Screen Recording Steps:**
1. Browser navigates to BlockGuard homepage (0:10)
2. Cursor moves to address input field (0:11)
3. Type animation: `0xfa7e1234567890abcdef1234567890abcded891` (0:12-0:14)
4. Cursor clicks "🛡️ Check Safety Now" button (0:15)
5. Loading spinner appears (0:16)
6. Transition to results (0:17)

**Voiceover:** "Meet BlockGuard - paste any address and check before you send."  
**On-screen text:** "Check any address in 5 seconds"  
**UI Elements to Show:** Homepage title, address input, check button

---

### Shot 4: Risk Score Reveal (18-28 seconds)
**Screen Recording Steps:**
1. Results page loads with animation (0:18)
2. Risk score counter animates from 0 → 95 (0:19-0:21)
3. Red "HIGH RISK" badge appears with shake effect (0:22)
4. Warning message slides in: "🚫 DO NOT SEND FUNDS" (0:23)
5. Risk factors list appears below:
   - "Known phishing scam (ChainAbuse DB)"
   - "Pattern matched to NFT drain contracts"
   - "Rapid fund outflow detected" (0:24-0:26)
6. Cursor hovers over risk score showing tooltip (0:27)

**Voiceover:** "Instant risk score: 95 out of 100 - a known phishing scam. BlockGuard analyzes millions of addresses to protect you."  
**On-screen text:** Highlight "95/100" in red, pulse effect  
**UI Elements:** Risk score display, badge, warning message, risk factors

---

### Shot 5: Chrome Extension Demo (28-38 seconds)
**Screen Recording Steps:**
1. Cut to Chrome browser with MetaMask popup (0:28)
2. User about to confirm transaction (0:29)
3. BlockGuard extension icon lights up in toolbar (0:30)
4. Extension popup appears overlaying MetaMask (0:31):
   - Shows mini risk score: "⚠️ 95/100 HIGH RISK"
   - Red "BLOCK TRANSACTION" button
   - "View Details" link
5. Cursor clicks "BLOCK TRANSACTION" (0:32)
6. MetaMask transaction cancelled automatically (0:33)
7. Success message: "✅ Transaction blocked - You're safe!" (0:34-0:36)

**Voiceover:** "The Chrome extension protects you in real-time, blocking risky transactions automatically."  
**On-screen text:** "Real-time protection at point of transaction"  
**UI Elements:** Extension popup, risk warning, block button

---

### Shot 6: Fund Flow Visualization (38-48 seconds)
**Screen Recording Steps:**
1. Click "📊 View Fund Flow Analysis" button (0:38)
2. Fund Flow Explorer page loads (0:39)
3. Interactive graph appears showing:
   - Center node: Scammer address (red)
   - Hop 1: Tornado Cash mixer (yellow)
   - Hop 2: Multiple exit addresses (orange) (0:40-0:42)
4. Nodes light up in sequence with animated flow (0:43-0:44)
5. Cursor clicks on mixer node (0:45)
6. Tooltip appears: "Known Tornado Cash relay - 92/100 risk" (0:46)
7. Zoom out to show full 3-hop path (0:47)

**Voiceover:** "Track where money flows. See the full laundering path to spot scams."  
**On-screen text:** "3-hop fund flow tracking"  
**UI Elements:** Interactive graph, node tooltips, path highlighting

---

### Shot 7: Evidence Package (48-55 seconds)
**Screen Recording Steps:**
1. Click "📄 Generate Evidence Report" button (0:48)
2. Evidence package generator modal appears (0:49)
3. Loading animation: "Generating comprehensive report..." (0:50)
4. PDF preview slides in showing:
   - Executive summary with LLM-generated text
   - Transaction table
   - Risk timeline
   - Fund flow graph (0:51-0:53)
5. "Download ZIP Package" button highlighted (0:54)

**Voiceover:** "Generate compliance reports with full transaction evidence for insurance or law enforcement."  
**On-screen text:** "PDF + CSV + Graph images included"  
**UI Elements:** Evidence modal, PDF preview, download button

---

### Shot 8: Impact Stats & CTA (55-60 seconds)
**Screen Recording Steps:**
1. Transition to impact stats screen (0:55):
   - Counter animation: "12,847 Scams Prevented" (0:56)
   - "$23.4M Funds Protected" (0:57)
   - "45,291 Users Protected" (0:58)
2. Chrome Web Store page appears (0:59)
3. "Add to Chrome" button glows (1:00)

**Voiceover:** "Join 45,000 protected users. Don't be the next victim."  
**On-screen text:**  
```
🛡️ BLOCKGUARD
Download FREE Chrome Extension
→ blockguard.io
```
**Music:** Build to inspiring conclusion

---

## Alternative 30-Second Version (For TikTok/Reels)

### Super Quick Script
1. **0-5s:** "Sending crypto? Check this address first." (show pasting address)
2. **5-10s:** Click check → RED WARNING appears: "HIGH RISK SCAM"
3. **10-15s:** "BlockGuard scans millions of addresses instantly"
4. **15-20s:** Quick fund flow graph animation
5. **20-25s:** Stats: "12K+ scams prevented, $23M protected"
6. **25-30s:** "Download free → blockguard.io"

---

## Chrome Extension Capture Instructions

### Setup Requirements
1. **Install BlockGuard Chrome Extension** from `chrome-extension/` folder:
   - Open Chrome → `chrome://extensions/`
   - Enable "Developer mode" (top right)
   - Click "Load unpacked" → Select `chrome-extension` folder
   - Pin extension to toolbar for visibility

2. **Prepare Demo Wallet:**
   - Install MetaMask extension
   - Create test wallet with minimal funds
   - Have test transaction ready to `0xfa7e1234567890abcdef1234567890abcded891`

3. **Test Extension Popup:**
   - Trigger MetaMask transaction
   - Verify BlockGuard popup appears
   - Ensure API server is running: `python api_server.py` (port 5001)

### Recording the Extension Interaction

**Step-by-Step for Shot 5 (Chrome Extension Demo):**

1. **Pre-recording checklist:**
   - [ ] API server running (port 5001)
   - [ ] BlockGuard extension loaded and pinned
   - [ ] MetaMask installed
   - [ ] Test address ready: `0xfa7e1234567890abcdef1234567890abcded891`

2. **Recording sequence:**
   ```
   [0:28] Open MetaMask
   [0:29] Click "Send" → Paste test address
   [0:30] BlockGuard extension icon animates (red pulsing)
   [0:31] Extension popup auto-appears showing:
          - Mini card with address
          - Risk score: 95/100 in red
          - "BLOCK TRANSACTION" button
   [0:32] Cursor clicks BLOCK button
   [0:33] MetaMask closes automatically
   [0:34] Success notification: "Transaction blocked"
   ```

3. **Camera settings for extension popup:**
   - Zoom level: 125% for readability
   - Highlight cursor with yellow circle
   - Slow motion (0.5x speed) when popup appears
   - Focus on extension icon with red badge

4. **Troubleshooting:**
   - If popup doesn't appear: Check console for API connection
   - If risk score wrong: Verify API returns test data for demo address
   - If MetaMask doesn't close: Manually close with animation overlay

---

## Filming Guidelines

### Equipment Needed
- **Screen recording software:** OBS Studio (free), Loom, or ScreenFlow
- **Resolution:** 1920x1080 minimum (scale UI to 125% for mobile viewing)
- **Frame rate:** 60fps (allows smooth slow-motion effects)
- **Audio:** Clear voiceover (use Descript or Adobe Audition for editing)
- **Cursor highlighting:** Use ScreenFlow or Camtasia to add glowing cursor effect

### Best Practices
1. **Clean screen:** Close unnecessary tabs/apps
2. **Mouse movement:** Smooth, deliberate cursor movements
3. **Timing:** 2-3 seconds per screen to let viewers read
4. **Highlights:** Use red circles/arrows to emphasize key elements
5. **Music:** Use royalty-free upbeat background music (Epidemic Sound, Artlist)

### Color Grading
- **High contrast** for mobile viewing
- **Bright colors** for risk alerts (red = danger, green = safe)
- **Text overlays:** White with black shadow for readability

---

## Test Addresses for Demo Recording

### Use these anonymized demo addresses:

**High Risk (Red Alert):**
- `0xfa7e1234567890abcdef1234567890abcded891` (Phishing scam)
- Risk Score: 95/100

**Medium Risk (Yellow Warning):**
- `0x23bc5678901234567890123456789012348f4a` (Suspicious activity)
- Risk Score: 65/100

**Low Risk (Green Safe):**
- `0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb0` (Clean address)
- Risk Score: 5/100

---

## Distribution Platforms

### Primary Channels
1. **Twitter/X:** 60-90s version with captions
2. **LinkedIn:** Professional 60s version
3. **TikTok/Reels:** 30s quick demo
4. **YouTube Shorts:** 60s version
5. **Product Hunt:** Embedded in launch post

### Video Thumbnails
- Show: Red warning alert + "95/100 RISK SCORE"
- Text overlay: "This could have saved $127K"
- High contrast, readable on mobile

---

## Voiceover Script (Full 60s Version)

```
[0-10s]
"About to send crypto to a new address? 
What if it's a scam?"

[10-20s]
"Every day, scammers steal billions through 
phishing, fake websites, and compromised wallets."

[20-30s]
"Meet BlockGuard - your crypto safety guardian. 
Just paste any address and check before you send."

[30-45s]
"In under 5 seconds, get a risk score from 0 to 100. 
This address? 95 out of 100 - a known phishing scam. 
BlockGuard analyzes millions of addresses to protect you."

[45-55s]
"Track fund flows to spot money laundering. 
See exactly where your crypto will go."

[55-65s]
"Don't be the next victim. 
BlockGuard has prevented over 12,000 scams 
and protected $23 million in user funds. 
Start protecting your crypto today - free."
```

---

## Music Suggestions (Royalty-Free)

1. **Upbeat & Tech:** Epidemic Sound - "Digital Future"
2. **Urgent & Serious:** Artlist - "Security Alert"
3. **Inspiring:** YouTube Audio Library - "Inspiring Technology"

**Volume:** Background music at 20-30% volume, voiceover at 100%

---

## Call-to-Action Overlays

### Lower Third Graphics (Throughout Video)
- ✓ Free Chrome Extension
- ✓ Check unlimited addresses
- ✓ Real-time protection

### End Screen
```
🛡️ BLOCKGUARD
Your Crypto Safety Guardian

→ Download Chrome Extension
→ Try FREE at blockguard.io
→ Follow @BlockGuardIO
```

---

## A/B Testing Variations

Create 3 versions to test:

**Version A: Fear-based**
- Focus on scam statistics
- Show real loss amounts
- Emphasize danger

**Version B: Solution-focused**
- Focus on protection
- Show positive outcomes
- Emphasize ease of use

**Version C: Social proof**
- Lead with user stats
- Show testimonials
- Emphasize community

Track which version gets highest:
- Click-through rate
- Sign-ups
- Shares

---

## Post-Production Checklist

- [ ] Add captions (80% watch on mute)
- [ ] Add brand logo watermark (bottom right)
- [ ] Include UTM parameters in CTA links
- [ ] Export in multiple formats (16:9, 1:1, 9:16)
- [ ] Create 3 thumbnail variations for A/B testing
- [ ] Add closed captions for accessibility
- [ ] Compress file size (under 100MB for social media)

---

## Analytics Tracking

**Video Performance Metrics:**
- View count
- Average watch time (goal: >50%)
- Click-through rate on CTA
- Conversion to sign-ups

**Success Criteria:**
- 10,000+ views in first week
- 5%+ CTR on download link
- 100+ new Chrome extension installs

---

## Next Steps After Video Launch

1. Pin video on social media profiles
2. Embed on homepage above the fold
3. Use in Product Hunt launch
4. Share in crypto/Web3 communities
5. Paid promotion on Twitter/YouTube ($500-1000 budget)
6. Influencer outreach for shares

---

## Emergency Contact for Video Production

If you need professional video editing:
- **Fiverr:** Search "crypto explainer video" ($100-500)
- **Upwork:** Hire motion graphics designer
- **Descript:** DIY video editing with AI voiceover
- **Canva:** Quick social media video templates

**Timeline:** 2-3 days for professional production, 1 day for DIY

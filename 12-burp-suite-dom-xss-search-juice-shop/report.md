# Technical Report — DOM XSS in Search Bar (OWASP Juice Shop)

## Summary
A **DOM-based Cross-Site Scripting (DOM XSS)** vulnerability was identified and reproduced in the search bar of OWASP Juice Shop (`http://localhost:3000/#/search?q=`). The `q` parameter is reflected and interpreted as HTML in the browser, allowing arbitrary JavaScript execution on the client side.

## Steps to Reproduce

1. **Environment Setup**
   - Verified that the Docker service was running (`sudo systemctl status docker`).
   - After confirming no existing container was present (`sudo docker ps -a` returned empty), created and launched `juice-shop`:
     ```bash
     sudo docker run -d --name juice-shop -p 127.0.0.1:3000:3000 bkimminich/juice-shop
     ```
   - Evidence: `screenshots/01-docker-status-running.jpg` and `screenshots/02-juice-shop-container-up.jpg`.

2. **Baseline Search**
   - Opened `http://localhost:3000` in Burp Suite's built-in browser and searched for `apple`.
   - Resulting URL: `http://localhost:3000/#/search?q=apple` (3 results returned).
   - Evidence: `screenshots/03-baseline-search-apple.png`.

3. **Payload Injection & Execution**
   - Entered the following payload into the search bar:
     ```html
     <iframe src="javascript:alert('XSS')">
     ```
   - Evidence before submission: `screenshots/04-payload-typed-in-search.png`.
   - Upon submitting the search, the URL updated to `http://localhost:3000/#/search?q=<iframe%20src%3D"javascript:alert('XSS')">` and the browser triggered the popup `localhost:3000 says XSS`.
   - Evidence: `screenshots/05-dom-xss-alert-executed.png`.
   - After dismissing the dialog, the empty `<iframe>` border remained rendered next to `Search Results -` along with `No results found`.
   - Evidence: `screenshots/06-iframe-rendered-no-results.png`.

4. **Burp Suite Traffic Analysis**
   - In `Proxy > HTTP history`, reviewed the requests triggered during the search, notably `GET /rest/products/search?q=` (returning `304 Not Modified`) and `GET /api/Quantitys/`.
   - The server returned standard headers (`Access-Control-Allow-Origin: *`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`), without a strict `Content-Security-Policy` blocking inline scripts or `javascript:` URIs.
   - Evidence: `screenshots/07-burp-http-history-search.png`.

## Impact
In a real-world application lacking modern defenses, an attacker could send a crafted link to an authenticated user to execute arbitrary JavaScript in their browser (e.g., stealing tokens accessible to JS, reading on-screen data, or performing actions on the victim's behalf).

## Remediation
- **Output Encoding / Sanitization:** Properly escape or sanitize all user-supplied input before inserting it into the DOM (avoid bypassing the framework's built-in sanitization).
- **Content Security Policy (CSP):** Implement a restrictive `Content-Security-Policy` header to block inline scripts and `javascript:` URIs.
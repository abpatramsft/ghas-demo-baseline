# GHAS Demo Application

> ⚠️ **WARNING: This application is intentionally vulnerable. DO NOT deploy to production.**

A deliberately insecure Python (Flask) + React application designed to demonstrate **GitHub Advanced Security (GHAS)** features including CodeQL analysis, secret scanning, Dependabot alerts, and dependency review.

---

## 🏗️ Application Structure

```
├── backend/             # Python Flask API
│   ├── app.py           # Main application with intentional vulnerabilities
│   ├── config.py        # Configuration with hardcoded secrets
│   ├── requirements.txt # Outdated/vulnerable Python dependencies
│   └── utils/
│       └── crypto.py    # Weak cryptographic implementations
├── frontend/            # React SPA
│   ├── package.json     # Outdated/vulnerable npm dependencies
│   └── src/
│       ├── App.js
│       └── components/
│           ├── LoginForm.js   # Client-side vulnerabilities
│           ├── Dashboard.js   # XSS vulnerabilities
│           └── AdminPanel.js  # eval() and no auth checks
└── .github/
    ├── workflows/
    │   ├── codeql.yml            # CodeQL analysis workflow
    │   └── dependency-review.yml # PR dependency review
    └── dependabot.yml            # Automated dependency updates
```

---

## 🔍 What Can Be Demonstrated

### 1. CodeQL Code Scanning
The following vulnerability classes are embedded and will be detected by CodeQL:

| Vulnerability | Location | CodeQL Query ID |
|---|---|---|
| **SQL Injection** | `backend/app.py` (login, search, register) | `py/sql-injection` |
| **Command Injection** | `backend/app.py` (ping, dns_lookup) | `py/command-line-injection` |
| **Path Traversal** | `backend/app.py` (read_file) | `py/path-injection` |
| **Server-Side Request Forgery (SSRF)** | `backend/app.py` (fetch_url) | `py/ssrf` |
| **Reflected XSS** | `backend/app.py` (greet) | `py/reflective-xss` |
| **Open Redirect** | `backend/app.py` (open_redirect) | `py/url-redirection` |
| **Insecure Deserialization** | `backend/app.py` (pickle.loads, yaml.load) | `py/unsafe-deserialization` |
| **Weak Cryptography (MD5/SHA1)** | `backend/utils/crypto.py` | `py/weak-cryptographic-algorithm` |
| **AES-ECB Mode** | `backend/utils/crypto.py` | `py/ecb-encryption` |
| **XSS via dangerouslySetInnerHTML** | `frontend/src/components/Dashboard.js` | `js/xss` |
| **eval() Usage** | `frontend/src/components/AdminPanel.js` | `js/eval-call` |
| **Clear-text Storage of Sensitive Data** | `frontend/src/components/LoginForm.js` | `js/clear-text-storage-of-sensitive-data` |

### 2. Secret Scanning
The following secret patterns are embedded for Secret Scanning to detect:

| Secret Type | Location |
|---|---|
| GitHub Personal Access Token | `backend/app.py` |
| AWS Access Key ID & Secret | `backend/app.py` |
| Database Connection Strings | `backend/config.py` |
| Webhook URLs with tokens | `backend/config.py` |
| Hardcoded API keys in config | `backend/config.py` |
| Payment processor keys in source | `backend/config.py` |
| Hardcoded Passwords | `backend/app.py`, `backend/config.py` |
| Frontend Hardcoded Credentials | `frontend/src/components/LoginForm.js` |

### 3. Dependabot Alerts
Both `requirements.txt` and `package.json` use **intentionally outdated versions** with known CVEs:

**Python (backend/requirements.txt):**
- `flask==2.0.1` — multiple known vulnerabilities
- `pyyaml==5.3.1` — arbitrary code execution
- `jinja2==2.11.3` — XSS vulnerabilities
- `urllib3==1.26.4` — CRLF injection
- `pillow==8.1.0` — multiple CVEs
- `cryptography==3.3.2` — various issues
- `paramiko==2.7.2` — security issues

**JavaScript (frontend/package.json):**
- `axios==0.21.1` — SSRF vulnerability
- `lodash==4.17.20` — prototype pollution
- `serialize-javascript==4.0.0` — XSS
- `node-forge==0.9.0` — multiple CVEs
- `marked==1.2.0` — ReDoS
- `express==4.17.1` — various CVEs

### 4. Dependency Review (PR Workflow)
The `.github/workflows/dependency-review.yml` workflow runs on PRs to flag:
- New dependencies with known vulnerabilities
- License compliance issues
- Dependency version changes introducing CVEs

### 5. Security Overview Dashboard
Once GHAS is enabled, the **Security** tab will show:
- Code scanning alerts grouped by severity (Critical, High, Medium, Low)
- Secret scanning alerts with remediation guidance
- Dependabot alerts with auto-fix PR suggestions
- Security overview across the repository

---

## 🚀 How to Use for Demos

### Enable GHAS Features
1. Go to **Settings → Code security and analysis**
2. Enable:
   - **Dependency graph**
   - **Dependabot alerts**
   - **Dependabot security updates**
   - **Code scanning** (CodeQL)
   - **Secret scanning**
   - **Push protection**

### Trigger CodeQL Analysis
- Push to `main` — CodeQL runs automatically via the workflow
- Create a PR — CodeQL runs and annotates findings inline
- View results in **Security → Code scanning alerts**

### Demo Secret Scanning
- Navigate to **Security → Secret scanning alerts**
- Show how secrets are detected and categorized
- Demonstrate push protection by trying to push new secrets

### Demo Dependabot
- Check **Security → Dependabot alerts** for CVE notifications
- Show auto-generated fix PRs
- Demo dependency review on PRs

### Demo Fix Workflow
1. Pick a CodeQL alert (e.g., SQL injection)
2. Create a branch with the fix (use parameterized queries)
3. Open a PR — show how the alert is resolved
4. Merge and confirm the alert closes

---

## 📊 Expected Alert Counts

| GHAS Feature | Expected Alerts |
|---|---|
| CodeQL (Python) | ~15-20 alerts |
| CodeQL (JavaScript) | ~5-8 alerts |
| Secret Scanning | ~8-12 alerts |
| Dependabot | ~15-25 alerts |

---

## 🛡️ GHAS Features Checklist

- [x] **CodeQL Analysis** — Workflow configured for Python + JavaScript
- [x] **Secret Scanning** — Embedded secrets in multiple formats
- [x] **Dependabot Alerts** — Outdated dependencies with known CVEs
- [x] **Dependabot Config** — Auto-update for pip, npm, and GitHub Actions
- [x] **Dependency Review** — PR workflow to catch new vulnerable dependencies
- [x] **Push Protection** — Can be demonstrated by attempting to push new secrets
- [x] **Security Overview** — Dashboard aggregating all findings
- [x] **Alert Management** — Dismiss, fix, or create issues from alerts

---

## 📝 License

This project is for **educational and demonstration purposes only**.

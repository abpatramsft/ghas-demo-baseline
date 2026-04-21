"""
Application configuration.
Contains intentional security issues for GHAS demonstration.
"""

# VULNERABILITY: Hardcoded secrets (Secret Scanning)
DATABASE_URL = "postgresql://admin:SuperSecret123!@db.example.com:5432/production"
REDIS_URL = "redis://:password123@cache.example.com:6379/0"

# VULNERABILITY: Webhook URL with token (Secret Scanning demo)
SLACK_WEBHOOK = "https://hooks.example.com/services/T00000000/B00000000/abcdef123456"

# VULNERABILITY: API keys hardcoded in config
SENDGRID_API_KEY = "sendgrid-api-key-fake-value-for-demo-purposes-only"

# VULNERABILITY: Payment processor keys in source code
STRIPE_SECRET_KEY = "stripe_secret_key_demo_value_not_real"
STRIPE_PUBLISHABLE_KEY = "stripe_pub_key_demo_value_not_real"

# VULNERABILITY: JWT secret that's too simple
JWT_SECRET = "secret"
JWT_ALGORITHM = "HS256"

# VULNERABILITY: Insecure configuration
SESSION_CONFIG = {
    "SESSION_COOKIE_SECURE": False,
    "SESSION_COOKIE_HTTPONLY": False,
    "SESSION_COOKIE_SAMESITE": None,
    "PERMANENT_SESSION_LIFETIME": 999999999,
}

# VULNERABILITY: Overly permissive CORS
CORS_CONFIG = {
    "origins": "*",
    "methods": ["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"],
    "allow_headers": "*",
}

DEBUG = True
TESTING = False

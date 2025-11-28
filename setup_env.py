"""
Helper script to create .env file from .env.example
"""
import shutil
from pathlib import Path

def create_env_file():
    """Create .env file from template if it doesn't exist"""
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if env_file.exists():
        print(".env file already exists. Skipping creation.")
        return
    
    if env_example.exists():
        shutil.copy(env_example, env_file)
        print(".env file created from .env.example")
        print("Please update .env with your actual configuration values.")
    else:
        # Create a basic .env file
        env_content = """# Database Configuration
POSTGRES_SERVER=localhost
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=community_db
DATABASE_URL=postgresql://postgres:postgres@localhost/community_db

# Security
SECRET_KEY=your-secret-key-change-in-production-use-openssl-rand-hex-32
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS Origins (comma-separated)
BACKEND_CORS_ORIGINS=http://localhost:3000,http://localhost:8000

# Stripe Configuration (for your friend)
STRIPE_SECRET_KEY=sk_test_your_stripe_secret_key
STRIPE_PUBLISHABLE_KEY=pk_test_your_stripe_publishable_key
STRIPE_WEBHOOK_SECRET=whsec_your_webhook_secret

# Project Settings
PROJECT_NAME=Community Backend
API_V1_STR=/api/v1
"""
        env_file.write_text(env_content)
        print(".env file created with default values.")
        print("Please update .env with your actual configuration values.")

if __name__ == "__main__":
    create_env_file()


# Gmail API Login Alert System

A production-ready FastAPI application that sends automated login alert emails using the Gmail API with OAuth 2.0 authentication.

## 🚀 Features

- **Gmail API Integration**: Send emails through Gmail API (not SMTP)
- **OAuth 2.0 Authentication**: Secure authentication without passwords
- **FastAPI Framework**: Modern, fast, and async Python web framework
- **Layered Architecture**: Clean separation of concerns (Controllers → Services → API)
- **Feature-based Organization**: Each feature has its own module
- **Production Ready**: Logging, error handling, and configuration management
- **Automatic Documentation**: Interactive API docs at `/docs`

## 📋 Prerequisites

1. **Google Cloud Console Setup**
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project or select existing one
   - Enable Gmail API:
     - Navigate to "APIs & Services" → "Library"
     - Search for "Gmail API"
     - Click "Enable"
   - Create OAuth 2.0 Credentials:
     - Go to "APIs & Services" → "Credentials"
     - Click "Create Credentials" → "OAuth client ID"
     - Application type: "Desktop app"
     - Name it (e.g., "Gmail Login Alert")
     - Download the JSON file
     - Rename it to `credentials.json` and place in project root

2. **Python Requirements**
   - Python 3.8 or higher
   - pip package manager

## 🔧 Installation

### 1. Clone or Navigate to Project
```bash
cd c:\Developer\Gmail-api
```

### 2. Create Virtual Environment
```bash
python -m venv venv
```

### 3. Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure Environment
```bash
# Copy example environment file
copy .env.example .env

# Edit .env with your settings (already pre-configured)
```

### 6. Add Google Credentials
- Place your downloaded `credentials.json` in the project root directory
- First run will generate `token.json` automatically

## 🏃 Running the Application

### Start the Server
```bash
python -m src.main
```

Or using uvicorn directly:
```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

The server will start at: `http://localhost:8000`

### First Run - OAuth Authorization
On the first run, a browser window will open asking you to:
1. Sign in with your Gmail account (takawaleaditya7@gmail.com)
2. Grant permissions to send emails
3. A `token.json` file will be created automatically
4. Future runs will use this token (no browser popup)

## 📚 API Endpoints

### 1. Health Check
```http
GET /auth/health
```

### 2. Test Email (Verify Setup)
```http
GET /auth/test-email
```
Sends a test email to verify Gmail API is working correctly.

### 3. User Login (Trigger Alert)
```http
POST /auth/login
Content-Type: application/json

{
  "user_email": "user@example.com"
}
```

**Example Response:**
```json
{
  "success": true,
  "message": "Login successful",
  "user_email": "user@example.com",
  "alert_sent": true,
  "email_message_id": "18d4f9c2e8f1234a",
  "timestamp": "2025-12-19T10:30:45.123456"
}
```

### 4. Interactive Documentation
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 🎯 Usage Examples

### Python Example (Direct Function Call)
```python
from src.services.gmail import send_login_alert

# Send login alert
response = send_login_alert("user@example.com")
print(f"Email sent! Message ID: {response['id']}")
```

### cURL Example
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"user_email": "user@example.com"}'
```

### JavaScript/Frontend Example
```javascript
async function sendLoginAlert(userEmail) {
  const response = await fetch('http://localhost:8000/auth/login', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      user_email: userEmail
    })
  });
  
  const data = await response.json();
  console.log('Alert sent:', data);
}

// Usage
sendLoginAlert('user@example.com');
```

## 📁 Project Structure

```
Gmail-api/
├── src/
│   ├── api/                    # API Layer (Controllers & Routes)
│   │   └── auth/              # Authentication feature
│   │       ├── auth_controller.py
│   │       ├── auth_service.py
│   │       └── auth_router.py
│   ├── services/              # Business Logic Layer
│   │   └── gmail/            # Gmail service
│   │       └── gmail_service.py
│   ├── config/               # Configuration
│   │   └── settings.py
│   ├── utils/                # Utilities
│   │   └── logger.py
│   ├── middleware/           # Middleware
│   └── main.py              # Application entry point
├── credentials.json          # OAuth 2.0 credentials (from Google)
├── token.json               # Generated access token (auto-created)
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## 🔐 Security Notes

1. **Never commit credentials:**
   - `credentials.json` (contains OAuth client secret)
   - `token.json` (contains access token)
   - `.env` (contains configuration)

2. **Production deployment:**
   - Use environment variables for sensitive data
   - Implement proper authentication/authorization
   - Configure CORS appropriately
   - Use HTTPS/TLS

## 🛠️ Configuration

Edit `.env` file to customize:

```env
# Gmail Configuration
GMAIL_SENDER_EMAIL=takawaleaditya7@gmail.com
GMAIL_RECEIVER_EMAIL=adityatakawale8@gmail.com

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=True
```

## 🧪 Testing

### Test Gmail API Connection
```bash
# Using the test endpoint
curl http://localhost:8000/auth/test-email
```

### Test Login Alert
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"user_email": "test@example.com"}'
```

## 📝 Email Template

**Subject:** Login Alert

**Body:**
```
You have successfully logged into your account.

Login Details:
- Email: {user_email}
- Time: {timestamp}
- IP: [Not tracked for privacy]

If this wasn't you, please secure your account immediately.

---
This is an automated message from Gmail API Login Alert System
```

## 🔧 Troubleshooting

### Issue: "credentials.json not found"
**Solution:** Download OAuth credentials from Google Cloud Console and place in project root.

### Issue: "Token has been expired or revoked"
**Solution:** Delete `token.json` and restart the application. Browser will open for re-authentication.

### Issue: "Access blocked: This app's request is invalid"
**Solution:** 
1. Add test users in Google Cloud Console → OAuth consent screen
2. Or publish the app (for public use)

### Issue: "Insufficient Permission"
**Solution:** Ensure Gmail API is enabled in Google Cloud Console.

## 🚀 Deployment

### Using Docker (Future Enhancement)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Environment Variables for Production
```bash
export GMAIL_SENDER_EMAIL=your-email@gmail.com
export GMAIL_RECEIVER_EMAIL=receiver@gmail.com
export DEBUG=False
```

## 📊 Monitoring & Logs

Logs are output to console with timestamps:
```
2025-12-19 10:30:45 - src.services.gmail.gmail_service - INFO - Gmail API service initialized successfully
2025-12-19 10:31:02 - src.services.gmail.gmail_service - INFO - Sending login alert for user: user@example.com
2025-12-19 10:31:03 - src.services.gmail.gmail_service - INFO - Email sent successfully. Message ID: 18d4f9c2e8f1234a
```

## 🤝 Integration Examples

### Flask Integration
```python
from flask import Flask, request
from src.services.gmail import send_login_alert

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    user_email = request.json.get('email')
    # Your authentication logic here
    send_login_alert(user_email)
    return {'message': 'Login successful'}
```

### Django Integration
```python
# views.py
from django.http import JsonResponse
from src.services.gmail import send_login_alert

def login_view(request):
    user_email = request.POST.get('email')
    # Your authentication logic here
    send_login_alert(user_email)
    return JsonResponse({'message': 'Login successful'})
```

## 📖 Additional Resources

- [Gmail API Documentation](https://developers.google.com/gmail/api)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [OAuth 2.0 Guide](https://developers.google.com/identity/protocols/oauth2)

## 📧 Configuration Details

**Current Setup:**
- Sender: takawaleaditya7@gmail.com (Primary Gmail - Authenticated)
- Receiver: adityatakawale8@gmail.com (Secondary Email - Alert Destination)

The email will appear in the **Sent folder** of takawaleaditya7@gmail.com.

## ✅ Checklist

- [x] FastAPI framework
- [x] Gmail API integration (OAuth 2.0)
- [x] Layered architecture
- [x] Feature-based organization
- [x] Production-ready logging
- [x] Error handling
- [x] Configuration management
- [x] Interactive API documentation
- [x] Email appears in Sent folder
- [x] Clean, commented code

---

**Built with ❤️ using FastAPI and Gmail API**

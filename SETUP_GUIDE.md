# Quick Setup Guide

## Google Cloud Console Setup (5 minutes)

### Step 1: Create Project
1. Go to https://console.cloud.google.com/
2. Click "Select a project" → "New Project"
3. Name: "Gmail Login Alert"
4. Click "Create"

### Step 2: Enable Gmail API
1. In the dashboard, click "APIs & Services" → "Library"
2. Search for "Gmail API"
3. Click on it and press "ENABLE"

### Step 3: Create OAuth Credentials
1. Go to "APIs & Services" → "Credentials"
2. Click "CREATE CREDENTIALS" → "OAuth client ID"
3. If prompted, configure OAuth consent screen:
   - User Type: "External" (or Internal if G Suite)
   - App name: "Gmail Login Alert"
   - User support email: your-email@gmail.com
   - Scopes: Add "gmail.send"
   - Test users: Add takawaleaditya7@gmail.com
   - Save and continue
4. Create OAuth client ID:
   - Application type: "Desktop app"
   - Name: "Gmail Alert Client"
   - Click "CREATE"
5. Download JSON file
6. Rename to `credentials.json`
7. Place in `c:\Developer\Gmail-api\`

### Step 4: Add Test User (Important!)
1. Go to "OAuth consent screen"
2. Scroll to "Test users"
3. Click "ADD USERS"
4. Add: takawaleaditya7@gmail.com
5. Save

## Local Setup (2 minutes)

### 1. Install Python Dependencies
```powershell
cd c:\Developer\Gmail-api
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Create .env file
```powershell
copy .env.example .env
```

### 3. Verify credentials.json exists
```powershell
# Should see credentials.json in the directory
dir credentials.json
```

## First Run

### 1. Start the server
```powershell
python -m src.main
```

### 2. Authorize the app
- Browser will automatically open
- Sign in with takawaleaditya7@gmail.com
- Click "Allow" to grant permissions
- token.json will be created automatically
- Server will start at http://localhost:8000

### 3. Test the setup
Visit: http://localhost:8000/auth/test-email

## Send Your First Alert

### Option 1: Using API Docs
1. Go to http://localhost:8000/docs
2. Expand "POST /auth/login"
3. Click "Try it out"
4. Enter: `{"user_email": "test@example.com"}`
5. Click "Execute"

### Option 2: Using cURL
```powershell
curl -X POST "http://localhost:8000/auth/login" -H "Content-Type: application/json" -d '{\"user_email\": \"test@example.com\"}'
```

### Option 3: Using Python Code
```python
from src.services.gmail import send_login_alert
send_login_alert("test@example.com")
```

## Verify Email Sent

1. Check adityatakawale8@gmail.com inbox
2. Check takawaleaditya7@gmail.com Sent folder

✅ If you see the email in both places, setup is complete!

## Common Issues

### "credentials.json not found"
- Download OAuth credentials from Google Cloud Console
- Place in c:\Developer\Gmail-api\
- Rename to exactly `credentials.json`

### "Access blocked"
- Add your email as test user in OAuth consent screen
- Wait a few minutes for changes to propagate

### "Token expired"
- Delete token.json
- Restart server
- Re-authorize in browser

## Next Steps

- Integrate with your web application
- Customize email template in [gmail_service.py](src/services/gmail/gmail_service.py)
- Add more features (2FA, IP tracking, etc.)

---

**Ready to use! 🎉**

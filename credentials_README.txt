⚠️ IMPORTANT: credentials.json FILE NEEDED ⚠️

You need to download credentials.json from Google Cloud Console before running the app.

Quick Steps:
1. Go to: https://console.cloud.google.com/
2. Select your project (or create one)
3. Enable Gmail API (APIs & Services → Library → Search "Gmail API" → Enable)
4. Create OAuth credentials:
   - Go to: APIs & Services → Credentials
   - Click "CREATE CREDENTIALS" → "OAuth client ID"
   - Configure consent screen if prompted:
     * User Type: External
     * App name: "Gmail Login Alert"
     * User support email: takawaleaditya7@gmail.com
     * Scopes: Add "gmail.send"
     * Test users: Add takawaleaditya7@gmail.com
   - Application type: "Desktop app"
   - Name: "Gmail Alert Client"
   - Click "CREATE"
   - Download the JSON file
5. Rename it to "credentials.json"
6. Place it in: C:\Developer\Gmail-api\credentials.json

Then run: python -m src.main

The app will open a browser for you to authorize (one-time only).
After authorization, a token.json file will be created automatically.

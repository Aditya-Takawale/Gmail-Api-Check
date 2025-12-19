"""
Gmail Service
Handles Gmail API authentication and email sending operations
"""

import os
import base64
from email.mime.text import MIMEText
from typing import Optional
from datetime import datetime

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from src.config import settings
from src.utils import get_logger


logger = get_logger(__name__)


class GmailService:
    """
    Gmail API Service Handler
    Manages authentication and email sending via Gmail API
    """
    
    def __init__(self):
        """Initialize Gmail service with OAuth 2.0 credentials"""
        self.credentials: Optional[Credentials] = None
        self.service = None
        self._authenticate()
    
    def _authenticate(self) -> None:
        """
        Authenticate with Gmail API using OAuth 2.0
        
        Process:
        1. Check for existing token.json
        2. Refresh token if expired
        3. Generate new token from credentials.json if needed
        4. Build Gmail API service
        """
        try:
            # Check if token.json exists
            if os.path.exists(settings.gmail_token_file):
                logger.info("Loading existing credentials from token.json")
                self.credentials = Credentials.from_authorized_user_file(
                    settings.gmail_token_file, 
                    settings.gmail_scopes
                )
            
            # Refresh or generate credentials
            if not self.credentials or not self.credentials.valid:
                if self.credentials and self.credentials.expired and self.credentials.refresh_token:
                    logger.info("Refreshing expired credentials")
                    self.credentials.refresh(Request())
                else:
                    logger.info("Generating new credentials from credentials.json")
                    if not os.path.exists(settings.gmail_credentials_file):
                        raise FileNotFoundError(
                            f"credentials.json not found. Please download it from Google Cloud Console."
                        )
                    
                    flow = InstalledAppFlow.from_client_secrets_file(
                        settings.gmail_credentials_file, 
                        settings.gmail_scopes
                    )
                    self.credentials = flow.run_local_server(port=0)
                
                # Save credentials for next run
                with open(settings.gmail_token_file, 'w') as token:
                    token.write(self.credentials.to_json())
                logger.info("Credentials saved to token.json")
            
            # Build Gmail API service
            self.service = build('gmail', 'v1', credentials=self.credentials)
            logger.info("Gmail API service initialized successfully")
            
        except FileNotFoundError as e:
            logger.error(f"Credentials file not found: {e}")
            raise
        except Exception as e:
            logger.error(f"Authentication failed: {e}")
            raise
    
    def create_message(
        self, 
        to: str, 
        subject: str, 
        body: str,
        from_email: Optional[str] = None
    ) -> dict:
        """
        Create an email message in RFC 2822 format
        
        Args:
            to: Recipient email address
            subject: Email subject
            body: Email body (plain text)
            from_email: Sender email (defaults to authenticated account)
            
        Returns:
            Dictionary with base64url encoded email
        """
        if from_email is None:
            from_email = settings.gmail_sender_email
        
        message = MIMEText(body)
        message['to'] = to
        message['from'] = from_email
        message['subject'] = subject
        
        # Encode message
        raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
        
        return {'raw': raw_message}
    
    def send_email(
        self, 
        to: str, 
        subject: str, 
        body: str,
        from_email: Optional[str] = None
    ) -> dict:
        """
        Send an email using Gmail API
        
        Args:
            to: Recipient email address
            subject: Email subject
            body: Email body (plain text)
            from_email: Sender email (defaults to authenticated account)
            
        Returns:
            API response with message ID and thread ID
            
        Raises:
            HttpError: If Gmail API request fails
        """
        try:
            message = self.create_message(to, subject, body, from_email)
            
            # Send the email
            sent_message = self.service.users().messages().send(
                userId='me', 
                body=message
            ).execute()
            
            logger.info(f"Email sent successfully. Message ID: {sent_message['id']}")
            return sent_message
            
        except HttpError as error:
            logger.error(f"Gmail API error: {error}")
            raise
        except Exception as e:
            logger.error(f"Failed to send email: {e}")
            raise
    
    def send_login_alert(
        self, 
        user_email: str,
        timestamp: Optional[datetime] = None
    ) -> dict:
        """
        Send a login alert email to the configured receiver
        
        Args:
            user_email: Email of the user who logged in
            timestamp: Login timestamp (defaults to now)
            
        Returns:
            API response with message ID and thread ID
        """
        if timestamp is None:
            timestamp = datetime.now()
        
        subject = "Login Alert"
        body = f"""You have successfully logged into your account.

Login Details:
- Email: {user_email}
- Time: {timestamp.strftime('%Y-%m-%d %H:%M:%S')}
- IP: [Not tracked for privacy]

If this wasn't you, please secure your account immediately.

---
This is an automated message from {settings.app_name}
"""
        
        logger.info(f"Sending login alert for user: {user_email}")
        return self.send_email(
            to=settings.gmail_receiver_email,
            subject=subject,
            body=body
        )


# Singleton instance
_gmail_service: Optional[GmailService] = None


def get_gmail_service() -> GmailService:
    """
    Get or create Gmail service singleton instance
    
    Returns:
        GmailService instance
    """
    global _gmail_service
    if _gmail_service is None:
        _gmail_service = GmailService()
    return _gmail_service


def send_login_alert(user_email: str) -> dict:
    """
    Convenience function to send login alert
    
    Args:
        user_email: Email of the user who logged in
        
    Returns:
        API response with message ID and thread ID
        
    Usage:
        from src.services.gmail import send_login_alert
        send_login_alert("user@example.com")
    """
    gmail_service = get_gmail_service()
    return gmail_service.send_login_alert(user_email)

"""
Authentication Controller
Handles HTTP requests and responses for authentication
"""

from fastapi import HTTPException
from typing import Dict, Any

from .auth_service import AuthService
from src.utils import get_logger


logger = get_logger(__name__)


class AuthController:
    """Controller for authentication endpoints"""
    
    def __init__(self):
        self.auth_service = AuthService()
    
    async def login(self, user_email: str) -> Dict[str, Any]:
        """
        Handle user login request
        
        Args:
            user_email: Email of the user logging in
            
        Returns:
            Login response with alert status
            
        Raises:
            HTTPException: If login fails critically
        """
        try:
            # Validate email format (basic check)
            if not user_email or '@' not in user_email:
                raise HTTPException(
                    status_code=400,
                    detail="Invalid email format"
                )
            
            # Process login and send alert
            result = self.auth_service.process_login(user_email)
            
            return result
            
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Login controller error: {e}")
            raise HTTPException(
                status_code=500,
                detail="Internal server error during login"
            )
    
    async def test_email(self) -> Dict[str, Any]:
        """
        Test endpoint to verify Gmail API configuration
        
        Returns:
            Test result with email sending status
        """
        try:
            from src.services.gmail import get_gmail_service
            from src.config import settings
            
            gmail_service = get_gmail_service()
            
            # Send test email
            response = gmail_service.send_email(
                to=settings.gmail_receiver_email,
                subject="Gmail API Test",
                body="This is a test email from the Gmail API Login Alert System."
            )
            
            return {
                "success": True,
                "message": "Test email sent successfully",
                "email_message_id": response.get('id'),
                "sender": settings.gmail_sender_email,
                "receiver": settings.gmail_receiver_email
            }
            
        except Exception as e:
            logger.error(f"Test email failed: {e}")
            raise HTTPException(
                status_code=500,
                detail=f"Test email failed: {str(e)}"
            )

"""
Authentication Service
Business logic for user authentication
"""

from datetime import datetime
from typing import Dict, Any

from src.services.gmail import send_login_alert
from src.utils import get_logger


logger = get_logger(__name__)


class AuthService:
    """Handles authentication business logic"""
    
    @staticmethod
    def process_login(user_email: str) -> Dict[str, Any]:
        """
        Process user login and send alert email
        
        Args:
            user_email: Email of the user logging in
            
        Returns:
            Dictionary with login status and alert info
        """
        try:
            logger.info(f"Processing login for user: {user_email}")
            
            # Send login alert email
            email_response = send_login_alert(user_email)
            
            return {
                "success": True,
                "message": "Login successful",
                "user_email": user_email,
                "alert_sent": True,
                "email_message_id": email_response.get('id'),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Login processing failed: {e}")
            return {
                "success": True,  # Login still succeeds
                "message": "Login successful but alert email failed",
                "user_email": user_email,
                "alert_sent": False,
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            }

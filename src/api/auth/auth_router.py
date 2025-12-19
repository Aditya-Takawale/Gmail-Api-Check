"""
Authentication Router
Defines API endpoints for authentication
"""

from fastapi import APIRouter, Body
from pydantic import BaseModel, EmailStr
from typing import Dict, Any

from .auth_controller import AuthController


router = APIRouter(prefix="/auth", tags=["Authentication"])
controller = AuthController()


class LoginRequest(BaseModel):
    """Login request body schema"""
    user_email: EmailStr
    
    class Config:
        json_schema_extra = {
            "example": {
                "user_email": "user@example.com"
            }
        }


@router.post("/login", response_model=Dict[str, Any])
async def login(request: LoginRequest):
    """
    User Login Endpoint
    
    Authenticates user and sends login alert email
    
    - **user_email**: Email address of the user logging in
    
    Returns login status and email alert confirmation
    """
    return await controller.login(request.user_email)


@router.get("/test-email", response_model=Dict[str, Any])
async def test_email():
    """
    Test Email Endpoint
    
    Sends a test email to verify Gmail API configuration
    
    Returns test email sending status
    """
    return await controller.test_email()


@router.get("/health", response_model=Dict[str, str])
async def health_check():
    """
    Health Check Endpoint
    
    Verifies API is running
    """
    return {
        "status": "healthy",
        "service": "Gmail API Login Alert System"
    }

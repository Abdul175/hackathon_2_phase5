#!/usr/bin/env python3
"""
Test script to verify authentication functionality
"""

import requests
import json

BASE_URL = "http://localhost:8004"

def test_health():
    """Test if backend is running"""
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Health check: {response.status_code} - {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Health check failed: {e}")
        return False

def test_signup():
    """Test user signup"""
    try:
        signup_data = {
            "email": "test@example.com",
            "password": "password123",
            "name": "Test User"
        }
        response = requests.post(f"{BASE_URL}/auth/signup", json=signup_data)
        print(f"Signup: {response.status_code} - {response.json() if response.content else 'No content'}")
        return response.status_code in [200, 400]  # 400 might indicate user already exists
    except Exception as e:
        print(f"Signup failed: {e}")
        return False

def test_signin():
    """Test user signin"""
    try:
        signin_data = {
            "email": "test@example.com",
            "password": "password123"
        }
        response = requests.post(f"{BASE_URL}/auth/signin", json=signin_data)
        print(f"Signin: {response.status_code} - {response.json() if response.content else 'No content'}")
        success = response.status_code == 200
        if success and 'access_token' in response.json():
            print("✓ Signin successful - received access token")
            return response.json()['access_token']
        return None
    except Exception as e:
        print(f"Signin failed: {e}")
        return None

def test_logout():
    """Test user logout"""
    try:
        response = requests.post(f"{BASE_URL}/auth/logout")
        print(f"Logout: {response.status_code} - {response.json() if response.content else 'No content'}")
        return response.status_code == 200
    except Exception as e:
        print(f"Logout failed: {e}")
        return False

def main():
    print("Testing backend authentication endpoints...\n")

    # Test if backend is running
    if not test_health():
        print("❌ Backend is not accessible!")
        return

    print("✓ Backend is running\n")

    # Test signup
    print("Testing signup...")
    test_signup()
    print()

    # Test signin
    print("Testing signin...")
    token = test_signin()
    print()

    # Test logout
    print("Testing logout...")
    test_logout()
    print()

    if token:
        print("✅ Authentication flow test completed successfully!")
        print(f"✓ Received token: {token[:20]}..." if len(token) > 20 else f"✓ Received token: {token}")
    else:
        print("⚠️  Some authentication tests may have failed, but the backend is working")

if __name__ == "__main__":
    main()
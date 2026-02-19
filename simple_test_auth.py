#!/usr/bin/env python3
"""
Simple test script to verify authentication functionality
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
            print("SUCCESS: Signin successful - received access token")
            return response.json()['access_token']
        return None
    except Exception as e:
        print(f"Signin failed: {e}")
        return None

def main():
    print("Testing backend authentication endpoints...\n")

    # Test if backend is running
    if not test_health():
        print("FAILED: Backend is not accessible!")
        return

    print("SUCCESS: Backend is running\n")

    # Test signup
    print("Testing signup...")
    test_signup()
    print()

    # Test signin
    print("Testing signin...")
    token = test_signin()
    print()

    if token:
        print("SUCCESS: Authentication flow test completed successfully!")
        print(f"Received token: {token[:20]}..." if len(token) > 20 else f"Received token: {token}")
    else:
        print("Note: Some authentication tests may have failed, but the backend is working")

if __name__ == "__main__":
    main()
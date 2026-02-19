# Testing Guide for Todo Application

## Backend API Testing

### 1. Authentication Testing

#### Test User Registration
- Send POST request to `/api/auth/signup`
- Request body: `{"email": "test@example.com", "name": "Test User", "password": "securepassword"}`
- Expected: 200 status with user data and no password field

#### Test User Login
- Send POST request to `/api/auth/signin`
- Form data: `email=test@example.com&password=securepassword`
- Expected: 200 status with token and user data

#### Test Invalid Login
- Send POST request to `/api/auth/signin` with wrong credentials
- Expected: 401 status with error message

### 2. Task Management Testing

#### Prerequisites
- Obtain a valid JWT token from login

#### Test Create Task
- Send POST request to `/api/tasks`
- Headers: `Authorization: Bearer <token>`
- Request body: `{"title": "Test Task", "description": "Test Description", "priority": "medium"}`
- Expected: 200 status with created task data

#### Test Read All Tasks
- Send GET request to `/api/tasks`
- Headers: `Authorization: Bearer <token>`
- Expected: 200 status with array of tasks owned by user

#### Test Read Single Task
- Send GET request to `/api/tasks/{task_id}`
- Headers: `Authorization: Bearer <token>`
- Expected: 200 status with task data if owned by user, 404 if not

#### Test Update Task
- Send PUT request to `/api/tasks/{task_id}`
- Headers: `Authorization: Bearer <token>`
- Request body: `{"title": "Updated Task"}`
- Expected: 200 status with updated task data if owned by user

#### Test Delete Task
- Send DELETE request to `/api/tasks/{task_id}`
- Headers: `Authorization: Bearer <token>`
- Expected: 200 status with success message if owned by user

#### Test Toggle Task Completion
- Send PATCH request to `/api/tasks/{task_id}/toggle`
- Headers: `Authorization: Bearer <token>`
- Expected: 200 status with updated task data if owned by user

### 3. Security Testing

#### Test Unauthorized Access
- Send any task-related request without Authorization header
- Expected: 401 status with unauthorized message

#### Test Cross-User Access
- Create two users with separate accounts
- User A creates a task
- User B attempts to access User A's task using User B's token
- Expected: 404 status (not found) or 403 status (forbidden)

## Frontend Testing

### 1. Authentication Flow
- Navigate to `/auth/register`
- Fill in registration form and submit
- Verify redirect to homepage
- Verify user data appears in header
- Click logout and verify redirect to login page

### 2. Task Management Flow
- Log in as a user
- Navigate to `/tasks` or homepage
- Click "Add New Task" or "Create your first task"
- Fill in task details and submit
- Verify task appears in task list
- Click checkbox to toggle completion status
- Click "Edit" to modify task
- Click "Delete" to remove task (confirm when prompted)

### 3. User Isolation Testing
- Register two different users
- User A creates several tasks
- User B logs in and verifies they cannot see User A's tasks
- User B creates their own tasks
- User A logs back in and verifies they cannot see User B's tasks

## API Endpoint Validation

### Authentication Endpoints
- [ ] POST /api/auth/signup
- [ ] POST /api/auth/signin
- [ ] POST /api/auth/logout

### Task Management Endpoints
- [ ] GET /api/tasks
- [ ] POST /api/tasks
- [ ] GET /api/tasks/{id}
- [ ] PUT /api/tasks/{id}
- [ ] DELETE /api/tasks/{id}
- [ ] PATCH /api/tasks/{id}/toggle

### HTTP Status Codes
- [ ] 200 for successful GET, PUT, PATCH requests
- [ ] 201 for successful POST requests
- [ ] 204 for successful DELETE requests
- [ ] 400 for bad requests (validation errors)
- [ ] 401 for unauthorized requests
- [ ] 403 for forbidden access (cross-user access)
- [ ] 404 for resources that don't exist
- [ ] 500 for internal server errors

## Error Handling
- [ ] Validation errors for incomplete form submissions
- [ ] Proper error messages for failed operations
- [ ] Graceful handling of network errors
- [ ] JWT token expiration handling

## JWT Authentication Validation
- [ ] Tokens are properly attached to all API requests
- [ ] Token expiration is handled gracefully
- [ ] Invalid tokens return 401 status
- [ ] Tokens cannot be used to access other users' data
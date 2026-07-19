from app import app

client = app.test_client()

print("\nSTUDYSPHERE CSRF SECURITY TESTING")
print("=" * 45)

tests = [
    ("Login without token", "/login", {}),
    ("Registration without token", "/register", {}),
    ("Assignments without token", "/assignments", {}),
    ("Planner without token", "/planner", {}),
    ("Flashcards without token", "/flashcards", {}),
    ("Quizzes without token", "/quizzes", {}),
    ("AI Assistant without token", "/ai-assistant", {}),
    ("Settings without token", "/settings", {}),
    ("Logout without token", "/logout", {}),
    ("Login with invalid token", "/login",
     {"csrf_token": "invalid-token"})
]

passed = 0

for name, route, data in tests:
    response = client.post(route, data=data)

    if response.status_code == 400 and b"CSRF" in response.data:
        print(f"PASS: {name} - HTTP 400")
        passed += 1
    else:
        print(f"FAIL: {name} - HTTP {response.status_code}")

# Verify that GET requests cannot trigger logout
response = client.get("/logout")

if response.status_code == 405:
    print("PASS: GET logout rejected - HTTP 405")
    passed += 1
else:
    print(f"FAIL: GET logout - HTTP {response.status_code}")

print("=" * 45)
print(f"Tests passed: {passed}/{len(tests) + 1}")
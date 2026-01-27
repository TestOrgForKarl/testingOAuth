#!/usr/bin/env python3
# python generate_jwt.py <APP_ID> <PATH_TO_PRIVATE_KEY.pem>
# Usage: 
import sys, time 
import jwt

if len(sys.argv) < 3:
    print("Usage: python generate_jwt.py <APP_ID> <PATH_TO_PRIVATE_KEY.pem>")
    sys.exit(1)

app_id = sys.argv[1]
key_path = sys.argv[2]
with open(key_path, "r", encoding="utf-8") as f:
    private_key = f.read()

now = int(time.time())
payload = {
    "iat": now - 60,
    "exp": now + (9 * 60),
    "iss": app_id
}

token = jwt.encode(payload, private_key, algorithm="RS256")
# PyJWT on >=2.0 returns a str; on older versions it may return bytes
if isinstance(token, bytes):
    token = token.decode("utf-8")
print(token)
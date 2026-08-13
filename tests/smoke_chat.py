import httpx, base64

BASE = 'http://127.0.0.1:8000'

print('Registering test user...')
try:
    r = httpx.post(f'{BASE}/register', data={'username':'smoketest','password':'smokepass'})
    print('register', r.status_code, r.text[:200])
except Exception as e:
    print('register error', e)

# Prepare Authorization header
token = base64.b64encode(b'smoketest:smokepass').decode()
headers = {'Authorization': 'Basic ' + token}

print('Posting chat/text...')
try:
    r = httpx.post(f'{BASE}/chat/text', data={'question':'Hello, test'}, headers=headers)
    print('chat/text', r.status_code, r.text)
except Exception as e:
    print('chat/text error', e)

print('Done')

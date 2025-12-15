import time
import urllib.request
import sys

urls = [
    'http://127.0.0.1:8000/',
    'http://127.0.0.1:8000/products/',
    'http://127.0.0.1:8000/cart/',
]

for u in urls:
    for i in range(20):
        try:
            r = urllib.request.urlopen(u, timeout=3)
            print(u, r.getcode())
            break
        except Exception as e:
            time.sleep(0.5)
    else:
        print(u, 'failed')
        sys.exit(1)

print('all ok')

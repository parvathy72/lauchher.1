import re
from datetime import datetime

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Add timestamp to force cache reload
timestamp = str(int(datetime.now().timestamp()))

# Update script tags with version
content = re.sub(
    r'<script src="/static/api\.js"></script>',
    f'<script src="/static/api.js?v={timestamp}"></script>',
    content
)

content = re.sub(
    r'<script src="/static/fix\.js"></script>',
    f'<script src="/static/fix.js?v={timestamp}"></script>',
    content
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print(f"Cache-busting version added: v={timestamp}")
print("Now restart your server and refresh browser with Ctrl+Shift+R")

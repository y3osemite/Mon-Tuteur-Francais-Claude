import subprocess
content = subprocess.check_output(['pbpaste']).decode('utf-8')
with open('index.html', 'w') as f:
    f.write(content)
print('Done! First line:', content.split('\n')[0])

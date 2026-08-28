import pandas as pd
import json
import urllib.request

# 1. Load sample community report
df = pd.read_parquet('projects/gpu_orders/output/community_reports.parquet')
sample_report = df.iloc[0]['full_content']

# 2. Load global search map prompt
with open('projects/gpu_orders/prompts/global_search_map_system_prompt.txt', 'r') as f:
    template = f.read()

# 3. Format prompt
prompt = template.replace('{response_type}', 'multiple paragraphs').replace('{context_data}', sample_report)

# 4. Request Qwen via Ollama
req = urllib.request.Request(
    'http://localhost:11434/api/generate',
    data=json.dumps({'model': 'qwen2.5:3b', 'prompt': prompt, 'stream': False}).encode('utf-8'),
    headers={'Content-Type': 'application/json'}
)

resp = urllib.request.urlopen(req)
raw_res = json.loads(resp.read().decode('utf-8'))['response']

print('=== RAW MAP RESPONSE FOR COMMUNITY 0 ===')
print(raw_res)

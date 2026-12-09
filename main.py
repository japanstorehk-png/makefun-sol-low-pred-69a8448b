import os

output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(output_dir, exist_ok=True)
with open(f"{output_dir}/entry.txt", 'w') as f:
    f.write("58.40 USD - SOL spot 61.84 sits above the recent range low, so the next 24h low tags 58.40.")
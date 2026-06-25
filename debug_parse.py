from pathlib import Path
import re
text = Path(r'd:\AI\GithubCert\AI_Cert\copilot_ontap.html').read_text(encoding='utf-8')
start = text.index('const rawContent = `') + len('const rawContent = `')
end = text.index('`;', start)
raw = text[start:end]
blocks = [b.strip() for b in re.split(r'\n\s*\n?________________________________________\s*\n?', raw) if b.strip()]
print('blocks', len(blocks))
for i, block in enumerate(blocks[:3], 1):
    lines = [l.strip() for l in block.splitlines() if l.strip()]
    print('BLOCK', i)
    print(lines[:12])
    separatorIndex = next((idx for idx, line in enumerate(lines) if line.startswith('=>')), -1)
    print('separatorIndex', separatorIndex)
    englishLines = lines[:separatorIndex] if separatorIndex != -1 else lines
    vietnameseLines = lines[separatorIndex+1:] if separatorIndex != -1 else []
    print('englishLines', englishLines[:8])
    print('vietnameseLines', vietnameseLines[:8])
    print('---')

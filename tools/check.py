# usage: python3 -I check.py file.tr.po [pot]   -> exits 1 on problems
import sys, re, subprocess
def parse(p):
    src=open(p,encoding='utf-8').read(); out=[]
    for blk in re.split(r'\n\s*\n', src):
        def field(name):
            m=re.search(r'^'+name+r' ((?:".*"\n?)+)', blk+'\n', re.M)
            if not m: return None
            return ''.join(bytes(x,'utf-8').decode('unicode_escape').encode('latin-1').decode('utf-8') for x in re.findall(r'"(.*)"', m.group(1)))
        i,s=field('msgid'),field('msgstr')
        if i: out.append((i,s or '', '#, fuzzy' in blk))
    return out
po=sys.argv[1]; E=parse(po); bad=[]
r=subprocess.run(['msgfmt','-c','-o','/dev/null',po],capture_output=True,text=True)
for l in r.stderr.splitlines():
    if 'header field' not in l and 'warning' not in l: bad.append('msgfmt: '+l)
if len(sys.argv)>2:
    want={i for i,_,_ in parse(sys.argv[2])}; have={i for i,_,_ in E}
    for m in want-have: bad.append('MISSING: '+repr(m[:80]))
pats=[r'%[-+ 0#]*\d*(?:\.\d+)?[sdifuxXc%]', r'\$\{?[A-Za-z_][A-Za-z0-9_]*\}?', r'</?[A-Za-z][^<>]*>', r'\\[nt]|\n|\t', r'`[^`]*`', r'&[a-z]+;']
for i,s,fz in E:
    if fz: bad.append('FUZZY: '+repr(i[:60]))
    if not s.strip() and i.strip(): bad.append('EMPTY: '+repr(i[:80])); continue
    if '\u2014' in s or '\u2013' in s: bad.append('DASH: '+repr(s[:80]))
    for p in pats:
        a,b=sorted(re.findall(p,i)),sorted(re.findall(p,s))
        if p.startswith('</?'):
            a=[re.sub(r'\s.*','>',x) for x in a]; b=[re.sub(r'\s.*','>',x) for x in b]
            a,b=sorted(a),sorted(b)
        if a!=b: bad.append(f'TOKENS {a} != {b}: '+repr(i[:70]))
    if i.endswith(' ')!=s.endswith(' ') or i.startswith(' ')!=s.startswith(' '): bad.append('SPACES: '+repr(i[:70]))
    if i.rstrip()[-1:] in ':' and s.rstrip()[-1:]!=':' : bad.append('COLON: '+repr(i[:70]))
    if i.count('_')!=s.count('_') and re.search(r'(^|\s)_\w',i): bad.append('MNEMONIC: '+repr(i[:70]))
print(f'{po}: {len(E)} entries, {len(bad)} problems'); [print('  '+b) for b in bad[:40]]
sys.exit(1 if bad else 0)

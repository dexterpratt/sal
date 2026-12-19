"""Render the existing agent guide and exact selected rule blocks. Requires Pandoc."""
import re,subprocess
from pathlib import Path
out=Path('docs')
md=(out/'AGENT-GUIDE.md').read_text()
def render(s):
    return subprocess.check_output(['pandoc','-f','gfm','-t','html5','--wrap=none'],input=s,text=True)
html="""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SAL-0.1 · Agent guide</title>
<style>body{max-width:48rem;margin:3em auto;padding:0 5%;font:17px/1.65 system-ui;color:#142e35;background:#faf9f4;overflow-wrap:anywhere}h1,h2{font:normal 2em Georgia,serif}a{color:#006957}td,th{padding:.5em;text-align:left;border-bottom:1px solid #cedad4}li{margin-bottom:.6em}section{background:white;padding:1em;margin:1em 0}section:target{outline:2px solid #b65524}</style></head><body><nav><a href="./">Search SAL</a> · <a href="../sax/AGENT-GUIDE.html">SAX guide</a> · <a href="AGENT-GUIDE.md">Markdown</a></nav>"""
html+=render(md)+'<h2>Five rules for reading an investigation</h2><p>These excerpts are from the frozen SAL-0.1 draft. The full specification supplies the definitions and remaining requirements.</p>'
for file,ids in [('core',['MAN-4','ADDR-2','REF-2']),('types',['GRD-3','ARG-20'])]:
    src=Path('spec',file+'.md').read_text()
    for rule in ids:
        start=src.index('- **'+rule+'**')
        end=src.index('\n- **',start)
        html+=f'<section id="{rule}">'+render(src[start:end])+f'<a href="./#{rule}">Open {rule} in context</a></section>'
(out/'AGENT-GUIDE.html').write_text(html+'</body></html>\n')

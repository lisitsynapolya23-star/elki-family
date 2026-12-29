from pathlib import Path
import json,base64,sys
def encode(f):
    return base64.b64encode(Path(f).read_bytes()).decode()
private=len(sys.argv)>1
data=json.loads(Path(sys.argv[1] if private else 'questions.json').read_text())
out=Path('game.html').read_text()
for font in ('golostext','unbounded'):
    out=out.replace(font.upper()+'FONT',encode(font+'.ttf')).replace(font.upper()+'LICENSE',Path(font+'.txt').read_text())
out=out.replace('SCENEDATA',encode('scenes.png')).replace('ARTDATA',encode('poster.png')).replace('QUESTIONS',json.dumps(data,ensure_ascii=False).replace('<',r'\u003c'))
Path('../family.html' if private else 'index.html').write_text(out)

import base64,json,pathlib
read=lambda f:pathlib.Path(f).read_text()
pathlib.Path('index.html').write_text(read('game.html').replace('FONTDATA',base64.b64encode(pathlib.Path('font.ttf').read_bytes()).decode()).replace('QUESTIONS',json.dumps(json.loads(read('questions.json')),ensure_ascii=False)).replace('LICENSEHERE',read('OFL.txt')))

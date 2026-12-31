from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
import webbrowser,sys
class Local(SimpleHTTPRequestHandler):
 def translate_path(self,url):
    p=Path(super().translate_path(url)).resolve()
    if p.is_relative_to(Path.cwd()):
        parts=p.relative_to(Path.cwd()).parts
        if not parts:return str(p/'index.html')
        if parts==('attribution.html',):return str(p)
        if parts[:2]==('korea-climate-attribution','site') and not any(x.startswith('.') for x in parts):return str(p)
        if not any(x.startswith('.') for x in parts) and (parts==('index.html',) or parts[0]=='published' or parts[:2] in [('Glosea6','docs'),('glosea6-bias-correction-synthesis','site')] or p.suffix=='.pdf'):return str(p)
    return str(Path.cwd()/'missing')
 def list_directory(self,path):return self.send_error(403)
url='http://127.0.0.1:8766/'
try: server=ThreadingHTTPServer(('127.0.0.1',8766),Local)
except OSError:
 if '--open' in sys.argv:webbrowser.open(url)
 raise
if '--open' in sys.argv:webbrowser.open(url)
server.serve_forever()


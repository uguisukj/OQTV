"""WEDJAT v3.0 desktop shell; launches a standalone native window."""
import hashlib, base64, socket, platform, uuid, time, os
from datetime import datetime
from pathlib import Path
import psutil
import webview

class API:
    def system_info(self):
        try:
            boot=psutil.boot_time(); uptime=int(time.time()-boot)
            return {'os':platform.system()+' '+platform.release(),'arch':platform.machine(),'user':os.getenv('USER') or os.getenv('USERNAME') or 'user','uptime':f'{uptime//3600}h {(uptime%3600)//60}m','cpu':psutil.cpu_percent(interval=.15),'ram':psutil.virtual_memory().percent,'disk':psutil.disk_usage('/').percent,'hostname':socket.gethostname()}
        except Exception as e: return {'error':str(e)}
    def hash_text(self, text, algorithm='sha256'):
        name=algorithm.lower().replace('-','')
        if name not in ('sha256','sha512','sha3_256','sha3_512','md5','sha1'): return {'error':'Algoritmo não suportado.'}
        return {'hash':hashlib.new(name,str(text).encode()).hexdigest(),'algorithm':name.upper()}
    def dns_lookup(self, host):
        host=str(host).strip()
        if not host or len(host)>253: return {'error':'Informe um domínio válido.'}
        try:
            rows=socket.getaddrinfo(host,None)
            ips=sorted({r[4][0] for r in rows})
            return {'host':host,'addresses':ips}
        except Exception as e: return {'error':str(e)}
    def check_local_port(self, port):
        try: p=int(port)
        except: return {'error':'Porta inválida.'}
        if not 1<=p<=65535: return {'error':'Porta deve estar entre 1 e 65535.'}
        s=socket.socket(); s.settimeout(.35)
        try: result=s.connect_ex(('127.0.0.1',p)); return {'port':p,'open':result==0,'target':'127.0.0.1'}
        finally: s.close()
    def base64_encode(self, text): return {'result':base64.b64encode(str(text).encode()).decode()}
    def base64_decode(self, text):
        try: return {'result':base64.b64decode(str(text),validate=True).decode('utf-8')}
        except Exception as e: return {'error':'Base64 inválido ou conteúdo não é UTF-8.'}
    def new_uuid(self): return {'uuid':str(uuid.uuid4())}
    def text_stats(self, text):
        t=str(text); return {'chars':len(t),'words':len(t.split()),'lines':len(t.splitlines()) or (1 if t else 0),'bytes':len(t.encode())}

if __name__=='__main__':
    api=API(); html=Path(__file__).parent/'ui'/'index.html'
    webview.create_window('WEDJAT v3.0 — O Olho que Tudo Vê',html=str(html),js_api=api,width=1480,height=920,min_size=(1050,700),background_color='#050604')
    webview.start(debug=False)

#!/usr/bin/env python3
import json, secrets, base64, html, os
from pathlib import Path
from urllib.parse import quote

PERSONAS = ['Rony','Claudia','Leo','Lui','Nico','Flor','Fran','Manu','Juani','Peter','Mau']
URL = 'https://TU-USUARIO.github.io/amigo-invisible/'
ANIO = 2026
TELEFONOS = {} # Opcional: {'Rony': '5493411234567'}

def main():
    if 'TU-USUARIO' in URL:
        raise SystemExit('Configurá URL en sortear.py antes de ejecutar.')
    if len(PERSONAS)<2 or len(set(PERSONAS))!=len(PERSONAS):
        raise ValueError('Se necesitan al menos dos nombres únicos.')
    salida=Path('privado'); salida.mkdir(exist_ok=True)
    panel=salida / f'envios-{ANIO}.html'
    if panel.exists():
        raise SystemExit('Ya existe un sorteo para este año. No se sobrescribirá.')
    receptores=PERSONAS[:]
    rng=secrets.SystemRandom()
    while True:
        rng.shuffle(receptores)
        if all(a!=b for a,b in zip(PERSONAS,receptores)): break
    filas=[]
    for persona, receptor in zip(PERSONAS,receptores):
        # Máscara aleatoria: oculta el resultado a simple vista, no es control de acceso.
        datos=json.dumps({'nombre':persona,'regalo':receptor,'anio':ANIO},ensure_ascii=False).encode()
        clave=secrets.token_bytes(len(datos))
        cifrado=bytes(a^b for a,b in zip(datos,clave))
        token=base64.urlsafe_b64encode(clave+cifrado).decode().rstrip('=')
        enlace=URL.rstrip('/')+'/#'+token
        mensaje=f'🎄 ¡Hola, {persona}! Ya hicimos el sorteo del amigo invisible. Descubrí a quién te toca regalarle acá: {enlace} 🤫'
        wa='https://wa.me/'+TELEFONOS.get(persona,'')+'?text='+quote(mensaje)
        filas.append(f'<li><strong>{html.escape(persona)}</strong><a target="_blank" rel="noopener" href="{html.escape(wa,quote=True)}">Enviar por WhatsApp</a><label><input type="checkbox" data-n="{html.escape(persona,quote=True)}"> Enviado</label></li>')
    contenido='''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Envíos privados</title><style>body{font:17px system-ui;background:#f5f3ec;color:#163e32;max-width:680px;margin:35px auto;padding:16px}li{display:flex;flex-wrap:wrap;gap:15px;align-items:center;background:white;padding:15px;margin:8px 0;border-radius:12px}strong{min-width:90px}a{background:#176b45;color:white;padding:10px;border-radius:8px;text-decoration:none}ul{padding:0}label{font-size:14px}</style><h1>🎄 Envíos privados</h1><p>Compartí cada enlace exclusivamente con su destinatario. No publiques este archivo. Las casillas son un control manual.</p><ul>'''+''.join(filas)+'''</ul><script>document.querySelectorAll('input').forEach(x=>{try{x.checked=localStorage.getItem(location.pathname+x.dataset.n)==='1';x.onchange=()=>localStorage.setItem(location.pathname+x.dataset.n,x.checked?'1':'0')}catch(e){}})</script></html>'''
    fd=os.open(panel,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,'w',encoding='utf-8') as f: f.write(contenido)
    print(f'Sorteo generado. Abrí {panel}. No se muestran las asignaciones.')
if __name__=='__main__': main()

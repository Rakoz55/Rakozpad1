import socket, time, secrets, json, math, hmac
PORT=27771
BUTTONS={'UP':1,'DOWN':2,'LEFT':4,'RIGHT':8,'START':16,'BACK':32,'L3':64,'R3':128,'LB':256,'RB':512,'A':4096,'B':8192,'X':16384,'Y':32768}
def decode(raw, token):
    p=json.loads(raw)
    if not isinstance(p,dict) or not isinstance(p.get('key'),str) or not hmac.compare_digest(p['key'],token): raise ValueError('key')
    axes=p['axes']; buttons=p['buttons']
    if len(axes)!=6 or not isinstance(buttons,list) or len(buttons)>16: raise ValueError('format')
    if any(type(x) not in (int,float) or not math.isfinite(x) for x in axes): raise ValueError('axis')
    return [max(-1,min(1,x)) for x in axes[:4]]+[max(0,min(1,x)) for x in axes[4:]],sum(BUTTONS[b] for b in set(buttons) if b in BUTTONS)
def main():
    import vgamepad as vg
    token=secrets.token_hex(8); pad=vg.VX360Gamepad(); s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
    s.bind(('0.0.0.0',PORT)); s.settimeout(.1)
    print('Rakoz Pad | UDP',PORT,'| Kod:',token,flush=True)
    print('Telefon uygulamasina bilgisayarin Tailscale IPv4 adresini ve kodu yaz. Ctrl+C: kapat.')
    last=0; active=False; peer=None; seq=-1
    try:
        while True:
            if active and time.monotonic()-last>.35:
                pad.reset(); pad.update(); active=False; peer=None; seq=-1; print('Baglanti kesildi; tuslar birakildi.',flush=True)
            try: raw,addr=s.recvfrom(2048)
            except socket.timeout: continue
            try:
                a,b=decode(raw,token); n=json.loads(raw)['seq']
                if type(n)!=int or n<0: continue
                if peer is not None and (addr!=peer or n<=seq): continue
            except (ValueError,TypeError,KeyError,OverflowError,AttributeError): continue
            peer=addr; seq=n
            pad.reset(); pad.left_joystick_float(a[0],a[1]); pad.right_joystick_float(a[2],a[3]); pad.left_trigger_float(a[4]); pad.right_trigger_float(a[5]); pad.press_button(b); pad.update()
            if not active: print('Kumanda baglandi:',addr[0],flush=True)
            active=True; last=time.monotonic()
    finally: pad.reset(); pad.update(); s.close()
if __name__=='__main__':
    try: main()
    except KeyboardInterrupt: pass

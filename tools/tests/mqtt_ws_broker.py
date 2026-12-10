"""Testler için küçük MQTT-over-WebSocket aracısı (yalnız standart kütüphane).
CONNECT/SUBSCRIBE/PUBLISH(QoS0)/PINGREQ destekler; joker karakter yok. Kullanım: python3 mqtt_ws_broker.py [port=9001]"""
import asyncio, base64, hashlib, struct, sys
SUBS={}   # konu -> set(writer)
DROP=set()  # test: bu istemcilere giden mesajlar düşürülür
def vlen(n):
    o=bytearray()
    while True:
        b=n%128; n//=128
        if n: b|=128
        o.append(b)
        if not n: return bytes(o)
async def ws_send(w,data):
    h=bytearray([0x82]); L=len(data)
    if L<126: h.append(L)
    elif L<65536: h+=bytes([126])+struct.pack('>H',L)
    else: h+=bytes([127])+struct.pack('>Q',L)
    try: w.write(bytes(h)+data); await w.drain()
    except Exception: pass
async def handle(r,w):
    req=await r.readuntil(b'\r\n\r\n'); hd={}
    for line in req.decode().split('\r\n')[1:]:
        if ':' in line: k,v=line.split(':',1); hd[k.strip().lower()]=v.strip()
    acc=base64.b64encode(hashlib.sha1((hd['sec-websocket-key']+'258EAFA5-E914-47DA-95CA-C5AB0DC85B11').encode()).digest()).decode()
    w.write(('HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: %s\r\nSec-WebSocket-Protocol: mqtt\r\n\r\n'%acc).encode()); await w.drain()
    buf=b''; mine=set()
    try:
        while True:
            b0,b1=await r.readexactly(2); L=b1&127
            if L==126: L=struct.unpack('>H',await r.readexactly(2))[0]
            elif L==127: L=struct.unpack('>Q',await r.readexactly(8))[0]
            mask=await r.readexactly(4) if b1&128 else b'\0\0\0\0'
            d=bytes(x^mask[i%4] for i,x in enumerate(await r.readexactly(L)))
            op=b0&15
            if op==8: break
            if op in (0,2): buf+=d
            while len(buf)>=2:
                rl=0;m=1;i=1
                while True:
                    if i>=len(buf): break
                    c=buf[i]; i+=1; rl+=(c&127)*m; m*=128
                    if not c&128: break
                if len(buf)<i+rl: break
                t=buf[0]>>4; body=buf[i:i+rl]; raw=buf[:i+rl]; buf=buf[i+rl:]
                if t==1: await ws_send(w,bytes([0x20,2,0,0]))
                elif t==8:
                    pid=body[:2]; tl=struct.unpack('>H',body[2:4])[0]; top=body[4:4+tl].decode(); SUBS.setdefault(top,set()).add(w); mine.add(top)
                    await ws_send(w,bytes([0x90,3])+pid+b'\0')
                elif t==3:
                    tl=struct.unpack('>H',body[:2])[0]; top=body[2:2+tl].decode()
                    for x in list(SUBS.get(top,())):
                        if x not in DROP: await ws_send(x,raw)
                elif t==12: await ws_send(w,bytes([0xD0,0]))
                elif t==14: raise EOFError
    except Exception: pass
    for t in mine: SUBS.get(t,set()).discard(w)
    try: w.close()
    except Exception: pass
async def main(port):
    s=await asyncio.start_server(handle,'127.0.0.1',port)
    async with s: await s.serve_forever()
if __name__=='__main__': asyncio.run(main(int(sys.argv[1]) if len(sys.argv)>1 else 9001))

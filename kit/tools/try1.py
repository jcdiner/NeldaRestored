import sys; sys.path.insert(0,'/home/claude/tools/KlikBack/src')
from klikback.core.common.compression_probe import decompress_clickteam_stream_with_consumed as D
d=open('/home/claude/nelda_src/NELDNOCK.dat','rb').read()
for n,o,s in [('cncs.dll',2,0x126bb),('dib.drv',0x126bd,0x4c52),('uninstal.exe',0x1730f,0x1ee2),('NELDNOCK.cca',0x191f1,0x1688eb),('NELDNOCK.exe',0x181adc,0x258c8),('NELDNOCK.HLP',0x1a73a4,0xeba3)]:
    u=int.from_bytes(d[o:o+4],'little')
    for k in (4,):
        try:
            r,c=D(d[o+k:o+s]); print(n,u,len(r),c,s-4,r[:24])
            if len(r)==u: open('/home/claude/game/'+n,'wb').write(r)
        except Exception as e: print(n,u,'ERR',e, format(d[o+4],'08b'))

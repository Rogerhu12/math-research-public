# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/r1609/rings.py','7418113a5be039ef43494cdfa02ea123d25ac5f4930403bfa493577bee673d7e','feeb66a3e0e640f5af162977e9428f41712aea690e75a2e4327478cc3da21042',[[112, 236, '# Positivity of ordinary radial support, not weighted support.\ncount=0;worst=0\ndef support(D,interval,depth):\n    global count,worst\n    r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp=D\n    co=interval.cos();si=interval.sin()\n    X=(r+e*a*co,-e*a*si/2,z+e*b*co)\n    U=(rp+e*ap*co,-e*ap*si/2,zp+e*bp*co)\n    V=(-ar("1.5")*e*a*si,r,-2*e*b*si)\n    nn=[V[i-2]*U[i-1]-V[i-1]*U[i-2] for i in range(3)]\n    return sum(x*n for x,n in zip(X,nn))>0\ndef box(D,x,y,depth):\n    global count,worst\n    count+=1;worst=max(worst,depth)\n    if support(D,hull(x,y),depth):return\n    if depth>=12:raise ArithmeticError([str(x),str(y)])\n'], [237, 293, '    box(D,x,m,depth+1);box(D,m,y,depth+1)\ng=A(1);gp=A(0);I=A(0);dx=A(1)/512\nfor i in range(12*512):\n    (g,gp,I),cell=march(g,gp,I,dx*i,dx)\n    D,f=cap_fields(cell)\n    box(D,A(0),A.pi(),0)\nassert L*I>ar(".1") and hi(1/g)<ar(".05")\ninfo=dict(cells=12*512,count=count,depth=worst)\nprint(\'SUPPORT\',json.dumps(info))\n'], [294, 299, "data=json.dumps(info).encode()\nPath('ordinary.json').write_bytes(data)\nprint('DIGEST','ordinary.json',len(data),hashlib.sha256(data).hexdigest())\n"]])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())

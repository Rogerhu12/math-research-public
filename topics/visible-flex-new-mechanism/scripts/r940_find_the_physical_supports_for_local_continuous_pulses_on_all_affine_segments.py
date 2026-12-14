"""Search the entire original affine part for candidate supports.
The separate ceiling verifier, not this sampler, supplies bounds.
"""
from r940_exact_quadratic_updates_for_the_fixed_middle_of_the_actual_motion import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,
 memory,err,whiten,create,normop,quad)
def scan(D,lo,noff,az,n,cut,events,digest):
 U=D.base[18];A=create(None,U)
 for name,k,a,Y,X,Z in D.visit(1):
  if name!='affine' or a:break
  u,v=whiten(X,A);p,q=whiten(Z,A)
  E=err(u,v);F=err(p,q);Q=quad(p-u,q-v)
  # Every subinterval has three Bernstein controls. Use this only
  # to discard sites from the numerical support search.
  skip=np.maximum.reduce([normop(E),normop(F),normop((E+F-Q)*.5)])*1.e6
  rows,cols=np.where(skip>cut)
  if not len(rows):continue
  L=E[:,rows,cols]*1.e6;R=F[:,rows,cols]*1.e6;J=Q[:,rows,cols]*1.e6
  for t in np.arange(n+1)/n:
   d=(1.-t)*L+t*R-t*(1.-t)*J
   b=normop(d);idx=np.flatnonzero(b>cut)
   if not len(idx):continue
   digest.update(np.asarray(b[idx],dtype='<f8').tobytes())
   for r in idx:
    row=int(rows[r]);col=int(cols[r])
    key=(k,lo+row//noff,min(col*240//az,239))
    old=events.get(key)
    if old is not None and old[0]>=b[r]:continue
    sign=1 if d[0,r]+d[2,r]>0 else -1
    events[key]=(float(b[r]),float(k+t),float(D.N.v[row]),float(D.N.phi[col]),sign)

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 az,noff,n,cut=map(int,sys.argv[3:]);setup=Files(cfg,af)
 digest=hashlib.sha256();events={}
 for lo in range(0,len(setup.sites)-1,16):
  D=Domain(setup,setup.sites[lo:lo+17],az,noff)
  scan(D,lo,noff,az,n,cut,events,digest)
  del D
  report('SCAN',first=lo,count=len(events),memory=memory(),elapsed=time.monotonic()-start)
 for key in sorted(events,key=events.get,reverse=True)[:40]:
  val=events[key]
  report('CELL',link=key[0],radial=key[1],angular=key[2],ppm=val[0],time=val[1],v=val[2],phi=val[3],sign=val[4])
 data=json.dumps(sorted(events.items()),separators=(',',':')).encode()
 Path('peak-cells.json').write_bytes(data)
 report('DONE',count=len(events),above100=sum(v[0]>=100. for v in events.values()),
        elapsed=time.monotonic()-start,sha256=hashlib.sha256(data).hexdigest(),samples=digest.hexdigest())
if __name__=='__main__':main()

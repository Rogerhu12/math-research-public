"""Enclose a wider cone of chord directions using a monotone vertical
support field. Sampling proposes two decimal coefficients and the angle.
Only the complete interval test on the continuous old motion can pass."""
from r940_common_angular_speed_on_the_hundred_and_forty_two_real_pieces import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,dot)
from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import cross
import importlib.util
spec=importlib.util.spec_from_file_location("tube",sys.argv[3])
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
A=c.A;one=c.one
R=A('.30')


def choose(setup):
    # Use a direct estimate of the tangent part of the gradient
    # and a uniform bound on its normal contribution. The vertical
    # secant is allowed any value from zero to one in this search.
    levels=[.29,.27,.25,.23,.21,.19,.18,.17,.16,.15,.14,.13,.12,.11,.1,.095,.09,.08,.07,.06]
    slopes=[1.,.7,.5,.3,.2,.1,.065,.04]
    cut={(q,p):[0.,2.] for q in levels for p in slopes}
    for lo in range(0,len(setup.sites)-1,24):
        D=Domain(setup,setup.sites[lo:lo+25],240,2)
        for name,i,t,F,X,Z in D.visit(1):
            Y,U,V=F[:3]
            N=cross(V,U);N=N/np.sqrt(dot(N,N))
            a=Y[2]-.30*N[2]
            z=np.abs(a);n=np.sign(a)*N[2]
            h=np.sqrt(dot(N[:2],N[:2]))
            f=dot(Y[:2]-.30*N[:2],N[:2])
            A=Y[:2]-.60*N[:2]
            B=dot(A,N[:2]);C=dot(A,A)
            L=np.maximum(C-B*B,C+.09*n*n-(B-.3*n*n)**2)
            v=np.sqrt(np.maximum(0.,L))
            for q in levels:
                live=[p for p in slopes if cut[q,p][0]<cut[q,p][1]]
                if not live:continue
                b=f-q*v-q*q*(.30+.5*np.maximum(B,0.))-.003
                c=n-q*h-.5*q*q*abs(n)
                high=c>0.
                if np.any((~high)&(b<0.)):
                    for p in live:cut[q,p][1]=-1.
                    continue
                good=high&(b<0.)
                low=c<0.
                zh=z[good];xh=-b[good]/c[good]
                zl=z[low];xl=-b[low]/c[low]
                for p in live:
                    t0=cut[q,p]
                    if len(zl):t0[0]=max(t0[0],float(np.max(zl-xl/p)))
                    if len(zh):t0[1]=min(t0[1],float(np.min(zh-xh/p)))
        del D
    for q in levels:
        ok=[(cut[q,p][1]-cut[q,p][0],p) for p in slopes]
        width,p=max(ok)
        if width>1.e-5 and q>=.09:
            a,b=cut[q,p]
            # Keep additional slack for the complete time/radius
            # and angular bounds. Every decimal is verified directly.
            radius=float(np.round(.96*q,6))
            startz=float(np.round((a+b)*.5,7))
            report("TRIAL",q=q,width=width,low=a,high=b,slope=p,radius=radius,kink=startz)
            return [str(p),str(startz),str(radius)]
    # A smaller constant slope can also be used if the estimate
    # allowing every possible vertical secant was inconclusive.
    return ['.0491648','0','.085']

def positive(z):
    return (z+abs(z))/2

def rise(z):
    return slope*(positive(z-kink)-positive(-z-kink))

def interval_rise(z):
    return rise(z.lower()).union(rise(z.upper()))

def good(X,N):
    h=X[2]-R*N[2]
    w=interval_rise(h)
    a=sum((X[j]-R*N[j])*N[j] for j in range(2))+w*N[2]-R*normal**2
    if not a>0:return False
    horizontal=[X[j]-2*R*N[j] for j in range(2)]
    if kink==0 or (h>kink+R*normal or h<-kink-R*normal):secants=[slope]
    elif abs(h)<kink-R*normal:secants=[A(0)]
    else:secants=[A(0),slope]
    for d in secants:
        T=[*horizontal,w-R*d*N[2]]
        B=sum(T[j]*N[j] for j in range(3))
        # For M=N+u, u.N=-|u|^2/2 and |u_T|<=normal.
        U=[T[j-2]*N[j-1]-T[j-1]*N[j-2] for j in range(3)]
        b=sum(abs(v).upper()**2 for v in U).sqrt()
        if not a>normal*b+normal**2*positive(B.upper())/2:return False
    return True

def support(P,stats):
 def spatial(Q,n):
  F=[c.enclosure(sum([list(v) for v in row],[])) for row in zip(*Q)]
  U,V=F[3:6],F[6:9]
  W=[V[i-2]*U[i-1]-V[i-1]*U[i-2] for i in range(3)]
  sq=sum(u*u for u in W)
  if sq>0:
   root=sq.sqrt()
   N=[u/root for u in W]
   X=[c.actual*x for x in F[:3]]
   if good(X,N):
    stats["verified"]+=1
    stats["depth"]=max(stats["depth"],n)
    return True
  if n>=11:return False
  sub=c.split_rad if n%3!=1 else c.split_time
  return all(spatial(y,n+1) for y in sub(Q))
 def test(a,b,k):
  v=a.union(b)
  Q=[[[p(v) for p in z] for z in F] for F in P]
  if spatial(Q,0):
   stats["angular"]=max(stats["angular"],k)
   return True
  if k>=5:return False
  m=(a+b)/2
  return test(a,m,k+1) and test(m,b,k+1)
 return test(-one,one,0)

def main():
 global slope,kink,normal
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 selected=choose(Files(cfg,af))
 slope,kink,normal=map(A,selected)
 assert slope>0 and slope<=1 and kink>=0 and normal>0
 c.support=support
 for i,cfg in enumerate(json.loads(Path(sys.argv[4]).read_text())['segments']):
  result=c.solve(cfg)
  del result['cut']
  result.update(slope=selected[0],kink=selected[1],normal=selected[2],radius='.30')
  data=json.dumps(result,sort_keys=True).encode()
  Path('tube-%d.json'%i).write_bytes(data)
  bad=result.pop('bad')
  report('FLOW',**result,fail=len(bad),example=bad[:4],sha256=hashlib.sha256(data).hexdigest(),
         elapsed=time.monotonic()-start)

if __name__=='__main__':main()
"""Intrinsic Gauss curvatures of three affine comparisons on physical
position data. Aggregate true first and second jets before taking the
inverse of the average metric. A sampled diagnostic only.
"""
import r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion as physical
from r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion import (
  np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,memory,
  normop,err,whiten,basis,symmetric,pack,actual,whole,restore,
  dot,cross,contact,focal,limits,factor)
from r940_minimize_the_true_spectral_peak_of_a_constant_convex_combination_of_quarter_time_metrics import weighted
def read(path,digest):
    raw=Path(path).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==digest
    v=np.zeros(285,dtype=np.int64)
    for i,w in json.loads(raw).items():v[int(i)]=int(w)
    assert v.min()>=0 and v.sum()==10**10
    return v*1.e-10

def walk():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af)
    plan=[]
    for name in sys.argv[3:6]:plan.extend(json.loads(Path(name).read_text()))
    az,n,steps=map(int,sys.argv[6:9]);goal=float(sys.argv[9])*1.e-6
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    u=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(u.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
    base=np.load('belt-quartic.npz',allow_pickle=False)['x']
    assert base.shape==(285,5649) and hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
   
    repairs=restore()
    report("DATA",scale=float(setup.scale),sites=len(setup.sites),az=az,rad=n,steps=steps,
           total=sum(map(len,repairs.values())),seconds=time.monotonic()-start)
    assert len(setup.sites)==103 and az%240==0
   
   
    w=read('weights.json','f1140a75d209550c05bf287c22cda1619fa01361575a75015777fb5382c717d4')

    avg=np.ones(285)/285
    signs=np.array([1,-1,1,1,-1,-1,1,1,-1,1,1,1,1])[:,None,None]
    outputs=[]
    for az,n in [(az,n),(az+480,n+2)]:
        stats={}
        for l in range(0,102,17):
            D=Domain(setup,setup.sites[l:l+18],az,n)
            V=basis(D,grid,False)
            H=np.zeros((13,*V.shape));U=np.zeros_like(H);M=np.zeros_like(H)
            for i,(_,_,Y,Z) in enumerate(actual(D,V,plan,base,repairs,4)):
                _,u,v,a,b,c=Y
                E=dot(u,u);F=dot(u,v);G=dot(v,v)
                N=cross(u,v)
                det=dot(N,N)
                curv=(dot(N,a)*dot(N,c)-dot(N,b)**2)/det**2
                R=np.array([E,F,G,*[dot(p,q) for p in (a,b,c) for q in (u,v)],
                          dot(a,c)-dot(b,b),curv,curv*det,abs(curv)*det])
                U+=avg[i]*R
                H+=w[i]*R
                if i==284:M=R
            assert i==284
            for name,T in [('equal',U),('twelve',H),('middle',M)]:
                A=.5*(T+signs*T[:,:,::-1])
                E,F,G,a,r,b,s,c,t,z,k,d,absd=A
                det=E*G-F*F
                assert det.min()>0.
                Q=(G*(b*b-a*c)-F*(2*b*s-a*t-r*c)+E*(s*s-r*t))/det
                K=(z+Q)/det
                extra=K-d/det
                discrepancy=K-k
                m=stats.setdefault(name,dict(low=100.,high=-100.,connection=0.,gap=0.,averaged=0.))
                for what,x0 in [('low',-K),('high',K),('connection',abs(extra)),
                                 ('gap',abs(discrepancy)),('averaged',absd/det)]:
                    mult=-1 if what=='low' else 1
                    index=int(x0.argmax())
                    val=float(x0.ravel()[index])
                    if val>mult*m[what]:
                        a,b=np.unravel_index(index,x0.shape)
                        m[what]=mult*val
                        m[what+'At']=[float(D.N.v[a]),float(D.N.phi[b])]
            report('SECTOR',lo=l,az=az,seconds=time.monotonic()-start,memory=memory())
        for key,values in stats.items():
            entry=dict(key=key,az=az,rad=n,**values)
            report('INTRINSIC',**entry)
            outputs.append(entry)
    data=json.dumps(outputs,sort_keys=True).encode()
    Path('intrinsic-weights.json').write_bytes(data)
    report("HASH",sha=hashlib.sha256(data).hexdigest(),seconds=time.monotonic()-start)

if __name__=='__main__':walk()

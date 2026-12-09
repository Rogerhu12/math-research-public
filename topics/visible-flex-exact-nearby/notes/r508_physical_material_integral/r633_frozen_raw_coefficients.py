"""Freeze the real raw R607 material form and bound its first derivatives on the two compact patches."""
import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from r508_material_scalar import Ball, Scalar
from nonlinear_optical_exterior_mass import field_rows
from p24_wave_exterior import Angular

UP=1.000001
TINY=1.e-110
FIELD='d15767269365d312b06b2f8c374a9e2910b4649476f700a91b12fa644a9b8a59'
CLOCK='c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599'
META='ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b'
JETS='55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5'
GEO='fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec'
GAUSS='2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a'
CELLS=(*range(3031,3040),*range(3076,3085))

def checked(p, sha, name=None):
    if name is None: data=p.read_bytes()
    else:
        with ZipFile(p) as archive: data=archive.read(name)
    if hashlib.sha256(data).hexdigest()!=sha:raise ValueError(str(p))
    return data

def cap(x,lo,hi):
    left=np.maximum(lo,(x.c-x.r)-(abs(x.c)+x.r+1)*1e-12)
    right=np.minimum(hi,(x.c+x.r)+(abs(x.c)+x.r+1)*1e-12)
    if np.any(right<left):raise ValueError('independent physical enclosures are disjoint')
    return Ball.endpoints(left,right)

def mx(x):
    return float(np.max(x.mag()))*UP+TINY

def operator(entries):
    # Maximum absolute row sum majorizes spectral norm for every real symmetric matrix.
    a,b,c=entries
    return float(np.max(b.mag()+np.maximum(a.mag(),c.mag())))*UP+TINY

def physical(V,ej,m,fb,geom):
    w,u,up=[Ball.endpoints(*m[k]) for k in ('w','u','q')]
    t=(w*w).recip()
    def f(i,j):return V[j][min(2,i)].a[max(0,i-2)]+Ball(0.,float(ej[i,j]))
    v,p,z,pp,pz,zz=[f(i,j) for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]
    X=t*(pp-u*p)-1;M=t*(pz-u*z);C=t*(zz+u*p)-1
    W=cap(2*v-t*(p*p+z*z),geom['W']/UP,7.278)
    invW=W.recip();J=(W*W.sqrt()).recip()
    # Exact determinant constrained by the original measured physical force.
    raw=X*C-M*M
    ref=Ball(0.,fb)-up*t*W
    left,right=ref.hull()
    det=cap(raw,left-(np.abs(left)+1)*1e-13,right+(np.abs(right)+1)*1e-13)
    invdet=det.recip()
    a=-J*C
    a=cap(a,geom['amin']/UP,geom['Amax']*UP)
    S=[C,-M,X]
    A=[-J*y for y in S]
    U=[-t*invdet*y for y in S]
    d=W*W.sqrt()*t*invdet
    ans={'A':operator(A),'U':operator(U),'d':mx(d),
         'invDetB':mx(invdet),'aInv':mx(a.recip())}
    # Original R497 scalar evaluated in the same true R607 metric. Only the test coefficient changes.
    def base(i,j):return V[j][min(2,i)].a[max(0,i-2)]
    pb,zb,pbb,pzb,zbb=[base(i,j) for i,j in ((1,0),(0,1),(2,0),(1,1),(0,2))]
    xb=t*(pbb-u*pb)-1;mb=t*(pzb-u*zb);cb=t*(zbb+u*pb)-1
    ex=t*(float(ej[2,0])+u.mag()*float(ej[1,0]))
    em=t*(float(ej[1,1])+u.mag()*float(ej[0,1]))
    ec=t*(float(ej[0,2])+u.mag()*float(ej[1,0]))
    # det B_b = det B_A - (C_A deltaX + X_A deltaC - 2 M_A deltaM) + det deltaB.
    detfee=(ex*C.mag()+ec*X.mag()+2*em*M.mag()+ex*ec+em*em).mag()
    extended=det+Ball(0.,detfee)
    dl,dh=extended.hull()
    dd=cap(xb*cb-mb*mb,dl-(np.abs(dl)+1)*1e-13,dh+(np.abs(dh)+1)*1e-13)
    ib=dd.recip()
    sb=[cb,-mb,xb]
    ub=[-t*ib*y for y in sb]
    ans['Uref']=operator(ub)
    # Matrix resolvent identity with both inverses independently enclosed.
    ans['deltaU']=mx(w*w)*operator(U)*operator([ex,em,ec])*operator(ub)*UP+TINY
    for key,dt,du,p0,z0,xx0,mm0,cc0 in [
            ('t',-2*u,up,pbb,pzb,base(3,0),base(2,1),base(1,2)),
            ('a',Ball(0.),Ball(0.),pzb,zbb,base(2,1),base(1,2),base(0,3))]:
        xx=t*(xx0-du*pb-u*p0)+dt*(1+xb)
        mm=t*(mm0-du*zb-u*z0)+dt*mb
        cc=t*(cc0+du*pb+u*p0)+dt*(1+cb)
        ld=(cb*xx+xb*cc-2*mb*mm)*ib
        ans['Uref_'+key]=operator([-t*ib*(d0+(dt-ld)*z0v) for d0,z0v in zip((cc,-mm,xx),sb)])
    for k,p1,z1,pp1,pz1,zz1 in [('t',pp,pz,f(3,0),f(2,1),f(1,2)),
                                   ('a',pz,zz,f(2,1),f(1,2),f(0,3))]:
        tt=-2*u if k=='t' else Ball(0.)
        uu=up if k=='t' else Ball(0.)
        W1=2*(p if k=='t' else z)-t*(tt*(p*p+z*z)+2*(p*p1+z*z1))
        logJ=-1.5*W1*invW
        X1=t*(pp1-uu*p-u*p1)+tt*(1+X)
        M1=t*(pz1-uu*z-u*z1)+tt*M
        C1=t*(zz1+uu*p+u*p1)+tt*(1+C)
        det1=C*X1+X*C1-2*M*M1
        logb=det1*invdet
        S1=[C1,-M1,X1]
        A1=[-J*(z1v+logJ*z0v) for z1v,z0v in zip(S1,S)]
        Uk=[-t*invdet*(z1v+(tt-logb)*z0v) for z1v,z0v in zip(S1,S)]
        ans.update({f'A_{k}':operator(A1),f'U_{k}':operator(Uk),
                    f'd_{k}':mx(d*(-logJ+tt-logb)),f'log_a_{k}':mx(A1[0]/a)})
    return ans

def path_factors(row,h):
    """Price j_lambda/j_A on the full old R628 parameter segment."""
    g,b=row['G'],row['B']
    if g['shell']:raise ValueError('the compact held metric intersects a patch')
    w,iw,u=[g[s]*UP for s in ('w','iw','u')]
    z,hp,ha,ss,st,aa=h[:6]*UP
    P=w*np.array([1.54,.72]);H=w*np.array([hp,ha])
    eta=1.85154e-12
    drift=eta*g['g']*UP
    drift1=24.2*eta*g['active']*UP
    if drift>.0001:raise ValueError('small log metric range')
    e1=2.001*drift*UP
    E=1+e1
    DG=e1*(P@P)+E*(2*P@H+H@H)
    w0=g['W']/UP
    dW=(2*z+iw**2*DG)*UP+TINY
    x=dW/w0
    if x>.0001:raise ValueError('positive W margin')
    # exp(2b)*(1-x)^(-3/2) and its reciprocal depart from 1 by <4(b+x).
    delta=4*(drift+x)*UP+TINY
    out={'alphaDelta':delta}
    X,M,C=b['X']+.010301,b['M']+.00001801,b['C']+.00001001
    pp=w*w*(1+X)+u*P[0];pa=w*w*M+u*P[1];aaa=w*w*(1+C)+u*P[0]
    htt=w*w*ss+u*H[0];hta=w*w*st+u*H[1];haa=w*w*aa+u*H[0]
    for it,(key,Pi,Hi,b1,u1) in enumerate([('t',np.array([pp,pa]),np.array([htt,hta]),drift1,u),
               ('a',np.array([pa,aaa]),np.array([hta,haa]),0.,0.)]):
        w1prime=(2*P[it]+2*iw**2*(u1*(P@P)+P@Pi))*UP+TINY
        DG1=2*b1*E*((P+H)@(P+H))+2*(e1*(P@Pi)+E*(P@Hi+Pi@H+H@Hi))
        dw1=(2*H[it]+iw**2*(2*u1*DG+DG1))*UP+TINY
        out['alpha_'+key]=(1+delta)*(2*b1+1.5*(dw1+w1prime*x)/(w0-dW))*UP+TINY
    return out

def measure(base,cells,angles):
    with np.load(io.BytesIO(checked(base/'actual-r607-bivariate-jets.npz',FIELD))) as z:
        nodes,reg,sleeve,sl,sr,grid,low=[z[k] for k in ('nodes','regular','sleeve','sl','sr','lowGrid','low')]
    metric=json.loads(checked(base/'r607-wave-clock.json',CLOCK))
    with np.load(io.BytesIO(checked(base/'all-real-jets.zip','1fc79fa774a8a02f9089dff4163fb3554d90ca4c07e95ae16b59415ba3a4325c','all-material-real-jets.npz'))) as jet:
        if not np.array_equal(jet['nodes'],nodes):raise ValueError('wrong actual R628 response mesh')
        hreal=jet['physical']
    ge=json.loads(gzip.decompress(checked(base/'geo.zip',GEO,'full-material-coefficient-budgets.json.gz')))
    with np.load(io.BytesIO(checked(base/'negative.zip',GAUSS,'negative-gauss-time-budgets.npz'))) as z:
        fl,fr,force=z['left'],z['right'],z['upper'][0]
    if not np.array_equal(nodes,ge['nodes']):raise ValueError('geometry clock')
    checked(base/'meta.json',META);checked(base/'jets.bin',JETS)
    bg=Scalar(base/'meta.json',base/'jets.bin');ang=Angular(bg,angles)
    for i in cells:
        if i not in CELLS:raise ValueError('unexpected material cell')
        l0,r0=nodes[i:i+2];g=ge['rows'][i]['G']
        assert not g['shell'] and g['chi']
        alpha=path_factors(ge['rows'][i],hreal[i]);end=l0;groups={};terms=[]
        for m in metric:
            l,r=max(l0,m['l']),min(r0,m['r'])
            if not l<r:continue
            if m['on'] or m['edge'] or end!=l:raise ValueError('metric coverage or held pulse')
            idx=m['i']
            assert bg.times[idx]<=l<r<=bg.times[idx+1]
            mesh=np.unique(np.r_[l,r,grid[(l<grid)&(grid<r)],fr[(l<fr)&(fr<r)],
                                  [s for s in (sl[i],sr[i]) if l<s<r]])
            for x,y in zip(mesh,mesh[1:]):
                k=np.searchsorted(grid,x,'right')-1; j=np.searchsorted(fr,x,'right')
                if not (grid[k]<=x<y<=grid[k+1] and fl[j]<=x<y<=fr[j]):raise ValueError('subcell clocks')
                e=reg[i]+low[k]
                region='regular'
                if x<sl[i]:e=e+sleeve[i,0];region='left'
                if y>sr[i]:e=e+sleeve[i,1];region='right'
                v=physical(field_rows(ang,idx,float(x),float(y)),e*UP+TINY,m,(float(force[j])+1.885e-9)*UP+TINY,g)
                for k in ('t','a'):
                    v['pathUref_'+k]=((1+alpha['alphaDelta'])*v['Uref_'+k]+alpha['alpha_'+k]*v['Uref'])*UP+TINY
                v['pathDeltaU']=(1+alpha['alphaDelta'])*v['deltaU']*UP+TINY
                width=mx(Ball(float(y))-float(x))
                terms.append([float(x),float(y),region,v])
                row=groups.setdefault(region,{'width':0.,'sup':{},'square':{}})
                row['width']+=width
                for n,price in v.items():
                    row['sup'][n]=max(row['sup'].get(n,0.),price)
                    row['square'][n]=row['square'].get(n,0.)+width*price**2
            end=r
        if end!=r0:raise ValueError('missing cell')
        for row in groups.values():
            row['width']*=UP
            row['l2']={n:np.sqrt(v)*UP+TINY for n,v in row.pop('square').items()}
        print(json.dumps(dict(cell=int(i),alpha=alpha,bounds=groups,parts=terms),separators=(',',':'),allow_nan=False),flush=True)

def upper(x):
    return x*UP+TINY

def whole_fee(root):
    qp=(root/'two-wave-hessians-and-radial-jumps.npz').read_bytes()
    assert hashlib.sha256(qp).hexdigest()=='0787374bb9efac8e00570274697392b113b745217a05ccc02e6be518cd44c2b1'
    q=np.load(io.BytesIO(qp))
    h=np.load(io.BytesIO(checked(root/'all-real-jets.zip','1fc79fa774a8a02f9089dff4163fb3554d90ca4c07e95ae16b59415ba3a4325c','all-material-real-jets.npz')))
    geo=json.loads(gzip.decompress(checked(root/'geo.zip',GEO,'full-material-coefficient-budgets.json.gz')))
    assert np.array_equal(q['nodes'],h['nodes']) and np.array_equal(q['nodes'],geo['nodes'])
    ng=np.load(io.BytesIO(checked(root/'negative.zip',GAUSS,'negative-gauss-time-budgets.npz')))
    raw=checked(root/'raw-path-all.jsonl','4abf34c088b02738c5cc81f940294878221b609c7844274a212bf8430faf33c1')
    prices=[]
    for row in map(json.loads,raw.splitlines()):
     i=row['cell'];alpha=row['alpha']['alphaDelta'];R=geo['rows'][i];g,b=R['G'],R['B']
     w,u=g['w'],g['u'];hv,p,a,ss,st,tt,sp,sa=h['physical'][i];qr=q['derivatives'][i]
     grad=np.minimum(w*np.array([p,a]),w*w*np.array([sp,sa]))*1.000001
     hg=np.linalg.norm(grad)*1.000001;qg=upper(np.hypot(qr[1],qr[2]))
     hp=w*w*np.array([ss,st,tt])+u*grad[[0,1,0]]
     fee=np.zeros(2); regular2=np.zeros(2); sleeve=np.zeros(2); lhinf=0.;weighted=0.
     for l,r,reg,v in row['parts']:
      idx=np.searchsorted(ng['right'],l,'right')
      assert ng['left'][idx]<=l<r<=ng['right'][idx]
      F=upper(ng['upper'][0,idx]+1.885e-9)
      div=upper(g['J']*(2*g['K']+3*F/g['W'])*w*np.hypot(1.54,.72)+2*v['A']*u)
      a0=min(v['A'],g['Amax']);a1=min(v['A'],g['E']);a2=min(v['A'],g['J']*(b['X']+.010301))
      lh=upper(a0*hp[0]+2*a1*hp[1]+a2*hp[2]+div*hg);lhinf=max(lhinf,lh)
      # chi supremum is <= 1. No distributional use of a broken test.
      weighted+=upper((r-l)*lh*v['pathDeltaU'])
      fee+=upper((r-l)*lh*v['pathDeltaU']*hg*qg)
      if reg=='regular':regular2+=upper((r-l)*(lh*v['pathDeltaU']*qg)**2)
      else:sleeve+=upper((r-l)*lh*v['pathDeltaU']*hg*qg)
     prices.append(dict(i=i,wholeSourceDensity=lhinf,weighted=upper(weighted),fee=upper(fee).tolist(),regular2=upper(regular2).tolist(),sleeve=upper(sleeve).tolist()))
    for sel in [prices[:9],prices[9:]]:
     print(sel[0]['i'],max(r['wholeSourceDensity'] for r in sel),upper(sum(r['weighted'] for r in sel)),upper(np.sum([r['fee'] for r in sel],axis=0)))
    print('sum',upper(np.sum([r['fee'] for r in prices],axis=0)))
    for rows in (prices[:9],prices[9:],prices):
     l2=upper(np.sqrt(np.sum([r['regular2'] for r in rows],axis=0)));ss=upper(np.sum([r['sleeve'] for r in rows],axis=0));print('regular, sleeve, total',rows[0]['i'],rows[-1]['i'],l2,ss,upper(7.158933e-10*l2+ss))
    (root/'whole-test-substitution.json').write_text(json.dumps(prices,separators=(',',':'))+'\n')

if __name__=='__main__':
    args=argparse.ArgumentParser()
    args.add_argument('dir',type=Path);args.add_argument('cells',nargs='*',type=int);args.add_argument('--angles',type=int,default=256)
    args.add_argument('--whole-fee',action='store_true')
    o=args.parse_args()
    if o.whole_fee:whole_fee(o.dir)
    else:measure(o.dir,o.cells or CELLS,o.angles)

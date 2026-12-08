"""Pair the signed low quadratic and the complete linear load with two full P6 waves."""
from pathlib import Path
import hashlib
import json
import sys
import numpy as np
from r508_material_scalar import Ball
from r596_selected_meridian_adjoint import gauss10

S=2.171e-7
UP=1.000000001
H=np.array([8.038838,7.835373])
TRACE=np.array([2.010e-11,4.159e-12])
FEE=np.array([1.525e-19+2.021e-19+2.045e-20,1.226e-13+1.613e-13+1.030e-14,
              4.449e-24+1.096e-23+7.549e-25,5.052e-24+1.180e-23+8.804e-25,
              5.957e-24+1.304e-23+1.020e-24])
HASHES=["21c7061eeb499b05e27398f5ae2251f95f035d70718b7196d305b93676003cf6","7f23e9a83c9115e425c6d9871d9e193a14b82bfa967eaf74fd84f0e5239032a3","8cdcff0e0bd799de28c018996f87c584abdbd222c97246e2b0acf745d85af842","afacbad32e67d04456d6f9d9bfb3ecff099aa6f39cfd830dc7113e573d83fb6e","f205be6209691054933c4b6c59c4dba12dd03d014641ff7bfa242c5831b60c4e","8af432feee43807b772d99060daf1544f1e51dad3913c4e08e4e3e4bce3249cc","49cb08d85356d318122ed425f25aa00b4a50727b4a936b48d7e1a60265a85a4c","e9d897dbfa50d762ad07dc9bca0a7ad25cb27784ec7797421ae6fc1fcb728554"]


def digest(path):
    with path.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()


def checked(root,pattern,sha):
    for p in root.rglob(pattern):
        if digest(p)==sha:return p
    raise ValueError((pattern,sha))


def array(root,name,sha):
    return np.load(checked(root,name,sha),mmap_mode='r')


def elevate(z):
    return np.stack((z[0],(z[0]+z[1])/2,(z[0]+4*z[1]+z[2])/6,(z[1]+z[2])/2,z[2]))


def pairing(f,c):
    # f[element,shape,angle,channel], c[element,shape,angle,test].
    a=np.einsum('ejkc,ejkt->ct',f,c,optimize=True)
    m=np.einsum('ejkc,ejkt->ct',np.abs(f),np.abs(c),optimize=True)
    return Ball(a,m*3e-10+1e-141)


def basis():
    x,g=gauss10()
    x=Ball(x.c[:,0,0],x.r[:,0,0]);g=Ball(g.c[:,0,0],g.r[:,0,0])
    pol=[Ball(np.ones_like(x.c)),x]
    for n in range(2,7):pol.append(((2*n-1)*x*pol[-1]-(n-1)*pol[-2])/n)
    b=[(1-x)/2,(1+x)/2]+[(pol[n]-pol[n-2])/(2*n-1) for n in range(2,7)]
    return np.stack([v.c for v in b],axis=1),np.stack([np.broadcast_to(v.r,x.c.shape) for v in b],axis=1),g.mag()


def value_squares(cf,h,sh):
    B,R,W=sh;tot=np.zeros((len(h),cf.shape[2],cf.shape[3]))
    for b,r,w in zip(B,R,W):
        v=np.einsum('esjt,s->ejt',cf,b)
        fee=np.einsum('esjt,s->ejt',abs(cf),r+3e-14*abs(b))
        tot+=(abs(v)+fee)**2*w
    return tot*h[:,None,None]*.5*UP+1e-145


def force_variances(root,nodes):
    blocks=[]
    for part,n,sha in [('low',25,'b1c7861d2b64cb99dd494f644f249a59fdf0b586add2b5468befeebb0fc18d90'),
                       ('middle',22,None),('high',308,'1b9ab1c8900618bf1c0ee4a8307c0dc2ce6cdde5b7cfe541ec7758ab96de2af7')]:
        d=root/part
        p=checked(d,'*.npz',sha) if sha else next(d.rglob('signed-q-integrals-*.npz'))
        with np.load(p) as f:
            block=f['q2']
            if not np.array_equal(f['nodes'],nodes) or block.shape!=(4119,n):raise ValueError('load clock')
            j0=sum(x.shape[1] for x in blocks)
            if not np.array_equal(f['order'],np.arange(j0,j0+n)):raise ValueError('load orders')
            blocks.append(block)
    return np.concatenate(blocks,axis=1)


def main(root):
    nodes=array(root/'waves','nodes.npy','83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff')
    h=np.diff(nodes)*UP+1e-150
    values=array(root/'waves','values.npy','7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad')
    body=array(root/'joined','joined-physical-body.npy','a20ea6cb1ea88c66492187d8f170fc36d12f0b8e1d5c388190afc4e68946d3ff')
    cuts=array(root/'joined','joined-physical-cuts.npy','78d4a5b984a7ddfe68bd3ad0487a10b5e7579b45f0d849c76167a4d6a802ef26')
    low=array(root/'low','*.npy','81f234f14174265f7697e2d5da3a7efe487cc5cf0b8b373530a699bcc2543c9f')
    high=array(root/'high','*.npy','a8a2c032ad2ed54707dc0619ce092431d7687693b0ca4f8ffe3d19ef99507782')
    with np.load(checked(root/'shape','*.npz','ceb6c3fe742ed7cbfa800e9a22244ccdabfe9505d17c5d25f24aaf6d5b024e35')) as f:
        first,end=map(int,(f['first'],f['end']));d1=f['delta']
        if not np.array_equal(f['nodes'],nodes[first:end+1]):raise ValueError('shape clock')
    report=json.loads(next((root/'joined').rglob('joined-physical-load.json')).read_text())
    weights=np.asarray(report['weights'])
    if weights.shape!=(5,3) or not np.array_equal(weights[1],[-S,0,S]):raise ValueError('Bernstein weights')
    bands=force_variances(root,nodes);j=np.arange(355);mass=np.where(j,.5,1.)
    sh=basis();parts=sorted((json.loads(p.read_text())['first'],p.parent) for p in (root/'waveparts').rglob('summary.json') if p.with_name('interiors.npy').exists())
    if len(parts)!=8:raise ValueError('wave count')
    scal={k:Ball(np.zeros((v,2))) for k,v in [('base',3),('lower',1),('higher',1),('compact',1),('quadratic',5)]}
    srcErr=np.zeros(2);quadraticFee=np.zeros((5,2));highQ=np.zeros(2);quadRound=np.zeros((5,2))
    qFiles=sorted((int(p.stem.split('-')[-1]),p) for p in (root/'quadratic').rglob('quadratic-*.npz'))
    if [i for i,_ in qFiles]!=list(range(8)):raise ValueError('quadratic shards')
    manifests={};prev=0;bound=np.zeros((5,3));zero2=0.;qQ=[]
    for part,(start,d) in enumerate(parts):
        if start!=prev:raise ValueError('wave partition')
        dst=d/'interiors.npy'
        if digest(dst)!=HASHES[part]:raise ValueError('comparison wave')
        inner=np.load(dst,mmap_mode='r');stop=start+len(inner)
        if not np.array_equal(nodes[start:stop+1],np.load(qFiles[part][1])['nodes']):raise ValueError('P6 mesh')
        qp=qFiles[part][1];manifests[str(part)]=digest(qp)
        with np.load(qp) as f:
            q=f['nodal'];rounding=f['rounding'];q2=f['model2'];mj2=f['mode2']
            third=f['cubic2'];omit=f['omitted2'];full=f['full2'];cutQ=f['cuts']
        if q.shape!=(len(inner),7,47,5):raise ValueError('signed quadratic axes')
        qQ.append(q);bound[:,0]+=q2.sum(axis=0);bound[:,1]+=third.sum();bound[:,2]+=omit.sum()
        zero2+=np.sum((h[start:stop]/11)**2*full)
        for a in range(start,stop,32):
            b=min(a+32,stop);reg=slice(a,b);rel=slice(a-start,b-start)
            cf=np.concatenate((values[a:b,None],values[a+1:b+1,None],inner[rel]),axis=1)[:,:,:,[1,3]]
            if cf.shape!=(b-a,7,355,2):raise ValueError('P6 coefficient order')
            E=value_squares(cf,h[reg],sh)
            Hlo=np.sum(E[:,:47]*mass[None,:47,None],axis=1)*UP
            Hhi=np.sum(E[:,47:]*mass[None,47:,None],axis=1)*UP
            srcErr+=np.sqrt(bands[reg,:,None]*E).sum(axis=(0,1))
            highQ+=np.sqrt(full[rel,None]*Hhi).sum(axis=0)
            for v in range(5):
                coarse=np.sqrt(q2[rel,v,None]*Hlo)
                per=np.sqrt(mj2[rel,:,v,None]*E[:,:47]).sum(axis=1)
                quadraticFee[v]+=(np.minimum(coarse,per)+np.sqrt((third[rel,None]+omit[rel,None])*Hlo)).sum(axis=0)
            scal['base']=scal['base']+pairing(body[reg],cf)
            scal['lower']=scal['lower']+pairing(low[reg,:,:,None],cf[:,:,:25])
            scal['higher']=scal['higher']+pairing(high[reg,:,:,None],cf[:,:,47:])
            if b>first and a<end:
                l,r=max(a,first),min(b,end)
                scal['compact']=scal['compact']+pairing(d1[l-first:r-first,:,:,None],cf[l-a:r-a])
            scal['quadratic']=scal['quadratic']+pairing(q[rel],cf[:,:,:47])
            quadRound+=np.einsum('eskv,esku->vu',rounding[rel],abs(cf[:,:,:47]),optimize=True)
        prev=stop
    if prev!=4119:raise ValueError('missing rows')
    edge=pairing(cuts[:,None,:,:],values[[0,-1],None,:,:][:,:,:,[1,3]])
    correct=scal['base']+edge+scal['lower']+scal['higher']+scal['compact']*np.array([[-S],[0.],[S]])
    # Evaluate elevation in interval arithmetic; old degree-two moments carry
    # no new forcing on the gauge rows, since these tests have zero gauge entry.
    z=[correct.at(i) for i in range(3)];z5=[z[0],(z[0]+z[1])/2,(z[0]+4*z[1]+z[2])/6,(z[1]+z[2])/2,z[2]]
    total=Ball(np.stack([x.c for x in z5]),np.stack([x.r for x in z5]))+scal['quadratic']
    fee=FEE@abs(weights)+np.sum(np.asarray(report['retainedPhysicalParameterFees'])[:2],axis=0)+np.asarray(report['assembly'])
    fee+=1.148e-21+abs(weights[1])*(1.518e-13+1.275e-20)+np.array([2.791e-19,0.,2.791e-19])
    # Original polynomial integration and the two refined signed tapes have separate radii.
    linear=fee[:,None]*H+np.asarray(report['capFee'])[:,None]*TRACE+srcErr*UP
    charges=elevate(linear)+quadraticFee+highQ+quadRound+2.516927e-18*H+np.sum(cutQ)*TRACE
    out=dict(signed={k:v.c.tolist() for k,v in scal.items()},cut=edge.c.tolist(),
        updatedLinear=correct.c.tolist(),fiveKnown=total.c.tolist(),arithmetic=total.r.tolist(),
        sourceModel=(srcErr*UP).tolist(),signedQError=(quadraticFee*UP).tolist(),highQ=(highQ*UP).tolist(),
        entireKnownUpper=((abs(total.c)+total.r+charges)*UP+1e-140).tolist(),
        ordinary=np.sqrt(bound*UP).tolist(),zeroMeridional=float(np.sqrt(zero2*UP)),inputs=manifests)
    full=np.concatenate(qQ,axis=0);outpath=root/'signed-low-quadratic-body.npy'
    np.save(outpath,full);out['bodySha']=digest(outpath)
    (root/'full-wave-source.json').write_text(json.dumps(out,separators=(',',':')))
    print('FULL_WAVE_SIGNED_SOURCE',json.dumps(out),flush=True)


if __name__=='__main__':main(Path(sys.argv[1]))

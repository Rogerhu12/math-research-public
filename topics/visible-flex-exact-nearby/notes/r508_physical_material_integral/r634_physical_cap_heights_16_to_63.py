"""Measure the 48 as-yet unread complete P4 cap inputs 16..63 in both true geometries."""
import io
import json
import hashlib
import sys
import zipfile
from pathlib import Path
import numpy as np
import r634_additional_physical_cap_columns as first
from r634_cap_trial_forms import FILES,T,V,get
from r634_free_cap_rows import NUM,RANK,physical_heights,spectra

UP=1.00002

def open_npz(path,suffix,desired):
    with zipfile.ZipFile(path) as z:
        names=[n for n in z.namelist() if n.endswith(suffix)]
        assert len(names)==1
        data=z.read(names[0])
    assert hashlib.sha256(data).hexdigest()==desired
    return np.load(io.BytesIO(data),allow_pickle=False)

def manifest(path,suffix):
    with zipfile.ZipFile(path) as z:
        name,=[n for n in z.namelist() if n.endswith(suffix)]
        return json.loads(z.read(name))

def slots(side,J,modes,n,p):
    southern=side=='south'
    pad=4e-13 if southern else 4e-12
    zeta,fp,v,t,dd=((1.276,.402,.000035918234,8.147e-8,6.85e-8) if southern else
                       (3.043,.2326,.000004099099,1.235e-9,8.88e-8))
    def diag(G,idx):
        return first.upper(np.sqrt(UP*np.maximum(0.,np.diagonal(G,axis1=-2,axis2=-1)[...,idx])+1e-90))
    jj=np.arange(len(J));k=3*J;top=int(modes[-1])+708
    assert J.tolist()==n['launches'].tolist()
    model=diag(n['signedCenterGrams'],jj)+diag(n['errorGramsOnAbsoluteCoefficients'],jj)
    end=diag(n['endPressureSquare'],jj)+first.upper(n['endPressureError'][jj])
    pd=end+.451*k
    dpt=3*top*end+3e5*k+.451*k*k
    thin=1.2*pad*(3e5*k+3*k*k+10*dpt+2e4*pd+66+zeta*pd)
    rs=first.upper(np.sqrt(pad/.05)*(pd+thin))
    slots=p['slots'];rad=p['radii']
    bulk=diag((slots[:3]+rad[:3]).sum(axis=0),J)
    near=diag(slots[3]+rad[3] if southern else p['rootAngular']+p['rootRadius'],J)
    weak=first.upper(p['weak'][:,J].max(axis=0))
    ca,cb=p['capConstants']
    osc=diag(p['cutOsc']+p['cutOscRadius'],J);mean=abs(p['cutMean'][J])
    r=first.upper(first.upper(rs+model.sum(axis=0))+bulk+near+weak+first.upper(ca*mean+cb*osc))
    b=first.upper((model[1]+near)*np.sqrt(.05/pad)+thin+1.2/fp*((v+t+dd)*mean+(t+dd)*osc))
    return r,b

def block(base,side,num,envelope,mom,p):
    ref=manifest(base/(side+'-list.zip'),side+'-material-turn-trials.json')
    model=base/(side+'-model-'+str(num)+'.zip')
    band=f'{num:02d}'
    idx=manifest(model,'-model-residual-gram-'+band+'.json')
    with open_npz(base/(side+'-fields-'+str(3*(num//3))+'.zip'),'-turn-trials-'+band+'.npz',ref['bands'][num]['sha256']) as f,open_npz(model,'-model-residual-gram-'+band+'.npz',idx['sha256']) as n:
        C=f['coefficients'];J=f['launches'];I=f['modes'];nodes=f['nodes'];cut=f['outerHeight']
        assert np.array_equal(J,np.arange(16*num,16*num+16))
        assert np.array_equal(I,np.arange(max(0,J[0]-48),J[-1]+49))
        assert np.array_equal(mom['nodes'],nodes) and str(f['momentSHA'])==ref['mother']['sha256']
        assert np.array_equal(f['legendreCoefficients'],V) and np.array_equal(C[:-1,1],C[1:,0])
        assert np.array_equal(C[-1,1] if side=='south' else C[0,0],np.eye(len(I))[:,J-I[0]])
        assert np.array_equal(cut,C[0,0] if side=='south' else C[-1,1])
        r,b=slots(side,J,I,n,p)
    m=mom['moments'];top=int(I[-1])+708;outm=np.arange(top+1)
    full=np.zeros((top+1,len(J)));full[I]=((.225620999 if side=='south' else .143429934)*3*I)[:,None]*cut
    integ=np.zeros((4,len(I),len(J)))
    l=abs(I[:,None]-outm);u=I[:,None]+outm
    norm=np.where(I[:,None]==0,np.sqrt(.5),1)*np.where(outm==0,np.sqrt(.5),1)
    signs=np.sign(outm-I[:,None])
    for e,width in enumerate(np.diff(nodes)):
        def radial(shape,ch):
            data=shape@m[e,:5,ch]
            return np.pad(data,((0,0),(0,max(0,int(u.max()+1-data.shape[1])))))
        sx=radial(T,1)/width;g=radial(V,2);v=radial(V,3)
        A=(3*outm*(sx[:,u]+signs*sx[:,l])-9*I[:,None]*outm*(g[:,l]-g[:,u])-v[:,l]-v[:,u])*norm
        full+=np.einsum('aik,aij->jk',C[e],A,optimize=True)
        for k,shape in enumerate((T,V,abs(T),abs(V))):
            ce=C[e] if k<2 else abs(C[e])
            integ[k]+=(1. if k%2==0 else width)*np.abs(np.einsum('ap,aik->pik',shape,ce,optimize=True)).sum(axis=0)
    bank=np.pad(envelope,((0,0),(0,int(u.max()+1-envelope.shape[1]))))
    mix=3*outm*(bank[1,l]+bank[1,u])
    zer=9*I[:,None]*outm*(bank[2,l]+bank[2,u])+bank[3,l]+bank[3,u]
    a,y,aa,ya=integ
    add=first.upper(np.linalg.norm(first.upper(2.001e-8*(mix.T@a+zer.T@y)+1e-11*(mix.T@aa+zer.T@ya))+1e-9,axis=0))
    return J,full,r,first.upper(b+add)

def midpoint(side,base,mid,J,full,r,b):
    e=int(side=='north')
    with open_npz(base/'ends.zip',f'physical-true-root-{e}-0.npz',NUM[e][0]) as f:
        x=f['endpointTrial'];cost=f['heightError'];q=f['pressureError'];y=x[:,:,0];p=x[:,:,1]
        assert list(f['ranks'])==RANK and x.shape==(257,66,2)
        L,E=physical_heights(side,f,mid)
        center=full[:257].T@y+(-1 if e==0 else 1)*p[J]
        error=[];w=np.sqrt(1+(3*np.arange(len(full)))**2)
        for i,j in enumerate(J):
            h=full[:,i];prefix=[np.zeros(66)];bl=np.linalg.norm(w*h)*cost[-1]
            for k,stop in enumerate(RANK):
                prefix.append(np.min([prefix[t]+first.upper(np.linalg.norm(h[0 if t==0 else RANK[t-1]+1:stop+1])*cost[k])
                                      for t in range(k+1)],axis=0))
            tail=np.linalg.norm(w[257:]*h[257:])*cost[-1]
            error.append(first.upper(np.minimum(bl,prefix[-1]+tail)+q[next(k for k,z in enumerate(RANK) if z>=j)]+r[i]*E+b[i]*L+
                         1e-11*(1+abs(h[:257])@abs(y))))
        return center,np.stack(error)

def main(base,out):
    out.mkdir(parents=True,exist_ok=True)
    bounds={}
    for side in ('south','north'):
        meta=manifest(base/(side+'-list.zip'),side+'-material-turn-trials.json')
        with get(base,side[0]+'mom','-physical-legendre-moments.npz',meta['mother']['sha256']) as m:
            n=m['nodes'];bounds[side]=(n[0],n[-1])
    banks,mid=spectra(base,bounds)
    report={}
    for side in ('south','north'):
        meta=manifest(base/(side+'-list.zip'),side+'-material-turn-trials.json')
        fields=[];rows=[]
        with get(base,side[0]+'mom','-physical-legendre-moments.npz',meta['mother']['sha256']) as m,get(base,side[0]+'_weak','-and-polar.npz' if side=='south' else '-grams.npz',FILES[side][2]) as p:
            for num in (1,2,3):
                J,full,r,b=block(base,side,num,banks[side],m,p);v,err=midpoint(side,base,mid,J,full,r,b)
                fields.append(np.pad(full,((0,820-len(full)),(0,0))));rows.append((J,r,b,v,err))
        J,r,b,v,err=[np.concatenate(s,axis=0) for s in zip(*rows)]
        assert np.array_equal(J,np.arange(16,64)) and np.isfinite(err).all()
        target=out/(side+'-complete-turn-pressures-16-63.npz')
        np.savez_compressed(target,orders=J,pressure=np.concatenate(fields,axis=1),energyDual=r,massDual=b,
                            physicalMidpointActions=v,wholeObservationRadii=err)
        report[side]={'file':target.name,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
                      'energyExtrema':[float(min(r)),float(max(r))],'traceExtrema':[float(min(b)),float(max(b))]}
    (out/'complete-turn-pressures-16-63.json').write_text(json.dumps(report,sort_keys=True)+'\n')
    print('COMPLETE_PHYSICAL_INPUTS_16_63',json.dumps(report),flush=True)

if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))

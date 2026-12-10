"""New crossed action rectangles on the complete material interval. Old/old data are reused."""
import ctypes
import gzip
import itertools
import json
import math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

import r634_joint_cap_pairing as joint
import r634_two_cap_incidences as old
import r634_critical_cap_residuals as critical
import r634_correlated_five_fields as corr
from r634_additional_crossed_pressure_prices import finish

UP=1.00001
PAD=1e-70

def load_paths(work):
    ds=[];ms=[];dn=[];mn=[]
    for e,side in enumerate(critical.SIDES):
        d=joint.unique(work/'incidents',side+'-cap-physical-data.npz').parent
        n=joint.unique(work/'newwaves',side+'-new-cap-waves.npz').parent
        a=json.loads((d/'receipt.json').read_text());b=json.loads((n/'literal-wave-index.json').read_text())
        assert a['side']==b['side']==side and a['banks']==b['banks']==old.BANK_SHA
        assert a['spans']==b['spans']==list(map(str,joint.TIMES)) and a['cells']==b['cells']==3933
        assert a['result']==('5c6615d51718d27871fb7ebbd093d95793c9642f3af4e8a71b9939157db708d9',
                             '7cbae3d8e1dd4bfddcca7c3d3b837c0f3a186e4e964f5abcf4770a154a2c2983')[e]
        assert b['selection'][side]==([5,6,7,9],[6,9,8,5])[e]
        assert b['pressureSource']==('f581001c6ddb8b47cdf7097a280740d28002140182e165149cc52138a1d406e7',
                                     '1ec3db5cf4620e97d2283723470e9a234d622e9149eb45c8a5422ed221c13768')[e]
        if mn:assert b['selection']==mn[0]['selection']
        ds.append(d);ms.append(a);dn.append(n);mn.append(b)
    return ds,ms,dn,mn

def selected_cells(directory,index,reverse,number=4):
    blocks=index['blocks']
    for name,sha,count in (reversed(blocks) if reverse else blocks):
        p=directory/name
        assert joint.digest(p)==sha
        with np.load(p,allow_pickle=False) as y:
            ids=y['indices'];controls=y['controls']
        assert controls.shape==(count,4,129,number,2) and ids.shape==(count,4)
        for j in (reversed(range(count)) if reverse else range(count)):
            yield tuple(ids[j]),controls[j]

def measure(work,expanded=False):
    original = joint.unique(work/"original","material-eight-shard-0-47927124421/rows.bin")
    bank = old.CollarBank(original.parent.parent,old.SOUTH[0]-1e-13,old.NORTH[1]+1e-13)
    assert bank.files == {f"material-eight-shard-{i}-47927124421":s for i,s in enumerate(old.BANK_SHA)}
    geo_file = joint.unique(work/"actual","full-material-coefficient-budgets.json.gz")
    edges,delta,geo = old.certified_geometry(geo_file,work/"weighted-geometry.json.gz")
    with gzip.open(geo_file,"rt") as f: rows = json.load(f)["rows"]
    physical = []
    for row in rows:
        g = row["G"]; a = math.sqrt(1/g["amin"])
        physical.append((a,a*g["iw"]/g["W"],math.sqrt(g["Amax"])*g["w"]*7.279))
    physical = np.array(physical)*UP+PAD
    dirs, meta, newdirs, newmeta = load_paths(work)
    groups=[(dirs,meta,5),(newdirs,newmeta,4)]
    previous_box=None
    if expanded:
        more_dirs=[];more_meta=[]
        for e,side in enumerate(critical.SIDES):
            d=joint.unique(work/'expanded',side+'-expanded-cap-waves.npz').parent
            b=json.loads((d/'expanded-wave-index.json').read_text())
            assert b['side']==side and b['banks']==old.BANK_SHA and b['spans']==meta[e]['spans'] and b['cells']==3933
            assert b['selection'][side]==([8,10,12,11,14,16,17,19],[12,15,18,11,22,14,25,28])[e]
            assert b['endData']==('39e0a5d451bbddca30727e99acbebe384f6c1ed504f4e6b509c6c74c68cb37bd',
                                  '1b3f2b9a5d4de47eed506db27787085e5ad7b905863f06a644324bf521477660')[e]
            more_dirs.append(d);more_meta.append(b)
        groups.append((more_dirs,more_meta,8))
        file=joint.unique(work/'seven','full-additional-physical-entries.json')
        assert joint.digest(file)=='f130d31e3590851d604afb1680c4c2c6b29e73374ad89e568daadedc058002e8'
        previous_box=json.loads(file.read_text())
    prices=np.load(joint.unique(work/'original-small','all-local-physical-residuals.npz'),allow_pickle=False)
    assert all(m['banks']==old.BANK_SHA and m['bodyGeometry']==joint.digest(geo_file) for m in meta)
    limits=np.array([[v["G"]["amin"],v["G"]["Amax"]] for v in rows])
    nodes,weights=old.gauss(7)
    fft=old.Synthesis(ctypes.CDLL(str((work/"synthesis.so").resolve())),2048)
    scale=np.full(33,math.sqrt(2));scale[0]=1.
    head=fft.grid(np.eye(33)*scale,0)
    quad=nodes,weights,old.bernstein(3,nodes),old.bernstein(2,nodes),fft,head
    records=[]
    previous=joint.TIMES[0]
    oldforces=prices['forcing'];zs=prices['z'];ms=prices['coupling'];halves=prices['half']
    assert oldforces.shape==(3933,2,2,6)
    oldforces=oldforces[:,:,:,2:5]
    if expanded:
        with np.load(joint.unique(work/'seven','additional-localized-source-defects.npz'),allow_pickle=False) as q:
            assert q['forcing'].shape==(3933,2,2,4) and np.array_equal(q['half'],halves)
            assert np.max(abs(q['z']-zs))<1e-9 and np.max(abs(q['coupling']-ms))<1e-9
            oldforces=np.concatenate((oldforces,q['forcing']),axis=-1)
    inherited=oldforces.shape[-1];size=inherited+groups[-1][2]
    signed=np.zeros((size,size));money=np.zeros_like(signed);magnitudes=np.zeros_like(signed)
    streams=[]
    for dirs0,meta0,num in groups:
        for e in (0,1):
            streams.append(joint.cells(dirs0[e],meta0[e],bool(e)) if num==5 else
                           selected_cells(dirs0[e],meta0[e],bool(e),num))
    for row_id, bundle in enumerate(itertools.zip_longest(*streams)):
        assert all(p is not None and p[0]==bundle[0][0] for p in bundle)
        (idx,lf,rt,tag),_=bundle[0];i=int(idx);k=int(tag)
        controls=[p[1] for p in bundle];X,Y=controls[-2:]
        previous_controls=[]
        for e in range(2):
            parts=[controls[e][:,:,2:5,:]]+controls[2+e:-2:2]
            previous_controls.append(np.concatenate(parts,axis=2) if len(parts)>1 else parts[0])
        oX,oY=previous_controls
        a,b=map(Q,bank.rows[i][0][:2]);left=max(a,joint.TIMES[k]);right=min(b,joint.TIMES[k+1])
        assert previous==left<right and (lf,rt)==(float(left),float(right))
        previous=right
        h=float(right-left);which=int(k>=2)
        sl=old.select(edges,left,right)
        sq_a,sq_D,inv_D=physical[sl].max(axis=0)
        A,drift=np.max(geo[sl],axis=0)[3:5]
        cc=old.Cubic(bank,i,fft); coeff=cc.at(left,right,nodes)
        rates=UP*np.max(delta[sl],axis=0)
        comp,comp_a=old.compression(bank.rows[i][0])
        change=(rates+comp)*UP+PAD
        der=UP*(2.719/.005*rates[:3]*np.maximum(1,np.log(5.e9/np.maximum(rates[:3],1e-85)))+comp_a)+PAD
        at=A*A*(cc.maximum[4]+der[0])
        ct=A*(cc.maximum[5]+der[1]+drift*(cc.maximum[4]+der[0]))
        mu=(20.35,2.1964)[which]
        dist=(float(left)-old.SOUTH[1] if which==0 else old.NORTH[0]-float(right))
        dlo=max(0.,dist-2e-14)
        dhi=dlo+h+5e-12
        if k in (0,3):
            assert dhi<.0008
            wgt=14*math.sqrt(h/mu)
        else:
            vc=bank.coeff(i)[3,:,:709].copy();vc[:,1:]*=2
            angular=np.sum(abs(vc)*3*np.arange(709))
            ub=np.max(old.power_bernstein(cc.physical[:,3,:]))+1e-10*cc.maximum[3]+UP*np.pi*angular/6144
            z2=max(0.,(-ub-comp[3])/4.8/UP-2e-7)
            wgt=h/math.sqrt(z2) if z2>0 else math.inf
            if dhi<.0008:
                wgt=min(wgt,14*h/(math.sqrt(mu)*(math.sqrt(dlo)+math.sqrt(dlo+h))))
                if dlo>0:wgt=min(wgt,math.sqrt(h*math.log1p(h/dlo)/mu))
        assert math.isfinite(wgt)
        # Mean V_b from this exact original slab. Its time Bernstein hull on
        # the whole slab is allowed; true kappa differs by at most 2e-7.
        v0=bank.coeff(i)[3,:,0]
        err0=11.0001*bank.rows[i][0][5]+1e-14
        vmin=float(np.min(old.power_bernstein(v0[:,None]))) - err0 - 1e-10*sum(abs(v0))
        z=min((2.905081,.935773)[which],math.sqrt(max(0.,-vmin/.214+2e-7))*UP+PAD)
        vals=[]
        for ctrl in (X,Y):
            L=np.eye(ctrl.shape[2])
            mo,re,ma,y,t,ya,ta,yaa,primitive,mean=corr.measured(ctrl,L,h,coeff,cc.maximum,quad)
            m=mo+change[0]*t+change[1]*ya
            m_a=ma+der[0]*t+change[0]*ta+der[1]*ya+change[1]*yaa
            flux=change[1]*t+change[2]*ya+drift*m
            val=change[3]*y
            # mean(d_theta flux)=0, periodic integration gives the full
            # primitive of the derivative up to one free constant.
            primitive+=flux+val/3
            mean+=val
            e0=h*sq_a*m+wgt*np.hypot(inv_D*primitive,mean)
            force=re+val+der[1]*t+change[1]*ta+der[2]*ya+change[2]*yaa+ct*m+drift*m_a
            e1=h*(sq_D*(at*m+A*m_a)+2*sq_a*m)+wgt*sq_a*force
            vals.append(UP*np.stack((e0,e1))+PAD)
        m=max(1,sq_a/2)*UP
        assert which==halves[row_id]
        # Use the saved outward prices for the identical 3933 old cells.
        # Geometry on the old cells is also an upper bound for these new fields.
        assert abs(z-zs[row_id])<1e-9 and abs(m-ms[row_id])<1e-9
        f=np.concatenate((oldforces[row_id],np.asarray(vals)),axis=-1)
        records.append((which,max(z,zs[row_id]),max(m,ms[row_id]),f))
        lower=np.min(limits[sl,0])/UP;upper=np.max(limits[sl,1])*UP
        # Tile only the three new rectangles into the original five-column kernel.
        for x,y,r0,c0 in ((oX,Y,inherited,0),(X,oY,0,inherited),(X,Y,inherited,inherited)):
            for ii in range(0,y.shape[2],5):
                for jj in range(0,x.shape[2],5):
                    sx=x[:,:,jj:jj+5];ny=y[:,:,ii:ii+5];nc=sx.shape[2];nr=ny.shape[2]
                    sn=np.pad(sx,((0,0),(0,0),(0,5-nc),(0,0)))
                    nn=np.pad(ny,((0,0),(0,0),(0,5-nr),(0,0)))
                    v,err=joint.sample_pair(sn,nn,left,right,cc,change,lower,upper,k in (0,3),quad[:5])
                    cut=(slice(r0+ii,r0+ii+nr),slice(c0+jj,c0+jj+nc))
                    signed[cut]+=v[:nr,:nc];money[cut]+=err[:,:nr,:nc].sum(axis=0)
                    magnitudes[cut]+=abs(v[:nr,:nc])
    assert previous==joint.TIMES[-1] and len(records)==meta[0]["cells"]==meta[1]["cells"]==3933
    ends=[];pres=[];mid=[];scalars=[]
    for e,side in enumerate(critical.SIDES):
        oldfile=joint.unique(work/'incidents',side+'-cap-physical-data.npz')
        assert joint.digest(oldfile)==meta[e]['result']
        prior=joint.unique(work/'free',side+'-cap-trial-and-all-primitive.npz')
        assert joint.digest(prior)==old.CAP_PRIMITIVE[side]
        with np.load(oldfile,allow_pickle=False) as o,np.load(prior,allow_pickle=False) as p:
            es=[o['opposite'][:,2:5,0]]; mids=[o['middle'][:,2:5]]; ps=[p['rootModelFreePressure'][:,2:5]]
        rs=[np.asarray(critical.E[e][2:5],float)];bs=[np.asarray(critical.B[e][2:5],float)+float(critical.EPS[e])]
        for dd,mm,num in groups[1:]:
            suffix='-new-cap-waves.npz' if num==4 else '-expanded-cap-waves.npz'
            af=dd[e]/(side+suffix)
            assert joint.digest(af)==mm[e]['endData']
            with np.load(af,allow_pickle=False) as y:
                assert y['orders'].tolist()==mm[e]['selection'][side]
                es.append(y['opposite'][:,:,0]);mids.append(y['middle']);ps.append(y['initialPressure'])
                rs.append(y['energyDual']);bs.append(y['massDual'])
        ends.append(np.column_stack(es));mid.append(np.concatenate(mids,axis=1))
        top=max(len(v) for v in ps)
        pres.append(np.column_stack([np.pad(v,((0,top-len(v)),(0,0))) for v in ps]))
        rr=np.concatenate(rs);bb=UP*(np.concatenate(bs)+np.linalg.norm(pres[e][129:],axis=0))+PAD
        scalars.append((rr,bb))
    center=signed-pres[1][:129].T@ends[0]-ends[1].T@pres[0][:129]
    money=UP*(money+1e-10*(magnitudes+abs(pres[1][:129]).T@abs(ends[0])+abs(ends[1]).T@abs(pres[0][:129])))+PAD
    return records,center,money,ends,mid,scalars,groups[-1][1],previous_box



if __name__=='__main__':
    import sys
    assert len(sys.argv) in (3,4) and (len(sys.argv)==3 or sys.argv[3]=='15')
    work,out=map(Path,sys.argv[1:3])
    for member,sha in [('all-local-physical-residuals.npz','242de9d3864057dc889fea3e82f2cd21b358e76a32c418bd6d15c18d681cc080'),('correlated-full-cap-actions.json','e13468488747cf025ae951947481985cb46f4fae48a168d6b1b752c56fe1f7d1'),('critical-switches.json','be0dffbc3c39feef2d3ece34fc796abf843f02fbc3b1804619e2793b6d71fc20')]:
        assert joint.digest(joint.unique(work/'original-small',member))==sha
    out.mkdir(parents=True,exist_ok=True)
    finish(work,out,*measure(work,len(sys.argv)==4))

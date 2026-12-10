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

def selected_cells(directory,index,reverse):
    blocks=index['blocks']
    for name,sha,count in (reversed(blocks) if reverse else blocks):
        p=directory/name
        assert joint.digest(p)==sha
        with np.load(p,allow_pickle=False) as y:
            ids=y['indices'];controls=y['controls']
        assert controls.shape==(count,4,129,4,2) and ids.shape==(count,4)
        for j in (reversed(range(count)) if reverse else range(count)):
            yield tuple(ids[j]),controls[j]

def measure(work):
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
    signed=np.zeros((7,7));money=np.zeros_like(signed);magnitudes=np.zeros_like(signed)
    streams=[joint.cells(dirs[0],meta[0],False),joint.cells(dirs[1],meta[1],True),
             selected_cells(newdirs[0],newmeta[0],False),selected_cells(newdirs[1],newmeta[1],True)]
    for row_id, bundle in enumerate(itertools.zip_longest(*streams)):
        assert all(p is not None and p[0]==bundle[0][0] for p in bundle)
        (idx,lf,rt,tag),_=bundle[0];i=int(idx);k=int(tag)
        oX,oY,X,Y=(p[1] for p in bundle)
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
        f=np.concatenate((oldforces[row_id,:,:,2:5],np.asarray(vals)),axis=-1)
        records.append((which,max(z,zs[row_id]),max(m,ms[row_id]),f))
        lower=np.min(limits[sl,0])/UP;upper=np.max(limits[sl,1])*UP
        packet=((oX[:,:,2:5,:],Y,slice(3,7),slice(0,3)),(X,oY[:,:,2:5,:],slice(0,3),slice(3,7)),
                (X,Y,slice(3,7),slice(3,7)))
        for sx,ny,ii,jj in packet:
            sn=np.pad(sx,((0,0),(0,0),(0,5-sx.shape[2]),(0,0)))
            nn=np.pad(ny,((0,0),(0,0),(0,5-ny.shape[2]),(0,0)))
            c0,err=joint.sample_pair(sn,nn,left,right,cc,change,lower,upper,k in (0,3),quad[:5])
            r0,c1=ny.shape[2],sx.shape[2]
            signed[ii,jj]+=c0[:r0,:c1]
            money[ii,jj]+=err[:,:r0,:c1].sum(axis=0)
            magnitudes[ii,jj]+=abs(c0[:r0,:c1])
    assert previous==joint.TIMES[-1] and len(records)==meta[0]["cells"]==meta[1]["cells"]==3933
    ends=[];pres=[];mid=[];scalars=[]
    for e,side in enumerate(critical.SIDES):
        oldfile=joint.unique(work/'incidents',side+'-cap-physical-data.npz')
        addfile=newdirs[e]/(side+'-new-cap-waves.npz')
        assert joint.digest(oldfile)==meta[e]['result'] and joint.digest(addfile)==newmeta[e]['endData']
        with np.load(oldfile,allow_pickle=False) as o,np.load(addfile,allow_pickle=False) as y:
            assert y['orders'].tolist()==newmeta[e]['selection'][side]
            ends.append(np.column_stack((o['opposite'][:,2:5,0],y['opposite'][:,:,0])))
            mid.append(np.concatenate((o['middle'][:,2:5],y['middle']),axis=1))
            prior=joint.unique(work/'free',side+'-cap-trial-and-all-primitive.npz')
            assert joint.digest(prior)==old.CAP_PRIMITIVE[side]
            with np.load(prior,allow_pickle=False) as p:
                pres.append(np.column_stack((p['rootModelFreePressure'][:,2:5],y['initialPressure'])))
            rr=np.r_[np.array(critical.E[e][2:5],float),y['energyDual']]
            bb=np.r_[np.array(critical.B[e][2:5],float)+float(critical.EPS[e]),y['massDual']]
            bb=UP*(bb+np.linalg.norm(pres[e][129:],axis=0))+PAD
            scalars.append((rr,bb))
    center=signed-pres[1][:129].T@ends[0]-ends[1].T@pres[0][:129]
    money=UP*(money+1e-10*(magnitudes+abs(pres[1][:129]).T@abs(ends[0])+abs(ends[1]).T@abs(pres[0][:129])))+PAD
    return records,center,money,ends,mid,scalars,newmeta



if __name__=='__main__':
    import sys
    work,out=map(Path,sys.argv[1:])
    for member,sha in [('all-local-physical-residuals.npz','242de9d3864057dc889fea3e82f2cd21b358e76a32c418bd6d15c18d681cc080'),('correlated-full-cap-actions.json','e13468488747cf025ae951947481985cb46f4fae48a168d6b1b752c56fe1f7d1'),('critical-switches.json','be0dffbc3c39feef2d3ece34fc796abf843f02fbc3b1804619e2793b6d71fc20')]:
        assert joint.digest(joint.unique(work/'original-small',member))==sha
    out.mkdir(parents=True,exist_ok=True)
    finish(work,out,*measure(work))

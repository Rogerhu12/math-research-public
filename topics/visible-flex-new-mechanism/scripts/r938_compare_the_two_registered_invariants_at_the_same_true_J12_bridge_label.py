"""Re-use the paid residual cells. Compare both Riemann invariants at the same material point and localize their transport."""
import argparse
import json
import math
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb, acb, ctx
from scipy.ndimage import maximum_filter1d
import r938_enclose_the_actual_J12_quartic_bridge_collar_in_fixed_physical_material as old

fl=old.fl
B=fl.B
ap=old.ap


class Jet:
    """Power polynomial on [-1,1] and a uniform enclosure of its remainder."""
    def __init__(self,coeff,tail=0.):
        self.c=coeff;self.tail=tail
    def plus(self,y,sign=1):
        return Jet(fl.add(self.c,y.c,sign),fl.major(self.tail+y.tail))
    def mult(self,y,order):
        c=fl.product(self.c,y.c)
        omitted=sum(fl.mag(z.v)+z.e for z in c[order+1:])
        r=(fl.absbound(self.c)+self.tail)*y.tail+fl.absbound(y.c)*self.tail+omitted
        return Jet(c[:order+1],fl.major(r))
    def scale(self,a):
        return self.mult(Jet([a]),len(self.c)-1)
    def bounds(self):
        lo,hi=fl.envelope(self.c)
        return fl.down(lo-self.tail),fl.up(hi+self.tail)


def absv(pair):return np.maximum(abs(pair[0]),abs(pair[1]))


def trig_tail(coeff,w,order):
    n=order+1
    terms=sum(((abs(arb(float(z.real)))+abs(arb(float(z.imag))))*(2*j*w)**n
               for j,z in enumerate(coeff) if j),arb(0))
    return old.ratio_upper(terms/math.factorial(n))


def gridjet(fft,z,w,n):
    return Jet([old.spectrum(fft,z,k)*fl.aball(w**k/math.factorial(k)) for k in range(n+1)],
               trig_tail(z,w,n))


def evaluate_at_material(fft,z,dU,index,unit,n):
    # Taylor around a chosen physical lattice point. index is only a proposal.
    delta=dU.scale(fl.aball(1/unit))
    size=arb(float(np.max(absv(dU.bounds()))))
    out=Jet([B(0.)])
    for k in reversed(range(n+1)):
        row=old.spectrum(fft,z,k)*fl.aball(unit**k/math.factorial(k))
        out=out.mult(delta,n).plus(Jet([B(row.v[index%fft.n],row.e)]))
    out.tail=fl.major(out.tail+trig_tail(z,size,n))
    return out


def high(ys):
    x=float(np.max(ys))
    if not np.isfinite(x):raise ArithmeticError('Nonfinite maximum')
    return x


def point(z,u,inverse=False):
    a=2*u;phase=acb(1);turn=acb(a.cos(),a.sin());v=arb(0)
    for j,zz in enumerate(z):
        c=acb(arb(float(zz.real)),arb(float(zz.imag)))
        if inverse and j:c/=acb(0,2*j)
        if not inverse or j:v+=(c*phase).real
        phase*=turn
    return v


def initial(mass,ct,bridge,oldrow,T,cfg):
    fft=fl.FFT(cfg['initial_mass_nodes']);n=cfg['composition_order']
    h=arb.pi()/(2*fft.n)
    co=mass['field_time_jet'][-1,0].copy()
    if co.shape!=(2,193) or not np.array_equal(mass['mode'],np.arange(0,385,2)) or np.any(co[0].imag) or np.any(co[1].real):
        raise ValueError('Wrong 384-mode J12 mass fields')
    co[:,1:]*=2  # turn the stored bilateral real field into Re sum
    J=arb(float(co[0,0].real));C=gridjet(fft,co[0],h,n);Y=gridjet(fft,co[1],h,n)
    if not J>0:raise ArithmeticError('Nonpositive mean mass')
    add=old.spectrum(fft,co[0],-1)*fl.aball(1/J)
    labels=B(np.arange(fft.n))*fl.aball(arb.pi()/fft.n)+add
    index=np.rint(labels.v*(fft.n/np.pi)).astype(int)
    delta0=labels-(B(index.astype(float))*fl.aball(arb.pi()/fft.n))
    # dU/dx=C/J; centered Taylor coefficient m of U is coefficient m-1 of C times h/(mJ).
    dU=Jet([delta0]+[C.c[k-1]*fl.aball(h/(k*J)) for k in range(1,n+1)],
           fl.major(old.ratio_upper(h/J)*(fl.mag(C.c[-1].v)+C.c[-1].e+C.tail)))
    a0=1+T**4/64;pp0=3*T**2/16;p=ap(a0);pp=ap(pp0);q=(pp/p).sqrt()
    ls=ct['l'][0];ms=bridge['base_coef'][3,0].copy()
    ms[0]=0
    mean=p*p*arb(float(bridge['left'][1,0].real))
    unit=arb(1)/1024
    L=evaluate_at_material(fft,ls,dU,index,unit,n).scale(fl.aball(p))
    M=evaluate_at_material(fft,ms,dU,index,unit,n).plus(Jet([fl.aball(mean)]))
    Z=Y.scale(fl.aball(1/(p*p*q)))
    MM=M.scale(fl.aball(1/(p*p*q)))
    lows=L.bounds()[0]
    if np.any(lows<=0):raise ArithmeticError('Local L at initial physical material not certified')
    oldE=old.up_record(oldrow['physical_upper']['V'])+old.up_record(oldrow['physical_upper']['G'])*old.up_record(oldrow['physical_upper']['dx'])
    vals=[];centers=[]
    for sign in (1,-1):
        numerator=C.plus(Z,sign).mult(L,n).plus(Jet([B(1.)]),-1).plus(MM,-sign)
        vals.append(fl.up(fl.up(absv(numerator.bounds())/lows)+old.ratio_upper(oldE)))
        centers.append(numerator.c[0].v/L.c[0].v)
    am=np.maximum(*vals)
    # Scatter each entire mass interval to every physical angular bin it
    # can meet. Neighbouring intervals cover all original material points.
    nb=cfg['physical_bins']
    original=dU.plus(Jet([B(index.astype(float))*fl.aball(arb.pi()/fft.n)]))
    coordinate=original.scale(fl.aball(arb(nb)/arb.pi()))
    l,r=coordinate.bounds()
    il=np.floor(l).astype(int);ir=np.floor(r).astype(int)
    if max(ir-il)>nb//2:raise ArithmeticError('Lost registered angular localization')
    bins=np.full(nb,-np.inf)
    for shift in range(int(np.max(ir-il))+1):
        live=il+shift<=ir
        np.maximum.at(bins,(il[live]+shift)%nb,am[live])
    if not np.all(np.isfinite(bins)):raise ArithmeticError('Incomplete original material bin cover')
    # Select lower witnesses from the approximate cell centers, then recompute
    # each selected point from exact dyadic coefficients with independent Arb arithmetic.
    ns=bridge['base_coef'][2,0];b0=bridge['base_coef'][3,0,0]
    mc=M.c[0].v;lc=L.c[0].v;cc=C.c[0].v;zc=Z.c[0].v
    approx=[centers[0],centers[1],(1/cc-lc)/float(p.mid()),
            (float(q.mid())*zc/cc-mc/float((p*p).mid()))]
    ids=set([int(np.argmax(abs(v))) for v in approx]+[0,fft.n//2])
    # All points are actual labels; add the centers selected by true-interval
    # angular balances even if they differ from the peak center proposal.
    ids.update((int(np.argmax(vals[0])),int(np.argmax(vals[1]))))
    witnesses=[]
    for i in sorted(ids):
        x=arb.pi()*i/fft.n;u=x+point(co[0],x,True)/J
        c=point(co[0],x);y=point(co[1],x);z=y/(p*p*q)
        ll=p*point(ls,u);mm=mean+point(ms,u);nn=point(ns,u,True)/p+arb(float(b0.real))
        actual=[c+z,c-z,1/(p*c),q*z/c,pp*(z*z/c-c)]
        finite=[(1+mm/(p*p*q))/ll,(1-mm/(p*p*q))/ll,ll/p,mm/(p*p),nn]
        radius=[oldE,oldE]+[old.up_record(oldrow['physical_upper'][k]) for k in ('shape_l','shape_m','shape_n')]
        lower=[max(0.,fl.scalar_low(abs(a-b)-rr)) for a,b,rr in zip(actual,finite,radius,strict=True)]
        witnesses.append(dict(mass_pi=[i,fft.n],material_u_interval=str(u),true_error_lower=lower))
    return bins,dict(max_initial_r_s=[high(a) for a in vals],true_prior=old.enc(oldE),
        numerator_tail_order=n,material_bins=nb,nonempty_bins=int(np.isfinite(bins).sum()),witnesses=witnesses)


def native_jump(final,i,T):
    if i==0:return arb(0)
    x=Q.from_float(float(final['base_knots'][i]))
    h=x-Q.from_float(float(final['base_knots'][i-1]))
    c=final['base_coef']
    s=arb(0)
    for j in range(1,c.shape[-1]):
        for part in ('real','imag'):
            z=[Q.from_float(float(getattr(v,part))) for v in c[:,i-1,j]]
            end=((z[0]*h+z[1])*h+z[2])*h+z[3]
            s+=ap(abs(end-Q.from_float(float(getattr(c[3,i,j],part)))))
    return s.upper()


def idx(a,x):
    import bisect
    return min(len(a)-2,bisect.bisect_right(a,x)-1)


def main():
    import sys
    ag=argparse.ArgumentParser()
    for n in ('config','parents','out'):ag.add_argument('--'+n,type=Path,required=True)
    o=ag.parse_args();cfg=json.loads(o.config.read_bytes());ctx.prec=cfg['bits']
    out=o.out;out.mkdir(parents=True,exist_ok=True);tic=time.perf_counter_ns()
    doc=dict(status='entered',new_Cauchy_steps=0,repeated_residual_cells=0,whole_cap=False)
    def save():
        doc['science_ns']=time.perf_counter_ns()-tic
        p=out/'summary.tmp';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:work(cfg,o.parents,out,doc,save)
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise


def work(cfg,root,out,doc,save):
    entries=cfg['parents'];summaries=[old.summary(root/str(i),p) for i,p in enumerate(entries)]
    def arrays(i,name):
        with np.load(root/str(i)/name,allow_pickle=False) as f:return {k:f[k].copy() for k in f.files}
    mass=arrays(0,entries[0]['files'][0]['name'])
    ct,final=[arrays(1,m['name']) for m in entries[1]['files']]
    cert=summaries[2];oldresult=summaries[3];S=summaries[1]
    if (not cert['complete_marked_rim'] or oldresult['rings']!=98
           or S['final_state']['sha256']!=entries[1]['files'][1]['sha256']
           or S['cauchy_state']['sha256']!=entries[1]['files'][0]['sha256']
           or summaries[0]['readings'][1]['mass_definition']!=entries[0]['files'][0]):
        raise ValueError('Changed physical parent')
    def lines(i,key):
        meta=summaries[i][key];f=root/str(i)/meta['name']
        if old.meta(f)!=meta:raise ValueError('Changed interval table')
        return [json.loads(v) for v in f.read_bytes().splitlines()]
    r=lines(2,'directed_residual_file')[-1];rows=lines(3,'directed_cells');T=Q(r['right'])
    if T!=Q(5882007452315891,18014398509481984) or len(rows)!=oldresult['cells']:
        raise ValueError('Different full collar time chain')
    bins,first=initial(mass,ct,final,r,T,cfg)
    doc['inlet']=first;print('JOINT_REGISTERED_INLET',json.dumps(first),flush=True);save()
    nb=len(bins);fft=fl.FFT(nb);boxes=old.AngularBoxes(nb,192)
    ref=old.Reference(ct,final,fft,T);wanted=set(ref.t[1:]);Mtrue=arb('12.01')
    growth=arb(1);source=arb(0);travel=arb(0);last=Q(0);prevk=0
    maxshape=np.zeros(3);stream=out/'localized-physical-error.jsonl'
    jumps={};endrows=[]
    def add_piece_jump(k,a):
        nonlocal source,prevk
        if k==prevk:return
        if k!=prevk+1:raise ValueError('Skipped Hermite jump')
        prevk=k
        if k not in jumps:jumps[k]=native_jump(final,k,T)
        p=ap(1+(T+a)**4/64);q=(ap(3*(T+a)**2/16)/p).sqrt()
        # Independent of the previous total E. At this isolated time only,
        # use the certified reference L lower on the adjacent closed cell.
        source=(source+jumps[k]/(p*p*q*Lfloor)).upper()
    def cone():
        sz=int(math.ceil(old.ratio_upper(travel*nb/arb.pi())))+1
        v=maximum_filter1d(bins,size=min(nb*2-1,2*sz+1),mode='wrap')
        return fl.up(fl.up(old.ratio_upper(growth)*v)+old.ratio_upper(source))
    def unpack(L,err,p,q,pp,prim,ngap):
        Lmax=boxes.whole(L)[1]
        sf=fl.down(2/Lmax)
        st=np.maximum(fl.scalar_low(arb('.72')),fl.down(sf-fl.up(2*err)))
        e_l=fl.up(fl.up(4*err)/fl.down(fl.scalar_low(p)*fl.down(st*sf)))
        e_m=fl.up(fl.up(old.ratio_upper(2*q)*err)/st)
        e_n=fl.up(old.ratio_upper(2*pp)*err)
        return np.array([high(fl.up(e_l+old.ratio_upper(prim/p))),high(e_m),
                         high(fl.up(e_n+old.ratio_upper(ngap)))])
    # Keep the old marked centers bit for bit. Recompute only the error
    # budgets for the same chosen constant m0,n0 on each old temporal cell.
    # This calls no rigid-motion update.
    centerfile=arrays(3,entries[3]['files'][0]['name'])
    if centerfile['sixjet_centers'].shape!=(98,256,6,3) or nb!=4096:
        raise ValueError('Different already paid marked center definition')
    initial_boxes=arrays(2,entries[2]['files'][0]['name'])
    startframe=old.Positions(initial_boxes['lower'],initial_boxes['upper'])
    angular_R=startframe.er;angular_X=startframe.ex;physical_radii=[]
    def marked_range(poly,den):
        lo,hi=old.intervals(poly,den);lo=lo[::nb//256];hi=hi[::nb//256]
        center=.5*(lo+hi)
        spread=arb(fl.major(max(fl.mag(center-lo),fl.mag(hi-center))+fl.U))
        return arb(fl.mag(center)),spread
    def frame_budget(P,M,N,h,shape):
        nonlocal angular_R,angular_X
        mm,em=marked_range(M,P**2);nn,en=marked_range(N,P)
        c=h*(mm+nn)
        if not c<arb(1)/16:raise ArithmeticError('Frozen frame arithmetic regime exceeded')
        # With c<1/16, |R|_max<2, |X|_max<4 (both guarded in parent),
        # all six powers are bounded by (3/16)^j/j!. The bounds in
        # old.mm, B.__add__, B.__mul__ sum below 1e-11 per three-row
        # output, including conversion of dt. Use a full 1e-10.
        rounding=arb('1e-10')
        rem=6*c.exp()*c**7/5040
        e=em+en+arb(float(shape[1]))+arb(float(shape[2]))
        angular_X=(angular_X+h*(angular_R+h*e/2+rem)+rounding).upper()
        angular_R=(angular_R+h*e+rem+rounding).upper()
    def marked_jets(D,p,v,shape):
        L,M,N=D[3],D[6],D[9]
        ll,el=marked_range(L,p);mm,em=marked_range(M,p**2);nn,en=marked_range(N,p)
        r=angular_R;esh=[arb(float(z)) for z in shape]
        ans=[angular_X,r,p*r,nn*r+en+esh[2],
             (abs(v)+p*mm)*r+p*(em+esh[1]),p*((abs(v)+p*ll)*r+p*(el+esh[0]))]
        return [old.ratio_upper(a+arb('1e-10')) for a in ans]
    with stream.open('w') as f:
        for j,row in enumerate(rows):
            a,b=Q(row['left']),Q(row['right']);k=idx(ref.k,a);i=idx(ref.t,a)
            if a!=last or b<=a:raise ValueError('Gap in archived residual partition')
            last=b;Lfloor=arb(float(row['L_lower']))
            if not Lfloor>0:raise ArithmeticError('Uncertified reference density')
            add_piece_jump(k,a)
            st={k:old.up_record(v) for k,v in row['bounds'].items()}
            p,v,pp=map(old.scalar,old.metric(T,a,b));q=(pp/p).sqrt();dt=ap(b-a)
            g=(dt*st['growth']).exp().upper()
            growth=(growth*g).upper();source=((source+dt*st['force'])*g).upper()
            travel=(travel+dt*q*Mtrue).upper()
            err=cone()
            prim=old.up_record(row['Codazzi_L_integral_error'])
            # That archived cumulative quantity already includes the jumps
            # through the start of this cell.
            tri=unpack(ref.ell(i,a,b,0),err,p,q,pp,prim,st['n_gap'])
            if not np.isfinite(tri).all():raise ArithmeticError('Nonfinite localized range')
            maxshape=np.maximum(maxshape,tri)
            Pgrid=old.metric(T,a,b)[0]
            Mgrid=ref.eval_basis(k,a,b,0);Mgrid[0]=Mgrid[0]+ref.mzero
            Ngrid=fl.add(ref.eval_basis(k,a,b,-1,1),
                         fl.product(Pgrid,ref.eval_basis(k,a,b,0,0,True)))
            frame_budget(p,Mgrid,Ngrid,dt,tri)
            outrow=dict(left=str(a),right=str(b),initial_amplification=old.enc(growth),
                       integrated_forcing_and_jumps=old.enc(source),travel=old.enc(travel),
                       maximum_Riemann_error=high(err),shape=tri.tolist())
            if b in wanted:
                # For the exact stored right-hand knot convention pay the
                # jump and use the raw new N(=pn) at that one knot.
                kk=idx(ref.k,b);ii=idx(ref.t,b);add_piece_jump(kk,b)
                if kk!=k:
                    prim+=abs(ap((T+b)**3/16)/ap(1+(T+b)**4/64))*arb.pi()*jumps[kk]
                D=ref.data(ii,kk,b,b)
                P,V,PP,L,Lu,Lt,M,Mu,Mt,N=D
                S=old.sub(fl.product(M,M),fl.product(fl.product(P,fl.product(P,P)),PP))
                ndef=old.sub(fl.product(fl.product(fl.product(P,P),L),N),S)
                pp1,v1,dd=map(old.scalar,(P,V,PP));q1=(dd/pp1).sqrt()
                low=boxes.whole(L)[0]
                if not np.all(low>0):raise ArithmeticError('Missing right-hand knot positivity')
                den=fl.down(fl.scalar_low(pp1**3)*low)
                ngap=arb(high(fl.up(boxes.absolute(ndef,2)/den)))
                exact=unpack(L,cone(),pp1,q1,dd,prim,ngap)
                maxshape=np.maximum(maxshape,exact);endrows.append(exact.tolist())
                outrow['knot_right_shape']=exact.tolist()
                physical_radii.append(marked_jets(D,pp1,v1,exact))
                if centerfile['relative_t'][len(physical_radii)-1]!=float(b):
                    raise ValueError('Marked center times differ')
                outrow['same_archived_center_sixjet_radius']=physical_radii[-1]
            f.write(json.dumps(outrow,allow_nan=False)+'\n');f.flush()
            doc.update(cells=j+1,through=str(b),whole_shape=maxshape.tolist(),last=outrow)
            if b in wanted and len(endrows) in (1,12,49,98):save()
    if len(endrows)!=98 or last!=ref.t[-1]:raise ValueError('Incomplete old read')
    fpath=out/'tight-radii-for-the-identical-stored-collar-centers.npz'
    np.savez_compressed(fpath,relative_t=centerfile['relative_t'],radii=np.array(physical_radii),
        source_center_sha256=entries[3]['files'][0]['sha256'],quantity_order=centerfile['quantity_order'])
    doc.update(saved_marked_radius=old.meta(fpath),status='completed same-material localized residual replay',rings=98,
               final_shape=endrows[-1],table=old.meta(stream))
    print('JOINT_MATERIAL_RETURN',json.dumps({k:doc[k] for k in ('whole_shape','final_shape','last')}),flush=True)
    save()


if __name__=='__main__':main()

"""Restore the five finite registrations; change the full geometry under convex finite curvature cuts."""
import json,hashlib,sys,time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import r939_vary_the_constant_height_support_and_both_material_coordinates_of_five_analytically_joined_polar_spheres as old
import r939_close_the_support_displacement_at_every_horizontal_normal_and_keep_every_radial_control_strictly_convex as pos

PER=2*np.pi

class RadiusControls:
    def __init__(self,world,settings):
        sec=world.sec;self.sec=sec
        self.core=old.Basis(settings['shape_knots'],settings['shape_modes'],False,sec.lo,sec.hi)
        self.k=self.core.k;self.n=self.core.n
    def values(self,z,p):
        B=self.core.values(z,p)/np.tile(1-self.k**2,self.n//len(self.k))[None,None,:]
        # The increment acts on the positive free spline before the donor collars are mixed.
        for sign,edge,width in ((1.,self.sec.lo,.021),(-1.,self.sec.hi,.055)):
            s=sign*(z-edge)/width;idx=s<1
            if not np.any(idx):continue
            t=np.clip((s[idx]-.11)/.89,0.,1.);c=sign/(width*.89)
            win=pos.hard.smooth(t)[:,None];d=(30*t*t*(1-t)**2*c)[:,None];dd=(60*t*(1-t)*(1-2*t)*c*c)[:,None]
            A=B[:,idx].copy();B[:,idx]=win*A
            B[1,idx]+=d*A[0];B[2,idx]+=2*d*A[1]+dd*A[0];B[4,idx]+=d*A[3]
        return B

def actual_g(forms):
    G=forms[0]['g'];inv=np.linalg.inv(np.linalg.cholesky(G))
    vals=[];vec=[]
    for f in forms:
        a,v=np.linalg.eigh(inv@f['g']@inv.transpose(0,2,1))
        vals.append(a);vec.append(inv.transpose(0,2,1)@v)
    return np.array(vals),vec

def magnitude(F):
    return float(np.max(abs(F['K'])))

def stats(world,x,u,c):
    return world.original(x,u+PER*world.tau/4,c)

def choose(world,curve,x,u,settings):
    oldsec=world.sec;results=[];best=None
    for floor,order in settings['banks']:
        sec=pos.PositiveSections(oldsec,curve,floor,order)
        world.sec=sec
        try:
            F=stats(world,x,u,world.c)
            rmax=float(np.max(np.linalg.norm(F['X'],axis=1)));wid=float(np.max(abs(F['X'][:,1])))
            z=dict(sec.report,minimum_support=float(F['B'][0].min()),sample_rho=float(F['B'][5].min()),peak=magnitude(F),radius=rmax,width=wid)
            loss=z['peak']+200*max(rmax-1.8,0)+250*(world.tau==0)*max(wid-.56,0)
            if best is None or loss<best[0]:best=loss,sec
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:z=dict(sec.report,rejected=str(err))
        results.append(z)
    if best is None:raise ArithmeticError('No positive reconstructed normal-angle support')
    world.sec=best[1];world.shape=RadiusControls(world,settings)
    return results

def quick_broken(w,c,x,u):
    u=u+w.tau*PER/4;l=w.labels.values(x,u);n=w.ns;j=w.nl
    a=u+l[0]@c[n+j:];q=x+l[0]@c[n:n+j]
    D=np.empty((len(x),2,2))
    for k,b in enumerate((l[1],l[3])):
        D[:,k,0]=(k==0)+b@c[n:n+j];D[:,k,1]=(k==1)+b@c[n+j:]
    ch=w.sec.chart(q,a);z,phi=ch[:,0];H=w.sec.base(z,phi)+w.shape.values(z,phi)@c[:n]
    jj=np.linalg.det(ch[:,1:].transpose(2,1,0))
    return dict(rho=float(H[5].min()),support=float(H[0].min()),spatial_chart=float(jj.min()),material_chart=float(np.linalg.det(D).min()))

def true_cost(worlds,fields,idx,geometry):
    ev,_=actual_g(fields);kk=np.abs(np.log(ev[1:] if idx==0 else ev[idx]))
    k=magnitude(geometry)
    return float(max(kk.max(),.01)+.46*np.log1p(k)+.12*np.sqrt(np.mean(kk**2))),float(kk.max()),k

def solve_rows(worlds,F,idx,physical,budget,settings):
    w=worlds[idx];n=w.size;A=[];rhs=[]
    def rows(a,b,which):
        M=np.zeros((len(a),n+2));M[:,:a.shape[1]]=a
        if which is not None:M[:,n+which]=-1.
        A.extend(M);rhs.extend(b)
    ev,V=actual_g(F);fg=F[idx]
    for i in (range(1,len(F)) if idx==0 else [idx]):
        ray=np.einsum('nia,nijd,nja->nad',V[i],fg['dg'],V[i])
        dl=(-ray if idx==0 else ray/ev[i][:,:,None]);log=np.log(ev[i])
        for order in (0,1):
            for sign in (-1,1):
                y=sign*log[:,order];keep=np.argsort(y)[-50:]
                rows(sign*dl[keep,order],-y[keep],0)
    H=physical['B'];S=physical['S'];p=H[1];rho=H[5];hzz=H[2];mixed=H[4]
    # This uniform slope window makes the frozen lower bound on sqrt(1+p^2) valid.
    tol=.29;a=np.hypot(1,np.maximum(abs(p)-tol,0.));A3=budget*a**3
    Y=np.zeros((len(p),2,2));Y[:,0,0]=rho-1/(budget*a)
    Y[:,1,1]=1+hzz/A3;Y[:,0,1]=Y[:,1,0]=mixed/np.sqrt(A3)
    dY=np.zeros((len(p),2,2,w.ns));dY[:,0,0]=S[5];dY[:,1,1]=S[2]/A3[:,None]
    dY[:,0,1]=dY[:,1,0]=S[4]/np.sqrt(A3)[:,None]
    use=np.max(abs(S[0])+abs(S[1])+abs(S[2]),axis=1)>1e-9
    def addcone(dc):
        dy=np.einsum('nijd,d->nij',dY,dc)
        evals,vec=np.linalg.eigh(Y+dy);err=-evals[:,0]
        sel=np.flatnonzero(use);sel=sel[np.argsort(err[sel])[-min(120,len(sel)):]]
        v=vec[sel,:,0]
        rows(-np.einsum('ni,nijd,nj->nd',v,dY[sel],v),np.einsum('ni,nij,nj->n',v,Y[sel],v),1)
    sel=np.flatnonzero(use)
    bad=sel[np.argsort((hzz/A3)[sel])[-120:]]
    rows(S[2,bad]/A3[bad,None],1-hzz[bad]/A3[bad],1)
    # Evaluate the genuine directional derivative of each of the two branch maxima.
    for j in range(2):
        bad=sel[np.argsort(abs(physical['K'][sel,j]))[-65:]]
        rows(np.sign(physical['K'][bad,j,None])*physical['dk'][bad,j]/budget,
             1-abs(physical['K'][bad,j])/budget,1)
    # Slope and component bounds need only be manufactured once over the whole working geometry grid.
    for sign in (-1,1):rows(sign*S[1,sel],np.full(len(sel),tol),None)
    # Rowwise box from a positive angular-radius measure; applies at all z and angles, including between samples.
    coeff_limit=.80*w.sec.floor/len(w.shape.k)
    bounds=[(max(-settings['shape_trust'],-coeff_limit-c),min(settings['shape_trust'],coeff_limit-c)) for c in w.c[:w.ns]]
    bounds+=[(0.,0.) if idx==0 else (-settings['label_trust'],settings['label_trust'])]*(2*w.nl)
    bounds.extend([(0.,None),(0.,None)])
    dc=np.zeros(w.ns);history=[]
    for _ in range(3):
        addcone(dc)
        result=linprog(np.r_[np.zeros(n),.64,1.],A_ub=np.asarray(A),b_ub=np.asarray(rhs),bounds=bounds,method='highs')
        if not result.success:return None,dict(status=result.message,history=history)
        dc=result.x[:w.ns]
        y=Y+np.einsum('nijd,d->nij',dY,dc)
        gap=float(np.max(-np.linalg.eigvalsh(y[sel])[:,0])-result.x[-1])
        slope=float(np.max(abs(S[1]@dc)));history.append([float(result.x[-2]),float(result.x[-1]),gap,slope])
        if gap<=3e-6:break
    return result.x[:n],dict(history=history,rows=len(A),target_bend=budget,whole_coefficient_bound=coeff_limit)

def actual(world,x,u,c):
    q=world.shape;w=world.c.copy()
    world.c=c
    try:return world.read(x,u)
    finally:world.c=w

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    work=cfg['support_step'];opt=cfg['positive'];log=dict(status='started',banks=[],initial=[],updates=[],held=[],definitions=[])
    start=time.perf_counter_ns()
    def emit(k,row):
        print('POSITIVE_RADIUS_WORLDS',k,json.dumps(row,default=old.convert,allow_nan=False),flush=True)
    def file(name,**kwargs):
        p=out/name;np.savez_compressed(p,**kwargs)
        with p.open('rb') as stream:return dict(name=name,bytes=p.stat().st_size,sha256=hashlib.file_digest(stream,'sha256').hexdigest())
    def flush():
        tmp=out/'latest.json';tmp.write_text(json.dumps(log,default=old.convert,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    basep=Path(sys.argv[2]);worlds=[]
    wx,wu=old.layout(*opt['working']);hx,hu=old.layout(*opt['guard']);cx,cu=old.layout(*opt['comparison'])
    for i,h in enumerate(cfg['hard_inputs']):
        with np.load(basep/h['name']) as native:
            w=old.World(native,i/4,work);worlds.append(w)
        cp=np.load(basep/f'current-true-shape-and-labels-{i}.npz')['coefficients']
        before=quick_broken(w,cp,cx,cu)
        curve,receipt,turns=pos.turn_data(w.sec,opt['spectrum'])
        bank=choose(w,curve,hx,hu,work)
        w.c[w.ns:]=0 if i==0 else cp[w.ns:]*.50
        model=file(f'positive-registered-normal-support-{i}.npz',knots=w.sec.t,coeff=w.sec.coeff,even_frequency=w.sec.m,
                   positive_radius_lower=w.sec.floor,saved_phi_shape=cp,turn_controls=turns,material=w.c)
        row=dict(time=w.tau,prior_held=before,turn=receipt,banks=bank,selected=w.sec.report,definition=model)
        log['banks'].append(row);emit('bank',row);flush()
    def save(stage):
        for j,(nx,na,shift) in enumerate(opt['held']):
            x,u=old.layout(nx,na,shift);F=[w.read(x,u) for w in worlds];ev,_=actual_g(F)
            ref=file(f'true-initial-induced-metric-{stage}-{j}.npz',x=x,u=u,G=F[0]['g'])
            for i,(w,f) in enumerate(zip(worlds,F)):
                P=stats(w,x,u,w.c);cloud=old.geometry_cloud(w,P)
                y=dict(stage=stage,layout=j,time=w.tau,eigen=[ev[i].min(),ev[i].max()],gram=float(abs(ev[i]-1).max()),
                       curvature=magnitude(P),rho=P['B'][5].min(),support=P['B'][0].min(),material_jac=f['jac'].min(),spatial_jac=f['world_jac'].min(),cloud=cloud,
                       reference=ref,field=file(f'positive-radius-held-{stage}-{j}-{i}.npz',x=x,u=u,X=f['X'],N=f['N'],I=f['g'],B=f['B'],principal=f['K'],tangents=f['material_frame']))
                log['held'].append(y);emit('held',y)
            flush()
        defs=[file(f'positive-radius-controls-{stage}-{i}.npz',coefficients=w.c) for i,w in enumerate(worlds)]
        log['definitions'].append(defs);flush()
    save('initial')
    for sweep in range(opt['sweeps']):
        for i in ([0,4,2,1,3] if sweep%2==0 else [3,1,2,4,0]):
            w=worlds[i];F=[v.read(wx,wu) if j!=i else v.read(wx,wu,derivative=True) for j,v in enumerate(worlds)]
            H=[v.read(hx,hu) for v in worlds];C=[v.read(cx,cu) for v in worlds]
            # Geometry and its working directions are read independent of all material changes.
            zero=w.c.copy();zero[w.ns:]=0;P=w.read(wx,wu,zero,derivative=True)
            HP=stats(w,hx,hu,w.c);CP=stats(w,cx,cu,w.c)
            prev=[true_cost(worlds,h,i,p) for h,p in ((H,HP),(C,CP))]
            d,qp=solve_rows(worlds,F,i,P,max(1/.36,.76*max(prev[0][2],prev[1][2])),opt)
            probes=None
            if sweep==0:
                rng=np.random.default_rng(800+i);v=rng.normal(size=w.size);v/=np.linalg.norm(v)
                mask=(wx>.16)&(wx<.85);idx=np.flatnonzero(mask)[::max(1,np.sum(mask)//70)];t=2e-7
                num=(w.read(wx[idx],wu[idx],w.c+t*v)['g']-w.read(wx[idx],wu[idx],w.c-t*v)['g'])/(2*t)
                probes=float(np.max(abs(num-F[i]['dg'][idx]@v)))
                if probes>2e-3:raise AssertionError(f'Interior derivative check {probes}')
            trials=[]
            if d is not None:
                for amp in opt['amplitudes']:
                    candidate=w.c+amp*d
                    try:
                        new=[]
                        for fs,x,u in ((H,hx,hu),(C,cx,cu)):
                            a=fs.copy();a[i]=w.read(x,u,candidate);p=stats(w,x,u,candidate)
                            cost,e,k=true_cost(worlds,a,i,p)
                            new.append([cost,e,k,p['B'][0].min(),np.max(np.linalg.norm(p['X'],axis=1)),np.max(abs(p['X'][:,1])),a[i]['jac'].min()])
                        ok=all(v[0]<r[0]-1e-6 and v[2]<=r[2]*1.015 and v[3]>.36 and v[4]<1.8 and (i or v[5]<.56) and v[6]>.1 for v,r in zip(new,prev))
                        trials.append(dict(amp=amp,gates=new,accepted=bool(ok)))
                        if ok:w.c=candidate;break
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:trials.append(dict(amp=amp,rejected=str(err)))
            rec=dict(sweep=sweep,time=w.tau,old=prev,probes=probes,cone=qp,trials=trials,state=file(f'latest-positive-whole-world-{i}.npz',coefficients=w.c))
            log['updates'].append(rec);emit('update',rec);flush()
    save('final');log.update(status='completed',inner_ns=time.perf_counter_ns()-start);flush();emit('complete',dict(inner_ns=log['inner_ns'],definitions=log['definitions'][-1]))

if __name__=='__main__':main()

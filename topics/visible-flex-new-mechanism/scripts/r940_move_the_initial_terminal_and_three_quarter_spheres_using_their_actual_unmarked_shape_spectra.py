"""Move the physical initial and terminal sections together with all three conserved integrals and real low spectral loads."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import bmat,csr_matrix
import r940_balance_both_focal_contacts_and_pay_for_the_offset_with_a_new_full_sphere_material_flow as prior
actual=prior.actual;prev=prior.prev;joint=prior.joint

def maps(par,cur,bal,n,t):
    p,J=prior.prior_map(par,cur,n,t);a=max(0.,(t-float(bal['onset']))/(1-float(bal['onset'])));a=a*a*(3-2*a)
    return joint.fixed_layers(p,J,bal['centers'],bal['steps'],a)

def mark_rows(x,y,P,Q,weights):
    vals=[];rows=[]
    for sg,ww in zip((1,-1),weights):
        w=ww/ww.sum();xx=x-w@x;yy=y-w@y;u,_,v=np.linalg.svd((xx*w[:,None]).T@yy)
        O=u@np.diag([1,1,sg*np.linalg.det(u@v)])@v;res=yy-xx@O;m=np.sqrt(w@np.sum(res**2,axis=1))
        load=w[:,None]*res/m
        vals.append(m);rows.append(np.r_[-np.einsum('ni,nki->k',load@O.T,P),np.einsum('ni,nki->k',load,Q)])
    return np.array(vals),np.stack(rows)

def relative(s0,s1,n,p,JD,der):
    a=s0.metric(n,der);b=s1.metric(p,der);L=np.linalg.inv(np.linalg.cholesky(a[0]))
    B=joint.gram(joint.local_frame(p),JD)@L.transpose(0,2,1);lam,V=np.linalg.eigh(joint.gram(B,b[0]@B))
    if not der:return np.log(lam).T.ravel(),a[1],b[1]
    V0=L.transpose(0,2,1)@V;V1=B@V
    da=-np.einsum('niu,nkij,nju->nuk',V0,a[3],V0)
    db=np.einsum('niu,nkij,nju->nuk',V1,b[3],V1)/lam[:,:,None]
    rows=np.concatenate((da,db),axis=2).transpose(1,0,2).reshape(2*len(n),-1)
    return np.log(lam).T.ravel(),rows,a[1],b[1],a[4],b[4]

def diameter_differential(m,sec,n):
    # Compute the true supporting pair of the radial body using the same continuous local optimization as the parent.
    d=actual.diameter(m,sec.c,n);return sec.s*d[0]+2*sec.d,d

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    par=np.load(next(root.rglob('changed-complete-registered-three-integral-movie.npz')))
    cur=np.load(next(root.rglob('complete-three-integral-contact-corrected-spherical-motion.npz')))
    bal=np.load(next(root.rglob('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')))
    dat=np.load(next(root.rglob('analytic-reciprocal-sphere-6-0.npz')));m=joint.Model(6);m.centers=list(np.split(dat['axes'],np.cumsum([2*j+1 for j in range(6)])))
    ang,w=joint.quad(cfg['quadrature']);tab=m.tab(ang);v=bal['donor'];target=float(bal['target']);delta=float(bal['offset'])
    n0=prev.fit_mass(bal['coeff'][0],v,tab,w,target)[0]
    fixed=prev.Section(m,n0,delta,tab,w,v).reference
    def section(c):return prev.Section(m,prev.fit_mass(c,v,tab,w,target)[0],delta,tab,w,v,fixed)
    c0=n0.copy();c1=bal['coeff'][-1].copy();s0=section(c0);s1=section(c1);c1=s1.c.copy()
    guard=joint.sphere(cfg['guard_level'])[0];gt=m.tab(guard);R=float(np.min(bal['record'][:,3:6]))-cfg['tube_reserve']
    atoms=np.where(bal['weights'].max(0)>1e-10)[0];work=joint.sphere(cfg['work_level'])[0];n=np.vstack((work,bal['material'][atoms]))
    p,J=maps(par,cur,bal,n,1.);ww=np.zeros((2,len(n)));ww[:,len(work):]=bal['weights'][:,atoms];ww/=ww.sum(1)[:,None]
    ww=(1-cfg['wreg'])*ww+cfg['wreg']/len(n);k=len(v)-1;D0,_=diameter_differential(m,s0,ang);maxD=10*(R-cfg['radius_margin'])
    hist=[];bases=[c0.copy(),c1.copy()];goal=.3*maxD+cfg['mark_margin']
    # A common eigenvalue at each ordered index is a necessary condition independent of every material map.
    def price(a,b,der=False):
        ev0,_,d0=prior.spectrum(a,cfg['eigen_level'],cfg['count'],der);ev1,_,d1=prior.spectrum(b,cfg['eigen_level'],cfg['count'],der)
        ef=np.log(ev1/ev0);mm=relative(a,b,n,p,J,der)
        if der:mag,mr=mark_rows(mm[2],mm[3],mm[4],mm[5],ww)
        else:mag=prev.marked(mm[1],mm[2],ww)[0]
        rr=[actual.own_budget(m,s,guard) for s in (a,b)]
        D,_=diameter_differential(m,a,ang);mk=.3*D+cfg['mark_margin']
        merit=np.max(abs(mm[0]))+cfg['unmarked_weight']*np.max(abs(ef))+cfg['penalty']*(max(0,R-np.min(rr))+max(0,D-maxD)+max(0,mk-min(mag)))
        ret=dict(full=float(np.max(abs(mm[0]))),named=ef.tolist(),mag=mag.tolist(),D=D,min_radius=float(np.min(rr)),merit=float(merit))
        if not der:return ret
        return ret,mm[0],mm[1],np.c_[-d0/ev0[:,None],d1/ev1[:,None]],mag,mr
    first=price(s0,s1);print('TRUE JOINT INITIAL AND TERMINAL BASE',json.dumps(first),flush=True)
    for it in range(cfg['steps']):
        curr,fe,jg,js,mag,mr=price(s0,s1,True);spec=np.asarray(curr['named']);spbr=[];spval=[]
        for idx,s in enumerate((s0,s1)):
            gs=actual.guards(s,gt,R);active=np.unique(np.argpartition(gs,cfg['contacts'],axis=0)[:cfg['contacts']].ravel())
            vals,gr=actual.guards(s,m.tab(guard[active]),R,True);gr=gr.reshape(-1,k);spbr.append(np.pad(gr,((0,0),(idx*k,(1-idx)*k))));spval.extend(vals.ravel())
        # The actual maximizing chord has collinear outward normals at its two feet.
        # A real reevaluation after every step covers switched maximizers.
        D,pair=diameter_differential(m,s0,ang);yy=s0.metric(pair[1],True);chord=yy[1][1]-yy[1][0];e=chord/np.linalg.norm(chord)
        dd=np.r_[np.einsum('a,ka->k',e,yy[-1][1]-yy[-1][0]),np.zeros(k)]
        Ridx=np.argsort(np.max(abs(js),axis=0))[-cfg['shape_columns']:];Ridx=np.unique(np.r_[Ridx,np.argsort(np.max(abs(mr),axis=0))[-10:],np.argsort(np.max(abs(jg),axis=0))[-10:]])
        allowed=Ridx;M=len(allowed);js=js[:,allowed];jg=jg[:,allowed];mr=(mr-.3*dd[None])[:,allowed];gr=np.vstack(spbr)[:,allowed];dd=dd[allowed]
        def block(A,target):
            z=np.zeros((len(A),3));z[:,target]=-1
            return np.c_[A,-A,z]
        A=np.vstack((block(jg,0),block(-jg,0),block(js,1),block(-js,1),block(-gr,2),block(-mr,2),block(dd[None,:],2),
            np.r_[np.ones(2*M),0,0,0][None]))
        b=np.r_[-fe,fe,-spec,spec,spval,mag-(.3*curr['D']+cfg['mark_margin']),maxD-curr['D'],cfg['trust']]
        sol=linprog(np.r_[np.full(2*M,.001),1.,cfg['unmarked_weight'],cfg['penalty']],A_ub=csr_matrix(A),b_ub=b,
                    bounds=[(0,cfg['step'])]*(2*M)+[(0,None)]*3,method='highs')
        if not sol.success:break
        step=np.zeros(2*k);step[allowed]=sol.x[:M]-sol.x[M:2*M];accepted=False
        for alpha in 2.**(-np.arange(9)):
            ac,bc=s0.c.copy(),s1.c.copy();ac[1:]+=alpha*step[:k];bc[1:]+=alpha*step[k:]
            try:a=section(ac);b=section(bc);cand=price(a,b)
            except ValueError:continue
            if cand['merit']>=curr['merit']-1e-5 or cand['min_radius']<min(curr['min_radius'],R)-1e-4:continue
            s0,s1=a,b;hist.append(cand);accepted=True;break
        if not accepted:break
    # The independent ordered spectrum found its largest drift at three quarters of the path.
    # Give that physical section its own compact time correction, with the accepted initial shape fixed.
    tp=.75;b0=bal['coeff'][48]+.5*(s1.c-bases[1]);ss=section(b0);starting=ss.c.copy();pm,jm=maps(par,cur,bal,n,tp)
    eig0=prior.spectrum(s0,cfg['eigen_level'],cfg['count'],False)[0];mid_hist=[]
    def middle(st,der=False):
        ev,_,je=prior.spectrum(st,cfg['eigen_level'],cfg['count'],der);field=relative(s0,st,n,pm,jm,der)
        er=np.log(ev/eig0);rad=min(actual.own_budget(m,st,guard))
        val=max(abs(field[0]))+cfg['unmarked_weight']*max(abs(er))+cfg['penalty']*max(0,R-rad)
        if der:return val,er,je/ev[:,None],field[0],field[1][:,k:],rad
        return val,er.tolist(),float(max(abs(field[0]))),rad
    for it in range(cfg['middle_steps']):
        merit,er,je,fe,gr,rad=middle(ss,True);allg=actual.guards(ss,gt,R)
        ix=np.unique(np.argpartition(allg,cfg['contacts'],axis=0)[:cfg['contacts']].ravel());gg,gj=actual.guards(ss,m.tab(guard[ix]),R,True)
        def ma(J,c):
            extra=np.zeros((len(J),3));extra[:,c]=-1;return np.c_[J,-J,extra]
        A=np.vstack([ma(gr,0),ma(-gr,0),ma(je,1),ma(-je,1),ma(-gj.reshape(-1,k),2),np.r_[np.ones(2*k),0,0,0][None]])
        lp=linprog(np.r_[np.full(2*k,.001),1.,cfg['unmarked_weight'],cfg['penalty']],A_ub=csr_matrix(A),b_ub=np.r_[-fe,fe,-er,er,gg.ravel(),cfg['trust']],
                   bounds=[(0,cfg['step'])]*(2*k)+[(0,None)]*3,method='highs')
        if not lp.success:break
        step=lp.x[:k]-lp.x[k:2*k];ok=False
        for alpha in 2.**(-np.arange(9)):
            cc=ss.c.copy();cc[1:]+=alpha*step
            try:other=section(cc);price_m=middle(other)
            except ValueError:continue
            if price_m[0]>=merit-1e-5 or price_m[-1]<min(rad,R)-1e-4:continue
            ss=other;mid_hist.append(price_m);ok=True;break
        if not ok:break
    mid_delta=ss.c-starting
    print('ACTUAL THREE-QUARTER SPECTRAL CORRECTION',len(mid_hist),middle(ss),flush=True)
    print('TRUE JOINT INITIAL AND TERMINAL UPDATE',len(hist),json.dumps(price(s0,s1)),flush=True)
    np.savez_compressed(out/'changed-initial-and-terminal-physical-fields-with-eight-eigenvalue-loads.npz',initial=s0.c,terminal=s1.c,threequarter=ss.c,mid_delta=mid_delta,old0=bases[0],old1=bases[1],weights=ww,material=n,
        delta=delta,reference=fixed,target=target,donor=v)
    (out/'actual-joint-initial-terminal-changes.json').write_text(json.dumps(dict(first=first,steps=hist)))
    ang,w=joint.quad(cfg['fine']);tab=m.tab(ang);reference=fixed.copy()
    newn=joint.sphere(cfg['fine_level'])[0];newc0=section(s0.c);G0,Y0,_=newc0.metric(newn);Ls=np.linalg.inv(np.linalg.cholesky(G0))
    currentD=diameter_differential(m,newc0,ang)[0];ss=[];cs=[];ef=[]
    for i in range(0,65,2):
        t=i/64
        c=bal['coeff'][i]+max(0,1-2*t)*(s0.c-bases[0])+max(0,2*t-1)*(s1.c-bases[1])+max(0,1-4*abs(t-.75))*mid_delta;sec=section(c);cs.append(sec.c)
        pp,jj=maps(par,cur,bal,newn,t);H,Y,_=sec.metric(pp)
        col=joint.gram(joint.local_frame(pp),jj)@Ls.transpose(0,2,1);lam=np.linalg.eigvalsh(joint.gram(col,H@col));r=actual.own_budget(m,sec,newn)
        ss.append([t,lam.min(),lam.max(),*r,sec.s,sec.d,sec.positive-target])
        if i in (0,32,48,64):ef.append(prior.spectrum(sec,4,cfg['count'],False)[0])
    terminalD=diameter_differential(m,sec,ang)[0];weights,mag=actual.measures(Y0,Y,150);ar=np.asarray(ss)
    print('COMPLETE MOVIE WITH CHANGED INITIAL AND TERMINAL WORLDS',json.dumps(dict(accepted=len(hist),spectrum=[ar[:,1].min(),ar[:,2].max()],
        initialD=currentD,terminalD=terminalD,r=ar[:,3:6].min(),rneed=.1*currentD,signed=mag.tolist(),sneed=.3*currentD,eigenvalues=np.asarray(ef).tolist(),mass_err=np.max(abs(ar[:,-1])))),flush=True)
    np.savez_compressed(out/'complete-spherical-movie-after-paired-spectral-shape-changes.npz',coeff=cs,record=ar,weights=weights,material=newn,laplace=ef,
        delta=delta,target=target,donor=v,reference=fixed)

if __name__=='__main__':main()

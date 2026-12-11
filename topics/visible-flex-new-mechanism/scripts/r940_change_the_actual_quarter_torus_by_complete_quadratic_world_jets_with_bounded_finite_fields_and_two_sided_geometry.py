"""Change the genuinely accepted quarter world in 36 spatial directions per clock knot."""
import json
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import move_the_true_harmonic_and_affinity_rows_of_the_actual_quarter_torus as owned
import bounded_world_jets_of_the_quarter_torus as core
from retained_true_post_affine_quarter_for_quadratic_world_moves import ID,ZIP

op=owned.op;fit=owned.fit;reg=owned.reg;aff=owned.aff
DEN=owned.parent.DEN
OUT='bounded_quadratic_world_fields_on_the_retained_physical_quarter_torus.json'
PAR='the_bounded_quadratic_world_clock_with_a_directed_macro_and_a_fixed_tensor.npz'


class Movie:
    def __init__(self,folder):
        read=lambda n:json.loads((folder/n).read_text())
        binding=read('bound_complete_physical_parent.json')
        if (binding['run'],binding['sha256'])!=(ID,ZIP):raise ArithmeticError('unexpected physical parent')
        W=owned.State(folder,parent_identity=(ID,ZIP))
        old=read(owned.OUT)
        if not old['finished'] or W.hash!=old['source'] or W.view['reference_sha']!=old['reference']:raise ArithmeticError('incomplete affine physical parent')
        if old['selected'] is not None:
            with np.load(folder/owned.PAR,allow_pickle=False) as z:
                if (str(z['world']),str(z['target']),int(z['denominator']))!=(W.hash,W.view['reference_sha'],DEN) or not np.array_equal(z['knots'],W.nodes):
                    raise ArithmeticError('changed affine or material controls')
                W.old=z['coefficients'].copy()
        self.W=W;self.old=old;self.h={}
        W.marks_module=aff;W.control_denominator=DEN
        self.endpoint=core.endpoint_data(W,folder)

    def frame(self,t):
        W=self.W;c,K,b,ms=W.M.state(float(t))
        a=op.interpolate(t,W.nodes,W.old/DEN)
        L=op.physical_matrix(t,W.bn,W.base,W.atoms,W.bd)@np.linalg.cholesky(owned.rows.square(a[W.nm:]))
        raw=reg.rational_jets(W.area.jets(K),b)
        n,w=op.normal_rule(raw[:,1:3])
        return c,K,b,ms*np.sqrt(W.beta/aff.theta(L@L.T,n,w)),a[:W.nm],L

    def registered(self,t,st,q,Wmat):
        c,K,b,s,a,L=st;W=self.W
        u,V=op.chart.chart(q,a,W.kx,W.ky)
        z,J,_=W.M.material(u,float(t),c)
        F=reg.rational_jets(reg.Basis(z,*reg.SH,1).jets(K),b)@L
        return F,(Wmat@V)@J

    @staticmethod
    def raw(st,basis):
        _,K,b,_,_,L=st
        return reg.rational_jets(basis.jets(K),b)@L

    def harmonic(self,st,dim):
        if dim not in self.h:self.h[dim]=reg.Basis(fit.points(dim),*reg.SH,1)
        return self.raw(st,self.h[dim])


def program(data,nodes,trust,weight,fix_initial):
    m=core.DIM*len(nodes)
    row=[];col=[];val=[];rhs=[]
    def add(t,A,y,extras):
        for a,z in zip(np.atleast_2d(A),np.atleast_1d(y)):
            i=len(rhs);rhs.append(-float(z))
            for j,v in owned.parent.pos.interpolate(float(t),nodes):
                row.extend([i]*core.DIM);col.extend(core.DIM*j+np.arange(core.DIM));val.extend(v*a)
            for j,v in extras:row.append(i);col.append(j);val.append(v)
    values=np.array([d[2] for d in data])
    spread=np.maximum(np.ptp(values,axis=0),[.005,.005,.001,.02])
    for t,cut,y,H,geo in data:
        for A,b in cut:add(t,A,b,[(m,-1)])
        for k in range(4):
            for sg in (-1,1):add(t,sg*H[k],sg*y[k],[(m+1+k,-1),(m+5+k,-sg)])
        for A,b in geo:add(t,A,b,[])
    bounds=[(-trust,trust)]*m+[(0,None)]*5+[(None,None)]*4
    if fix_initial:bounds[:core.DIM]=[(0,0)]*core.DIM
    c=np.r_[np.zeros(m),1,np.array(weight)/spread,np.zeros(4)]
    result=linprog(c,A_ub=coo_matrix((val,(row,col)),shape=(len(rhs),len(c))).tocsr(),b_ub=rhs,bounds=bounds,method='highs')
    info=dict(status=int(result.status),message=result.message,trust=trust,weights=weight,fix_initial=fix_initial,rows=len(rhs))
    if not result.success:return None,info
    info.update(linear_peak=float(result.x[m]),linear_ranges=(2*result.x[m+1:m+5]).tolist())
    return np.rint(result.x[:m].reshape(len(nodes),core.NF,3)*DEN).astype(np.int64),info


def calibrate(d,data,nodes,shape):
    """Track one common four-component intrinsic target at the actual world knots."""
    table={float(row[0]):row for row in data}
    goal=np.asarray(table[float(nodes[0])][2])
    Fout=np.zeros((len(nodes),core.NF,3));stats=[]
    scales=np.maximum(np.ptp([z[2] for z in data],axis=0),[.005,.005,.001,.02])
    for i,t in enumerate(nodes):
        _,cuts,base,J0,geo=table[float(t)]
        work=d.frame(t);F=d.harmonic(work,shape);s=work[3];P=core.features(F)
        def evaluate(c,derivative=False):
            return core.laws(F+P@c.reshape(core.NF,3),s,shape,derivative,P)
        # The norm of a true spatial update includes the already exposed two
        # fixed-target spectral sides and the signed focal/chord responses.
        C=np.vstack([a for a,_ in cuts]+[a for a,_ in geo])
        Q=np.eye(core.DIM)+(C.T@C)*(3./len(C))
        L=np.linalg.cholesky(Q)
        c=np.zeros(core.DIM);initial=np.linalg.norm((base-goal)/scales);accepted=0
        y=base;A=J0
        singular=np.linalg.svd(np.linalg.solve(L,(A/scales[:,None]).T).T,compute_uv=False)
        for k in range(5):
            if np.linalg.norm((y-goal)/scales)<1.e-6:break
            if k:y,A=evaluate(c,True)
            B=np.linalg.solve(L,(A/scales[:,None]).T).T
            step=np.linalg.solve(L.T,np.linalg.lstsq(B,(goal-y)/scales,rcond=1.e-9)[0])
            size=max(abs(step))
            if not size>0:break
            step*=min(1.,.012/size)
            old=np.linalg.norm((y-goal)/scales);did=False
            for gain in (1.,.5,.25,.125,.0625):
                v=c+gain*step
                if max(abs(v))>.04:continue
                h=evaluate(v);cost=np.linalg.norm((h-goal)/scales)
                if cost<old-1.e-10:
                    accepted+=1;c=v;y=h;did=True;break
            if not did:break
        Fout[i]=c.reshape(core.NF,3)
        stats.append(dict(time=float(t),steps=accepted,old=float(initial),new=float(np.linalg.norm((y-goal)/scales)),
                          singular=singular.tolist(),intrinsic=y.tolist(),max_coefficient=float(max(abs(c)))))
    return np.rint(Fout*DEN).astype(np.int64),dict(method='nonlinear knotwise intrinsic calibration',knots=stats,
        target=goal.tolist(),norm_scales=scales.tolist())


def main():
    ctx.prec=175;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    d=Movie(p);W=d.W;ts=W.M.ts;nodes=W.nodes;coarse=(25,29);fineH=(39,43)
    Z=np.zeros((len(nodes),core.NF,3),np.int64)
    oldmark=core.directed_price(Z,DEN,W.ep,d.endpoint)
    if not oldmark['valid']:raise ArithmeticError('unchanged body lost its signed and unmarked witnesses')
    radius=lambda m:np.nextafter(float((arb(m['D'])/10).upper()),np.inf)
    r=radius(oldmark);work=np.unique(np.r_[nodes,ts[::5],ts[-1],ts[315],W.view['price_times'][::7]])
    S=dict(finished=False,selected=None,parent=ID,parent_selected=d.old['selected'],target=W.view['reference_sha'],
        base_world=W.hash,full_controls=[len(nodes),core.NF,3],uniform_gauss_fraction=str(d.endpoint['eta']),
        baseline_endpoint=oldmark,proposals=[],trials=[],derivative_checks=[])
    save=lambda:fit.report(o,OUT,S)
    save();data=[]
    for j,t in enumerate(work):
        f=d.frame(t);s=f[3];F,J=d.registered(t,f,W.q,W.W);h=d.harmonic(f,coarse);B=d.raw(f,W.g0)
        y,A=core.laws(h,s,coarse,True)
        cuts=core.metric_rows(F,J,s,15)
        support=[] if j in (0,len(work)//2,len(work)-1) else None
        geo=core.geometry_rows(B,s,r,support=support)
        if j in (0,len(work)//2,len(work)-1):
            c=np.sin(np.arange(core.DIM)*1.29+.4).reshape(core.NF,3);step=2**-17
            h1=core.features(h)@c
            fd=(core.laws(h+step*h1,s,coarse)-core.laws(h-step*h1,s,coarse))/(2*step)
            gap=np.max(abs(fd-A@c.ravel()))
            dz=core.features(B)@c
            fdg=(core.frozen_contact_values(B+step*dz,s,r,support)-core.frozen_contact_values(B-step*dz,s,r,support))/(2*step)
            pred=np.concatenate([g@c.ravel() for g,_ in geo]);ge=float(np.max(abs(fdg-pred)/(1+abs(fdg))))
            original=W.at(t);actual=core.spectrum(s*(J@F[:,1:3]))
            target=owned.simple_spectrum(original,W.scale(original,original['c']),original['c'])
            if max(gap,ge,np.max(abs(actual-target)))>4.e-5:raise ArithmeticError(('physical derivative or registered baseline',gap,ge,actual,target))
            S['derivative_checks'].append([float(t),float(gap),ge,float(max(abs(actual-target)))]);save()
        data.append((float(t),cuts,y,A,geo))
    S['linearization_span']=np.ptp([row[2] for row in data],axis=0).tolist()
    fields=[]
    for tr,w,fix in [(1/512,[.018,.01,.025,.003],True),(1/128,[.05,.022,.065,.004],False),
                     (1/64,[.017,.016,.035,.013],True),(1/32,[.05,.025,.11,.011],False)]:
        c,meta=program(data,nodes,tr,w,fix);idx=len(S['proposals']);S['proposals'].append(meta)
        if c is not None:fields.append((idx,c))
        save()
    c,meta=calibrate(d,data,nodes,coarse)
    fields.append((len(S['proposals']),c));S['proposals'].append(meta);save()
    if fields:np.savez_compressed(o/'all_full_bounded_quadratic_world_directions.npz',numbers=[i for i,_ in fields],
        fields=np.stack([c for _,c in fields]),knots=nodes,denominator=DEN,old_affine=W.old,target=W.view['reference_sha'])
    fs=[Z/DEN];radii=[r];keys=[None];seen={Z.tobytes()}
    for j,c in fields:
        for div in (1,2,4,8,16,32):
            a=np.rint(c/div).astype(np.int64)
            if a.tobytes() in seen:continue
            seen.add(a.tobytes());m=core.directed_price(a,DEN,W.ep,d.endpoint)
            row=dict(proposal=j,divisor=div,marks=m);S['trials'].append(row)
            if m['valid']:fs.append(a/DEN);radii.append(radius(m));keys.append(len(S['trials'])-1)
    original=d.old['independent_baseline'] if d.old['selected'] is None else d.old['trials'][d.old['selected']]['sides']
    limit=max(original);save()
    fine=np.unique(np.r_[ts,(ts[:-1]+ts[1:])/2,(3*ts[:-1]+ts[1:])/4,(ts[:-1]+3*ts[1:])/4,
        W.view['price_times'],W.view['geometry_times'],(np.arange(119)+.316)/119,(np.arange(211)+.4129)/211,
        (np.arange(167)+.671)/167,(np.arange(127)+.4563)/127])
    live=set(range(len(fs)));ii=np.arange(len(W.q));it=np.arange(len(fine))
    hot=d.old.get('trials',[]);crit=[np.argmin(abs(fine-v)) for x in hot for v in x.get('hot',[])]
    novel=np.searchsorted(fine,(np.arange(127)+.4563)/127)
    sides=np.zeros((len(fs),2))
    # Establish the actual inherited peak at the new times on every material site before screening.
    for i in novel:
        t=fine[i];f=d.frame(t);F,J=d.registered(t,f,W.q,W.W)
        sides[0]=np.maximum(sides[0],core.spectrum(f[3]*(J@F[:,1:3])))
    limit=max(limit,max(sides[0]))
    for stage,(times,ids) in enumerate([(np.unique(np.r_[crit,it[::13],it[-1]]).astype(int),ii[::11]),
             (np.unique(np.r_[crit,it[::4],it[-1]]).astype(int),ii[::4]),(it,ii)]):
        for j,i in enumerate(times):
            t=fine[i];st=d.frame(t);F,J=d.registered(t,st,W.q[ids],W.W[ids])
            T=st[3]*(J@F[:,1:3]);P=st[3]*(J@core.features(F)[:,1:3])
            for k in list(live):
                c=op.interpolate(t,nodes,fs[k]);v=core.spectrum(T+P@c)
                sides[k]=np.maximum(sides[k],v)
                if k and max(sides[k])>=limit-1.e-10:live.remove(k)
            if stage==2 and (j+1)%180==0:
                S['spectral_progress']=[j+1,len(times),len(live),sides.tolist()];save()
        S['spectral_stage']=[stage,len(times),len(ids),len(live)];save()
    S['fixed_baseline']=sides[0].tolist();S['fixed_stations']=[len(fine),len(ii)]
    for k in range(1,len(fs)):S['trials'][keys[k]].update(sides=sides[k].tolist(),complete_spectrum=k in live)
    save();geo=np.unique(np.r_[ts,W.view['geometry_times'],(np.arange(163)+.351)/163,(np.arange(131)+.109)/131,(np.arange(101)+.727)/101])
    scores=np.zeros((len(fs),3))
    for t in geo:
        f=d.frame(t);B=d.raw(f,W.gf);P=core.features(B)
        for k in list(live):
            c=op.interpolate(t,nodes,fs[k]);g=aff.contact_price(f[3]*(B+P@c),radii[k])
            scores[k]=np.maximum(scores[k],g)
            if k and max(scores[k])>=1:live.remove(k)
    S['geometry_baseline']=scores[0].tolist();S['geometry_stations']=[len(geo),len(W.gf.x)]
    for k in range(1,len(fs)):S['trials'][keys[k]].update(contact=scores[k].tolist(),complete_geometry=k in live)
    harm=np.unique(np.r_[ts,(np.arange(37)+.29)/37,(np.arange(31)+.105)/31])
    hs={k:[] for k in live}
    for t in harm:
        f=d.frame(t);H=d.harmonic(f,fineH);P=core.features(H)
        for k in live:
            c=op.interpolate(t,nodes,fs[k]);hs[k].append(core.laws(H+P@c,f[3],fineH))
    def describe(z):
        z=np.asarray(z);return dict(ranges=np.ptp(z,axis=0).tolist(),end=(z[-1]-z[0]).tolist(),marked315=(z[np.searchsorted(harm,ts[315])]-z[0]).tolist())
    S['intrinsic_baseline']=base=describe(hs[0]);S['intrinsic_stations']=[len(harm),*fineH]
    best=max(sides[0])
    for k in sorted(live-{0},key=lambda k:max(sides[k]),reverse=True):
        h=describe(hs[k]);j=keys[k];S['trials'][j]['intrinsic']=h
        if max(sides[k])>=best-1.e-10:continue
        if abs(h['end'][2])>=abs(base['end'][2]) or max(abs(np.array(h['marked315'][:2])))>=max(abs(np.array(base['marked315'][:2]))):continue
        S['selected']=j;best=max(sides[k])
        np.savez_compressed(o/PAR,fields=np.rint(fs[k]*DEN).astype(np.int64),knots=nodes,denominator=DEN,
            axes=core.AXES,old_affine=W.old,base_world=W.hash,target=W.view['reference_sha'],parent_zip=ZIP)
        save()
    S['finished']=True;save()
    print('finite rational physical fields on the true quarter',S['fixed_stations'],S['fixed_baseline'],S['intrinsic_baseline'],
        'uniform Gauss normal fraction',S['uniform_gauss_fraction'],'selected',S['selected'],
        S['trials'][S['selected']] if S['selected'] is not None else None,flush=True)


if __name__=='__main__':main()

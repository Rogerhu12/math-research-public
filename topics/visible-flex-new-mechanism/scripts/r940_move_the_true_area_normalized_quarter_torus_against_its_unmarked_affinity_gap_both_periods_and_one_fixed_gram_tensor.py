"""Use the actual post-affine parent to decrease both harmonic periods, its unmarked affinity gap and a fixed tensor."""
from fractions import Fraction
import json
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import test_the_saved_mixed_world_and_material_fields_of_the_actual_quarter_torus as previous
import affine_harmonic_and_unmarked_quarter_rows as rows
from actual_screened_quarter_for_period_and_affinity import ID,ZIP

parent=previous.parent;op=previous.op;reg=previous.reg;fit=previous.fit;aff=previous.aff
OUT='periods_and_unmarked_affinity_of_the_spectrally_and_geometrically_priced_quarter_world.json'
PAR='the_actual_dyadic_post_affinity_and_two_anchored_material_clocks_on_the_changed_torus.npz'


def program(data,nodes,trust,weights):
    ii=[];jj=[];vv=[];rhs=[];n=5*len(nodes)
    def add(t,J,b,extra):
        for row,z in zip(np.atleast_2d(J),np.atleast_1d(b)):
            h=len(rhs)
            for j,w in parent.pos.interpolate(float(t),nodes):
                ii.extend([h]*5);jj.extend(5*j+np.arange(5));vv.extend(w*row)
            for col,x in extra:ii.append(h);jj.append(col);vv.append(x)
            rhs.append(float(z))
    # There is one common, freely chosen real center per scalar for every physical time.
    for t,grams,h,J,geom in data:
        for A,b in grams:add(t,A,-b,[(n,-1)])
        for k in range(3):
            for sg in (-1,1):add(t,sg*J[k],-sg*h[k],[(n+1+k,-1),(n+4+k,-sg)])
        for A,b in geom:add(t,A,-b,[])
    scale=np.ptp([v[2] for v in data],axis=0)
    cost=np.r_[np.zeros(n),1.,weights/np.maximum(scale,1.e-4),np.zeros(3)]
    bounds=[(-trust,trust)]*n+[(0,None)]*4+[(None,None)]*3
    sol=linprog(cost,A_ub=coo_matrix((vv,(ii,jj)),shape=(len(rhs),n+7)).tocsr(),b_ub=rhs,bounds=bounds,method='highs')
    meta=dict(status=int(sol.status),message=sol.message,trust=trust,weights=weights.tolist(),rows=len(rhs))
    if not sol.success:return None,meta
    meta.update(peak=float(sol.x[n]),ranges=(2*sol.x[n+1:n+4]).tolist())
    return np.rint(sol.x[:n].reshape(-1,5)*parent.DEN).astype(np.int64),meta


class State:
    def __init__(self,p,parent_identity=(ID,ZIP)):
        read=lambda name:json.loads((p/name).read_text())
        bind=read('bound_complete_physical_parent.json');prior=read(previous.OUT);old=read(parent.OLD)
        if (bind['run'],bind['sha256'])!=parent_identity or not prior['finished'] or not old['finished']:raise ArithmeticError('changed physical input')
        self.prior=prior;self.M,self.view=parent.pos.portable.load(p/parent.ref.PAR);self.ep=read(parent.ref.REPORT)['endpoint']
        self.hash=fit.digest(self.M.K)
        if self.hash!=prior['source'] or self.view['reference_sha']!=prior['reference']:raise ArithmeticError('world/target identity')
        self.q=self.view['price_material'];self.W=np.linalg.inv(np.linalg.cholesky(self.view['held_reference_tensor']))
        self.marks=aff.endpoints(self.M,self.ep)
        self.kx,self.ky,self.lock=op.chart.knots_and_end_indices(aff.epcheck.points((25,29)),self.marks[0]);self.nm=3*(len(self.kx)+len(self.ky))
        with np.load(p/parent.FIELD) as z:
            self.base=z['coefficients'].copy();self.atoms=z['atom_deltas_times_sixteen'].copy();self.bn=z['knots'].copy();self.bd=int(z['denominator'])
            bq=Fraction(int(z['initial_squared_numerator']),int(z['initial_squared_denominator']))
            self.beta=float(bq)
            if Fraction.from_float(self.beta)!=bq:raise ArithmeticError('initial squared physical scale requires exact endpoint interval')
        self.nodes=np.array(prior['clock'])
        if prior['selected'] is None:self.old=np.zeros((len(self.nodes),self.nm+5),np.int64)
        else:
            with np.load(p/previous.PAR) as z:
                if str(z['world'])!=self.hash or str(z['target'])!=self.view['reference_sha'] or int(z['denominator'])!=parent.DEN or not np.array_equal(z['knots'],self.nodes):raise ArithmeticError('attained parent material and physical clock')
                self.old=z['coefficients'].copy()
        self.area=reg.Basis(fit.points((97,109),.437),*reg.SH,1)
        self.harm={n:reg.Basis(fit.points(n),*reg.SH,1) for n in [(25,29),(39,43)]}
        self.g0=reg.Basis(fit.unique_rows(np.vstack((self.M.g['BG'].x,fit.points((33,37),.337)))),*reg.SH,2)
        self.gf=reg.Basis(fit.unique_rows(np.vstack((self.g0.x,fit.points((47,53),.719),fit.points((61,67),.435)))),*reg.SH,2)

    def endpoints(self,extra):
        return rows.directed_marks(self.old[:,self.nm:]+extra,parent.DEN,self.base,self.bd,self.atoms,self.beta,self.ep,self.marks)

    def at(self,t,need_tensor=True,harmonic=None,geometry=None):
        st=self.M.state(float(t));_,K,b,s=st
        L=op.physical_matrix(t,self.bn,self.base,self.atoms,self.bd)
        a=op.interpolate(t,self.nodes,self.old/parent.DEN);c=a[self.nm:]
        U=reg.rational_jets(self.area.jets(K),b)[:,1:3]
        n,w=op.normal_rule(U);result=dict(c=c,L=L,n=n,w=w,areaT=U@L)
        if need_tensor:
            z,J=op.chart.chart(self.q,a[:self.nm],self.kx,self.ky)
            result['T']=(self.W@J)@(self.M.jets(float(t),z,st,1)@L)
        if harmonic is not None:
            T=reg.rational_jets(self.harm[harmonic].jets(K),b)[:,1:3]@L
            result['H']=T.reshape(*harmonic,2,3)
        if geometry is not None:result['F']=s*(reg.rational_jets(geometry.jets(K),b)@L)
        return result

    def scale(self,st,c):
        P=st['L']@rows.square(c)@st['L'].T
        return np.sqrt(self.beta/aff.theta(P,st['n'],st['w']))


def simple_spectrum(st,s,c):
    T=st['T'];e=np.linalg.eigvalsh(s*s*(T@rows.square(c)@T.swapaxes(1,2)))
    return np.array([1-e[:,0].min(),e[:,1].max()-1])


def reprice_completed_angular_intervals(folder):
    from flint import arb
    from fractions import Fraction
    def exact(x):
        q=Fraction(float.fromhex(x));return arb(q.numerator)/q.denominator
    def clip(x):return max(arb(0),min(arb(1),x))
    angles=[]
    for i in range(3):
        words=(folder/f'previous_physical_134_affinity_cells_{i}.txt').read_text().split()
        if len(words)!=15:raise ArithmeticError('missing completed interval integral')
        a=[]
        for l,h in zip(words[:12:2],words[1:12:2]):
            lo,hi=exact(l),exact(h);a.append((lo+hi)/2+arb(0,((hi-lo)/2).upper()))
        area,n1,n2,g11,g12,g22=a
        upper=max(arb(1),(g11*g22-g12**2).upper())
        err=clip((1/upper.sqrt()).lower()).acos().upper()
        lo=arb(0);hi=arb.pi().upper()/2
        for n,g in [(n1,g11),(n2,g22)]:
            b=n/(area*g).sqrt()
            lo=max(lo,(clip(b.upper()).acos()-err).lower())
            hi=min(hi,(clip(b.lower()).acos()+err).upper())
        if lo>hi:raise ArithmeticError('inconsistent true half-density angle')
        angles.append((lo,hi))
    out=[]
    for j,i in [(0,1),(0,2),(1,2)]:
        dis=max(arb(0),angles[i][0]-angles[j][1],angles[j][0]-angles[i][1]).lower()
        l=arb(0);h=arb(1)/4
        for _ in range(53):
            m=(l+h)/2
            if dis>2*(m.asin()+m.atan()):l=m
            else:h=m
        out.append(dict(phases=[[0,315,332][j],[0,315,332][i]],angle_gap=str(dis),epsilon_lower=str(l.lower())))
    return dict(angles=[[str(l),str(h)] for l,h in angles],comparisons=out)

def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    W=State(p);ts=W.M.ts;nodes=W.nodes;Z=np.zeros((len(nodes),5),np.int64)
    radius=lambda m:np.nextafter(float((arb(m['initial_diameter_upper'])/10).upper()),np.inf)
    oldmark=W.endpoints(Z)
    if not oldmark['valid']:raise ArithmeticError('parent lost endpoint')
    r=radius(oldmark)
    baseline=W.prior['baseline'] if W.prior['selected'] is None else W.prior['trials'][W.prior['selected']]['held_windows'][-1][3]
    S=dict(finished=False,selected=None,source=W.hash,reference=W.view['reference_sha'],parent_selected=W.prior['selected'],
        baseline=baseline,parent_marks=oldmark,derivative_checks=[],proposals=[],trials=[])
    S["completed_original_134_angular_measurement"]=reprice_completed_angular_intervals(p)
    print("angular repricing of the recorded physical Cholesky 134",S["completed_original_134_angular_measurement"],flush=True)
    save=lambda:fit.report(o,OUT,S)
    when=np.unique(np.r_[nodes,ts[::4],ts[-1],W.view['price_times'][::8],ts[315]])
    data=[];save()
    for i,t in enumerate(when):
        st=W.at(t,True,(25,29),W.g0);c=st['c'];s=W.scale(st,c);da=rows.area_scale(st['areaT'],c)
        h,J=rows.intrinsic(st['H'],c,True)
        A,_=rows.tensor(st['T'],s,c,da)
        geom,_=rows.contacts(st['F'],c,s,da,r)
        if i in (0,len(when)//2,len(when)-1):
            d=np.cos(np.arange(5)*.83+.1);e=2**-15
            a=rows.intrinsic(st['H'],c+e*d);b=rows.intrinsic(st['H'],c-e*d);fd=(a-b)/(2*e)
            g=(np.log(W.scale(st,c+e*d))-np.log(W.scale(st,c-e*d)))/(2*e)
            error=max(float(np.max(abs(fd-J@d))),abs(g+.5*da@d))
            if error>3.e-7:raise ArithmeticError('incorrect actual Cholesky or area derivative '+str((error,fd,J@d)))
            S['derivative_checks'].append([float(t),error]);save()
        data.append((t,A,h,J,geom))
    H=np.array([d[2] for d in data]);S['work_intrinsic_ranges']=np.ptp(H,axis=0).tolist()
    S['work_actual_intrinsic_endpoint_difference']=(H[-1]-H[0]).tolist();qs=[];idx=[]
    for trust,ws in ((.0035,[.014,.01,.025]),(.009,[.03,.018,.08]),(.018,[.025,.025,.16]),(.035,[.05,.026,.2])):
        f,meta=program(data,nodes,trust,np.array(ws));idx0=len(S['proposals']);S['proposals'].append(meta)
        if f is not None:qs.append(f);idx.append(idx0)
        save()
    if qs:np.savez_compressed(o/'all_harmonic_affinity_world_proposals.npz',fields=np.stack(qs),programs=idx,knots=nodes,denominator=parent.DEN,world=W.hash)
    fs=[];keys=[];radii=[];seen=set()
    for j,c in zip(idx,qs):
        for g in (1,2,4,8,16,32):
            field=np.rint(c/g).astype(np.int64);key=field.tobytes()
            if key in seen:continue
            seen.add(key);marks=W.endpoints(field);row=dict(source=j,divisor=g,marks=marks);S['trials'].append(row)
            if marks['valid']:
                fs.append(field/parent.DEN);keys.append(len(S['trials'])-1);radii.append(radius(marks))
    fs.append(Z/parent.DEN);baseidx=len(fs)-1;radii.append(r)
    fine=np.unique(np.r_[ts,(ts[1:]+ts[:-1])/2,W.view['price_times'],W.view['geometry_times'],
        (np.arange(119)+.316)/119,(np.arange(211)+.4129)/211,(ts[:-1]+3*ts[1:])/4,(3*ts[:-1]+ts[1:])/4,(np.arange(167)+.671)/167])
    sides=np.zeros((len(fs),2));hot=np.zeros((len(fs),2));live=set(range(len(fs)));base_peak=max(baseline)
    novelty=np.searchsorted(fine,(np.arange(167)+.671)/167)
    old_sites=np.unique(np.r_[np.arange(0,len(fine),11),np.searchsorted(fine,ts[315]),len(fine)-1])
    first=np.r_[novelty,np.setdiff1d(old_sites,novelty)]
    seq=np.r_[first,np.setdiff1d(np.arange(len(fine)),first)]
    # Reuse every genuinely evaluated material jet for all affine proposals.
    for number,jt in enumerate(seq):
        t=fine[jt];st=W.at(t)
        for i in list(live):
            c=st['c']+op.interpolate(t,nodes,fs[i]);s=W.scale(st,c);v=simple_spectrum(st,s,c)
            hot[i]=np.where(v>sides[i],t,hot[i]);sides[i]=np.maximum(sides[i],v)
            if number>=len(novelty) and i!=baseidx and max(sides[i])>=base_peak-1.e-10:live.remove(i)
        if number+1==len(novelty):base_peak=max(base_peak,max(sides[baseidx]))
        if (number+1)%128==0:
            S['spectral_progress']=[number+1,len(fine),len(live),sides.tolist()];save()
    S['independent_baseline']=sides[baseidx].tolist();S['independent_stations']=[len(fine),len(W.q)]
    for i,k in enumerate(keys):S['trials'][k].update(sides=sides[i].tolist(),full_spectrum=i in live,hot=hot[i].tolist())
    save()
    geo=np.unique(np.r_[ts,W.view['geometry_times'],(np.arange(163)+.351)/163,(np.arange(131)+.109)/131])
    G=np.zeros((len(fs),3))
    for j,t in enumerate(geo):
        st=W.at(t,False,geometry=W.gf)
        for i in list(live):
            c=st['c']+op.interpolate(t,nodes,fs[i]);s=W.scale(st,c)
            score=aff.contact_price(s*st['F']@np.linalg.cholesky(rows.square(c)),radii[i]);G[i]=np.maximum(G[i],score)
            if i!=baseidx and max(G[i])>=1:live.remove(i)
    S['base_geometry']=G[baseidx].tolist();S['geometry_stations']=[len(geo),len(W.gf.x)]
    for i,k in enumerate(keys):S['trials'][k].update(contact=G[i].tolist(),full_geometry=i in live)
    save();harm=np.unique(np.r_[ts,ts[315],(np.arange(37)+.29)/37]);hv={i:[] for i in live}
    for t in harm:
        st=W.at(t,False,harmonic=(39,43))
        for i in live:
            c=st['c']+op.interpolate(t,nodes,fs[i]);hv[i].append(rows.intrinsic(st['H'],c))
    def report_curve(i):
        h=np.asarray(hv[i]);return dict(ranges=np.ptp(h,axis=0).tolist(),end=(h[-1]-h[0]).tolist(),marked315=(h[np.searchsorted(harm,ts[315])]-h[0]).tolist())
    S['intrinsic_baseline']=base=report_curve(baseidx);best=max(sides[baseidx])
    for i in sorted(live-{baseidx},key=lambda j:max(sides[j]),reverse=True):
        v=report_curve(i);row=S['trials'][keys[i]];row['intrinsic']=v
        if max(sides[i])>=best-1.e-10 or abs(v['end'][2])>=abs(base['end'][2]):continue
        if max(abs(np.array(v['marked315'][:2])))>=max(abs(np.array(base['marked315'][:2]))):continue
        best=max(sides[i]);S['selected']=keys[i]
        new=W.old.copy();new[:,W.nm:]+=np.rint(fs[i]*parent.DEN).astype(np.int64)
        np.savez_compressed(o/PAR,world=W.hash,target=W.view['reference_sha'],knots=nodes,coefficients=new,denominator=parent.DEN,
            xknots=W.kx,yknots=W.ky,endpoint_indices=W.lock,affinity_parent_zip=ZIP)
        save()
    S['finished']=True;save()
    print('actual period-affinity world',len(harm),len(fine),S['independent_baseline'],S['intrinsic_baseline'],S['selected'],
          None if S['selected'] is None else S['trials'][S['selected']],flush=True)


if __name__=='__main__':main()

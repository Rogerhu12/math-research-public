"""Move both real endpoint surfaces using every marked intermediate metric and both endpoint energy forms."""
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
import r939_deform_the_actual_initial_spindle_inside_its_exact_diameter_ball_and_take_both_registered_metric_and_boundary_energy_variations as core

previous=core.previous
ambient=core.ambient


class Joint:
    def __init__(self,pairs,endpoint_fields,meshes,hard,op):
        self.pairs=pairs
        self.fields=endpoint_fields
        self.meshes=meshes
        self.hard=hard
        self.op=op
        self.sym=[previous.Symmetry(m.field.space) for m in meshes]
        self.cols=sum(s.nc for s in self.sym)
        self.counts=np.cumsum([0]+[s.nc for s in self.sym])
        self.weights=np.asarray(op['weights'])
        if len(self.weights)!=11:raise ValueError('Provide four material, two curvature, two ball, matrix, area and capacity weights')

    def read(self,C,rays=False):
        R=[m.read(c) for m,c in zip(self.meshes,C)]
        row=dict(gram=[],mu=[],curvature=[],cloud=[],bounds=[])
        marked=[]
        for i,p in enumerate(self.pairs):
            state=p.read(*C,rays=True);marked.append(state)
            v=state[2];row['gram'].append(float(np.max(abs(v-1))))
            row['mu'].append([v.min(),v.max()])
        geometric=[]
        for idx,(group,c) in enumerate(zip(self.fields,C)):
            measured=[f.read(c) for f in group]
            geometric.append(measured)
            row['curvature'].append(max(abs(v['K']).max() for v in measured))
            v=measured[0]
            row['cloud'].append(previous.prior.phys.cloud(v['X'],v['N'],self.hard[idx],self.op['r']))
            row['bounds'].append(group[0].space.bound(c)[0])
        v0,v4=R
        row['spectrum']=[float(eigh(v4['L'],v0['U'],eigvals_only=True)[-1]),
                         float(eigh(v0['L'],v4['U'],eigvals_only=True)[-1])]
        row['area']=[v0['area'],v4['area']]
        row['capacity']=[v0['U'][0,0],v4['U'][0,0]]
        row['area_error']=row['area'][1]/row['area'][0]-1
        row['capacity_error']=row['capacity'][1]/row['capacity'][0]-1
        contact=[max(v['depth'] for v in cl['ordered']) for cl in row['cloud']]
        values=np.r_[row['gram'],np.asarray(row['curvature'])-self.op['B'],contact,
                     max(row['spectrum'])-1,abs(row['area_error']),abs(row['capacity_error'])]
        row['objective']=float(self.weights@np.maximum(values,0))
        return row,(R,marked,geometric) if rays else None

    def cuts(self,C,state,detail):
        R,marked,geo=state
        rows=[];rhs=[]
        def send(j,x,d0,d4):
            v=np.zeros(self.cols+len(self.weights))
            for i,d in enumerate((d0,d4)):
                if d is not None:v[self.counts[i]:self.counts[i+1]]=self.sym[i].fold(d)
            v[self.cols+j]=-1;rows.append(v);rhs.append(-x)
        for i,(p,parts) in enumerate(zip(self.pairs,marked)):
            A,B,mu,V=parts
            for j,k in previous.sample_rays(abs(mu-1),self.op['material_sites']):
                d0,d4=p.row(A,B,mu,V,j,k)
                for s in (-1.,1.):
                    send(i,s*(mu[j,k]-1),s*d0,None if d4 is None else s*d4)
        for i,(group,worlds) in enumerate(zip(self.fields,geo)):
            for field,Y in zip(group,worlds):
                for k in (0,1):
                    score=abs(Y['K'][:,k])
                    for j in np.argsort(score)[-self.op['curvature_sites']:]:
                        d=np.sign(Y['K'][j,k])*field.bend_row(Y,j,k)
                        send(4+i,score[j]-self.op['B'],d if i==0 else None,d if i==1 else None)
            for sign,entry in zip((-1.,1.),detail['cloud'][i]['ordered']):
                d=previous.ball_gradient(group[0],worlds[0],self.hard[i],entry,sign,self.op['r'])
                send(6+i,entry['depth'],d if i==0 else None,d if i==1 else None)
        for val,a,b,_,_ in core.full_energy_rows(*self.meshes,*R,top=3):
            send(8,val-1,a,b)
        for j,(v,a,b) in enumerate(core.two_forms(*self.meshes,*R)):
            for s in (-1.,1.):send(9+j,s*v,s*a,s*b)
        return np.asarray(rows),np.asarray(rhs)

    def step(self,C,trust):
        old,state=self.read(C,True)
        A,b=self.cuts(C,state,old)
        scales=[]
        for sym in self.sym:
            sp=sym.space
            widths=np.array([sp.knots[i+6]-sp.knots[i] for i in range(3,sp.nr-3)])
            size=np.minimum(self.op['trust'],self.op['floor']+self.op['width_factor']*widths**2)
            scales.append(trust*np.repeat(size,sp.na//2*3))
        scale=np.concatenate(scales);A[:,:self.cols]*=scale
        v=linprog(np.r_[np.zeros(self.cols),self.weights],A_ub=A,b_ub=b,
                  bounds=[(-1.,1.)]*self.cols+[(0.,None)]*len(self.weights),method='highs')
        if not v.success:return C,[np.zeros_like(c) for c in C],dict(accepted=0.,reason=v.message,before=old,trials=[])
        change=scale*v.x[:self.cols]
        D=[sym.expand(change[self.counts[i]:self.counts[i+1]]) for i,sym in enumerate(self.sym)]
        out=dict(before=old,linear=v.fun,accepted=0.,trials=[])
        for f in self.op['rates']:
            trial=[a+f*d for a,d in zip(C,D)]
            bounds=[sym.space.bound(a)[0] for sym,a in zip(self.sym,trial)]
            if max(bounds)>=self.op['bound']:
                out['trials'].append(dict(rate=f,reason=['spatial_diffeomorphism'],bounds=bounds));continue
            new,_=self.read(trial)
            failures=[]
            if new['objective']>=old['objective']-self.op['min_gain']:failures.append('weighted_objective')
            if max(new['spectrum'])>max(old['spectrum'])+self.op['energy_margin']:failures.append('boundary_matrix')
            if max(new['gram'])>max(old['gram'])+self.op['gram_margin']:failures.append('marked_tensor')
            for j in (0,1):
                if new['curvature'][j]>old['curvature'][j]+self.op['bend_margin'][j]:failures.append('curvature_'+str(j))
            out['trials'].append(dict(rate=f,reason=failures,**new))
            if not failures:
                out.update(accepted=f,after=new)
                return trial,D,out
        return C,D,out

    def certify_direction(self,c):
        """Measure a nonzero signed bend derivative and a both-end marked boundary Rayleigh derivative."""
        old,state=self.read(c,True);R,marked,geom=state
        field=self.fields[0][0]
        W=geom[0][0]
        # Select a genuinely adjustable bending direction in the free annulus.
        ids=np.argsort(-abs(W['K']).max(axis=1))
        for j in ids:
            k=int(np.argmax(abs(W['K'][j])));raw=field.bend_row(W,j,k)
            d=self.sym[0].fold(raw)
            if np.linalg.norm(d)>.002 and abs(W['K'][j,0]-W['K'][j,1])>.008:break
        else:raise ArithmeticError('No nonzero simple signed curvature found for this independent derivative check')
        direction=self.sym[0].expand(d/np.linalg.norm(d));h=2e-7
        bend_fd=(field.read(c[0]+h*direction)['K'][j,k]-field.read(c[0]-h*direction)['K'][j,k])/(2*h)
        bend=float(np.sum(raw*direction))
        lam,a,b,v,side=next(core.full_energy_rows(*self.meshes,*R,top=1))
        parts=[self.sym[i].fold(g) for i,g in enumerate((a,b))]
        length=np.sqrt(sum(np.sum(g*g) for g in parts));D=[s.expand(g/length) for s,g in zip(self.sym,parts)]
        def E(hh):
            a,b=[m.read(y+hh*d) for m,y,d in zip(self.meshes,c,D)]
            return (v@b['L']@v)/(v@a['U']@v)
        fd=(E(h)-E(-h))/(2*h)
        exact=np.sum(a*D[0])+np.sum(b*D[1])
        p=self.pairs[-1];SA,SB,mu,V=marked[-1]
        j,k=np.unravel_index(np.argmax(abs(mu-1)),mu.shape);va=V[j,:,k]
        ga,gb=p.row(SA,SB,mu,V,j,k)
        def marked_ray(hh):
            A=p.source.read(c[1]+hh*D[1]);B=p.target.read(c[0]+hh*D[0])
            return np.sum((va@A['T'][j])**2)/np.sum((va@p.J[j]@B['T'][j])**2)
        mf=(marked_ray(h)-marked_ray(-h))/(2*h)
        me=np.sum(ga*D[0])+np.sum(gb*D[1])
        errors=np.abs([bend_fd-bend,exact-fd,me-mf])/np.maximum(1.,np.abs([bend,exact,me]))
        if np.max(errors)>8e-5:raise ArithmeticError(f'Actual nonzero coupled derivatives differ: {errors}')
        return dict(curvature=[bend,bend_fd],energy=[exact,fd],marked=[me,mf],relative_errors=errors)

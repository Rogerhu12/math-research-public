"""Every true moved height cut and every material spline corner on the full nonaxis bridge."""
import numpy as np
from r885_complete_named_scientific_operands import raw,aid,sha
from r894_physical_capacity_and_current_angular_density import Space,metric,pd,derivative_rows
from r896_complete_coaxial_world_and_two_ended_spatial_columns import Bridge,material_angle_map,WINDOWS,WIDTH
from r896_complete_two_speed_clocks_and_cone_free_waist import TwoClocks,Growth,Extrema

class World:
    def __init__(self,book,parent,opt):
        self.ident=sha(raw([opt['world_id'],parent['identity']]))
        self.parents={'complete_original_R892':parent}
        def solve_clocks():
            clocks=TwoClocks()
            def record(g):
                return dict(data={k:v for k,v in vars(g).items() if k!='E'},envelope=vars(g.E))
            return dict(left=clocks.inner.receipt(),right=clocks.outer.receipt(),knots=clocks.cuts(),
                        waist=[clocks.left,clocks.right],coefficients=[record(clocks.inner),record(clocks.outer)],
                        interpretation='R896 Sections 1 and 2')
        self.profile=book.unit('both_exact_schedule_parent_functions_and_numeric_Darboux_debits',[],solve_clocks)
        self.clock=TwoClocks.__new__(TwoClocks)
        self.clock.left,self.clock.right=self.profile['waist']
        def restore(r):
            g=Growth.__new__(Growth);g.__dict__.update(r['data'])
            g.E=Extrema.__new__(Extrema);g.E.__dict__.update(r['envelope']);return g
        self.clock.inner,self.clock.outer=map(restore,self.profile['coefficients'])
    def tag(self,params):return [self.ident,list(map(list,params[0])),aid(params[1])]
    def new_world(self,params):
        return Bridge(zip(params[0],params[1],strict=True),self.clock)
    def read(self,book,params,u,phi):
        u,p=np.broadcast_arrays(np.asarray(u,float),np.asarray(phi,float))
        return book.unit('R896_actual_complete_registered_nonaxis_bridge_six',[self.tag(params),aid(u),aid(p)],
                         lambda:self.new_world(params).sample(u,p))
    def coordinates(self,book,params,lev,angular_order=None,cuts_only=False):
        n=lev['angles'] if angular_order is None else angular_order
        ph=2*np.pi*np.arange(n)/n
        key=[self.tag(params),lev,n,cuts_only]
        def compute():
            moving=self.new_world(params);nom=np.unique(self.profile['knots']/WIDTH)
            physical=moving.physical_cut_mesh(nom,ph)
            extra=np.unique(np.r_[lev['basis'],[a for x in WINDOWS.values() for a in x],0.,1.])
            registered_cuts=np.concatenate((physical,np.broadcast_to(extra[:,None],(len(extra),n))),axis=0)
            x=np.sort(registered_cuts,axis=0)
            if cuts_only:
                U=registered_cuts;T=np.broadcast_to(ph,U.shape);P,jac,_=material_angle_map(U,T)
                return dict(U=U,phi=P,raw_theta=T,changes=x,nominal=nom,physical=physical,jacobian=jac)
            z,w=np.polynomial.legendre.leggauss(lev['gauss'])
            width=np.diff(x,axis=0)
            U=(x[:-1,None,:]+.5*(1+z)[None,:,None]*width[:,None,:]).reshape(-1,n)
            T=np.broadcast_to(ph,U.shape);P,jac,_=material_angle_map(U,T)
            measure=(width[:,None,:]*w[None,:,None]*np.pi/n).reshape(-1,n)*jac
            if np.any(measure<0) or np.any(jac<=0):raise ValueError('moved physical cuts lost order')
            return dict(U=U,phi=P,raw_theta=T,weight=measure,changes=x,nominal=nom,physical=physical,jacobian=jac)
        return book.unit('all_actual_moving_spatial_cuts_and_original_material_cell_weights',key,compute)

def fit(book,world,params,level):
    sp=Space(level['basis'],level['band']);src=world.coordinates(book,params,level)
    key=[world.tag(params),level]
    pieces=[]
    for j in range(0,len(src['U']),level['radial_block']):
        sl=slice(j,j+level['radial_block'])
        U=src['U'][sl];P=src['phi'][sl];w=src['weight'][sl].ravel()
        six=world.read(book,params,U,P)['six']
        def first_piece():
            _,_,A=metric(six);A=A.reshape(-1,2,2)
            Z=derivative_rows(sp,U.ravel(),P.ravel());AZ=A@Z;WA=w[:,None,None]*AZ
            return dict(A=A,K=Z.reshape(2*len(w),-1).T@WA.reshape(2*len(w),-1),
                        radial=-WA[:,0,:].sum(axis=0))
        pieces.append(book.unit('actual_nonaxis_capacity_piece_on_this_moving_partition',[key,j],first_piece))
    def potential():
        K=sum(b['K'] for b in pieces);b=sum(c['radial'] for c in pieces)
        c=np.zeros((sp.nr*sp.na,2));c[sp.xx,0],stat=pd(K[np.ix_(sp.xx,sp.xx)],b[sp.xx])
        return dict(K=K,c=c,X_stats=stat)
    first=book.unit('complete_inner_hard_to_outer_circle_harmonic_coordinate',key,potential)
    energy=[];rhs=[]
    for k,piece in enumerate(pieces):
        j=k*level['radial_block'];sl=slice(j,j+level['radial_block'])
        U=src['U'][sl];P=src['phi'][sl];w=src['weight'][sl].ravel()
        def second_piece():
            Z=derivative_rows(sp,U.ravel(),P.ravel())
            v=Z@first['c'][:,0];v[:,0]+=1.
            flux=(piece['A']@v[...,None])[...,0]
            return dict(energy=float(np.einsum('i,ij,ij->',w,v,flux)),
                        radial=np.einsum('i,ink,in->k',w,Z,(piece['A']@np.stack((-flux[:,1],flux[:,0]),axis=-1)[...,None])[...,0],optimize=True),
                        angular=np.einsum('i,ink,in->k',w,Z,piece['A'][:,:,1],optimize=True))
        r=book.unit('actual_capacity_energy_and_conjugate_load_on_each_true_cell',[key,j],second_piece)
        energy.append(r['energy']);rhs.append(r)
    def second():
        P=sum(energy)
        if not P>0:raise ArithmeticError('capacity energy not positive')
        B=2*np.pi/P;K=first['K'];c=first['c'].copy();q=sum(B*r['radial']-r['angular'] for r in rhs)
        c[sp.yy,1],stat=pd(K[np.ix_(sp.yy,sp.yy)],q[sp.yy])
        c[::sp.na,1]-=float(sp.parts(0.,0.,c,[(0,0)])[0][1])
        return dict(c=c,B=B,capacity=P,X_stats=first['X_stats'],y_stats=stat)
    return sp,book.unit('free_angular_mark_for_full_waist_bridge',key,second)

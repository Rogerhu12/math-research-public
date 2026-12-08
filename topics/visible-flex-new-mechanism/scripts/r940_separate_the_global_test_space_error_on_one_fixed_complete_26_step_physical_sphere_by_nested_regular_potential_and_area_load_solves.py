"""Use identical full physical triangles, source flux, area and material direction throughout a nested closed-sphere Galerkin comparison."""
import copy,gc,json,sys
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import splu
from retained_full_flux import Fine
from composed_static import ComposedStatic,restore_regular_part

class NestedSolver:
    def __init__(self,P,K):
        self.P=P[:-1,:-1].tocsr()
        Kc=self.P.T@(K[:-1,:-1]@self.P)
        self.lu=splu(Kc.tocsc())
    def solve(self,b,trans='N'):
        return self.P@self.lu.solve(self.P.T@b,trans=trans)
def prolong(rows,nr,na):
    row=np.arange(nr);k=np.maximum(0,np.minimum(len(rows)-2,np.searchsorted(rows,row,side='right')-1))
    frac=(row-rows[k])/(rows[k+1]-rows[k]);ids=np.arange(nr*na);ir=ids//na;a=ids%na;nt=nr*na;ns=len(rows)*na
    rr=np.r_[ids,ids,nt,nt+1];cc=np.r_[k[ir]*na+a,(k[ir]+1)*na+a,ns,ns+1];vv=np.r_[1-frac[ir],frac[ir],1.,1.]
    T=csr_matrix((vv,(rr,cc)),shape=(nt+2,ns+2));T.eliminate_zeros()
    if max(abs(np.asarray(T.sum(axis=1)).ravel()-1))>1e-13:raise ArithmeticError('constant')
    return T
def norm2(K,a):return float(np.dot(a.real,K@a.real)+np.dot(a.imag,K@a.imag))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    with np.load(next(root.rglob(cfg['parent_member']))) as z:
        w=z['world_six_global_rows'];pole=z['pole_six'];s=z['material_s'].ravel();P=float(z['period']);normal=z['world_normal']
    nr,na=w.shape[:2];fullV=np.concatenate([w.reshape(-1,6,3),pole])
    with np.load(next(root.rglob('actual-26-coarse-test-direction-and-world-orbits.npz'))) as z:
        D=np.zeros((len(fullV),3));D[z['ids']]=z['full_direction'][:,0]
    rs=np.arange(nr);aa=np.arange(na);S=Fine(w,pole,s,P,2,rs,aa)
    S.solve();C=S.reg.copy();rhs=S.assembled_compact_flux_rhs
    closest=int(np.argmin(np.linalg.norm(pole[:,0]-w[0,:,0].mean(axis=0),axis=1)))
    I=np.r_[np.arange(nr*na),nr*na+closest,nr*na+1-closest]
    if not np.array_equal(fullV[I,0],S.v):raise ArithmeticError('full 26 parent map')
    D=D[I];L=cfg['order'];K=S.stiff;Efull=norm2(K,C);input_res=K@C-rhs
    print('FINE_FIXED_PHYSICAL_ENERGY',json.dumps(dict(n=len(C),faces=len(S.f),energy=Efull,
            flux_L2_res=float(np.linalg.norm(input_res[:-1])),pinned_res=abs(input_res[-1]),area=float(S.area.sum()))),flush=True)
    last=None;reports=[]
    for stride in cfg['fixed_mesh_test_spaces']:
        R=copy.copy(S)
        if stride==1:
            coarse=C;E=Efull;R.lu=S.lu
        else:
            rows=np.unique(np.r_[np.arange(0,nr,stride),nr-1,nr//2,np.argmin(abs(w[:,0,0,1]-1.08))])
            T=prolong(rows,nr,na)
            R.lu=NestedSolver(T,K);v=R.lu.solve(np.stack([rhs[:-1].real,rhs[:-1].imag],axis=1));coarse=np.r_[v[:,0]+1j*v[:,1],0j]
            E=norm2(K,coarse)
        restore_regular_part(R,coarse,False)
        M=ComposedStatic(R,L);G=M.physical_gradient();work=float(np.sum(G*D))
        fullgap=norm2(K,C-coarse);increment=(norm2(K,coarse-last) if last is not None else None)
        defect=Efull-E-fullgap
        if abs(defect)>2e-8*(1+Efull):raise ArithmeticError(('Galerkin identity',Efull,E,fullgap,defect))
        rec=dict(test_row_stride=stride,test_dof=len(C) if stride==1 else T.shape[1],physical_vertices=len(C),physical_faces=len(S.f),
                 J=M.value,whole_world_work=work,base_flips=M.base_flips,min_orientation=M.base_min,
                 energy=E,norm2_to_full_solution=fullgap,pythagoras_defect=defect,norm2_increment=increment,raw_zero_mean_rhs=float(abs(rhs.sum())),
                 scales=[M.minimum_scale,M.maximum_scale])
        print('NESTED_FIXED_PHYSICAL_POLAR_MOMENT_AND_LOAD',json.dumps(rec),flush=True);reports.append(rec)
        np.savez_compressed(out/f'fixed-physical-grid-and-Galerkin-test-stride-{stride}.npz',test_stride=stride,parent_flat_ids=I,world_gradient=G,
            moments=M.moments,registered_anchored_chart=R.qraw,reg=coarse,price=M.value,work=work,whole_flux_error_energy=fullgap,
            material_rows=rs,material_angle_ids=aa,physical_vertices=S.v,pole_ids=[M.n,M.s],k=M.k,vp=R.vp,vt=R.vt,wn=M.wn,ws=M.ws)
        (out/'all-fixed-physical-nested-global-prices.json').write_text(json.dumps(reports,indent=2)+'\n')
        last=coarse.copy();del M,R,G
        if stride!=1:del T
        gc.collect()
if __name__=='__main__':main()

"""Release the literal polar linear material jet on the complete actual disk."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_enclose_the_actual_chiral_polar_second_jet_and_its_full_mean_height_coefficient as pole
mean=pole.mean
ctx.prec=192
TAU=2*np.pi

def exact(x):return pole.exact(x)
def emit(k,v):print(k+" "+json.dumps(v,allow_nan=False),flush=True)
def cross(a,b):return a[:,0]*b[:,1]-a[:,1]*b[:,0]
def dot(a,b):return np.sum(a*b,axis=1)

def linear_change(A):
    G=[[sum(A[k][i]*A[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    determinant=G[0][0]*G[1][1]-G[0][1]*G[1][0]
    d=determinant.sqrt();tr=G[0][0]+G[1][1]
    factor=(d*(tr+2*d)).sqrt()
    den=(G[0][0]+d)*(G[1][1]+d)-G[0][1]*G[1][0]
    L=[[factor*(G[1][1]+d)/den,-factor*G[0][1]/den],
       [-factor*G[1][0]/den,factor*(G[0][0]+d)/den]]
    literal=np.array([[float(v.mid()) for v in row] for row in L])
    M=literal-np.eye(2)
    # Re-enclose the actual finite matrix used by every evaluator.
    La=[[arb(int(i==j))+exact(M[i,j]) for j in range(2)] for i in range(2)]
    Gn=[[sum(La[k][i]*G[k][l]*La[l][j] for k in range(2) for l in range(2))
         for j in range(2)] for i in range(2)]
    residual=((Gn[0][0]-Gn[1][1])**2+4*Gn[0][1]**2).sqrt()/(Gn[0][0]+Gn[1][1])
    norm=sum(exact(x)**2 for x in M.ravel()).sqrt()
    lip=arb(32)*norm/25
    detL=La[0][0]*La[1][1]-La[0][1]*La[1][0]
    old=((G[0][0]-G[1][1])**2+4*G[0][1]**2).sqrt()/tr
    if not lip<arb(1)/30 or not detL>0 or not residual<arb("1e-13"):
        raise ArithmeticError(("literal material linear gate",str(lip),str(detL),str(residual)))
    return M,dict(binary_matrix_M=M.tolist(),old_pole_relative_error=str(old),
                  new_pole_relative_error=str(residual),determinant_L=str(detL),
                  global_directed_derivative_distance_from_identity=str(lip),
                  method="Literal binary matrix; exact rational input and 192-bit Arb. "
                         "The derivative bound uses 32/25 times the Frobenius norm.")

class CartesianPoleMap:
    def __init__(self,b,M,eta):
        self.b=float(b);self.width=1-self.b;self.sb=1-self.b*self.b
        self.M=np.asarray(M,float);self.eta=float(eta)
        if not 0<self.eta<1:raise ArithmeticError("support not inside the fixed material disk")
    def jets(self,x,u):
        x=np.asarray(x,float);u=np.asarray(u,float)
        y=self.b+self.width*x
        rho=(1-y*y)/self.sb
        rho_x=-2*self.width*y/self.sb;rho_xx=-2*self.width*self.width/self.sb
        s=rho/self.eta;active=s<1
        h=np.maximum(1-s,0)
        chi=h**3;chi_r=-3*h*h/self.eta;chi_rr=6*h/self.eta**2
        v=np.column_stack((np.cos(u),np.sin(u)))
        vu=np.column_stack((-np.sin(u),np.cos(u)))
        w=v@self.M.T;wu=vu@self.M.T
        S=v+chi[:,None]*w;Sr=chi_r[:,None]*w;Srr=chi_rr[:,None]*w
        Su=vu+chi[:,None]*wu;Sru=chi_r[:,None]*wu
        nu=dot(S,S);nur=2*dot(S,Sr);nuu=2*dot(S,Su)
        nurr=2*(dot(Sr,Sr)+dot(S,Srr))
        nuru=2*(dot(Su,Sr)+dot(S,Sru))
        nuuu=2*(dot(Su,Su)-nu)
        Q=rho*nu;Qr=nu+rho*nur;Qu=rho*nuu
        Qrr=2*nur+rho*nurr;Qru=nuu+rho*nuru;Quu=rho*nuuu
        new_y=np.sqrt(1-self.sb*Q)
        psi1=-self.sb/(2*self.width*new_y)
        psi2=-self.sb*self.sb/(4*self.width*new_y**3)
        X=(new_y-self.b)/self.width
        Xr=psi1*Qr;Xu=psi1*Qu
        Xrr=psi2*Qr*Qr+psi1*Qrr
        Xru=psi2*Qr*Qu+psi1*Qru
        Xuu=psi2*Qu*Qu+psi1*Quu
        U=u+np.arctan2(cross(v,S),dot(v,S))
        Ur=cross(S,Sr)/nu;Uu=cross(S,Su)/nu
        Urr=cross(S,Srr)/nu-Ur*nur/nu
        Uru=(cross(Su,Sr)+cross(S,Sru))/nu-Ur*nuu/nu
        Uuu=-Uu*nuu/nu
        result=[X,U,Xr*rho_x,Xu,Ur*rho_x,Uu,
                Xrr*rho_x*rho_x+Xr*rho_xx,Xru*rho_x,Xuu,
                Urr*rho_x*rho_x+Ur*rho_xx,Uru*rho_x,Uuu]
        # Preserve the identity as an exact floating expression off support,
        # including the seam x=0; do not clip a nontrivial material image.
        identity=[x,u,np.ones_like(x),np.zeros_like(x),np.zeros_like(x),np.ones_like(x),
                  np.zeros_like(x),np.zeros_like(x),np.zeros_like(x),
                  np.zeros_like(x),np.zeros_like(x),np.zeros_like(x)]
        return tuple(np.where(active,a,b) for a,b in zip(result,identity))

class PolarRegisteredWorld:
    def __init__(self,world,mapping):
        self.world=world;self.mapping=mapping;self.z=world.z
        self.b=mapping.b
    def jets(self,x,u):
        x=np.asarray(x,float);u=np.asarray(u,float);parts=[]
        for start in range(0,len(x),512):
            sl=slice(start,start+512)
            X,U,Xx,Xu,Ux,Uu,Xxx,Xxu,Xuu,Uxx,Uxu,Uuu=self.mapping.jets(x[sl],u[sl])
            if np.any(X<0) or np.any(X>=1):raise ArithmeticError("genuine polar map left the open chart")
            F=self.world.jets(X,U);a,b,c,d,e=F[1:]
            scale=lambda z,v:z*v[:,None]
            parts.append(np.stack((F[0],scale(a,Xx)+scale(b,Ux),scale(a,Xu)+scale(b,Uu),
                scale(c,Xx*Xx)+2*scale(d,Xx*Ux)+scale(e,Ux*Ux)+scale(a,Xxx)+scale(b,Uxx),
                scale(c,Xx*Xu)+scale(d,Xx*Uu+Xu*Ux)+scale(e,Ux*Uu)+scale(a,Xxu)+scale(b,Uxu),
                scale(c,Xu*Xu)+2*scale(d,Xu*Uu)+scale(e,Uu*Uu)+scale(a,Xuu)+scale(b,Uuu))))
        return np.concatenate(parts,axis=1)

def price(world,shape,offset):
    nr,nu=shape
    x=np.r_[0.,(np.arange(nr)+offset[0])/nr,1-1e-6]
    u=TAU*(np.arange(nu)+offset[1])/nu
    F=world.jets(np.repeat(x,nu),np.tile(u,len(x)))
    mean_ring=lambda a:np.repeat(a.reshape(len(x),nu).mean(axis=1),nu)
    e=mean_ring(np.sum(F[1]*F[1],axis=1));g=mean_ring(np.sum(F[2]*F[2],axis=1))
    if np.any(e<=0) or np.any(g<=0):raise ArithmeticError("nonpositive actual normalization")
    U=F[1]/np.sqrt(e)[:,None];V=F[2]/np.sqrt(g)[:,None]
    Q=np.stack((U,V),axis=2);G=Q.swapaxes(1,2)@Q
    H=G.reshape(len(x),nu,2,2).mean(axis=1)
    W=np.repeat(np.linalg.inv(np.linalg.cholesky(H)),nu,axis=0)
    eigen=np.linalg.eigvalsh(W@G@W.swapaxes(1,2));defect=np.max(abs(eigen-1),axis=1)
    k=int(defect.argmax());ring=k//nu;angular=k%nu
    return dict(peak=float(defect[k]),spectrum=[float(eigen.min()),float(eigen.max())],
                rms=float(np.sqrt(np.mean((eigen-1)**2))),points=len(defect),
                worst_x_u=[float(x[ring]),float(u[angular])],
                last_ring_peak=float(defect[-nu:].max()))

def derivative_gate(world,mapping):
    # Distinct ordinary addresses, concentrated on the new support and pole.
    x=np.array([.13,.61,.89,.941,.955,.969,.978,.987,.995,.998])
    u=np.mod(.319+.731*np.arange(len(x)),TAU);h=1e-6
    F=world.jets(x,u)
    p=world.jets(x+h,u);m=world.jets(x-h,u)
    q=world.jets(x,u+h);r=world.jets(x,u-h)
    differences=[(p[0]-m[0])/(2*h),(q[0]-r[0])/(2*h),
                 (p[1]-m[1])/(2*h),(p[2]-m[2])/(2*h),
                 (q[1]-r[1])/(2*h),(q[2]-r[2])/(2*h)]
    targets=[F[1],F[2],F[3],F[4],F[4],F[5]]
    errors=[float(abs(a-b).max()/max(1.,abs(b).max())) for a,b in zip(differences,targets)]
    seam=mapping.jets(np.zeros(17),TAU*(np.arange(17)+.17)/17)
    if np.max(abs(seam[0]))!=0 or np.max(abs(seam[2]-1))!=0 or np.max(abs(seam[5]-1))!=0:
        raise ArithmeticError("changed boundary first jet")
    if max(float(abs(v).max()) for v in [seam[3],seam[4],*seam[6:]])!=0:
        raise ArithmeticError("changed boundary second jet")
    if max(errors)>2e-5:raise ArithmeticError(("complete actual polar material two jet",errors))
    return errors

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(parents=True,exist_ok=True);started=time.perf_counter()
    seed,physical,m,layers,identity=mean.restore(cfg,root)
    incumbent=physical
    for layer in layers:incumbent=mean.material.RegisteredWorld(incumbent,m,layer)
    A,B,_=pole.directed_jet(seed,physical,cfg)
    M,certificate=linear_change(A)
    emit("POLAR_LINEAR_CERTIFICATE",certificate)
    workshape=cfg["polar_map_work"];guardshape=cfg["polar_map_guard"]
    before_work=price(incumbent,workshape,(.317,.719))
    before_guard=price(incumbent,guardshape,(.783,.193))
    trials=[]
    for eta in cfg["polar_map_supports"]:
        mapping=CartesianPoleMap(seed.b,M,eta);world=PolarRegisteredWorld(incumbent,mapping)
        gate=derivative_gate(world,mapping)
        work=price(world,workshape,(.317,.719));guard=price(world,guardshape,(.783,.193))
        admissible=max(work["peak"]-before_work["peak"],guard["peak"]-before_guard["peak"])<=2e-9
        f=out/("actual-polar-map-support-"+str(eta).replace(".","p")+".npz")
        np.savez_compressed(f,linear_increment_matrix=M,support_squared=eta,
            physical_parent=cfg["physical_parent_member"],prior_material_parent=cfg["inherited_map_sha256"])
        record=dict(support_squared=eta,work=work,guard=guard,actual_six_jet_relative_differences=gate,
                    retained_on_both_complete_banks=bool(admissible),
                    member=dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
        trials.append(record);emit("POLAR_MAP_TRIAL",record)
    allowed=[i for i,r in enumerate(trials) if r["retained_on_both_complete_banks"]]
    winner=min(allowed,key=lambda i:trials[i]["guard"]["peak"]) if allowed else None
    independent=None
    if winner is not None:
        selected=trials[winner];eta=selected["support_squared"]
        chosen=PolarRegisteredWorld(incumbent,CartesianPoleMap(seed.b,M,eta))
        independent=dict(parent=price(incumbent,cfg["polar_map_independent"],(.491,.827)),
                         new=price(chosen,cfg["polar_map_independent"],(.491,.827)))
        independent["no_sampled_peak_increase"]=independent["new"]["peak"]<=independent["parent"]["peak"]+2e-9
    result=dict(input=identity,certificate=certificate,before_work=before_work,before_guard=before_guard,
                trials=trials,selected=winner,independent=independent,seconds=time.perf_counter()-started,
                scope="Actual complete-disk material maps on the unchanged physical image. "
                      "Global positivity and polar tensor residual are directed; whole metric prices are finite. "
                      "No new physical image, energy improvement or fixed-g family is claimed.")
    (out/"actual-complete-polar-material-maps.json").write_text(json.dumps(result,indent=2)+"\n")
    emit("POLAR_MAP_FINAL",result)

if __name__=="__main__":main()

"""Compare finite analytic saddle profiles that change the turning budget, then build actual positive-curvature meridians only when the complete point ball permits them."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
from r940_develop_noninfinitesimal_analytic_elliptic_waists_to_a_herglotz_admissible_positive_exit import start,dth,normalize,dot
from r940_close_the_two_actual_elliptic_exit_meridians_at_one_pole_height_and_one_intrinsic_length import axis_data,curve_bounds,solve
def develop(N,eps,mag,L,power,initial=start,controlled=None):
    X,T,V,N0,k,sp,ss,P=initial(N);u=np.arange(N)*P/N
    Y=np.concatenate((k[:,None],np.zeros((N,1)),X,T,V,N0),axis=1);j=np.array([1.,0.])
    def project(y):
        if controlled is None:return y
        h=np.fft.rfft(y,axis=0);h[int(N*controlled['fraction'])+1:]=0
        return np.fft.irfft(h,n=N,axis=0)
    Y=project(Y)
    def rhs(z,y,s):
        K=mag*((z/eps)**power-1);kk=y[:,0];mm=y[:,1];nn=(K+mm*mm)/kk;J,Jp=s
        T=y[:,5:8];V=y[:,8:11];N0=y[:,11:14];beta=Jp/J
        D=dth(np.stack((mm,nn),axis=1))/(J*sp[:,None])
        return project(np.concatenate(((D[:,0]+beta*(nn-kk))[:,None],(D[:,1]-2*beta*mm)[:,None],V,-mm[:,None]*N0,-nn[:,None]*N0,mm[:,None]*T+nn[:,None]*V),axis=1)),np.array([Jp,-K*J])
    def audit(z,y,s,terminal=False):
        C,Cp=s;K=mag*((z/eps)**power-1);F=y[:,2:5];tv=y[:,5:8];v=y[:,8:11];nf=y[:,11:14]
        Fu=dth(F);Fuu=dth(Fu);Fuz=dth(v);rat=np.linalg.norm(Fu,axis=1)/(C*sp);Ttrue=normalize(Fu);Ntrue=normalize(np.cross(Fu,v));Vtrue=np.cross(Ntrue,Ttrue)
        k,mm=y[:,0],y[:,1];nn=(K+mm**2)/k;Fzz=-nn[:,None]*nf;E=dot(v,v);G=dot(Fu,Fu);H=dot(v,Fu);det=E*G-H*H
        IIzz=-dot(Ntrue,Fzz);IIuu=-dot(Ntrue,Fuu);IIuz=-dot(Ntrue,Fuz)
        tr=(G*IIzz+E*IIuu-2*H*IIuz)/det;realK=(IIzz*IIuu-IIuz**2)/det
        sqrt=np.sqrt(np.maximum(0,tr*tr-4*realK));foc=.286*.5*(abs(tr)+sqrt)
        r=dict(z=float(z),targetK=float(K),J=float(C),Jp=float(Cp),gram=float(max(abs(E-1).max(),abs(rat*rat-1).max(),abs(H/(C*sp)).max())),focal=float(foc.max()),actual_K=[float(realK.min()),float(realK.max())],frame_error=float(np.linalg.norm(Fu/(C*sp[:,None])-tv,axis=1).max()),support=float(np.min(dot(F,Ntrue))-.286))
        if terminal:
            Q=F-.31*Ntrue;M=min(N,512);ids=np.arange(M)*N//M
            dg=dot(Q[ids],Ntrue[ids])[:,None]-Ntrue[ids]@Q[ids].T
            jump=np.arange(M);den=4*np.sin(np.pi*(jump[:,None]-jump[None,:])/M)**2;pick=den>1e-15
            r['circle_exposure_normalized']=float((dg[pick]/den[pick]).min())
            r['center_ball_upper']=float(np.linalg.norm(Q,axis=1).max()+.31)
            r['zlim']=[float(F[:,2].min()),float(F[:,2].max())]
            # Actual boundary normal derivative is taken from the single physical position and second jets.
            kk=IIuu/G;mo=-(IIuz-H*IIuu/G)/np.sqrt(det)
            Vout=-Vtrue
            def eq(qq):return CubicSpline(np.r_[ss,P],np.concatenate((qq,qq[:1])),bc_type='periodic')(u)
            k0,m0=eq(kk),eq(mo);X0=eq(F);v0=eq(Vout);T0=eq(Ttrue)
            rows=[]
            for kphase in range(1,25):
                shift=int(round(kphase*N/48));kd=k0-np.roll(k0,-shift);md=m0-np.roll(m0,-shift)
                A=kd[:,None]*v0-md[:,None]*T0;B=float(np.mean(dot(X0,A))*P*C);Vsum=A.mean(axis=0)*P*C
                vals=B-X0@Vsum;rows.append([shift/N,float(vals.min()),float(vals.max())])
            r['min_sample_herglotz']=float(np.min(np.array(rows)[:,1]));r['quarter_herglotz']=rows[11]
        return r
    nstep=max(96,int(np.ceil(eps*L*N*1.25)));step=eps*L/nstep;z=0.;honest=True;reason='arrived';hist=[]
    projected_peak=0.;minstep=step
    checkpoints=[] if controlled is None else list(controlled.get("checkpoints",[]))
    for i in range(nstep if controlled is None else 200000):
        if controlled is not None:
            K=mag*((z/eps)**power-1)
            speed=float(np.max((abs(Y[:,1])+np.sqrt(abs(K)))/(j[0]*sp*Y[:,0])))
            projected_peak=max(projected_peak,speed)
            step=min(eps*L/96,controlled['cfl']*2*np.pi/(N*max(speed,.1)),eps*L-z)
            if checkpoints:step=min(step,checkpoints[0]-z)
            minstep=min(minstep,step)
        a,b=rhs(z,Y,j);c,d=rhs(z+step/2,Y+step*a/2,j+step*b/2);e,f=rhs(z+step/2,Y+step*c/2,j+step*d/2);g,h=rhs(z+step,Y+step*e,j+step*f)
        Y+=step*(a+2*c+2*e+g)/6;j+=step*(b+2*d+2*f+h)/6;z=(i+1)*step if controlled is None else z+step
        if controlled is not None:Y=project(Y)
        if checkpoints and abs(z-checkpoints[0])<=1e-14:
            snap=checkpoints.pop(0);controlled['capture'](snap,Y.copy(),j.copy(),audit(snap,Y,j,True))
        if not np.all(np.isfinite(Y)) or np.min(Y[:,0])<.015 or np.max(abs(Y[:,:2]))>20:
            honest=False;reason='shape evolution lost positive angular entry';break
        if (i+1)%max(1,nstep//8)==0:hist.append(audit(z,Y,j))
        if controlled is not None and z>=eps*L-1e-15:break
    if z<eps*L-1e-10:honest=False
    last=audit(z,Y,j,terminal=honest) if np.all(np.isfinite(Y)) else {}
    return dict(N=N,eps=eps,mag=mag,L=L,steps=i+1,complete=honest,reason=reason,history=hist,last=last,peak_speed=projected_peak,minstep=minstep),Y,j

def ball_screen(d,H,r,B):
    A,z,b=d['A'],d['z'],d['beta'];th=np.pi/2+b;sn,cs=np.sin(b),np.cos(b)
    R=B-r;Z=np.array([A-r*cs,z+r*sn]);T=np.array([sn,cs]);zp=H-r
    if np.linalg.norm(Z)>R+1e-12 or zp<Z[1] or zp>R:return -1e9
    ell=(zp-Z[1])/cs;F=Z+T*ell
    if np.linalg.norm(F)<=R:return r*th+ell+F[0]
    ell=float(-T@Z+np.sqrt((T@Z)**2+R**2-Z@Z));E=Z+ell*T
    px=np.sqrt(max(0,R*R-zp*zp));ang=np.arctan2(zp,px)-np.arctan2(E[1],E[0])
    if ang<-1e-8:raise ArithmeticError('reversed extremal support arc')
    return r*th+ell+R*ang+px
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True);rows=[];saved=[]
    for eps,mag,power in cfg['inputs']:
        L=(1+cfg['endK']/mag)**(1/power)
        for N in cfg['angles']:
            audit,Y,J=develop(N,eps,mag,L,power);row={k:v for k,v in audit.items() if k!='history'};row['power']=power
            if audit['complete'] and audit['last']['gram']<1e-6:
                # axis_data takes 'L' only through the physical terminal K. Match it exactly for nonquadratic input.
                parts=[axis_data(Y,0,0,[eps,mag,np.sqrt(1+cfg['endK']/mag)]),axis_data(Y,N//4,1,[eps,mag,np.sqrt(1+cfg['endK']/mag)])]
                if any(d['Rend']<=0 for d in parts):raise ArithmeticError('nonpositive computed end radius')
                row['axis']=parts;row['closed']=[]
                for B in cfg['balls']:
                    r=B/5;lo=max(d['z']+r*(1+np.sin(d['beta'])) for d in parts)
                    def gap(H):
                        return min(ball_screen(d,H,r,B) for d in parts)-max(curve_bounds(d,H,r)[0] for d in parts)
                    opt=minimize_scalar(lambda h:-gap(h),bounds=(lo,B),method='bounded');H=max((lo,B,opt.x),key=gap)
                    q=dict(B=B,report_H=H,convex_ball_length_gap=gap(H))
                    if gap(H)>0 and N==cfg['angles'][-1]:
                        fit,m=solve(parts,r,B,B);q.update(fit=fit)
                        if m:
                            fn=out/f'actual-stronger-elliptic-saddle-with-both-common-physical-meridians-{eps}-{mag}-{power}-{B}.npz'
                            np.savez_compressed(fn,**m,world=Y,J=J,parameters=[eps,mag,L,power,B]);saved.append([fn.name,hashlib.sha256(fn.read_bytes()).hexdigest()]);q['member']=saved[-1][1]
                    row['closed'].append(q)
            rows.append(row)
            print(json.dumps({k:v for k,v in row.items() if k not in ['axis','last']}|{'end':{k:row['last'].get(k) for k in ['gram','focal','quarter_herglotz','circle_exposure_normalized']}}),flush=True)
    (out/'stronger-elliptic-belt-and-global-meridian-budget.json').write_text(json.dumps(dict(rows=rows,members=saved)))
if __name__=='__main__':main()

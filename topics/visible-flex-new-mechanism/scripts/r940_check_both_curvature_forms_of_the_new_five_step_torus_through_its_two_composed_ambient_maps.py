"""Full ambient chain rule on the independently changed five-step torus.
Each physical certificate recomputes both signs on the full circle domain."""
import json,os,pathlib
from fractions import Fraction
import numpy as np
import r940_enclose_the_complete_focal_matrices_of_the_repaired_torus_in_the_original_spine_and_normal_angle as fc
import r940_certify_the_initial_diameter_and_both_terminal_displacements_after_the_five_returned_local_world_updates as five
from r940_bound_the_bishop_rotation_of_the_moving_spine_in_a_single_regular_spherical_chart import NorthBoundary
ar=fc.ar;mark=fc.mark;proof=fc.proof;I=ar.I;A=fc.A;R=fc.R;Q=fc.Q;w2=fc.w2;w4=fc.w4;matrix_seed=fc.matrix_seed
class Enclosure(fc.Enclosure):
    def __init__(self,book,lo,hi,den,n,model):
        super().__init__(lo,hi,den,n,book['parent'],mark.r(book['blend']),[mark.r(x) for x in book['scale']],model,boundary_type=NorthBoundary)
        z=five.Layer(book,self.x);old=fc.geom.polynomial(model,book['parent'],self.x);factor=1-mark.r(book['blend'])*(1-self.x)**2
        old=[v*factor if i<39 else v for i,v in enumerate(old)]
        scale=sum(x*y for x,y in zip(fc.rep.Hphi(self.x),[mark.r(q) for q in book['scale']]))
        self.new_centers=[[ar.ai(scale*q) for q in self.b.marked(Fraction(float(t)),2*mark.pi*mark.r(u),old)] for t,u,_ in book['sites']]
        self.cc=[ar.ai(v) for c in z.C for v in c];self.widths=[ar.ai(w) for w in z.scales]
    def test(self,octant,ids,nx,nu,cot,sit):
        s=ids[:,0];u=ids[:,1]
        x,t,k=([ar.quant(l[s,k],h[s,k],q) for k in range(3)] for l,h,q in self.ranges(nx))
        e=ar.normalized(ar.cross(t,[I(1),I(0),I(0)]));f=ar.cross(t,e)
        co=ar.quant(cot[u,0],cot[u,1],Q);si=ar.quant(sit[u,0],sit[u,1],Q)
        nr=ar.add(ar.mul(e,co),ar.mul(f,si));v=ar.sub(ar.mul(f,co),ar.mul(e,si))
        c=ar.dot(k,nr);native=[c/(1-c),I(-1)]
        # The meridian curvature vector and the radial generator transform as
        # physical vectors in the reflection; the choice of signs of the two
        # orthonormal tangent basis vectors is immaterial to semidefiniteness.
        def transform(p):return mark.transform(p,octant%2,octant//2,False)
        X=ar.add(transform(x),transform(nr));N=transform(nr);T=[transform(t),transform(v)]
        cf=self.c;C=[[cf[3*j+i]/4 for j in range(3)] for i in range(3)]
        disp=ar.mv(C,X)
        terms=[]
        for i,(p,z) in enumerate(zip(self.centers,[cf[9+3*j:12+3*j] for j in range(10)])):
            d=ar.sub(X,p);g=ar.gauss(ar.ss(d)/(2*w2));b=ar.mul(d,-g/w2)
            disp=ar.add(disp,ar.mul(z,g))
            C=[[C[j][k]+z[j]*b[k] for k in range(3)] for j in range(3)]
            terms.append((z,g,[ar.dot(d,v) for v in T]))
        old=C
        Y=ar.mul(ar.add(X,disp),self.scale)
        V=[ar.add(t0,ar.mv(old,t0)) for t0 in T]
        layer=self.cc;D=[[layer[3*j+i]/4 for j in range(3)] for i in range(3)];terms2=[]
        for i,(p,width) in enumerate(zip(self.new_centers,self.widths)):
            d=ar.sub(Y,p);w=width*width;g=ar.gauss(ar.ss(d)/(2*w));b=ar.mul(d,-g/w)
            z=layer[9+3*i:12+3*i]
            D=[[D[j][k]+z[j]*b[k] for k in range(3)] for j in range(3)]
            terms2.append((z,g,w,[ar.dot(d,v) for v in V]))
        C=[[old[i][j]+D[i][j]+sum(D[i][k]*old[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
        cof=ar.cof(C);tr=sum(C[j][j] for j in range(3));J=matrix_seed()
        dcof=[[tr*J[i][j]-C[j][i]+cof[i][j] for j in range(3)] for i in range(3)]
        dn=ar.mv(dcof,N);W=ar.add(N,dn)
        sigma=(1+2*ar.dot(N,dn)+ar.ss(dn)).sqrt()
        det=1+tr+sum(cof[j][j] for j in range(3))+ar.dot(C[0],cof[0])
        # sigma-det = -W^T (M M^T-I) W/(sigma+det); M^TW=det(M)N
        dtw=ar.mv(ar.mt(C),W);sd=-(2*ar.dot(W,dtw)+ar.ss(dtw))/(sigma+det)
        dv=[ar.mv(C,t) for t in T];sc=self.scale
        rr=[]
        for i,j in ((0,0),(0,1),(1,1)):
            dG=ar.dot(T[i],dv[j])+ar.dot(T[j],dv[i])+ar.dot(dv[i],dv[j])
            # (I+D) multiplies the old Hessian. The second Hessian receives the
            # actual old tangent pair, not an orthogonalized replacement.
            Wold=ar.add(W,ar.mv(ar.mt(D),W))
            hsum=sum(ar.dot(Wold,z)*g*(dv0[i]*dv0[j]/w4-I(int(i==j))/w2) for z,g,dv0 in terms)
            ct=ar.mv(old,T[i]);cv=ar.mv(old,T[j])
            vg=I(int(i==j))+ar.dot(T[i],cv)+ar.dot(T[j],ct)+ar.dot(ct,cv)
            hsum+=self.scale*sum(ar.dot(W,z)*g*(dd[i]*dd[j]/(w*w)-vg/w) for z,g,w,dd in terms2)
            rr.append([dG,hsum])
        good=np.ones(len(ids),bool);lowest=[]
        for sign in (-1,1):
            diag=[]
            for row,ind in ((0,0),(2,1)):
                dg,h=rr[row];base=native[ind]
                diag.append((sc+sign*R*base)*sigma-sign*R*base*sd+sc*sigma*dg+sign*R*h)
            dg,h=rr[1];mix=sc*sigma*dg+sign*R*h
            minor=diag[0]*diag[1]-mix.sq()
            okay=(diag[0].l>0)&(diag[1].l>0)&(minor.l>0)
            good&=okay
            lowest.append(float(np.min(minor.l)))
        return good,lowest

def main():
    book=np.load(next(pathlib.Path('.').rglob('repaired-whole-torus-after-strict-localized-world-fields.npz')))
    P=fc.pa.bsh.prep(384,12288);model=mark.mov.PeriodicMovie([fc.pa.RegularOracle(P,0.,0.,6)],24,12,P[3])
    face=int(os.environ['PHASE_TICK']);src=Enclosure(book,face,face,2,16384,model)
    nx,nu=8,16;rows=np.indices((8,nx,nu),dtype=np.int32).reshape(3,-1).T;history=[];cert=Fraction()
    while len(rows):
        a=[2*mark.pi*mark.bx(i,i+1,nu) for i in range(nu)]
        co=np.asarray([proof.endpoints(z.cos(),Q) for z in a]);si=np.asarray([proof.endpoints(z.sin(),Q) for z in a])
        retained=[]
        for oc in range(8):
            rr=rows[rows[:,0]==oc,1:]
            for j in range(0,len(rr),4096):
                dd=rr[j:j+4096]
                try:ok,_=src.test(oc,dd,nx,nu,co,si)
                except ArithmeticError:ok=np.zeros(len(dd),dtype=bool)
                left=dd[~ok]
                if len(left):retained.append(np.column_stack((np.full(len(left),oc,dtype=np.int32),left)))
        left=np.concatenate(retained) if retained else np.empty((0,3),np.int32)
        cert+=Fraction(len(rows)-len(left),8*nx*nu);history.append([nx,nu,len(rows),len(left)])
        print('FOCAL',face,history[-1],str(cert),flush=True)
        assert cert+Fraction(len(left),8*nx*nu)==1
        if not len(left) or len(left)>225000 or nx>=2048:break
        rows=np.concatenate([left*np.array([1,2,2],np.int32)+[0,a,b] for a in range(2) for b in range(2)]).astype(np.int32)
        nx*=2;nu*=2
    np.savez_compressed('five-world-fields-focal-pending-%d.npz'%face,pending=left,nx=nx,nu=nu,history=history)
    out=dict(phase_tick=face,phase_denominator=2,radius='237/250',closed_fraction=str(cert),remaining=len(left),history=history)
    with open('five-world-fields-full-focal-%d.json'%face,'w') as f:json.dump(out,f)
    print('RESULT '+json.dumps(out,separators=(',',':')))
if __name__=='__main__':main()

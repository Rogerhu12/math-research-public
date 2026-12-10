"""Enclose both positive Gauss masses via a registered periodic boundary and a sign error."""
import json
from pathlib import Path
import numpy as np
from flint import arb,ctx
import initial_normal_support_cover as base
import integrate_actual_gauss_mass_and_remaining_initial_contacts as old
from raw_first_slab_support_curvature import Parent,fr,exact_parameter,report
from actual_focal_samples import approx
from affine_conformal_rows import rational_jets

RUN=48551145641
ZIP='a0ebcf10d47539509125f857b4616945f024323a2c83f60e6b0f37294912b2ec'
SCALE=2

CPP=r"""
    I E=length_sq(e),F=dot3(e,f),G=length_sq(f);
    I h=2*dot3(subv(scalev(bb,x),b),normal)/w;
    out=((B[0]+h*E)*(B[2]+h*G)-sq(B[1]+h*F))/(root(J2)*i1*i2);return true;
}
void split(const Bank& z,int ax,Bank& a,Bank& c){
    for(int k=0;k<6;k++)divideP(z.src[k],a.src[k],c.src[k],ax);
}
Bank side(const Bank& z,int fixed,int high){
    Bank a;for(int k=0;k<6;k++)for(int i=0;i<6;i++)for(int j=0;j<6;j++)
        a.src[k][i][j]=z.src[k][fixed==0?5*high:i][fixed==1?5*high:j];return a;
}
bool connection(const Bank& z,int axis,I& omega){
    V x=bound(z.src[0]),u=bound(z.src[1]),v=bound(z.src[2]),H=bound(z.src[axis?4:3]);
    I E=length_sq(u);if(E.l<=0)return false;
    I k(mid(dot3(midvec(u),midvec(v)))/mid(length_sq(midvec(u))));
    V c=subv(v,scalev(k,u));I ac=dot3(u,c);V ortho=subv(c,scalev(ac/E,u));
    I J2=length_sq(cross3(u,c));if(J2.l<=0)return false;I J=root(J2);
    I w=1-2*dot3(b,x)+bb*length_sq(x);if(w.l<=0)return false;
    V dw=scalev(2,subv(scalev(bb,x),b));
    I du=dot3(dw,u)/w,dv=dot3(dw,v)/w;
    I F=dot3(u,v),G=length_sq(v);
    omega=(-dot3(ortho,H)+(axis?G*du-F*dv:F*du-E*dv))/J;
    return true;
}
long long nedge=0,edgecalls=0,wrongcalls=0,wide=0;
I boundary(0),mismatch(0);double width_goal=0;
void edge(const Bank& z,int ax,int sg,int level){
    ++edgecalls;I a;bool good=connection(z,ax,a);double wt=ldexp(.5,-level);
    if(good&&(a.h-a.l<=width_goal||level>=13)){
        boundary=boundary+I(sg*wt)*a;return;
    }
    if(level>=28)throw 24;Bank l,r;split(z,ax,l,r);edge(l,ax,sg,level+1);edge(r,ax,sg,level+1);
}
void wrong(const Bank& z,bool pos,int level,int& used){
    ++wrongcalls;++used;I v;bool good=density(z,v);
    if(good){
        I u=pos?I(max(0.,-v.h),max(0.,-v.l)):I(max(0.,v.l),max(0.,v.h));
        bool tight=u.h-u.l<=.44/(n*m);
        if(tight||level>=16||used>=800){
            mismatch=mismatch+I(ldexp(.25,-level))*u;if(!tight)++wide;return;
        }
    }
    if(level>=38)throw 25;Bank a,b;split(z,level&1,a,b);wrong(a,pos,level+1,used);wrong(b,pos,level+1,used);
}
int run(){
    setup();ifstream pars("two-mass-boundary-fields.txt");ifstream flags("gauss-positive-pixels.bin",ios::binary);
    if(!pars||!flags)throw 26;ofstream out("world/two-directed-flux-and-sign-errors.txt");
    for(int ph=0;ph<2;ph++){
        for(auto& u:b){double l,h;pars>>l>>h;u=I(l,h);}bb=length_sq(b);
        constexpr int nx=n*2,ny=m*2;vector<unsigned char> mask(nx*ny);
        flags.read((char*)mask.data(),mask.size());if(!flags)throw 27;
        auto at=[&](int i,int j){return mask[((i+nx)%nx)*ny+((j+ny)%ny)]!=0;};
        nedge=edgecalls=wrongcalls=wide=0;boundary=I(0);mismatch=I(0);
        for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)if(at(i,j))
            nedge+=!at(i,j-1)+!at(i+1,j)+!at(i,j+1)+!at(i-1,j);
        if(nedge<=0)throw 28;width_goal=.33/(nedge*.5);
        auto patches=loadphase(ph);
        for(int i=0;i<n;i++)for(int j=0;j<m;j++){
            Bank z;z.src[0]=patches[i*m+j];z.src[1]=derivative(z.src[0],0);z.src[2]=derivative(z.src[0],1);
            z.src[3]=derivative(z.src[1],0);z.src[4]=derivative(z.src[1],1);z.src[5]=derivative(z.src[2],1);
            Bank first[2];split(z,0,first[0],first[1]);
            for(int dx=0;dx<2;dx++){Bank pix[2];split(first[dx],1,pix[0],pix[1]);for(int dy=0;dy<2;dy++){
                auto& w=pix[dy];int ix=2*i+dx,iy=2*j+dy;bool pos=at(ix,iy);int used=0;
                wrong(w,pos,0,used);if(!pos)continue;
                if(!at(ix,iy-1))edge(side(w,1,0),0,1,0);
                if(!at(ix+1,iy))edge(side(w,0,1),1,1,0);
                if(!at(ix,iy+1))edge(side(w,1,1),0,-1,0);
                if(!at(ix-1,iy))edge(side(w,0,0),1,-1,0);
            }}
        }
        I mass=boundary+mismatch;
        out<<ph<<" "<<hexfloat<<boundary.l<<" "<<boundary.h<<" "<<mismatch.l<<" "<<mismatch.h<<" "<<mass.l<<" "<<mass.h<<defaultfloat<<" "<<nedge<<" "<<edgecalls<<" "<<wrongcalls<<" "<<wide<<"\n";out.flush();
        cout<<"complete positive Gauss mass from real boundary and signed-error windows "<<ph<<" "<<setprecision(17)<<boundary.l<<" "<<boundary.h<<" "<<mismatch.l<<" "<<mismatch.h<<" "<<mass.l<<" "<<mass.h<<" "<<nedge<<" "<<edgecalls<<" "<<wrongcalls<<" "<<wide<<endl;
    }return 0;
}
}
int main(){return odd_initial::run();}
"""


def main():
    ctx.prec=194;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);A=Parent(p,expected=RUN)
    if A.B.bound['sha256']!=ZIP or A.h>=0:raise ArithmeticError('different closed original Gauss map')
    previous=json.loads((p/'two_complete_directed_gaussian_positive_masses_of_the_raw_torus_sections_preserved_under_odd_support_changes.json').read_text())
    if previous['separated']:raise ArithmeticError('positive masses already separated on this parent')
    K=A.B.K[[0,-1]];n,m=77,87
    if K[0].size!=n*m*3:raise ArithmeticError('different periodic raw frame')
    xx,yy=np.meshgrid((np.arange(2*n)+.5)/(2*n),(np.arange(2*m)+.5)/(2*m),indexing='ij');q=np.column_stack((xx.ravel(),yy.ravel()))
    values=[];fields=[]
    for i,t in enumerate((0.,1.)):
        bc=[fr(x) for x in exact_parameter(A.B.g['maps'],t)];fields.extend([u for x in bc for u in base.endpoints(x)])
        selected=[]
        for part in np.array_split(q,32):
            J=rational_jets(approx(K[i],part),np.array([float(x.mid()) for x in bc]))
            N=np.cross(J[:,1],J[:,2]);B=np.einsum('pia,pa->pi',J[:,3:],N)
            selected.extend(B[:,0]*B[:,2]>B[:,1]**2)
        values.append(np.asarray(selected,np.uint8))
    np.stack(values).tofile('gauss-positive-pixels.bin')
    Path('two-mass-boundary-fields.txt').write_text(' '.join(format(v,'.17g') for v in fields)+'\n')
    src=base.CPP[:base.CPP.index('    V dx=subv(scalev(bb,x),b)')].replace('bool pay(const Bank& z){','bool density(const Bank& z,I& out){')+CPP
    old.compile_run('certified-frame-boundary-and-misclassification',src,K,o)
    results=[]
    for line in (o/'two-directed-flux-and-sign-errors.txt').read_text().splitlines():
        ph,*a=line.split();results.append(dict(phase=int(ph),intervals=a[:6],boundary_edges=int(a[6]),edge_visits=int(a[7]),sign_visits=int(a[8]),wide=int(a[9])))
    if len(results)!=2:raise ArithmeticError('lost an actual endpoint')
    lo=(arb(float.fromhex(results[0]['intervals'][4]))-arb(float.fromhex(results[1]['intervals'][5]))).lower()
    report(o,'total_positive_Gauss_mass_of_the_two_actual_complete_phases_from_boundary_flux_and_certified_sign_errors.json',dict(sections=results,delta=str(lo),separated=bool(lo>0)))
    print('directed positive Gauss mass difference from the weighted boundary',str(lo),flush=True)


if __name__=='__main__':main()

"""Preserve accepted focal cells; merge only dyadic siblings of remaining addresses and restrict stable derivative nets."""
import sys
from pathlib import Path
import numpy as np
import r940_certify_the_current_changed_polynomial_world_both_focal_signs_and_its_nonplanar_regular_cartesian_pole as ten

def maximal_cover(path,group):
    a=np.loadtxt(path,dtype=np.int64,ndmin=2)
    if a.shape[1]!=6 or np.any(a[:,1]%4!=group):raise ValueError("unexpected previous cover")
    r,j,dr,du,ar,au=a.T
    depth=dr+du;N=21
    if np.any(depth>N) or np.any(dr!=(depth+1)//2) or np.any(du!=depth//2):raise ArithmeticError("unexpected separating tree")
    left=np.zeros(len(r),dtype=np.int64)
    for d in range(N):
        if d%2==0:bit=(ar>>np.maximum(0,dr-1-d//2))&1
        else:bit=(au>>np.maximum(0,du-1-d//2))&1
        left+=(bit*(d<depth))<<(N-1-d)
    root=r*256+j
    start=(root<<N)+left;end=start+(1<<(N-depth))
    order=np.argsort(start);start=start[order];end=end[order];root=root[order]
    if np.any(start[1:]<end[:-1]):raise ArithmeticError("overlapping previous interval leaves")
    cuts=np.flatnonzero(np.r_[True,(start[1:]!=end[:-1])|(root[:-1]!=root[1:])])
    ends=np.r_[cuts[1:]-1,len(end)-1]
    original=int(np.sum(end-start));represented=0;out=[]
    for l,k in zip(cuts,ends):
        rr=int(root[l]);st=int(start[l])-(rr<<N);en=int(end[k])-(rr<<N)
        while st<en:
            length=1<<(en-st).bit_length()-1
            if st:length=min(length,st&-st)
            dep=N-(length.bit_length()-1);ix=iy=0
            value=st>>(N-dep)
            for d in range(dep):
                bit=(value>>(dep-1-d))&1
                if d%2==0:ix=ix*2+bit
                else:iy=iy*2+bit
            out.append((rr//256,rr%256,(dep+1)//2,dep//2,ix,iy))
            represented+=length;st+=length
    if represented!=original:raise ArithmeticError("union area changed")
    np.savetxt("stable-focal-cover.txt",np.array(out),fmt="%d")
    print("EXACT MERGED REMAINDER",len(a),len(out),int(np.unique(root).size),represented,flush=True)
CPP=r'''
typedef array<P,5> DerNet;
P deri(P p,int dx,int dy){
    int n=5,m=5;
    for(int k=0;k<dx;k++){for(int i=0;i<n;i++)for(int j=0;j<=m;j++)p[i][j]=scalev(n,subv(p[i+1][j],p[i][j]));n--;}
    for(int k=0;k<dy;k++){for(int i=0;i<=n;i++)for(int j=0;j<m;j++)p[i][j]=scalev(m,subv(p[i][j+1],p[i][j]));m--;}
    while(n<5){P v{};for(int i=0;i<=n+1;i++)for(int j=0;j<=m;j++){
        if(i>0)v[i][j]=addv(v[i][j],scalev(I(i)/I(n+1),p[i-1][j]));
        if(i<=n)v[i][j]=addv(v[i][j],scalev(I(n+1-i)/I(n+1),p[i][j]));
    }p=v;n++;}
    while(m<5){P v{};for(int i=0;i<=n;i++)for(int j=0;j<=m+1;j++){
        if(j>0)v[i][j]=addv(v[i][j],scalev(I(j)/I(m+1),p[i][j-1]));
        if(j<=m)v[i][j]=addv(v[i][j],scalev(I(m+1-j)/I(m+1),p[i][j]));
    }p=v;m++;}
    return p;
}
long long stepsC=0,okC=0,leftC=0;ofstream remC,probes;int failedC=0;Address badC;int signC;
double peak_width[5]={};int ords[5][2]={{1,0},{0,1},{2,0},{1,1},{0,2}};
void halves(const DerNet& p,DerNet&a,DerNet&b,int dim){for(int k=0;k<5;k++)divideP(p[k],a[k],b[k],dim);}
DerNet restrict_dyadic(DerNet t,Address q){
   for(int i=0;i<q.a+q.b;i++){int dim=i%2;int n=(dim?q.b:q.a),k=(dim?q.bi:q.ai);DerNet l,h;halves(t,l,h,dim);t=((k>>(n-1-i/2))&1)?h:l;}
   return t;
}
array<V,5> enclosure(const DerNet&p,const Rem&er,Address q,bool point){
    array<V,5> w{};close_edge(w,er,q,point);
    I as=I(sr[q.i+1])-I(sr[q.i]),bt=2*PI/I(nu),qs=I(ldexp(1.,-q.a)),qu=I(ldexp(1.,-q.b));
    I hs=as*qs,hu=bt*qu;
    I cs=point?I(q.ai+.5):I(q.ai,q.ai+1),cu=point?I(q.bi+.5):I(q.bi,q.bi+1);
    auto v=variations(I(sr[q.i])+cs*hs,bt*q.j+cu*hu);
    for(int k=0;k<5;k++){
        V B=p[k][0][0];if(point)B=center_eval(p[k],0,0);else for(auto&row:p[k])for(auto &x:row)cover(B,x);
        int a=ords[k][0],b=ords[k][1];w[k]=addv(addv(B,scalev(I(1)/(ipow(qs,a)*ipow(qu,b)),w[k])),
                                                scalev(ipow(as,a)*ipow(bt,b),v[k+1]));
    }return w;
}
void price_d(const DerNet&p,const Rem&er,Address q){
    if(failedC)return;++stepsC;
    auto w=enclosure(p,er,q,false);if(positive(w)){okC++;return;}
    if(q.a+q.b>=7){
        auto wc=enclosure(p,er,q,true);int f=bad(wc);
        if(f){failedC=1;badC=q;signC=f;return;}
        if(q.a+q.b>=18&&leftC<4&&stepsC%11==0){
            probes<<q.i<<" "<<q.j<<" "<<q.a<<" "<<q.b<<" "<<q.ai<<" "<<q.bi;
            for(auto&v:wc)for(auto d:v)probes<<" "<<setprecision(17)<<d.l<<" "<<d.h;probes<<"\n";
        }
    }
    if(q.a+q.b>=23||stepsC>=2300000){leftC++;remC<<q.i<<" "<<q.j<<" "<<q.a<<" "<<q.b<<" "<<q.ai<<" "<<q.bi<<"\n";return;}
    int dim=q.a<=q.b?0:1;DerNet l,h;halves(p,l,h,dim);
    Address a=q,b=q;if(dim){a.b++;b.b++;a.bi*=2;b.bi=a.bi+1;}else{a.a++;b.a++;a.ai*=2;b.ai=a.ai+1;}
    price_d(l,er,a);price_d(h,er,b);
}
'''
def main(group):
    [f]=list(Path("previous-intervals").rglob(f"harmonic-cap-pending-focal-{group}-8.txt"));maximal_cover(f,group)
    source=ten.source()
    pivot=source.index("int main(int argc,char**argv){")
    pos=source.index("    string end=",pivot)
    source=source[:pivot]+CPP+source[pivot:pos]+r'''
    ifstream boxes("stable-focal-cover.txt");if(!boxes)throw 124;
    string groupstr=to_string(group);remC.open("stable-pending-"+groupstr+".txt");probes.open("stable-probes-"+groupstr+".txt");
    int oldi=-1,oldj=-1;Address a;DerNet root{};Rem er{};long long boxes_seen=0;
    while(boxes>>a.i>>a.j>>a.a>>a.b>>a.ai>>a.bi){boxes_seen++;if(failedC)break;
        if(a.i!=oldi||a.j!=oldj){
            oldi=a.i;oldj=a.j;er=Rem{};auto p=patch(oldi,oldj,er);delta_table.clear();
            for(int k=0;k<5;k++)root[k]=deri(p,ords[k][0],ords[k][1]);
        }
        price_d(restrict_dyadic(root,a),er,a);
    }
    ofstream out("stable-focal-receipt-"+groupstr+".txt");
    for(ostream* o:{(ostream*)&out,(ostream*)&cout})*o<<"STABLE ROOT-DERIVATIVE TEST "<<group<<" "<<boxes_seen<<" "<<stepsC<<" "<<okC<<" "<<leftC<<" "<<failedC<<" "<<signC<<" "<<badC.i<<" "<<badC.j<<" "<<badC.a<<" "<<badC.b<<" "<<badC.ai<<" "<<badC.bi<<endl;
}
'''
    ten.source=lambda:source
    ten.main(group)
if __name__=="__main__":main(int(sys.argv[1]))

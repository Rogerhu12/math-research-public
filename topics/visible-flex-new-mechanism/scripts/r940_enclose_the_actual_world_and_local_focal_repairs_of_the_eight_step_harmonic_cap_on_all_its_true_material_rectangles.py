"""Evaluate the actual additive world and covariant local second-jet repairs on four partitions of the closed cap."""
from pathlib import Path
import sys,subprocess
import numpy as np
import r940_enclose_the_entire_true_gamma20_shoulder_with_its_exact_waist_replacement_and_collect_all_mixed_contact_boxes as bounds
import r940_repair_the_actual_five_world_step_harmonic_cap_at_the_independent_focal_stations_before_releasing_its_whole_gram_again as fix
CPP=r'''

struct WorldTerm{double s,h,weight;int mode,axis;};
struct FootTerm{double s,u,rs,ru,b1,b2,nx,ny,nz,weight;int su,ku,sx,sz,sc;};
vector<WorldTerm> base_modes;vector<FootTerm> foot_modes;I height_mode,alpha;
I pospart(I x){return I(max(0.,x.l),max(0.,x.h));}
I cap01(I x){return I(clamp(x.l,0.,1.),clamp(x.h,0.,1.));}
void add6(array<V,6>&w,int k,I scale,V field){if(scale.l!=0||scale.h!=0)w[k]=addv(w[k],scalev(scale,field));}
array<V,6> variations(I s,I u){
    array<V,6> W{};I t=s/I(Smax);auto e=sc(u);V rad{e.c,0,e.s},tan{-e.s,0,e.c},vert{0,1,0};
    int d1[]={0,1,0,2,1,0},d2[]={0,0,1,0,1,2};Pair angle[4];for(int i=0;i<4;i++)angle[i]=sc(2*i*u);
    for(auto &q:base_modes){
        if(q.weight==0)continue;I scale=I(Smax)*q.h,z=(t-I(q.s))/I(q.h),g=pospart(1-sq(z));if(g.h<=0)continue;
        I g2=sq(g),g3=g2*g,g4=sq(g2);I b[]={g4*g,-10*z*g4/scale,(80*sq(z)*g3-10*g4)/sq(scale)};
        int n=2*q.mode;auto c=angle[q.mode];I f[3];V v[3]{};
        if(q.axis==2){f[0]=c.s;f[1]=n*c.c;f[2]=-n*n*c.s;v[0]=tan;v[1]=scalev(-1,rad);v[2]=scalev(-1,tan);}
        else{f[0]=c.c;f[1]=-n*c.s;f[2]=-n*n*c.c;v[0]=q.axis==0?rad:vert;if(q.axis==0){v[1]=tan;v[2]=scalev(-1,rad);}}
        V angular[]={scalev(f[0],v[0]),addv(scalev(f[1],v[0]),scalev(f[0],v[1])),
                    addv(addv(scalev(f[2],v[0]),scalev(2*f[1],v[1])),scalev(f[0],v[2]))};
        for(int k=0;k<6;k++)add6(W,k,I(q.weight)*b[d1[k]],angular[d2[k]]);
    }
    if(height_mode.h!=0||height_mode.l!=0){
        I width=I(.38)*I(Smax),z=cap01((t-I(.45))/I(.38)),hh=z*z*z*(10+z*(-15+6*z));
        add6(W,0,height_mode*hh,vert);
        if(t.h>.45&&t.l<(I(.45)+I(.38)).h){
            I o=1-z;add6(W,1,height_mode*30*sq(z)*sq(o)/width,vert);
            add6(W,3,height_mode*60*z*o*(1-2*z)/sq(width),vert);
        }
    }
    for(auto&q:foot_modes){
        if(q.weight==0)continue;I x=s-I(q.s),rx=I(1)/sq(I(q.rs)),ry=I(1)/sq(I(q.ru));
        if(sq(x).l>=sq(I(q.rs)).h)continue;
        I center=q.su*I(q.u)+q.ku*PI;
        long turn=lround((mid(u)-mid(center))/(2*mid(PI)));I y=u-center-I(2*turn)*PI;
        // All supports are narrower than pi/2. A fundamental-domain edge can carry no omitted support.
        if(mag(y)>.6&&min(abs(y.l),abs(y.h))<=q.ru&&!(y.l<=0&&y.h>=0))throw runtime_error("uncertain local angular lift");
        I z=pospart(1-sq(x)*rx-sq(y)*ry);if(z.h<=0)continue;
        I a(q.b1),b=I(q.sc)*I(q.b2),tt=a*x+b*y,tx=-2*rx*x,ty=-2*ry*y,z2=sq(z),z3=z2*z,z4=sq(z2),z5=z4*z;
        I f1=5*z4*tx,f2=5*z4*ty,f11=20*z3*sq(tx)-10*z4*rx,f12=20*z3*tx*ty,f22=20*z3*sq(ty)-10*z4*ry;
        I c=sq(tt)/2;
        I vals[]={c*z5,a*tt*z5+c*f1,b*tt*z5+c*f2,sq(a)*z5+2*a*tt*f1+c*f11,
                  a*b*z5+a*tt*f2+b*tt*f1+c*f12,sq(b)*z5+2*b*tt*f2+c*f22};
        V n{I(q.sx)*I(q.nx),I(q.ny),I(q.sz)*I(q.nz)};
        for(int k=0;k<6;k++)add6(W,k,I(q.weight)*vals[k],n);
    }
    for(auto &v:W)v=scalev(alpha,v);return W;
}
I Hu(I xs){return (xs+1)/2;}
V center_eval(P q,int ds,int du){
    int ns=5,nuu=5;for(int k=0;k<ds;k++){for(int i=0;i<ns;i++)for(int j=0;j<=nuu;j++)q[i][j]=scalev(ns,subv(q[i+1][j],q[i][j]));ns--;}
    for(int k=0;k<du;k++){for(int i=0;i<=ns;i++)for(int j=0;j<nuu;j++)q[i][j]=scalev(nuu,subv(q[i][j+1],q[i][j]));nuu--;}
    for(int m=ns;m>0;m--)for(int i=0;i<m;i++)for(int j=0;j<=nuu;j++)q[i][j]=scalev(.5,addv(q[i][j],q[i+1][j]));
    for(int m=nuu;m>0;m--)for(int j=0;j<m;j++)q[0][j]=scalev(.5,addv(q[0][j],q[0][j+1]));return q[0][0];
}
array<V,5> actual(const P&pos,const Rem&er,Address q,bool point){
    array<V,5> W{};int ds[]={1,0,2,1,0},du[]={0,1,0,1,2};
    if(point){for(int k=0;k<5;k++)W[k]=center_eval(pos,ds[k],du[k]);}
    else W=jets(pos);
    close_edge(W,er,q,point);
    I as=I(sr[q.i+1])-I(sr[q.i]),bt=2*PI/I(nu);I hs=as*ldexp(1.,-q.a),ht=bt*ldexp(1.,-q.b);
    I ls=point?I(q.ai+.5):I(q.ai,q.ai+1),lu=point?I(q.bi+.5):I(q.bi,q.bi+1);
    auto v=variations(I(sr[q.i])+ls*hs,I(q.j)*bt+lu*ht);
    for(int k=0;k<5;k++)W[k]=addv(W[k],scalev(ipow(hs,ds[k])*ipow(ht,du[k]),v[k+1]));
    return W;
}
int bad(array<V,5> W){
    auto t=cross3(W[1],W[0]);I det=length_sq(t);if(det.l<=0)return 0;auto N=scalev(I(1)/root(det),t);
    I a=length_sq(W[0]),b=dot3(W[0],W[1]),c=length_sq(W[1]);
    I x=dot3(W[2],N),y=dot3(W[3],N),z=dot3(W[4],N);
    for(int s:{-1,1}){I A=a+s*r*x,C=c+s*r*z,D=A*C-sq(b+s*r*y);if(A.h<0||C.h<0||D.h<0)return s;}
    return 0;
}
long long visits=0,pass=0,rem13=0,failure=0;ofstream boxes_file;Address worst;int sign13=0;
void chase_world(const P&pos,const Rem&er,Address q){
    if(failure)return;++visits;auto w=actual(pos,er,q,false);if(positive(w)){++pass;return;}
    if(q.a+q.b>=7){int v=bad(actual(pos,er,q,true));if(v){++failure;worst=q;sign13=v;return;}}
    if(q.a+q.b>=16||visits>1900000){++rem13;boxes_file<<q.i<<" "<<q.j<<" "<<q.a<<" "<<q.b<<" "<<q.ai<<" "<<q.bi<<"\n";return;}
    int dim=q.a<=q.b?0:1;Address a=q,b=q;if(dim){a.b++;b.b++;a.bi*=2;b.bi=a.bi+1;}else{a.a++;b.a++;a.ai*=2;b.ai=a.ai+1;}
    P lo,hi;divideP(pos,lo,hi,dim);chase_world(lo,er,a);chase_world(hi,er,b);
}
int main(int argc,char**argv){
    if(argc!=3)throw 11;int group=stoi(argv[1]),scale=stoi(argv[2]);alpha=I(scale)/8;r=I(101)/100;
    ifstream f("soft.bin",ios::binary);isSleeve=false;make_table();weights();input(f);
    ifstream ctrl("actual-controls.txt");int nb,nc;double hm;ctrl>>nb>>nc>>hm;height_mode=I(hm);
    for(int i=0;i<nb;i++){WorldTerm v;ctrl>>v.s>>v.h>>v.mode>>v.axis>>v.weight;base_modes.push_back(v);}
    for(int i=0;i<nc;i++){FootTerm v;ctrl>>v.s>>v.u>>v.rs>>v.ru>>v.b1>>v.b2>>v.nx>>v.ny>>v.nz>>v.weight>>v.su>>v.ku>>v.sx>>v.sz>>v.sc;foot_modes.push_back(v);}
    if(!ctrl||nb!=44||nc<1)throw runtime_error("partial physical control set");
    string end=to_string(group)+"-"+to_string(scale)+".txt";boxes_file.open("harmonic-cap-pending-focal-"+end);
    vector<pair<int,int>> seq;for(int i=0;i<na-1;i++)for(int j=group;j<nu;j+=4)seq.emplace_back(i,j);
    if(scale==8){
        ifstream h("original-hottest-finite-patches.txt");int i,j;vector<pair<int,int>> hot;
        while(h>>i>>j)if(j%4==group)hot.emplace_back(i,j);
        hot.insert(hot.end(),seq.begin(),seq.end());seq.swap(hot);
    }
    vector<char> seen(na*nu);for(auto a:seq){if(failure)break;int id=a.first*nu+a.second;if(seen[id])continue;seen[id]=1;Rem er{};auto p=patch(a.first,a.second,er);delta_table.clear();chase_world(p,er,{a.first,a.second,0,0,0,0});}
    ofstream rec("harmonic-cap-actual-focal-"+end);rec<<group<<" "<<scale<<" "<<visits<<" "<<pass<<" "<<rem13<<" "<<failure<<" "<<sign13<<" "<<worst.i<<" "<<worst.j<<" "<<worst.a<<" "<<worst.b<<" "<<worst.ai<<" "<<worst.bi<<"\n";
    cout<<"INTERVAL PHYSICAL HARMONIC CAP "<<group<<" "<<scale<<" "<<visits<<" "<<pass<<" "<<rem13<<" "<<failure<<" "<<sign13<<" "<<worst.i<<" "<<worst.j<<" "<<worst.a<<" "<<worst.b<<" "<<worst.ai<<" "<<worst.bi<<endl;return 0;
}
'''

def digits(*values):return " ".join(format(float(x),".17g") for x in values)
def main(group,scale):
    [f]=list(Path("canonical").rglob(bounds.old.OUT+".npz"));[co]=list(Path("actual-eight").rglob(fix.OUT+".npz"))
    with np.load(f) as z,np.load(co) as v,Path("soft.bin").open("wb") as o:
        s=z["s"];j=z["jet"];b=z["hard"]
        np.asarray([len(s),j.shape[1],len(b)],dtype="<i4").tofile(o);np.asarray([z["tip"],z["flat"],z["S"]],dtype="<f8").tofile(o)
        s.astype("<f8").tofile(o);j.astype("<f8").tofile(o);np.stack((b.real,b.imag),axis=-1).astype("<f8").tofile(o)
        C=fix.old.physical.Canonical(s,j,b,float(z["tip"]),float(z["flat"]),float(z["S"]));base=fix.old.World(C)
        q=v["world"];cent=v["centers"];entries=[];hot=set()
        if len(q)!=base.n+len(cent):raise ArithmeticError("wrong true eight-step physical load")
        for (cs,u,rs,ru,a,bb,nx,ny,nz),wt in zip(cent,q[base.n:]):
            seen=[]
            for sign,pi,sx,sz,der in ((1,0,1,1,1),(-1,0,1,-1,-1),(-1,1,-1,1,-1),(1,1,-1,-1,1)):
                ang=sign*u+pi*np.pi
                if any(abs(fix.wrapped(ang-ey))<1.e-9 for ey in seen):continue
                seen.append(ang);entries.append(digits(cs,u,rs,ru,a,bb,nx,ny,nz,wt)+" "+" ".join(map(str,(sign,pi,sx,sz,der))))
                ii=np.searchsorted(s,cs)-1;jj=int(np.floor(256*(ang%(2*np.pi))/(2*np.pi)))
                for i in range(max(0,ii-4),min(len(s)-1,ii+5)):
                    for j0 in range(jj-3,jj+4):hot.add((i,j0%256))
        leads=[" ".join((digits(a,h),str(m),str(k),digits(w))) for (a,h,m,k),w in zip(base.labels,q)]
        Path("actual-controls.txt").write_text(str(len(leads))+" "+str(len(entries))+" "+digits(q[base.n-1])+"\n"+"\n".join(leads+entries)+"\n")
        Path("original-hottest-finite-patches.txt").write_text("".join(f"{i} {j}\n" for i,j in sorted(hot)))
    body=bounds.source().split("int main(int argc,char**argv){",1)[0]+CPP
    Path("focal.cpp").write_text(body);subprocess.run(["g++","-O3","-std=c++17","-fno-fast-math","-ffp-contract=off","focal.cpp","-o","focal"],check=True)
    subprocess.run(["./focal",str(group),str(scale)],check=True)
if __name__=="__main__":main(int(sys.argv[1]),int(sys.argv[2]))

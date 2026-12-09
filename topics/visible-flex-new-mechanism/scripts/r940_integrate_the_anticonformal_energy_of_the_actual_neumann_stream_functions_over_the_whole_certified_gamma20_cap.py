"""Certify a lower bound on the full physical fixed-rim energy by integrating only the anti-conformal part of saved stream fields."""
from pathlib import Path
import subprocess
import numpy as np
import r940_enclose_the_entire_true_gamma20_shoulder_with_its_exact_waist_replacement_and_collect_all_mixed_contact_boxes as bounds
import r940_construct_two_actual_neumann_stream_functions_on_the_whole_gamma20_cap_for_its_fixed_rim_dirichlet_energy as stream

CHECK=r'''
using Stream2=array<I,2>;
vector<Stream2> Vg;
Stream2 st_sub(Stream2 a,Stream2 b){return {a[0]-b[0],a[1]-b[1]};}
I st_dot(Stream2 a,Stream2 b){return a[0]*b[0]+a[1]*b[1];}
I st_sq(Stream2 a){return sq(a[0])+sq(a[1]);}
I st_det(Stream2 a,Stream2 b){return a[0]*b[1]-a[1]*b[0];}
Stream2 st_lerp(Stream2 a,Stream2 b,I s){return {a[0]+s*(b[0]-a[0]),a[1]+s*(b[1]-a[1])};}
long long probes=0,parts=0,broad=0;I total(0);
I defect(const P&pos,const Rem&er,Address q){
    auto W=jets(pos);close_edge(W,er,q,false);
    I E=length_sq(W[1]),D2=length_sq(cross3(W[1],W[0]));
    if(D2.l<=0||E.l<=0)return I(-1,-1);
    I alpha=dot3(W[1],W[0])/E,gamma=root(D2)/E;
    if(gamma.l<=0)return I(-1,-1);
    auto v00=Vg[nu*q.i+q.j],v01=Vg[nu*q.i+(q.j+1)%nu],v10=Vg[nu*(q.i+1)+q.j],v11=Vg[nu*(q.i+1)+(q.j+1)%nu];
    I hs(ldexp(1.,-q.a)),hu(ldexp(1.,-q.b));I s=hs*I(q.ai,q.ai+1),u=hu*I(q.bi,q.bi+1);
    auto du=st_lerp(st_sub(v01,v00),st_sub(v11,v10),s),ds=st_lerp(st_sub(v10,v00),st_sub(v11,v01),u);
    for(int j=0;j<2;j++){du[j]=hu*du[j];ds[j]=hs*ds[j];}
    Stream2 excess{ds[0]-alpha*du[0]+gamma*du[1],ds[1]-alpha*du[1]-gamma*du[0]};
    I z=st_sq(excess)/(2*gamma);return I(max(0.,z.l),z.h);
}
void integrate_stream(const P&pos,const Rem&er,Address q,I tol){
    probes++;I z=defect(pos,er,q);
    if(z.l>=0&&(z.h-z.l<=tol.l||q.a+q.b>=14||probes>=6400000)){
        if(z.h-z.l>tol.l)broad++;parts++;total=total+z;return;
    }
    if(q.a+q.b>=20)throw runtime_error("physical area denominator not yet enclosed");
    int dim=q.a<=q.b?0:1;Address a=q,b=q;
    if(dim){a.b++;b.b++;a.bi*=2;b.bi=a.bi+1;}else{a.a++;b.a++;a.ai*=2;b.ai=a.ai+1;}
    P lo,hi;divideP(pos,lo,hi,dim);integrate_stream(lo,er,a,tol/2);integrate_stream(hi,er,b,tol/2);
}
int main(int argc,char**argv){
    if(argc!=2)throw 21;int group=stoi(argv[1]);if(group<0||group>=4)throw 22;
    isSleeve=false;ifstream f("soft.bin",ios::binary);make_table();weights();input(f);
    Vg.resize(na*nu);ifstream v("stream.bin",ios::binary);
    for(auto &w:Vg){double x[2];readbin(x,sizeof(x),v);w={I(x[0]),I(x[1])};}
    char extra;if(v.read(&extra,1))throw runtime_error("extra stream value");
    I h=2*PI/I(nu),boundary(0),area(0),flat_energy(0);
    for(int j=0;j<nu;j++){
        int k=(j+1)%nu,lj=j*(NT/nu),lk=k*(NT/nu);auto a=Vg[j],b=Vg[k],d=st_sub(b,a);
        boundary=boundary+(d[0]*(sn[lk]-sn[lj])+d[1]*(cs[lj]-cs[lk]))/h;
        area=area+st_det(a,b)/2;
        a=Vg[(na-1)*nu+j];b=Vg[(na-1)*nu+k];d=st_sub(b,a);
        flat_energy=flat_energy+(h*(st_sq(a)+st_dot(a,b)+st_sq(b))/3+st_sq(d)/h-2*st_det(a,b))/4;
    }
    for(int i=0;i<na-1;i++)for(int j=group;j<nu;j+=4){
        Rem er{};auto p=patch(i,j,er);delta_table.clear();I tol=I(2)/1000*(I(sr[i+1])-I(sr[i]))/(I(sr.back())*I(nu));integrate_stream(p,er,{i,j,0,0,0,0},tol);
    }
    // Each part integrates a disjoint angular class. The boundary and planar center are common for combining once.
    ofstream o("certified-real-stream-energy-part-"+to_string(group)+".txt");o<<setprecision(17);
    o<<group<<" "<<probes<<" "<<parts<<" "<<broad<<" "<<boundary.l<<" "<<area.h<<" "<<flat_energy.h<<" "<<total.l<<" "<<total.h<<"\n";
    cout<<"FULL FIXED-RIM ENERGY PART "<<group<<" "<<probes<<" "<<parts<<" "<<broad<<" "<<setprecision(17)<<boundary.l<<" "<<area.h<<" "<<flat_energy.h<<" "<<total.l<<" "<<total.h<<endl;return 0;
}
'''
def main(group):
    [f]=list(Path("canonical").rglob(bounds.old.OUT+".npz"));[q]=list(Path("streams").rglob(stream.OUT+".npz"))
    with np.load(f) as z,np.load(q) as v,Path("soft.bin").open("wb") as o:
        s=z["s"];j=z["jet"];b=z["hard"];v["V"].astype("<f8").tofile("stream.bin")
        if not np.array_equal(s,v["s"]) or v["V"].shape!=(len(s),256,2):raise ValueError("physical stream registration changed")
        np.asarray([len(s),j.shape[1],len(b)],dtype="<i4").tofile(o);np.asarray([z["tip"],z["flat"],z["S"]],dtype="<f8").tofile(o)
        s.astype("<f8").tofile(o);j.astype("<f8").tofile(o);np.stack((b.real,b.imag),axis=-1).astype("<f8").tofile(o)
    body=bounds.source().split("int main(int argc,char**argv){",1)[0]+CHECK
    Path("diskenergy.cpp").write_text(body);subprocess.run(["g++","-O3","-std=c++17","-fno-fast-math","-ffp-contract=off","diskenergy.cpp","-o","diskenergy"],check=True)
    subprocess.run(["./diskenergy",str(group)],check=True)
if __name__=="__main__":
    import sys
    main(int(sys.argv[1]))

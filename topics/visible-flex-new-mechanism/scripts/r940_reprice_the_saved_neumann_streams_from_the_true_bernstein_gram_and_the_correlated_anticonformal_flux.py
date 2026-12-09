"""Enclose the saved physical streams using ten-by-ten Gram coefficients and their center-cancelled anti-conformal derivatives."""
import r940_integrate_the_anticonformal_energy_of_the_actual_neumann_stream_functions_over_the_whole_certified_gamma20_cap as full
import r940_enclose_all_three_gram_entries_on_the_whole_true_gamma20_shoulder_against_its_prescribed_radial_metric as gram
import sys
ADD=r'''

I improved_defect(const P&pos,const Grid10&metric,const Rem&er,Address q){
    V g=metric[0][0];for(const auto&row:metric)for(auto v:row)cover(g,v);
    I hr=(I(sr[q.i+1])-I(sr[q.i]))*I(ldexp(1.,-q.a)),ht=(2*PI/I(nu))*I(ldexp(1.,-q.b));
    if(q.i==0||q.i==na-2){
        array<V,5> dw{};close_edge(dw,er,q,false);auto jw=jets(pos);
        V a=scalev(I(1)/hr,jw[0]),b=scalev(I(1)/ht,jw[1]),da=scalev(I(1)/hr,dw[0]),db=scalev(I(1)/ht,dw[1]);
        g[0]=g[0]+2*dot3(a,da)+length_sq(da);g[1]=g[1]+dot3(a,db)+dot3(da,b)+dot3(da,db);
        g[2]=g[2]+2*dot3(b,db)+length_sq(db);
    }
    I det=g[0]*g[2]-sq(g[1]);if(det.l<=0||g[2].l<=0)return I(-1);
    I alpha=(hr/ht)*(g[1]/g[2]),gamma=(hr/ht)*(root(det)/g[2]);if(gamma.l<=0)return I(-1);
    auto a=Vg[nu*q.i+q.j],b=Vg[nu*q.i+(q.j+1)%nu],c=Vg[nu*(q.i+1)+q.j],d=Vg[nu*(q.i+1)+(q.j+1)%nu];
    I hs(ldexp(1.,-q.a)),hu(ldexp(1.,-q.b)),am(mid(alpha)),gm(mid(gamma));I err[2];bool first=true;
    for(int x=0;x<2;x++)for(int y=0;y<2;y++){
        auto du=st_lerp(st_sub(b,a),st_sub(d,c),hs*I(q.ai+x)),ds=st_lerp(st_sub(c,a),st_sub(d,b),hu*I(q.bi+y));
        for(int k=0;k<2;k++){du[k]=hu*du[k];ds[k]=hs*ds[k];}
        Stream2 e{ds[0]-am*du[0]+gm*du[1],ds[1]-am*du[1]-gm*du[0]};
        for(int k=0;k<2;k++)err[k]=first?e[k]:hull(err[k],e[k]);first=false;
    }
    auto du=st_lerp(st_sub(b,a),st_sub(d,c),hs*I(q.ai,q.ai+1));du[0]=hu*du[0];du[1]=hu*du[1];
    err[0]=err[0]-(alpha-am)*du[0]+(gamma-gm)*du[1];err[1]=err[1]-(alpha-am)*du[1]-(gamma-gm)*du[0];
    I z=(sq(err[0])+sq(err[1]))/(2*gamma);return I(max(0.,z.l),z.h);
}
I block_sum;long long block_probes=0;ofstream detail;
void enhanced(const P&pos,const Grid10&metric,const Rem&er,Address q,I tol){
    ++probes;++block_probes;I z=improved_defect(pos,metric,er,q);
    bool ok=z.l>=0&&(z.h-z.l<=(.54*z.l+tol.l));
    if(z.l>=0&&(ok||q.a+q.b>=16||block_probes>1400)){
        ++parts;if(!ok)++broad;block_sum=block_sum+z;return;
    }
    if(q.a+q.b>=21)throw runtime_error("stream physical regularity could not be bounded");
    int dim=q.a<=q.b?0:1;Address a=q,b=q;
    if(dim){a.b++;b.b++;a.bi*=2;b.bi=a.bi+1;}else{a.a++;b.a++;a.ai*=2;b.ai=a.ai+1;}
    P lo,hi;Grid10 lm,hm;divideP(pos,lo,hi,dim);split_grid(metric,lm,hm,dim);
    enhanced(lo,lm,er,a,tol/2);enhanced(hi,hm,er,b,tol/2);
}
'''

def main(group):
    prefix=gram.CPP.split("struct MetricLedger",1)[0]
    body=full.CHECK
    first=body.index("I defect(");last=body.index("int main(",first)
    body=prefix+body[:first]+ADD+body[last:]
    body=body.replace('isSleeve=false;ifstream','metric_weights();isSleeve=false;detail.open("actual-stream-defect-cell-enclosures-"+to_string(group)+".txt");detail<<setprecision(17);ifstream')
    previous='integrate_stream(p,er,{i,j,0,0,0,0},tol);'
    new='''array<I,11> zero{};auto G=make_defect(p,I(sr[i+1])-I(sr[i]),2*PI/I(nu),zero);
        for(auto &r:G)for(auto &v:r)v[0]=v[0]+1;
        block_sum=0;block_probes=0;enhanced(p,G,er,{i,j,0,0,0,0},tol);total=total+block_sum;
        detail<<i<<" "<<j<<" "<<block_sum.l<<" "<<block_sum.h<<" "<<block_probes<<"\\n";'''
    if body.count(previous)!=1:raise ValueError("unexpected parent energy loop")
    full.CHECK=body.replace(previous,new);full.main(group)
if __name__=="__main__":main(int(sys.argv[1]))

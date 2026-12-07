#define main unused_initial_skin_meshing_entry_point
#include "r940_evaluate_the_actual_unequal_inside_and_outside_radius_envelope_and_its_regular_boundary.cpp"
#undef main
#include <cstdint>

#include <queue>
using I=long long;
using Wide=__int128_t;
using UWide=__uint128_t;
using P=std::array<I,3>;
constexpr I Q=25*(1<<18), M=1<<16;
constexpr I C=181, D=380, J=D-C;
Wide square(I x){return Wide(x)*x;}
I d2(const P& a,const P& b){I n=0;for(int k=0;k<3;++k){I d=a[k]-b[k];n+=d*d;}return n;}
I rootlo(Wide n){
    if(n<=0)return 0;
    I x=static_cast<I>(std::sqrt(static_cast<long double>(n)));
    while(square(x)>n)--x;
    while(square(x+1)<=n)++x;
    return x;
}
I roothi(Wide n){I a=rootlo(n);return a+(square(a)<n);}
I rounddiv(I a,I b){return a>=0?(a+b/2)/b:-((-a+b/2)/b);}
class BoxTree {
    struct Node { P lo,hi; int left,right,lo_id,hi_id; };
    const std::vector<P>& pts; std::vector<int> ids; std::vector<Node> nodes; int root=-1;
    int build(int lo,int hi) {
        Node n{pts[ids[lo]],pts[ids[lo]],-1,-1,lo,hi};
        for(int j=lo+1;j<hi;++j)for(int k=0;k<3;++k){
            n.lo[k]=std::min(n.lo[k],pts[ids[j]][k]);n.hi[k]=std::max(n.hi[k],pts[ids[j]][k]);
        }
        int ix=int(nodes.size());nodes.push_back(n);
        if(hi-lo>12){
            int dim=0;for(int k=1;k<3;++k)if(n.hi[k]-n.lo[k]>n.hi[dim]-n.lo[dim])dim=k;
            int m=(lo+hi)/2;
            std::nth_element(ids.begin()+lo,ids.begin()+m,ids.begin()+hi,[&](int i,int j){return pts[i][dim]<pts[j][dim];});
            int l=build(lo,m),r=build(m,hi);nodes[ix].left=l;nodes[ix].right=r;
        }
        return ix;
    }
    I lower(const P& p,int id)const {
        I d=0;const auto& n=nodes[id];
        for(int k=0;k<3;++k){I v=std::max({I(0),n.lo[k]-p[k],p[k]-n.hi[k]});d+=v*v;}return d;
    }
    I upper(const P& p,int id)const {
        I d=0;const auto& n=nodes[id];
        for(int k=0;k<3;++k){I v=std::max(std::abs(n.lo[k]-p[k]),std::abs(n.hi[k]-p[k]));d+=v*v;}return d;
    }
    void visit(const P& p,int id,I& dist,int& nearest)const{
        const auto& n=nodes[id];
        if(n.left<0){for(int j=n.lo_id;j<n.hi_id;++j){I d=d2(p,pts[ids[j]]);if(d<dist){dist=d;nearest=ids[j];}}return;}
        int l=n.left,r=n.right;I dl=lower(p,l),dr=lower(p,r);
        if(dl>dr){std::swap(dl,dr);std::swap(l,r);}
        if(dl<dist)visit(p,l,dist,nearest);
        if(dr<dist)visit(p,r,dist,nearest);
    }
    void farvisit(const P& p,int id,I& best)const{
        if(upper(p,id)<=best)return;
        const auto& n=nodes[id];
        if(n.left<0){for(int j=n.lo_id;j<n.hi_id;++j)best=std::max(best,d2(p,pts[ids[j]]));return;}
        int l=n.left,r=n.right;if(upper(p,l)<upper(p,r))std::swap(l,r);
        farvisit(p,l,best);farvisit(p,r,best);
    }
public:
    BoxTree(const std::vector<P>& p,int first,int last):pts(p),ids(last-first){
        if(first>=last)throw std::runtime_error("empty class");
        std::iota(ids.begin(),ids.end(),first);root=build(0,ids.size());
    }
    std::pair<int,I> query(const P& p)const{I d=std::numeric_limits<I>::max();int j=-1;visit(p,root,d,j);return {j,d};}
    void farthest(const P& p,I& best)const{farvisit(p,root,best);}
};
struct ProofData{Wide upper;I native2,free2,sweep,gradlo,gradhi,sigma; P mean; std::array<int,4> ids; std::array<I,4> weights; int count;};
ProofData witnesses(const P& z,const std::vector<P>& a,const std::vector<Vec>& p,const BoxTree& native,const BoxTree& free){
    Vec x;for(int k=0;k<3;++k)x[k]=double(z[k])/Q;
    auto both=[&](const P& y){auto n=native.query(y),f=free.query(y);return n.second<f.second?n:f;};
    std::vector<int> ids={both(z).first};Candidate q;
    for(int it=0;it<80;++it){
        q=correct(x,p,ids);
        if(!std::isfinite(q.H))throw std::runtime_error("empty feasible candidate");
        Vec y=(D*x-J*q.m)/C;P iy;for(int k=0;k<3;++k)iy[k]=std::llround(y[k]*Q);auto n=both(iy);
        double gap=(double(C)/D)*(q.var+(y-q.m).squaredNorm()-(y-p[n.first]).squaredNorm());
        if(gap<=1e-12*std::max(1.,q.H))break;
        ids.clear();for(int j=0;j<q.size;++j)if(q.wt[j]>1e-13)ids.push_back(q.id[j]);
        if(std::find(ids.begin(),ids.end(),n.first)!=ids.end())break;
        ids.push_back(n.first);
    }
    P num={0,0,0},y;Wide var=0,gn=0;
    I total=M;std::array<I,4> weights{};
    for(int j=0;j<q.size;++j){
        I w=(j+1==q.size?total:std::min(total,I(std::floor(M*q.wt[j]))));total-=w;weights[j]=w;
        const P& s=a[q.id[j]];
        for(int k=0;k<3;++k){num[k]+=w*s[k];var+=Wide(M)*w*square(s[k]);}
    }
    for(int k=0;k<3;++k){var-=square(num[k]);gn+=square(M*z[k]-num[k]);y[k]=rounddiv(D*M*z[k]-J*num[k],C*M);}
    if(var<0||total!=0)throw std::runtime_error("invalid exact probability");
    return {D*gn+C*var,native.query(y).second,free.query(y).second,d2(y,z),rootlo(gn),roothi(gn),roothi(var),num,q.id,weights,q.size};
}

I updiv(Wide a,Wide b){if(a<=0)return 0;return I((a+b-1)/b);}
int main(int argc,char** argv){
    if(argc!=4)throw std::runtime_error("usage: oracle sites queries output");
    std::ifstream f(argv[1],std::ios::binary);
    std::istream& in=std::cin;std::ostream& out=std::cout;I hdr[7];f.read(reinterpret_cast<char*>(hdr),sizeof(hdr));
    const I n=hdr[0],nn=hdr[1],e=hdr[3],v=hdr[4],eta=hdr[5],R=hdr[6];
    if(n<=nn||nn<1||hdr[2]!=Q||R!=181*Q/200)throw std::runtime_error("bad source header");
    std::vector<P>a(n);std::vector<Vec>p(n);f.read(reinterpret_cast<char*>(a.data()),n*sizeof(P));
    for(int i=0;i<n;++i)for(int k=0;k<3;++k)p[i][k]=double(a[i][k])/Q;
    if(!f)throw std::runtime_error("truncated centers");
    shrink_factor=double(C)/D;BoxTree native(a,0,nn),free(a,nn,n);
    I count;P z;
    const Wide den=Wide(D)*J*M*M,tar=den*square(R);
    while(in.read(reinterpret_cast<char*>(&count),sizeof(count))&&count>0){
    if(count>16000000)throw std::runtime_error("query batch exceeds capacity");
    std::vector<P> packet(static_cast<std::size_t>(count));
    in.read(reinterpret_cast<char*>(packet.data()),count*sizeof(P));
    if(!in)throw std::runtime_error("truncated query batch");
    for(I it=0;it<count;++it){
        z=packet[static_cast<std::size_t>(it)];
        const auto w=witnesses(z,a,p,native,free);
        const I lowd=std::max(I(0),std::min(rootlo(std::max(I(0),w.native2-v))-e,rootlo(w.free2)-1));
        const Wide lo=Wide(M)*M*C*(J*square(lowd)-D*Wide(w.sweep));
        const Wide hi=J*w.upper+2*Wide(M)*J*eta*(D*Wide(w.gradhi)+C*Wide(w.sigma))+
                       Wide(J)*(D+C)*M*M*square(eta);
        const Wide lon=Wide(M)*M*C*(J*Wide(std::min(w.native2,w.free2))-D*Wide(w.sweep));
        if(lo>hi||lon>J*w.upper)throw std::runtime_error("invalid primal-dual ordering");
        const I me=M*eta+updiv(roothi(hi-lo),J);
        const I grad=w.gradlo-me;
        const Wide err=std::max(tar-lo,hi-tar);
        I dist=-1,nerr=-1;
        if(grad>0&&err<Wide(D)*J*square(grad)){
            I dl=-1,dh=updiv(err,Wide(D)*J*M*grad)+1;
            if(Wide(D)*J*(2*Wide(M)*dh*grad-Wide(M)*M*square(dh))>=err){
                while(dh-dl>1){I dm=(dl+dh)/2;
                    if(Wide(D)*J*(2*Wide(M)*dm*grad-Wide(M)*M*square(dm))>=err)dh=dm;else dl=dm;}
                dist=dh;nerr=updiv(2*Wide(Q)*(me+M*dist),w.gradlo)+2;
            }
        }
        std::array<double,23> o{};
        o[0]=double(J*w.upper-tar)/(double(den)*Q*2*R);
        for(int k=0;k<3;++k)o[1+k]=double(M*z[k]-w.mean[k])/(double(M)*R);
        o[4]=double(w.sigma)*w.sigma/(double(M)*M*Q*Q);
        o[5]=double(J*w.upper-lon)/(double(den)*Q*Q);o[6]=0;o[7]=w.count;
        for(int j=0;j<4;++j){o[8+2*j]=j<w.count?w.ids[j]:-1;o[9+2*j]=j<w.count?double(w.weights[j])/M:0.;}
        o[16]=dist;o[17]=nerr;o[18]=double(lo-tar)/(double(den)*Q*2*R);
        o[19]=double(hi-tar)/(double(den)*Q*2*R);o[20]=double(me)/(double(M)*Q);
        o[21]=double(w.free2)/(double(Q)*Q);o[22]=double(w.native2)/(double(Q)*Q);
        out.write(reinterpret_cast<char*>(o.data()),sizeof(o));
    } out.flush();
    }
}

// Whole initial diameter from a certified intrinsic net and the stationarity of its diameter feet.
#include <numeric>
using ll=long long;
using wide=__int128;
constexpr ll quant=100000000;
constexpr int Kmax=2;
const I mesh_width=I(3)/I(125);
M extra_matrix{};V extra_origin{};
vector<Term> extra;
struct Box{ll a[3],b[3];};
vector<Box> samples;
ofstream station_stream, focal_stream;
constexpr int focal_scale=1<<20;
int focal_bound(I g,I h,I f,I e,I b,I m,bool whole_cell){
    // Positivity of both pencils certifies all smaller radii by convexity.
    // A strictly negative direction at a genuine station gives an upper bound.
    auto test=[&](int k){
        bool positive=true,negative=false;
        for(int sign:{-1,1}){
            I step(ldexp(double(sign*k),-20));
            I a0=g+step*e,c0=h+step*b,off=f+step*m,det=a0*c0-sq(off);
            positive=positive&&lo(a0)>0&&lo(det)>0;
            negative=negative||hi(a0)<0||hi(c0)<0||hi(det)<0;
        }
        return whole_cell?positive:negative;
    };
    if(whole_cell){
        int a=focal_scale/2,bound=2*focal_scale;
        if(!test(a))throw 23;
        if(test(bound))return bound;
        while(bound-a>1){int k=a+(bound-a)/2;if(test(k))a=k;else bound=k;}
        return a;
    }
    int a=0,bound=8*focal_scale;
    if(!test(bound))return bound+1;
    while(bound-a>1){int k=a+(bound-a)/2;if(test(k))bound=k;else a=k;}
    return bound;
}
int source_patch=0;
double parameter_speed[2]={0,0};
ll cells=0,failed=0,center_fail=0,nodes=0,pairs=0,point_tests=0;
int maxdepth=0;double actual_radius=0;
J final_surface(const J&raw){
    J q=parallel(raw_shape(raw));
    for(auto&v:q)v=mul(scale0,v);
    for(const auto&f:groups)q=corrected(q,f);
    if(!extra.empty()){
        J v=corrected(q,extra);
        for(int i=0;i<6;i++)v[i]=add(v[i],mat(extra_matrix,i?q[i]:sub(q[i],extra_origin)));
        q=v;
    }
    return q;
}
void cover(const Cell&cell,int depth,int ix,int iy,long long uidx=0,long long vidx=0){
    cells++;maxdepth=max(maxdepth,depth);bool good=false;int lower_focal=0;double rad=1e99,su=0,sv=0;int axis=depth%2;
    try{
        J q=final_surface(hull(cell));V crossv=cross(q[1],q[2]);I area=rt(norm2(crossv));
        if(lo(area)<=0)throw 9;V n=mul(inv(area),crossv);
        I g=norm2(q[1]),h=norm2(q[2]),f=dot(q[1],q[2]);
        I e=dot(n,q[3]),m=dot(n,q[4]),b=dot(n,q[5]);
        good=true;for(int a:{-1,1}){
            I c=I(.5*a),g0=g+c*e,h0=h+c*b,off=f+c*m;
            good=good&&lo(g0)>0&&lo(g0*h0-sq(off))>0;
        }
        su=hi(I(96)*rt(g));sv=hi(I(32)*rt(h));
        I U=I(ldexp(1.,-ix))*rt(g),V0=I(ldexp(1.,-iy))*rt(h);
        axis=hi(U)>hi(V0)?0:1;rad=hi(I(.5)*(U+V0));
        good=good&&rad<=lo(mesh_width);
        if(good)lower_focal=focal_bound(g,h,f,e,b,m,true);
    }catch(int){good=false;}
    if(good){
        try{
            J q=final_surface(point(cell,I(.5),I(.5)));Box b{};
            for(int k=0;k<3;k++){
                b.a[k]=(ll)floor(lo(q[0][k])*quant)-3;b.b[k]=(ll)ceil(hi(q[0][k])*quant)+3;
                if(abs(b.a[k])>500*quant||abs(b.b[k])>500*quant||b.a[k]>b.b[k])throw 20;
            }
            V cc=cross(q[1],q[2]);I ja=rt(norm2(cc));if(lo(ja)<=0)throw 7;
            V nn=mul(inv(ja),cc);ll rec[17]={(ll)source_patch,ix,iy,uidx,vidx};
            for(int k=0;k<3;k++){
                rec[5+2*k]=b.a[k];rec[6+2*k]=b.b[k];
                rec[11+2*k]=(ll)floor(lo(nn[k])*quant)-3;rec[12+2*k]=(ll)ceil(hi(nn[k])*quant)+3;
            }
            int radii[2]={lower_focal,focal_bound(norm2(q[1]),norm2(q[2]),dot(q[1],q[2]),
                dot(nn,q[3]),dot(nn,q[5]),dot(nn,q[4]),false)};
            if(radii[0]>=radii[1])throw 24;
            station_stream.write((char*)rec,sizeof rec);
            focal_stream.write((char*)radii,sizeof radii);
            parameter_speed[0]=max(parameter_speed[0],su);parameter_speed[1]=max(parameter_speed[1],sv);
            samples.push_back(b);actual_radius=max(actual_radius,rad);return;
        }catch(int){center_fail++;}
    }
    if(depth>=30||cells>6000000){failed++;return;}
    // Split the longer certified curve bound unless a failed enclosure repeatedly locks one coordinate.
    if(ix>iy+4)axis=1;if(iy>ix+4)axis=0;
    Cell l=cell,r=cell;
    for(int j=0;j<6;j++){auto seg=divide(cell.nets[j],axis);l.nets[j]=seg.first;r.nets[j]=seg.second;}
    cover(l,depth+1,ix+(axis==0),iy+(axis==1),axis==0?2*uidx:uidx,axis==1?2*vidx:vidx);
    cover(r,depth+1,ix+(axis==0),iy+(axis==1),axis==0?2*uidx+1:uidx,axis==1?2*vidx+1:vidx);
}
Box combined(Box a,const Box&b){
    for(int i=0;i<3;i++){a.a[i]=min(a.a[i],b.a[i]);a.b[i]=max(a.b[i],b.b[i]);}
    return a;
}
wide upper(const Box&a,const Box&b){
    wide z=0;
    for(int i=0;i<3;i++){ll d=max(a.b[i]-b.a[i],b.b[i]-a.a[i]);z+=(wide)d*d;}
    return z;
}
wide lower(const Box&a,const Box&b){
    wide z=0;
    for(int i=0;i<3;i++){ll d=max(0LL,max(a.a[i]-b.b[i],b.a[i]-a.b[i]));z+=(wide)d*d;}
    return z;
}
struct Node{Box bounds;int a,b,left,right;};
vector<Node> tree;vector<int> idx;wide best_upper=0,best_lower=0;
int build(int a,int b){
    Box B=samples[idx[a]];for(int j=a+1;j<b;j++)B=combined(B,samples[idx[j]]);
    int tag=(int)tree.size();tree.push_back({B,a,b,-1,-1});
    if(b-a<=14)return tag;
    int ax=0;for(int k=1;k<3;k++)if(B.b[k]-B.a[k]>B.b[ax]-B.a[ax])ax=k;
    int m=(a+b)/2;nth_element(idx.begin()+a,idx.begin()+m,idx.begin()+b,[&](int i,int j){
        return samples[i].a[ax]+samples[i].b[ax]<samples[j].a[ax]+samples[j].b[ax];});
    int left=build(a,m),right=build(m,b);tree[tag].left=left;tree[tag].right=right;return tag;
}
void scan(int a,int b){
    const Node&A0=tree[a],&B=tree[b];pairs++;
    if(upper(A0.bounds,B.bounds)<=best_upper)return;
    if(A0.left<0&&B.left<0){
        for(int i=A0.a;i<A0.b;i++)for(int j=B.a;j<B.b;j++)if(a!=b||j<i){
            const Box&x=samples[idx[i]],&y=samples[idx[j]];
            best_upper=max(best_upper,upper(x,y));best_lower=max(best_lower,lower(x,y));point_tests++;
        }
        return;
    }
    if(a==b){scan(A0.left,A0.right);scan(A0.left,A0.left);scan(A0.right,A0.right);return;}
    if(B.left<0||(A0.left>=0&&A0.b-A0.a>=B.b-B.a)){
        int c=A0.left,d=A0.right;
        if(upper(tree[c].bounds,B.bounds)<upper(tree[d].bounds,B.bounds))swap(c,d);scan(c,b);scan(d,b);
    }else{
        int c=B.left,d=B.right;
        if(upper(A0.bounds,tree[c].bounds)<upper(A0.bounds,tree[d].bounds))swap(c,d);scan(a,c);scan(a,d);
    }
}
string word(wide v){
    if(v==0)return "0";string s;
    while(v){s.push_back('0'+int(v%10));v/=10;}
    reverse(s.begin(),s.end());return s;
}
void readgroup(istream&f,vector<Term>&arr){
    int n;f>>n;for(int j=0;j<n;j++){
        Term a;f>>a.degree;a.center=readV(f);a.axis=readV(f);a.direction=readV(f);
        a.coefficient=readI(f);a.iv=inv(sq(readI(f)));arr.push_back(a);
    }
}
int main(){
    phase=0;read_parameters();nets();ifstream f("all-terminal-scale-factors.txt");
    scale0=readI(f);scale1=readI(f);scale2=readI(f);
    ifstream groupsin("new-groups.txt");for(auto&arr:groups)readgroup(groupsin,arr);
    ifstream more("extra-ambient-stage.txt");readgroup(more,extra);extra_origin=readV(more);extra_matrix=readM(more);
    if(!f||!groupsin||!more)return 7;
    station_stream.open("directed-initial-position-normal-and-material-grid.bin",ios::binary);
    focal_stream.open("directed-initial-focal-bounds.bin",ios::binary);
    for(int i=0;i<(int)patches.size();i++){
        source_patch=i;cover(patches[i],0,0,0);
        if(i%256==0)cout<<"COVER "<<i<<" "<<cells<<" "<<samples.size()<<" "<<failed<<endl;
    }
    station_stream.close();focal_stream.close();if(!station_stream||!focal_stream||samples.empty())return 8;
    ofstream bounds_file("whole-grid-parameter-speeds.txt");
    bounds_file<<(ll)ceil(parameter_speed[0]*1000000)+3<<" "<<(ll)ceil(parameter_speed[1]*1000000)+3<<"\n";
    idx.resize(samples.size());iota(idx.begin(),idx.end(),0);build(0,idx.size());scan(0,0);
    ofstream out("actual-integer-intrinsic-net-bounds.txt");
    out<<cells<<" "<<samples.size()<<" "<<failed<<" "<<maxdepth<<" "<<center_fail<<" "<<pairs<<" "<<point_tests<<" "
       <<word(best_lower)<<" "<<word(best_upper)<<" "<<quant<<"\n";
    cout<<"ACTUAL INITIAL NET "<<cells<<" "<<samples.size()<<" "<<failed<<" "<<actual_radius<<endl;
}

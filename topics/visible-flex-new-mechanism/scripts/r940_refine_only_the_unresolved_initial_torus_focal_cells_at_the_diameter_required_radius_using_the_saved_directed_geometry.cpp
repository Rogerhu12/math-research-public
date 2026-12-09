struct FocalLeafLabel{int source,iu,iv;long long ku,kv;};
struct FocalForms{I g,h,f,e,b,m;};
FocalForms focal_forms(const J& q){
    V c=cross(q[1],q[2]);I area=rt(norm2(c));
    if(lo(area)<=0)throw 51;
    V n=mul(inv(area),c);
    return {norm2(q[1]),norm2(q[2]),dot(q[1],q[2]),dot(n,q[3]),dot(n,q[5]),dot(n,q[4])};
}
bool passes(const FocalForms& z,int target){
    for(int s:{-1,1}){
        I r(ldexp(double(s*target),-20));
        I a=z.g+r*z.e,b0=z.h+r*z.b,m=z.f+r*z.m;
        if(!(lo(a)>0&&lo(a*b0-sq(m))>0))return false;
    }
    return true;
}
pair<Cell,Cell> focal_children(const Cell& u,int axis){
    Cell a,b;
    for(int j=0;j<6;j++){
        auto halves=divide(u.nets[j],axis);
        a.nets[j]=halves.first;b.nets[j]=halves.second;
    }
    return {a,b};
}
Cell restrict_to(const FocalLeafLabel& x){
    if(x.iu<0||x.iv<0||x.iu>49||x.iv>49||x.ku<0||x.kv<0||x.ku>=(1LL<<x.iu)||x.kv>=(1LL<<x.iv))throw 52;
    Cell u=patches.at(x.source);
    for(int axis:{0,1}){
        int n=axis?x.iv:x.iu;long long k=axis?x.kv:x.ku;
        for(int j=n-1;j>=0;j--){
            auto c=focal_children(u,axis);u=(k&(1LL<<j))?c.second:c.first;
        }
    }
    return u;
}
long long processed=0,accepted_focal=0,unsolved=0,passed_old=0,point_seen=0,original_open=0;
int want=0,lower_comparator=0,sharp_upper=8*focal_scale+1;bool physical_exclusion=false;
FocalLeafLabel witness{};ofstream rest;
void save_remaining(const FocalLeafLabel& x){
    rest<<x.source<<" "<<x.iu<<" "<<x.iv<<" "<<x.ku<<" "<<x.kv<<"\n";unsolved++;
}
void refine(const Cell& u,const FocalLeafLabel& x,int extra){
    if(physical_exclusion||processed>=5000000||extra>=18){save_remaining(x);return;}
    processed++;int axis=(x.iu+x.iv)%2;
    try{
        auto whole=focal_forms(final_surface(hull(u)));
        if(passes(whole,want)){accepted_focal++;return;}
        axis=hi(I(ldexp(1.,-x.iu))*rt(whole.g))>=hi(I(ldexp(1.,-x.iv))*rt(whole.h))?0:1;
    }catch(int){}
    try{
        auto point_bound=focal_forms(final_surface(point(u,I(.5),I(.5))));
        int upper=focal_bound(point_bound.g,point_bound.h,point_bound.f,point_bound.e,point_bound.b,point_bound.m,false);
        point_seen++;if(upper<sharp_upper){sharp_upper=upper;witness=x;}
        if(upper<=lower_comparator){physical_exclusion=true;save_remaining(x);return;}
    }catch(int){}
    if(x.iu>x.iv+4)axis=1;if(x.iv>x.iu+4)axis=0;
    auto c=focal_children(u,axis);FocalLeafLabel a=x,b=x;
    if(axis==0){a.iu=b.iu=x.iu+1;a.ku=2*x.ku;b.ku=a.ku+1;}
    else{a.iv=b.iv=x.iv+1;a.kv=2*x.kv;b.kv=a.kv+1;}
    refine(c.first,a,extra+1);refine(c.second,b,extra+1);
}
int main(){
    phase=0;read_parameters();nets();ifstream f("all-terminal-scale-factors.txt");
    scale0=readI(f);scale1=readI(f);scale2=readI(f);
    ifstream gs("new-groups.txt");for(auto& g:groups)readgroup(gs,g);
    ifstream more("extra-ambient-stage.txt");readgroup(more,extra);extra_origin=readV(more);extra_matrix=readM(more);
    ifstream todo("initial-focal-subdivision-input.txt");
    todo>>want>>lower_comparator>>passed_old>>original_open;
    if(!todo||!f||!gs||!more||want<=0||want>=8*focal_scale||lower_comparator>want)return 21;
    rest.open("remaining-new-initial-focal-labels.txt");
    for(long long j=0;j<original_open;j++){
        FocalLeafLabel x{};todo>>x.source>>x.iu>>x.iv>>x.ku>>x.kv;
        if(!todo)return 22;
        if(physical_exclusion||processed>=5000000){save_remaining(x);continue;}
        refine(restrict_to(x),x,0);
        if(j%1000==0)cout<<"INITIAL TRUE FOCAL "<<j<<" "<<processed<<" "<<accepted_focal<<" "<<unsolved<<endl;
    }
    rest.close();if(!rest)return 23;
    ofstream out("initial-directed-focal-refinement-counts.txt");
    out<<processed<<" "<<accepted_focal<<" "<<unsolved<<" "<<point_seen<<" "<<sharp_upper<<" "
       <<physical_exclusion<<" "<<witness.source<<" "<<witness.iu<<" "<<witness.iv<<" "<<witness.ku<<" "<<witness.kv<<"\n";
}

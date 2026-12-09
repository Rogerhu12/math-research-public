// Included after the verified integer support tree in the preceding diameter proof.
// One integer unit is 1e-8 in world coordinates.
#include <queue>
using wide_int=__int128;
struct Owner{I face,j,k,scale,upper;};
struct Largest{bool operator()(const Owner&a,const Owner&b)const{return a.upper<b.upper;}};
I floor_ratio(I width,I normsq){
    if(width<0||normsq<=0)throw std::runtime_error("invalid width");
    const wide_int square=(wide_int)width*width;
    I answer=static_cast<I>(std::sqrt((long double)square/normsq));
    while((wide_int)answer*answer*normsq>square)--answer;
    while((wide_int)(answer+1)*(answer+1)*normsq<=square)++answer;
    return answer;
}
int main(int argc,char**argv){
    if(argc!=4)return 2;
    const I tol=std::stoll(argv[1]),den=100000000,levels=std::stoll(argv[2]);
    const int stages=std::stoi(argv[3]);if(stages<1||stages>10||levels<6||levels>18||tol<1)return 3;
    Tree points("width-initial-net-boxes.bin");
    V err{};
    for(const auto& b:points.boxes)for(int k=0;k<3;k++)err[k]=std::max(err[k],b.hi[k]-b.lo[k]);
    for(int s=0;s<stages;s++){
        const auto ctr=std::string("control-hull-at-initial-step-")+std::to_string(s)+".bin";
        Tree shift(ctr.c_str());
        I best=0,closed_upper=0,true_lower=0,nodes=0,leaves=0,deepest=0;
        std::priority_queue<Owner,std::vector<Owner>,Largest> regions;
        auto append=[&](I face,I j,I k,I m){
            V v{},w{};v[face]=m;v[(face+1)%3]=j;v[(face+2)%3]=k;
            I normsq=0,one_error=0;
            for(int l=0;l<3;l++){w[l]=-v[l];normsq+=v[l]*v[l];one_error+=std::abs(v[l])*err[l];}
            I po=points.support(v)+points.support(w),co=shift.support(v)+shift.support(w);
            I lo=floor_ratio(po+co,normsq);
            true_lower=std::max(true_lower,floor_ratio(std::max<I>(0,po-2*one_error-co),normsq));
            best=std::max(best,lo);
            I square=m*m;
            wide_int numerator=(wide_int)(lo+1)*square;
            I upper=static_cast<I>((numerator+square-2)/(square-1));
            regions.push({face,j,k,m,upper});nodes++;
            deepest=std::max(deepest,m);
        };
        for(I f=0;f<3;f++)for(I j:{-1,1})for(I k:{-1,1})append(f,j,k,2);
        while(!regions.empty()){
            const Owner cell=regions.top();regions.pop();
            if(cell.upper<=best+tol||cell.scale>=(I(1)<<levels)){
                closed_upper=std::max(closed_upper,cell.upper);leaves++;continue;
            }
            for(I sj:{-1,1})for(I sk:{-1,1})
                append(cell.face,2*cell.j+sj,2*cell.k+sk,2*cell.scale);
        }
        if(closed_upper<best||leaves<12||3*(nodes-leaves)!=leaves-12||true_lower<=0||den<=0)return 4;
        std::cout<<s<<" "<<nodes<<" "<<leaves<<" "<<deepest<<" "<<best<<" "<<closed_upper<<" "<<true_lower<<"\n";
    }
}

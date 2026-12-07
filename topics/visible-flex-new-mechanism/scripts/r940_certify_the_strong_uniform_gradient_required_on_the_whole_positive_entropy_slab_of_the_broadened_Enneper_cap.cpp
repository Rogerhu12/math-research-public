#include "global_skin_predicates.hpp"
int main(int argc,char**argv){
    if(argc!=4)throw std::runtime_error("integer sources, full slab counts, and saved undecided cubes expected");
    std::ifstream in(argv[1]);int n;I scale,R;in>>n>>scale>>R;
    if(n!=34000||scale!=Q||2*R!=Q)throw std::runtime_error("wrong broad free cap");
    std::vector<P> a(n);std::vector<Vec> p(n);
    for(int i=0;i<n;++i)for(int k=0;k<3;++k){in>>a[i][k];if(std::abs(a[i][k])>3*Q)throw std::runtime_error("outer cube too small");p[i][k]=double(a[i][k])/Q;}
    if(!in)throw std::runtime_error("incomplete integer sites");
    ExactTree et(a);Nearest proposals(p);
    const I eta=1;
    const I required=935*R/1000;
    if(1000*required!=935*R)throw std::runtime_error("nonintegral gradient threshold");
    // F=(H-R_phys^2)/(2 R_phys), F_top=.001044 exactly. Upper target for 2H.
    const Wide lower=2*Wide(M)*M*square(R);
    const Wide upper=lower+(4*Wide(M)*M*R*Q*1044+999999)/1000000;
    std::ofstream out(argv[2]),unresolved(argv[3]);
    std::queue<Cube> boxes;boxes.push({P{0,0,0},4*Q,0,1});
    long long count[20][4]={},visited=0,left=0;int lev=-1;
    while(!boxes.empty()){
        auto c=boxes.front();boxes.pop();++visited;
        if(c.depth!=lev){lev=c.depth;std::cout<<"EXACT_ENTROPY_SLAB_LEVEL "<<lev<<" "<<visited-1<<" "<<boxes.size()+1<<std::endl;}
        auto w=witnesses(c.x,a,p,proposals,et);
        I ld=std::max(I(0),rootlo(w.nearest)-eta);
        Wide lo=Wide(M)*M*(square(ld)-2*Wide(w.sweep));
        Wide hi=w.upper+Wide(M)*eta*(4*Wide(w.gradhi)+2*Wide(w.sigma))+3*Wide(M)*M;
        if(lo>hi)throw std::runtime_error("inverted actual source interval");
        I er=M*eta+roothi(hi-lo),dx=roothi(3*square(c.half));
        Wide osc=4*Wide(M)*(w.gradhi+er)*dx+2*Wide(M)*M*square(dx);
        if(hi+osc<lower){++count[lev][0];continue;}
        if(lo-osc>upper){++count[lev][1];continue;}
        if(w.gradlo-er>=M*(dx+required)){++count[lev][2];continue;}
        ++count[lev][3];
        if(lev<16&&visited+boxes.size()<6500000){
            I h=c.half/2;for(int i=0;i<8;++i){P x=c.x;for(int k=0;k<3;++k)x[k]+=(i&(1<<k)?h:-h);boxes.push({x,h,lev+1,1});}
        }else{++left;unresolved<<lev<<" "<<c.half<<" "<<c.x[0]<<" "<<c.x[1]<<" "<<c.x[2]<<" 1\n";}
    }
    out<<"actual_slab "<<n<<" "<<Q<<" "<<R<<" "<<eta<<" "<<1044<<" "<<1000000<<" "<<required<<" "<<visited<<" "<<lev<<" "<<left<<"\n";
    for(int i=0;i<=lev;++i)out<<"level "<<i<<" "<<count[i][0]<<" "<<count[i][1]<<" "<<count[i][2]<<" "<<count[i][3]<<"\n";
    std::cout<<"ENTIRE_ACTUAL_UNQUANTIZED_SOURCE_ENTROPY_SLAB "<<n<<" "<<required<<" "<<visited<<" "<<lev<<" "<<left<<std::endl;
}

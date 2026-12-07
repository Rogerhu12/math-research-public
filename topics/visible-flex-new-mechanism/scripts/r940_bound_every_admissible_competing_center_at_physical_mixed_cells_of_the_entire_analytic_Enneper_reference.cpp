// Check every competing site on the original lattice at all proposed polar-cell duals.
#include <array>
#include <cstdint>
#include <fstream>
#include <algorithm>
#include <limits>
#include <stdexcept>
using I=std::int64_t;
using P=std::array<I,3>;
I squared(P a,P b){I v=0;for(int j=0;j<3;j++){I d=a[j]-b[j];v+=d*d;}return v;}
int main(){
    std::ifstream input("competitors.bin",std::ios::binary);std::ofstream output("nearest-squared.bin",std::ios::binary);
    auto read=[&](auto &v){input.read(reinterpret_cast<char*>(&v),sizeof(v));if(!input)throw std::runtime_error("truncated");};
    std::array<I,4> head;read(head);auto [n,h,f,count]=head;
    if(n!=34000||h!=22529||f!=26626||count<0||count>1000000)throw std::runtime_error("source counts");
    auto sites=new P[n];auto points=new P[h];
    for(I i=0;i<n;i++)read(sites[i]);for(I i=0;i<h;i++)read(points[i]);
    for(I i=0;i<count;i++){
        P y,x;std::array<I,4> cod;read(y);read(x);read(cod);
        std::array<I,4> answer;answer.fill(std::numeric_limits<I>::max());
        for(I j=0;j<h;j++){answer[0]=std::min(answer[0],squared(y,sites[j]));answer[3]=std::min(answer[3],squared(x,points[j]));}
        for(I j=h;j<f;j++)answer[1]=std::min(answer[1],squared(y,sites[j]));
        for(I j=f;j<n;j++)if(std::find(cod.begin(),cod.end(),j)==cod.end())answer[2]=std::min(answer[2],squared(y,sites[j]));
        output.write(reinterpret_cast<const char*>(answer.data()),sizeof(answer));
    }
    delete[] points;delete[] sites;
}

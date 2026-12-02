// Compare only the assembled momentum-row division, holding the native F/J and charts fixed.
#include <cfloat>
#include <climits>
#define main native_full_tangent_main
#include "native_grassmann.cpp"
#undef main
static_assert(HELD_QUAD == 1 && __FLT128_MANT_DIG__ == 113 && sizeof(Real)*CHAR_BIT == 128,
              "raw momentum-row comparison requires IEEE binary128");
static_assert(DBL_MANT_DIG == 53 && LDBL_MANT_DIG == 64,
              "baseline words and extended diagnostics require their archived precisions");

int main(int argc,char** argv) {
    if(argc!=3) return 2;
    const int n=std::stoi(argv[1]);
    const std::string path=argv[2];
    std::array<double,m> far;
    Pivots pivot;
    read_items(far.data(),m);
    read_items(pivot.data(),m);
    Frame tail{};
    for(int i=0;i<m;++i){tail[i*m+i]=1;tail[(m+i)*m+i]=far[i];}
    Square change;
    Frame assembled=coordinates(tail,pivot,change), elevated=assembled;
    for(int i=n-1;i>=0;--i) {
        double denominator;
        Transfer raw;
        read_items(&denominator,1);
        read_items(raw.data(),k*k);
        read_items(pivot.data(),m);
        Frame new_image{};
        for(int a=0;a<k;++a) for(int l=0;l<k;++l) {
            const Real value=Real(raw[a*k+l])/(a<m?Real(1):Real(denominator));
            for(int col=0;col<m;++col) new_image[a*m+col]+=value*elevated[l*m+col];
            if(a>=m) raw[a*k+l]/=denominator;
        }
        assembled=coordinates(stage_image(raw,assembled),pivot,change);
        elevated=coordinates(new_image,pivot,change);
    }
    std::ofstream baseline(path+"/graph-assembled-decimal.txt"),extended(path+"/graph-raw-decimal.txt");
    for(int i=m*m;i<k*m;++i){
        baseline<<format(assembled[i])<<'\n';
        extended<<format(elevated[i])<<'\n';
    }
    return baseline&&extended?0:3;
}

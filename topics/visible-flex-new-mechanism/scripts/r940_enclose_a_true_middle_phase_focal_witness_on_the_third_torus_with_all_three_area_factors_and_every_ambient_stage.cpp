// True signed-normal parallel, both middle-phase area scales and all compact maps.
J middle_position(const J& x) {
    J y=parallel(raw_shape(x)), z=y;
    for(const auto& g:newer) linearGaussian(y,z,g);
    for(auto& w:z) w=mul(scale1,w);
    vector<Term> corrections;
    for(const auto& a:last) corrections.push_back({a.c,a.e,a.n,a.v,inv(sq(I(.55))),2});
    z=corrected(z,corrections);
    for(auto& w:z) w=mul(scale2,w);
    for(const auto& group:groups) z=corrected(z,group);
    return z;
}
constexpr int grid_unit=1024;
struct Sample{int upper,patch,iu,iv;};
Sample best_sample{8*focal_scale+1,0,0,0};
long long count_middle=0;
array<I,6> best_form{};
void test_middle(int ix,int iy){
    int nx=96*grid_unit,ny=32*grid_unit;
    ix=(ix%nx+nx)%nx;iy=(iy%ny+ny)%ny;
    int patch=(ix/grid_unit)*32+(iy/grid_unit),iu=ix%grid_unit,iv=iy%grid_unit;
    J z=middle_position(point(patches.at(patch),I(ldexp(double(iu),-10)),I(ldexp(double(iv),-10))));
    V c=cross(z[1],z[2]);I area0=rt(norm2(c));
    if(lo(area0)<=0)throw 61;
    V n=mul(inv(area0),c);
    array<I,6> forms{norm2(z[1]),norm2(z[2]),dot(z[1],z[2]),dot(n,z[3]),dot(n,z[5]),dot(n,z[4])};
    int bound=focal_bound(forms[0],forms[1],forms[2],forms[3],forms[4],forms[5],false);
    count_middle++;
    if(bound<best_sample.upper){best_sample={bound,patch,iu,iv};best_form=forms;}
}
int main(int argc,char**argv){
    if(argc<2)return 2;
    read_parameters();nets();
    if(string(argv[1])=="initial"){normalization(0);return 0;}
    if(argc!=3||string(argv[1])!="middle")return 3;
    int target=stoi(argv[2]);if(target<=0||target>=2*focal_scale)return 4;
    ifstream gs("new-groups.txt");for(auto& group:groups)readgroup(gs,group);if(!gs)return 5;
    normalization(1);
    for(int i=0;i<96*4;i++) for(int j=0;j<32*4;j++)
        test_middle(i*(grid_unit/4)+grid_unit/8,j*(grid_unit/4)+grid_unit/8);
    for(int step=grid_unit/8;step>=1;step/=2){
        Sample old=best_sample;
        int x=(old.patch/32)*grid_unit+old.iu,y=(old.patch%32)*grid_unit+old.iv;
        for(int a=-2;a<=2;a++)for(int b=-2;b<=2;b++)test_middle(x+a*step,y+b*step);
    }
    if(best_sample.upper>8*focal_scale)return 6;
    ofstream out("one-middle-physical-focal-station.txt");
    out<<count_middle<<" "<<grid_unit<<" "<<best_sample.upper<<" "<<best_sample.patch<<" "<<best_sample.iu<<" "<<best_sample.iv<<"\n";
    for(auto x:best_form)write_interval(out,x);
    return out?0:7;
}

// This continuation extends the six-jet interval transport and Bernstein net
// primitives already checked on the same physical rational parameter surface.
// The original integrals have been enclosed independently. Only the physical
// area increment and the signed parallel-area slope enter this calculation.
struct CompactSite{V c,n;I value,quad,iv,iq;};
vector<CompactSite> sites;M local_matrix;vector<G> local_gauss;
const I offset=I(17)/I(625);
I positive(I x){return box(max(0.,lo(x)),max(0.,hi(x)));}
J compact_delta(const J& w){
 J z{};
 for(const auto& b:sites){
  V d=sub(w[0],b.c);I s=norm2(d);V y=sub(d,mul(dot(d,b.n),b.n));
  I yy=norm2(y)*I(.5);I a[3],v[3],angle[3];
  for(int i=1;i<=2;i++){a[i]=dot(d,w[i]);v[i]=dot(y,w[i]);angle[i]=dot(b.n,w[i]);}
  for(int mode=0;mode<2;mode++){
   I coeff=mode?b.quad:b.value;if(coeff.m==0 && coeff.r==0)continue;
   I iv=mode?b.iq:b.iv;I q=I(1)-iv*s;if(hi(q)<=0)continue;
   q=positive(q);I q2=q*q,q3=q2*q,q4=q2*q2,q5=q4*q;
   I df[3];for(int i=1;i<=2;i++)df[i]=I(-10)*iv*q4*a[i];
   z[0]=add(z[0],mul(coeff*q5*(mode?yy:I(1)),b.n));
   for(int i=1;i<=2;i++)z[i]=add(z[i],mul(coeff*(mode?yy*df[i]+q5*v[i]:df[i]),b.n));
   for(int k=0;k<3;k++){
    int i=aa[k],j=bb[k];I tm=dot(w[i],w[j]),r=dot(d,w[3+k]);
    I d2=I(80)*iv*iv*q3*a[i]*a[j]-I(10)*iv*q4*(tm+r);
    if(mode)d2=yy*d2+df[i]*v[j]+df[j]*v[i]+q5*(tm-angle[i]*angle[j]+dot(y,w[3+k]));
    z[3+k]=add(z[3+k],mul(coeff*d2,b.n));
   }
  }
 }return z;
}
pair<I,I> increment(const Cell &c){
 J a=transport(hull(c)),w;
 for(int k=0;k<6;k++)w[k]=mat(local_matrix,a[k]);
 for(auto&b:local_gauss)linearGaussian(a,w,b);
 J v=compact_delta(w),y;for(int k=0;k<6;k++)y[k]=add(w[k],v[k]);
 V old=cross(w[1],w[2]);
 V dc=add(add(cross(v[1],w[2]),cross(w[1],v[2])),cross(v[1],v[2]));
 V n=add(old,dc);I det=norm2(n),J0=rt(norm2(old)),J1=rt(det);
 if(lo(det)<=0||lo(J0)<=0)throw 1;
 I dj=dot(dc,add(old,n))/(J0+J1);
 I e=norm2(y[1]),f=dot(y[1],y[2]),g=norm2(y[2]);
 I trace=(g*dot(y[3],n)-I(2)*f*dot(y[4],n)+e*dot(y[5],n))/det;
 // The genuine outward normal on this orientation is -n/|n|.
 return {dj+offset*trace,J0};
}
I total;uint64_t visits=0,leaves=0,undone=0;int deepest=0;
void accumulate_cell(const Cell&c,int depth,double area){
 visits++;deepest=max(deepest,depth);
 try{auto w=increment(c);
     if(w.first.r<.004*lo(w.second)||depth>=24){
        total=total+I(area)*w.first;leaves++;
        if(depth>=24&&w.first.r>=.004*lo(w.second))undone++;
        return;
     }
 }catch(int){if(depth>=24)throw;}
 Cell l,h;for(int k=0;k<6;k++){auto q=divide(c.nets[k],depth%2);l.nets[k]=q.first;h.nets[k]=q.second;}
 accumulate_cell(l,depth+1,area*.5);accumulate_cell(h,depth+1,area*.5);
}
void nonzero_gaussians(vector<G> &a,int count,istream&f){
 for(int i=0;i<count;i++){G q;q.c=readV(f);q.b=readV(f);q.B=readM(f);q.inv=readI(f);
   double magnitude=0;for(auto y:q.b)magnitude+=abs(y.m)+y.r;for(auto row:q.B)for(auto y:row)magnitude+=abs(y.m)+y.r;
   // An exactly zero stored dyadic interval is read as the exact number zero.
   if(magnitude!=0)a.push_back(q);}
}
int main(int argc,char**argv){
 if(argc!=4)return 1;int t=atoi(argv[1]),part=atoi(argv[2]),count=atoi(argv[3]);tab[0]=1;
 I decay=expnear(-I(1)/I(16));for(int k=1;k<=1024;k++)tab[k]=tab[k-1]*decay;
 ifstream f("true-world-intervals.txt");A[0]=readM(f);A[1]=readM(f);scaleSize=readI(f);
 for(int i=0;i<2;i++){int m;f>>m;nonzero_gaussians(ga[i],m,f);}
 int m;f>>m;for(int i=0;i<m;i++){Q q;q.c=readV(f);q.n=readV(f);q.inv=readI(f);q.k=readI(f);if(q.k.m!=0||q.k.r!=0)quad.push_back(q);}if(!f)return 2;
 ifstream b("real-local-field.txt");local_matrix=readM(b);b>>m;nonzero_gaussians(local_gauss,m,b);if(!b)return 3;
 ifstream h("compact-repair-sites.txt");h>>m;for(int i=0;i<m;i++){
  CompactSite q;q.c=readV(h);q.n=readV(h);q.value=readI(h);q.quad=readI(h);q.iv=readI(h);q.iq=readI(h);sites.push_back(q);}if(!h)return 4;
 ifstream file("world-and-trial-patches.bin",ios::binary);
 for(int i=0;i<count;i++){
  Cell c;for(int x=0;x<6;x++)for(int y=0;y<6;y++)for(int k=0;k<4;k++){int64_t a;file.read((char*)&a,8);if(llabs(a)>=(1LL<<52))return 5;if(k<3)c.nets[0].a[x][y][k]=I(ldexp((double)a,-40),ldexp(1.,-40));}
  if(!file)return 6;
  c.nets[1]=dnet(c.nets[0],0);c.nets[2]=dnet(c.nets[0],1);c.nets[3]=dnet(c.nets[1],0);
  c.nets[4]=dnet(c.nets[1],1);c.nets[5]=dnet(c.nets[2],1);
  accumulate_cell(c,0,1.);if((i+1)%128==0)cout<<"PARALLEL AREA INCREMENT "<<t<<" "<<part<<" "<<i+1<<" "<<leaves<<" "<<hi(total)-lo(total)<<endl;
 }
 const long long low=(long long)floor(lo(total)*1.e9-1),high=(long long)ceil(hi(total)*1.e9+1);
 string text="{\"lower_e9\":"+to_string(low)+",\"upper_e9\":"+to_string(high)+",\"t\":"+to_string(t)+",\"part\":"+to_string(part)+",\"leaves\":"+to_string(leaves)+",\"wide_valid_leaves\":"+to_string(undone)+",\"deepest\":"+to_string(deepest)+"}";
 ofstream out("signed-parallel-area-increment-"+to_string(t)+"-"+to_string(part)+".json");out<<text;cout<<"RESULT "<<text<<endl;
}
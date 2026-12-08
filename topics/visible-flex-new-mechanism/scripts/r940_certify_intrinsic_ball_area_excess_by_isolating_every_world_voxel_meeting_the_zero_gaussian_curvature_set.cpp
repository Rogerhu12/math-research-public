// Enclose the sign interface in fixed world voxels, then integrate curvature
// only on the material fragments whose world image can approach the interface.
#include <unordered_set>
int mode=0;
long long nz=0,nclear=0,nweight=0,nterminal=0; I lost, area_upper;
unordered_set<long long> zeros,collar;
const double gridfactor=32.;
long long key(int i,int j,int k){
 if(abs(i)>50000||abs(j)>50000||abs(k)>50000)throw 24;
 return ((long long)(i+50000)*100001+(j+50000))*100001+k+50000;
}
array<int,3> unpack(long long v){
 int k=v%100001-50000;v/=100001;int j=v%100001-50000;int i=v/100001-50000;return {i,j,k};
}
J actual(const Cell&c){
 J a=transport(hull(c)),w;for(int k=0;k<6;k++)w[k]=mat(local_matrix,a[k]);
 for(auto&g:local_gauss)linearGaussian(a,w,g);J d=compact_delta(w);for(int k=0;k<6;k++)w[k]=add(w[k],d[k]);return w;
}
void branch(const Cell&c,int depth,double size);
void visit(const Cell&c,int depth,double size){
 try{
  J w=actual(c);V N=cross(w[1],w[2]);I D=norm2(N);if(lo(D)<=0)throw 1;
  I J0=rt(D);V n=mul(-inv(J0),N);I a=dot(w[3],N),b=dot(w[4],N),e=dot(w[5],N);
  I num=a*e-sq(b);
  if(mode==2){
   J y=parallel(w),z=y;for(const auto&g:extra[1])linearGaussian(y,z,g);
   V c1=cross(z[1],z[2]);I d=norm2(c1);if(lo(d)<=0)throw 2;
   I k=(dot(z[3],c1)*dot(z[5],c1)-sq(dot(z[4],c1)))/sq(d);
   if(lo(k)>-8.5){nterminal++;return;}
  }else{
   if(mode==0&&(lo(num)>0||hi(num)<0)){nclear++;return;}
   V pos=add(w[0],mul(offset,n));array<int,3>l,h;int count=1;
   for(int j=0;j<3;j++){l[j]=(int)floor(lo(pos[j])*gridfactor);h[j]=(int)floor(hi(pos[j])*gridfactor);if(h[j]-l[j]>400)throw 3;count*=h[j]-l[j]+1;}
   if(mode==0){
    if(count<=12){
      for(int i=l[0];i<=h[0];i++)for(int j=l[1];j<=h[1];j++)for(int k=l[2];k<=h[2];k++)zeros.insert(key(i,j,k));
      nz++;return;}
   }else{
    bool possible=true;
    if(count<=200){
      possible=false;
      for(int i=l[0];i<=h[0]&&!possible;i++)for(int j=l[1];j<=h[1]&&!possible;j++)for(int k=l[2];k<=h[2];k++)if(collar.count(key(i,j,k))){possible=true;break;}
    }
    if(!possible){nclear++;return;}
    I m=num/(D*J0);
    if(count<=12&&(m.r<=.0008||depth>=19)){
      I v=box(0.,max(abs(lo(m)),abs(hi(m))));lost=lost+I(size)*v;nweight++;return;}
   }
  }
 }catch(int){if(depth>=27)throw;}
 if(depth>=27)throw 8;
 branch(c,depth,size);
}
void branch(const Cell&c,int depth,double size){
 Cell a,b;for(int k=0;k<6;k++){auto q=divide(c.nets[k],depth%2);a.nets[k]=q.first;b.nets[k]=q.second;}
 visit(a,depth+1,size*.5);visit(b,depth+1,size*.5);
}
void widen(){
 vector<array<int,3>> offsets;
 // 1/8 world radius. Regions containing points of world distance <= 1/8
 // have integer voxel separations satisfying this exact squared inequality.
 for(int i=-5;i<=5;i++)for(int j=-5;j<=5;j++)for(int k=-5;k<=5;k++){
  int x=max(abs(i)-1,0),y=max(abs(j)-1,0),z=max(abs(k)-1,0);
  if(x*x+y*y+z*z<=16)offsets.push_back({i,j,k});
 }
 for(auto v:zeros){auto p=unpack(v);for(auto o:offsets)collar.insert(key(p[0]+o[0],p[1]+o[1],p[2]+o[2]));}
}

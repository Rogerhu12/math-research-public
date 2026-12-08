// Integrate the ordered sign masses on every material neighborhood. Reuses the
// proven raw physical interval transport and the exact compact positive fifth
// field. All binary Gaussian controls are enclosed before this executable runs.
vector<G> extra[2];
I totals[3];long long nvis=0,nleaf=0,nwide=0;int deepest=0;

I mass(const J&y){
 V C=cross(y[1],y[2]);I D=norm2(C),area=rt(D);
 if(lo(D)<=0||lo(area)<=0)throw 1;
 I a=dot(C,y[3]),b=dot(C,y[4]),c=dot(C,y[5]);
 return positive(-(a*c-sq(b))/(D*area));
}
J parallel(const J&y){
 V C=cross(y[1],y[2]);I det=norm2(C),jac=rt(det);
 if(lo(det)<=0||lo(jac)<=0)throw 1;
 V n=mul(-inv(jac),C);I a=norm2(y[1]),b=dot(y[1],y[2]),c=norm2(y[2]);
 I B[2][2]={{dot(n,y[3]),dot(n,y[4])},{dot(n,y[4]),dot(n,y[5])}};
 I M[2][2];J w;w[0]=add(y[0],mul(offset,n));
 for(int i=0;i<2;i++){
  M[i][0]=(B[i][0]*c-B[i][1]*b)/det;
  M[i][1]=(B[i][1]*a-B[i][0]*b)/det;
  w[1+i]=sub(y[1+i],mul(offset,add(mul(M[i][0],y[1]),mul(M[i][1],y[2]))));
 }
 for(int k=0;k<3;k++){int i=aa[k]-1,j=bb[k]-1;
  I bd=B[i][j]-offset*(M[i][0]*B[0][j]+M[i][1]*B[1][j]);w[3+k]=mul(bd,n);
 }
 return w;
}
array<I,3> value(const Cell &c){
 J a=transport(hull(c)),w;for(int k=0;k<6;k++)w[k]=mat(local_matrix,a[k]);
 for(const auto&g:local_gauss)linearGaussian(a,w,g);
 J q=compact_delta(w);for(int k=0;k<6;k++)w[k]=add(w[k],q[k]);
 array<I,3> result;result[0]=mass(w);
 if(extra[0].empty()&&extra[1].empty()){result[1]=result[2]=result[0];return result;}
 J y=parallel(w);
 for(int j=0;j<2;j++){if(extra[j].empty()){result[j+1]=result[0];continue;}
  J z=y;for(const auto&g:extra[j])linearGaussian(y,z,g);result[j+1]=mass(z);}
 return result;
}
void integrate(const Cell&c,int depth,double area){
 nvis++;deepest=max(deepest,depth);
 try{auto v=value(c);double worst=0;for(const I&x:v)worst=max(worst,x.r);
  if(worst<.00054||depth>=22){for(int j=0;j<3;j++)totals[j]=totals[j]+I(area)*v[j];
   nleaf++;if(worst>=.00054)nwide++;return;}}
 catch(int){if(depth>=22)throw;}
 Cell a,b;for(int k=0;k<6;k++){auto q=divide(c.nets[k],depth%2);a.nets[k]=q.first;b.nets[k]=q.second;}
 integrate(a,depth+1,area*.5);integrate(b,depth+1,area*.5);
}

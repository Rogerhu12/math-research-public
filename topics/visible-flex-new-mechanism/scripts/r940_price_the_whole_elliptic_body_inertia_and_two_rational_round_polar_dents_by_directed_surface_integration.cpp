// The position and its first jets have the identical outward enclosure used by the full tube proof.
#define main original_elliptic_enclosure_main
#include "r940_enclose_the_entire_nonconvex_elliptic_annulus_on_actual_spline_and_angle_cells.cpp"
#undef main

I integrand(int k,double l,double h,double bl,double bh){
 singular=false;const RC&r=radial(k,l,h);const AC&t=angular(bl,bh);D ang=t.phi+r.blend*(t.u-t.phi);
 auto ss=sc(ang);D sn=ss.first,cs=ss.second;D vs=sr(D(sq(bz))+(D(sq(ax)-sq(bz))*sn)*sn);
 D X=(r.original_elliptic_enclosure_main[0]+r.turn*(D(bz)/vs-1))*cs;
 D Z=(r.original_elliptic_enclosure_main[1]+r.turn*(D(ax)/vs-1))*sn;
 D Y=r.original_elliptic_enclosure_main[2]+(r.original_elliptic_enclosure_main[3]-r.original_elliptic_enclosure_main[2])*sn*sn;
 D fourth=sc(4*ang).second;auto third=sc(3*ang);D q=2*r.s-1;
 X=X+r.envelope*(D(add[0])+D(add[1])*q)*third.second;
 Z=Z+r.envelope*(D(add[2])+D(add[3])*q)*third.first;
 Y=Y+r.envelope*(D(add[4])+D(add[5])*q)*fourth;
 array<D,3>w={X,Y,Z};auto u=t.u;D s=r.s;
 for(int m=0;m<4;m++){
 auto odd=sc((2*m+1)*u);D even=sc(2*m*u).second;
 w[0]=w[0]+r.co[m]*odd.second;w[1]=w[1]+r.co[4+m]*even;w[2]=w[2]+r.co[8+m]*odd.first;
 }
 // All quadrants satisfy these bounds, even if the original numerical Fourier data have tiny asymmetric roundoff.
 for(int axis=0;axis<3;axis++){
  D rr=0;
  for(int n=0;n<3;n++){D e(sym(endb[n][0][axis]));e.a[2]=sym(endb[n][1][axis])*t.u.a[2];
   e.a[5]=sym(endb[n][2][axis])*sq(t.u.a[2])+sym(endb[n][1][axis])*t.u.a[5];
   // endb contains the unscaled longitudinal endpoint jets.
   I speed=base[2].center(1,0);D weight=n==0?D(1):n==1?s*D(speed):.5*s*s*D(sq(speed));
   rr=rr+e*weight;
  }
  if(axis==1)rr=rr-D(wide(.08));w[axis]=w[axis]+r.chi*rr;
 }

 if(singular)throw runtime_error("invalid cell in moment integral");
 I vertical=w[2].a[1]*w[0].a[2]-w[0].a[1]*w[2].a[2];
 return w[1].a[0]*(sq(w[0].a[0])-sq(w[2].a[0]))*vertical;
}
int main(int argc,char**argv){
 if(argc!=2)throw runtime_error("expected original certified field.txt");
 ifstream f(argv[1]);vector<I>v(11);for(auto &p:base){for(I &a:v)a=readi(f);p=Poly(v);}
for(I&a:add)a=readi(f);for(I&a:A)a=readi(f);for(auto &a:endb)for(auto&b:a)for(double&z:b)f>>z;
int n;f>>n;spans.resize(n);for(auto&s:spans){f>>s.lo>>s.hi;for(auto&p:s.spl){vector<I>b(4);for(I&i:b)i=readi(f);p=Poly(b);}}
if(!f)throw runtime_error("input shape");
 init_angle();
 I H=base[2].center(0,1);
 I amplitude=I(1)/262144, disk=I(1)/32, offset=I(1)/8;
 I slope=6*amplitude/disk, hess=30*amplitude/sq(disk), r=wide(.95);
 I ah(0,max(A[0].h,A[2].h));
 I support=(A[1]*(H-amplitude)-ah*(offset+disk)*slope)/root(1+sq(slope))-r*(A[1]+ah*sq(slope));
 I curvature=r*hess;
 if(support.l<=0||curvature.h>=1)throw runtime_error("actual dent direct focal/support test");
 cout<<setprecision(17)<<"EXPLICIT_TWO_DENT_TUBE "<<H.l<<" "<<H.h<<" "<<support.l<<" "<<curvature.h<<endl;
 // Eight copies account for the four angular charts and for the exact lower vertical reflection.
 // The asymmetric Fourier endpoint correction is covered with either sign by each evaluated upper chart.
 for(int mesh:{24,48,96,192,384}) {
   I integral(0); long long cells=0;
   for(int k=0;k<n;k++){
     vector<double> cut={spans[k].lo,spans[k].hi};
     for(double q:{.04,.39,.63,.94})if(q>spans[k].lo&&q<spans[k].hi)cut.push_back(q);
     sort(cut.begin(),cut.end());
     for(size_t j=1;j<cut.size();j++){
       int sub=max(1,int(ceil(mesh*(cut[j]-cut[j-1]))));
       for(int h=0;h<sub;h++){
         double l=h==0?cut[j-1]:cut[j-1]+(cut[j]-cut[j-1])*h/sub;
         double e=h+1==sub?cut[j]:cut[j-1]+(cut[j]-cut[j-1])*(h+1)/sub;
         for(int b=0;b<mesh;b++){
           double left=double(b)/mesh,right=double(b+1)/mesh;
           integral=integral+integrand(k,l,e,left,right)*(I(e)-I(l))*(I(right)-I(left));
           cells++;
         }
       }
     }
   }
   I total=8*integral+sym(.051);
   I volume=PI*sq(disk)*amplitude/2;
   I difference=8*total*sq(offset)*volume;
   cout<<"EXPLICIT_WHOLE_BODY_QUARTIC_MOMENT "<<mesh<<" "<<cells<<" "<<total.l<<" "<<total.h<<" "<<difference.l<<" "<<difference.h<<endl;
   if(difference.l>0||difference.h<0)return 0;
 }
 throw runtime_error("no separated quartic invariant, preserve all tested bounds");
}

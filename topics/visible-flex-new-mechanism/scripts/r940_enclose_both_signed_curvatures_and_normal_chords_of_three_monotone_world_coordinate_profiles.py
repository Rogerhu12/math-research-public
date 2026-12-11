"""Continuous covariant focal and remote chord tests for three independent monotone world coordinates."""
import covariant_focal_and_normal_chords_after_a_positive_world_affinity as affine
DATA=r'''using Mat3=array<V,3>;
Mat3 Dshape,Cshape;I signedshift,radial;
struct Profile {
    array<I,17> co; array<I,321> offsets; I low,high,gmax,hmax,err2;
    I c(int j)const{return j>=-8&&j<=8?co[j+8]:I(0);}
    void local(double m,I& f,I& df)const{
        if(m<=-2.5||m>=2.5){f=I(0);df=I(0);return;}
        int k=int(floor(4*m));I z=I(4)*I(m)-k,one=I(1)-z,z2=z*z,z3=z2*z;
        array<I,4> w={one*one*one,4-6*z2+3*z3,1+3*z+3*z2-3*z3,z3};
        array<I,4> dw={-3*one*one,-12*z+9*z2,3+6*z-9*z2,3*z2};
        f=df=I(0);
        for(int j=0;j<4;j++){I cj=c(k+j-1);f=f+cj*w[j]/I(6);df=df+4*cj*dw[j]/I(6);}
    }
    I increment(double a,double b)const{
        if(a==b)return I(0);
        I h=I(b)-I(a),mid=(I(a)+I(b))/I(2);double m=.5*a+.5*b;I f,g;local(m,f,g);
        I dr=gmax*I(mag(mid-I(m)));f=f+I(-dr.h,dr.h);
        I v=f/(root(I(1)+f)+1),e=err2*h*h*h/24;
        return h*v+I(-e.h,e.h);
    }
    void prepare(){
        low=high=gmax=hmax=I(0);
        for(int j=-10;j<=10;j++){
            I v=c(j);low=I(min(low.l,v.l));high=I(max(high.h,v.h));
            gmax=I(max(gmax.h,mag(4*(v-c(j-1)))));
            hmax=I(max(hmax.h,mag(16*(v-2*c(j-1)+c(j-2)))));
        }
        if((I(1)+low).l<=0)throw runtime_error("profile slope not positive");
        I s=root(I(1)+low);
        err2=hmax/(2*s)+gmax*gmax/(4*s*s*s);
        offsets[160]=I(0);
        for(int k=160;k<320;k++)offsets[k+1]=offsets[k]+increment((k-160)/64.,(k-159)/64.);
        for(int k=159;k>=0;k--)offsets[k]=offsets[k+1]-increment((k-160)/64.,(k-159)/64.);
    }
    I value_at(double x)const{
        if(x<=-2.5)return I(x)+offsets[0];if(x>=2.5)return I(x)+offsets[320];
        int k=int(floor(x*64));return I(x)+offsets[k+160]+increment(k/64.,x);
    }
    I value(I x)const{return I(value_at(x.l).l,value_at(x.h).h);}
    void squared_slope(I x,I& f,I& df)const{
        double m=.5*x.l+.5*x.h;I w,g;local(m,w,g);
        I rad=I(mag(x-I(m))),a=gmax*rad,b=hmax*rad;
        f=I(max(low.l,(w-a).l),min(high.h,(w+a).h));
        df=I(max(-gmax.h,(g-b).l),min(gmax.h,(g+b).h));
    }
};
array<Profile,3> profiles;
V mv(const Mat3&A,V x){return {dot3(A[0],x),dot3(A[1],x),dot3(A[2],x)};}
I metricdot(V a,V b){return dot3(a,b)+dot3(a,mv(Dshape,b));}
I normalshift(V a,V b){return signedshift*dot3(a,b)+dot3(a,mv(Cshape,b));}
bool setup_metric(V x,const array<V,5>&w){
    auto nr=cross3(w[0],w[1]);I ns=length_sq(nr);if(ns.l<=0)return false;
    auto n=scalev(I(1)/root(ns),nr);I xx=length_sq(x),pp=length_sq(par);
    I den=denominator(x);if(den.l<=0)return false;
    V y=scalev(I(1)/den,subv(x,scalev(xx,par))),v=subv(scalev(pp,x),par);
    Mat3 O;for(int i=0;i<3;i++)for(int j=0;j<3;j++)O[i][j]=I(i==j)-2*(par[i]*x[j]+y[i]*v[j]);
    auto on=mv(O,n);V f,df;I eta2=1;
    for(int i=0;i<3;i++){profiles[i].squared_slope(y[i],f[i],df[i]);eta2=eta2-sq(on[i])*f[i]/(I(1)+f[i]);}
    if(eta2.l<=0)return false;I inv=I(1)/root(eta2);signedshift=2*r*dot3(n,v)*inv;radial=r*den*inv;
    for(int i=0;i<3;i++)for(int j=0;j<3;j++){
        Dshape[i][j]=Cshape[i][j]=I(0);
        for(int k=0;k<3;k++){
            I t=O[k][i]*O[k][j];Dshape[i][j]=Dshape[i][j]+t*f[k];
            Cshape[i][j]=Cshape[i][j]+t*r*inv*on[k]*df[k]/(2*(I(1)+f[k]));
        }
    }
    return true;
}
'''

def source():
    s=affine.source(); edit=affine.old.edit
    a=s.index('using Mat3=array<V,3>;');b=s.index('bool positive(array<V,5> W){',a);s=s[:a]+DATA+'\n'+s[b:]
    for old,new in [('signedshift*length_sq(e)','normalshift(e,e)'),('signedshift*length_sq(f)','normalshift(f,f)'),
                    ('signedshift*dot3(e,f)','normalshift(e,f)'),('s*signedshift*dot3(a,b)','s*normalshift(a,b)')]:
        s=edit(s,old,new)
    s=edit(s,'if((I(1)+minD).l<=mag(signedshift))return false;',r'''
    double cmax=0;for(int i=0;i<3;i++){I line=0;for(int j=0;j<3;j++)line=line+I(mag(Cshape[i][j]));cmax=max(cmax,line.h);}
    if((I(1)+minD).l<=(I(mag(signedshift))+I(cmax)).h)return false;''')
    s=edit(s,'q.u=mv(lm,push(q.u));q.v=mv(lm,push(q.v));q.x=mv(lm,q.x);return q;',r'''
    V U=push(q.u),Vv=push(q.v);
    for(int j=0;j<3;j++){
        I f,g;profiles[j].squared_slope(q.x[j],f,g);I slope=root(I(1)+f);
        q.u[j]=slope*U[j];q.v[j]=slope*Vv[j];q.x[j]=profiles[j].value(q.x[j]);
    }return q;''')
    a=s.index('double lo,hi;\n        for(Mat3* mat:');b=s.index('double pathrad,lip;',a)
    s=s[:a]+r'''double lo,hi;for(auto&pr:profiles){
        for(auto&v:pr.co){if(!(choose>>lo>>hi)||lo>hi||!isfinite(lo)||!isfinite(hi))throw runtime_error("profile coefficient");v=I(lo,hi);}
        pr.prepare();}
        '''+s[b:]
    return s

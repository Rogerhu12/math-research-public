"""Covariant Bernstein focal and remote normal tests under a conformal map and a positive affine map."""
import cover_released_conformal as old

EXTRA=r'''
using Mat3=array<V,3>;
Mat3 lm,pd,ij,Dshape;I signedshift,radial;
V mv(const Mat3&A,V x){return {dot3(A[0],x),dot3(A[1],x),dot3(A[2],x)};}
I metricdot(V a,V b){return dot3(a,b)+dot3(a,mv(Dshape,b));}
bool setup_metric(V x,const array<V,5>&w){
    auto nr=cross3(w[0],w[1]);I ns=length_sq(nr);if(ns.l<=0)return false;
    auto n=scalev(I(1)/root(ns),nr);I xx=length_sq(x),pp=length_sq(par);
    I den=denominator(x);if(den.l<=0)return false;
    V y=scalev(I(1)/den,subv(x,scalev(xx,par))),v=subv(scalev(pp,x),par);
    Mat3 O;for(int i=0;i<3;i++)for(int j=0;j<3;j++)O[i][j]=I(i==j)-2*(par[i]*x[j]+y[i]*v[j]);
    auto on=mv(O,n);I rad=I(1)+dot3(on,mv(ij,on));if(rad.l<=0)return false;
    I invnorm=I(1)/root(rad);signedshift=2*r*dot3(n,v)*invnorm;radial=r*den*invnorm;
    for(int i=0;i<3;i++)for(int j=0;j<3;j++){
        Dshape[i][j]=0;
        for(int k=0;k<3;k++)for(int l=0;l<3;l++)Dshape[i][j]=Dshape[i][j]+O[k][i]*pd[k][l]*O[l][j];
    }
    return true;
}
'''
CHECK=r'''
    V pos=p.pos[0][0][0];
    for(const auto&patch:p.pos)for(const auto&row:patch)for(const auto&point:row)cover(pos,point);
    if(setup_metric(pos,w)){
        if(positive(w)){fastpass++;return;}
        if(affine_positive(p,w)){affpass++;return;}
    }
'''

def source():
    s=old.source();edit=old.edit
    s=edit(s,'bool positive(array<V,5> W){',EXTRA+'\nbool positive(array<V,5> W){')
    s=edit(s,'I g0=length_sq(e),g1=dot3(e,f),g2=length_sq(f);','I g0=metricdot(e,e),g1=metricdot(e,f),g2=metricdot(f,f);')
    s=edit(s,'I r=sign_r[s>0];\n        I a=g0+s*r*b[0],c=g2+s*r*b[2],b1=g1+s*r*b[1],det=a*c-sq(b1);',
      'I a=g0+s*(radial*b[0]+signedshift*length_sq(e)),c=g2+s*(radial*b[2]+signedshift*length_sq(f)),b1=g1+s*(radial*b[1]+signedshift*dot3(e,f)),det=a*c-sq(b1);')
    s=edit(s,'err[k]=rr_max*','err[k]=radial*')
    s=edit(s,'I gu0=dot3(u,u),gv0=dot3(v,v),guv=dot3(u,v);',r'''
    I minD=0;
    for(int i=0;i<3;i++){I lo=Dshape[i][i];for(int j=0;j<3;j++)if(i!=j)lo=lo-I(mag(Dshape[i][j]));
        if(i==0||lo.l<minD.l)minD=I(lo.l);}
    if((I(1)+minD).l<=mag(signedshift))return false;''')
    a='''I g0=2*dot3(u,z[0])-gu0,g2=2*dot3(v,z[1])-gv0;
        I g1=dot3(u,z[1])+dot3(v,z[0])-guv;
        for(int s:{-1,1}){I r=sign_r[s>0];'''
    s=edit(s,a,r'''for(int s:{-1,1}){
            auto weight=[&](V a,V b){return metricdot(a,b)+s*signedshift*dot3(a,b);};
            I r=radial;
            I g0=2*weight(u,z[0])-weight(u,u),g2=2*weight(v,z[1])-weight(v,v);
            I g1=weight(u,z[1])+weight(v,z[0])-weight(u,v);''')
    a=s.index('    V pos=p.pos[0][0][0];');b=s.index('    if(level>=16',a);s=s[:a]+CHECK+s[b:]
    s=edit(s,'q.u=push(q.u);q.v=push(q.v);return q;',
           'q.u=mv(lm,push(q.u));q.v=mv(lm,push(q.v));q.x=mv(lm,q.x);return q;')
    return edit(s,'path_limit=(PI*r*I(wmin)).l;',r'''double lo,hi;
        for(Mat3* mat:{&lm,&pd,&ij})for(auto&row:*mat)for(auto&x:row){
            if(!(choose>>lo>>hi)||lo>hi||!isfinite(lo)||!isfinite(hi))throw runtime_error("invalid matrix enclosure");
            x=I(lo,hi);}
        double pathrad,lip;
        if(!(choose>>pathrad>>lip)||!(pathrad>0&&pathrad<=r.l&&lip>0))throw runtime_error("invalid path bounds");
        path_limit=(PI*I(pathrad)*I(wmin)/I(lip)).l;''')

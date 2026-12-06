// Whole same-point R517 principal, potential and weak metric rows.
// Each time ball covers its complete meridional interval on the real material grid.
export function lockedControlRows(B,base,southern){
 const {v,p,a,X,M,C,W,K,k,w2}=base;
 const add=(x,y)=>B.add(x,y),sub=(x,y)=>B.subtract(x,y),mul=(x,y)=>B.multiply(x,y),scale=(x,k)=>B.scale(x,k),cn=x=>B.constant(x),err=x=>B.constant(0,x),chi=B.constant(.5,.500000000000001),
   invE=southern?err(4.915e-10):cn(0),em=southern?err(4.915e-10):cn(0),e=southern?err(8.703e-10):cn(0),h=southern?err(8.215e-9):cn(0),
   c=err(8.9593901e-11),one=cn(1),v1=add(v,c),S=sub(scale(v,2),W),P=mul(p,B.sqrtInverse(w2)),A=mul(a,B.sqrtInverse(w2)),
   wd=sub(scale(c,2),mul(invE,S)),W1=add(W,wd),fac0=B.sqrtInverse(W1),fac=mul(fac0,mul(fac0,fac0)),
   ei=add(one,invE),wave=add(one,em),area1=mul(w2,wave),k1=sub(k,mul(w2,h)),K1=mul(ei,sub(K,h)),
   X1=add(X,sub(mul(invE,add(one,X)),mul(ei,mul(e,P)))),
   C1=add(C,add(mul(invE,add(one,C)),mul(ei,mul(e,P)))),
   M1=add(M,sub(mul(invE,M),mul(ei,mul(e,A)))),Fb=err(1.88500001e-9),
   Dshift=add(add(mul(invE,add(add(one,add(X,C)),add(mul(K,W),Fb))),em),
    add(mul(ei,sub(mul(e,add(mul(sub(X,C),P),scale(mul(M,A),2))),mul(mul(e,e),S))),
     sub(mul(h,W1),mul(K,wd)))),
   F=mul(ei,add(Fb,Dshift)),Fc=mul(chi,scale(mul(F,B.inverse(scale(C1,-1))),-1)),inverseW=mul(fac0,fac0),area=mul(area1,fac),
   d=mul(C1,fac),s=scale(mul(M1,fac),-1),g=mul(sub(X1,Fc),fac),
   V=add(scale(mul(k1,fac),2),scale(mul(area,mul(F,inverseW)),3)),
   metricG=mul(area,add(scale(add(add(X1,C1),scale(mul(K1,v1),2)),-2),
     add(mul(F,sub(cn(-2),scale(mul(sub(scale(v1,2),W1),inverseW),3))),scale(mul(Fc,add(C1,one)),2)))),
   metricD=scale(mul(fac,add(sub(mul(p,C1),mul(a,M1)),mul(Fc,p))),-1);
 return [d,s,g,V,scale(fac0,-1),metricG,metricD];
}

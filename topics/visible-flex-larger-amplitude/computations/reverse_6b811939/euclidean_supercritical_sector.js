'use strict';
function point(x,q,t,scale=1){
  const a=1-t, b=1+t, c=a-2*x;
  if(!(x>0&&a>0&&b>0&&c>0&&scale>0))throw Error('outside regular Euclidean sector');
  const m=b/a, rt=Math.sqrt(m), r=2*x**1.5, rp=3*Math.sqrt(x), z=c**1.5/Math.sqrt(a);
  const zp=-3*Math.sqrt(c/a), zpp=3/Math.sqrt(a*c), y=q/rt;
  const cs=Math.cos(y), sn=Math.sin(y), toWorld=(p,v,h)=>[scale*(p*cs-v*sn),scale*(p*sn+v*cs),scale*h];
  const X=toWorld(rt*r,0,z), U=toWorld(rt*rp,0,zp), T=toWorld(0,r,0);
  const XX=toWorld(1.5*rt/Math.sqrt(x),0,zpp), XQ=toWorld(0,rp,0), QQ=toWorld(-r/rt,0,0);
  const v=3*x-1, w=.5*(a*a-6*a*x+12*x*x-4*x**3)*scale**2;
  const g11=9*(1-x)*scale**2,g22=r*r*scale**2, norm=Math.sqrt(g11)/scale;
  const N=[-zp*cs/norm,-zp*sn/norm,rt*rp/norm],dot=(l,r)=>l.reduce((s,a,i)=>s+a*r[i],0);
  const k1=dot(XX,N)/g11,k2=dot(QQ,N)/g22;
  return {X,U,T,XX,XQ,QQ,N,w,rad:dot(X,X)/2,K:-1/(12*(x*(1-x)*scale)**2),k1,k2,
    gram:Math.max(Math.abs(dot(U,U)-g11),Math.abs(dot(U,T)),Math.abs(dot(T,T)-g22)),
    support:dot(X,N), predictedSupport:scale*Math.sqrt(x*b*c/(1-x)),v};
}
function verify(nx=32,nq=64,nt=9){
  const out={nx,nq,nt,c:1/9,minSupport:Infinity,minGradSquareMinusC:Infinity,maxAbsC:0,gram:0,
    squaredRadius:0,chord:0,gauss:0,supportFormula:0};
  for(let i=0;i<=nx;i++)for(let j=0;j<=nq;j++){
    const x=.1+.08*i/nx,q=-.3+.6*j/nq,p0=point(x,q,-1/6),p1=point(x,q,1/6);
    for(let k=0;k<nt;k++){
      const tau=k/(nt-1),p=point(x,q,(tau-.5)/3);
      out.minSupport=Math.min(out.minSupport,p.support);
      out.minGradSquareMinusC=Math.min(out.minGradSquareMinusC,x/(9*(1-x)));
      out.maxAbsC=Math.max(out.maxAbsC,Math.abs(p.k1),Math.abs(p.k2));out.gram=Math.max(out.gram,p.gram);
      out.squaredRadius=Math.max(out.squaredRadius,Math.abs(p.w-p.rad));
      out.chord=Math.max(out.chord,Math.abs(p.rad-((1-tau)*p0.rad+tau*p1.rad-out.c*tau*(1-tau)/2)));
      out.gauss=Math.max(out.gauss,Math.abs(p.k1*p.k2-p.K));
      out.supportFormula=Math.max(out.supportFormula,Math.abs(p.support-p.predictedSupport));
    }
  }return out;
}
function balanced(nx=32,nq=64,nt=9){
  const out={nx,nq,nt,scale:3,tMid:-.23,c:1/9,minSupport:Infinity,minGradSquareMinusC:Infinity,maxAbsC:0,gram:0,chord:0,gauss:0};
  for(let i=0;i<=nx;i++)for(let j=0;j<=nq;j++){
    const x=.32+.025*i/nx,q=-.15+.3*j/nq,p0=point(x,q,-.23-1/18,3),p1=point(x,q,-.23+1/18,3);
    for(let k=0;k<nt;k++){
      const tau=k/(nt-1),p=point(x,q,-.23+(tau-.5)/9,3);
      out.minSupport=Math.min(out.minSupport,p.support);
      out.minGradSquareMinusC=Math.min(out.minGradSquareMinusC,x/(9*(1-x)));
      out.maxAbsC=Math.max(out.maxAbsC,Math.abs(p.k1),Math.abs(p.k2));out.gram=Math.max(out.gram,p.gram);
      out.chord=Math.max(out.chord,Math.abs(p.rad-((1-tau)*p0.rad+tau*p1.rad-out.c*tau*(1-tau)/2)));
      out.gauss=Math.max(out.gauss,Math.abs(p.k1*p.k2-p.K));
    }
  }return out;
}
function alternative(nx=32,nq=64,nt=9){
 const o={nx,nq,nt,mu:1,d:1/3,tMid:0,x:[1/3,3/8],q:[-.3,.3],c:1/9,gram:0,chord:0,gauss:0,support:Infinity,C:0};
 for(let i=0;i<=nx;i++)for(let j=0;j<=nq;j++){const x=1/3+(3/8-1/3)*i/nx,q=-.3+.6*j/nq,p0=point(x,q,-1/6),p1=point(x,q,1/6);for(let k=0;k<nt;k++){const t=k/(nt-1),z=point(x,q,(t-.5)/3);o.gram=Math.max(o.gram,z.gram);o.chord=Math.max(o.chord,Math.abs(z.rad-((1-t)*p0.rad+t*p1.rad-o.c*t*(1-t)/2)));o.gauss=Math.max(o.gauss,Math.abs(z.k1*z.k2-z.K));o.support=Math.min(o.support,z.support);o.C=Math.max(o.C,Math.abs(z.k1),Math.abs(z.k2));}}return o;
}
module.exports={point,verify,balanced,alternative};if(require.main===module)console.log(JSON.stringify([verify(),balanced(),alternative()]));
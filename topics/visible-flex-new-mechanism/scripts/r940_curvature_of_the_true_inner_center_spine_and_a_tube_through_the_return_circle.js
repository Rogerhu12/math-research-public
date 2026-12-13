'use strict';
// Transport the full material circle by the physical inner-center spine.
const source=require('./r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js');
function makeSpine(b,cfg){
 const {I,Q,one,zero,pi,add,sub,neg,mul,div,sq,scale,root,trig}=b.g;
 const plain=v=>[v,zero,zero],rat=x=>plain(Q(x,1000)),plus=(a,b)=>a.map((x,i)=>add(x,b[i])),minus=(a,b)=>a.map((x,i)=>sub(x,b[i])),sum=(...vs)=>vs.reduce(plus),
 prod=(a,b)=>[mul(a[0],b[0]),add(mul(a[1],b[0]),mul(a[0],b[1])),add(add(mul(a[2],b[0]),mul(a[0],b[2])),scale(mul(a[1],b[1]),2))],
 dot=(a,b)=>a.map((x,i)=>mul(x,b[i])).reduce(add),times=(...vs)=>vs.reduce(prod),sqr=v=>[sq(v[0]),scale(mul(v[0],v[1]),2),scale(add(mul(v[0],v[2]),sq(v[1])),2)],
 inv=a=>{const p=div(one,a[0]);return [p,neg(mul(sq(p),a[1])),mul(sq(p),sub(scale(mul(p,sq(a[1])),2),a[2]))]},
 sqrt=a=>{const p=root(a[0]),d=div(a[1],scale(p,2));return[p,d,div(sub(a[2],scale(sq(d),2)),scale(p,2))]},
 cross=(a,b)=>a.map((x,i)=>{const j=(i+1)%3,k=(i+2)%3;return sub(mul(a[j],b[k]),mul(a[k],b[j]))}),
 norm=a=>root(a.map(sq).reduce(add)),scl=(a,k)=>a.map(v=>mul(v,k)),
 rot=(v,r)=>[neg(mul(v[1],r)),mul(v[0],r),zero],
 axes=w=>{
    function sn(l,c=false){const t=scale(w,l),s=trig(t,c);return[s,scale(trig(t,!c),c?-l:l),scale(s,-l*l)]}
    const z=sn(.5),v=sn(.5,true),s=sn(1),c=sn(1,true),p=sn(2),d=sn(2,true),x=sn(3),y=sn(3,true),
    j=sum(rat(cfg.J),s,prod(rat(cfg.C),p),prod(rat(cfg.C3),x)),
    jp=sum(c,prod(rat(2*cfg.C),d),prod(rat(3*cfg.C3),y)),
    Z=times(rat(cfg.B),z,sum(plain(one),prod(rat(cfg.D),c),prod(rat(cfg.D2),d))),
    L=sum(prod(rat(cfg.L1),z),times(rat(cfg.L7),z,sqr(z),sqr(sqr(z))),times(rat(cfg.LC),v,s),prod(rat(cfg.LS),p));
    return {j,jp,K:plus(sqr(Z),sqr(jp)),L}
 },
 phase=h=>{
   let lo=Math.max(0,h[0],-h[1]),hi=Math.max(-h[0],h[1]),x=b.analytic.extrema(I(lo)),y=b.analytic.extrema(I(hi));
   return {h:plain(h),om:plain([x.omega[0],y.omega[1]]),peak:[y.peak[0],x.peak[1]]}
 };
 function jets(z,H){
  const {j,jp,K,L}=axes(z),{h,om,peak}=H,j2=sqr(j),g2=minus(j2,sqr(h)),g=sqrt(g2),A=sqrt(K),
      r=prod(g,inv(om)),rp=times(j,jp,inv(om),inv(g)),
      x=prod(j2,inv(g2)),f=prod(x,minus(K,sqr(rp)));
  if(f[0][0]<=0||trig(scale(sub(z,peak),.5),false)[1]>=0)throw Error("vertical");
  const zp=prod(rat(-1000),sqrt(f)),up=times(rat(-1000),h,zp,inv(j2)),P=add(L[1],up[0]),D=add(L[2],up[1]),u=mul(om[0],P),du=mul(om[0],D),
  X1=[rp[0],mul(r[0],u),add(zp[0],mul(h[0],P))],
  X2=[sub(rp[1],mul(r[0],sq(u))),add(scale(mul(rp[0],u),2),mul(r[0],du)),add(zp[1],mul(h[0],D))];
  const den=inv(prod(j,A)),Nv=[times(den,g,zp),times(den,h,rp),times(rat(-1000),den,g,rp)],
   [N,U,V]=[0,1,2].map(i=>Nv.map(d=>d[i])),
   N1=plus(U,rot(N,u)),N2=sum(V,rot(U,scale(u,2)),rot(N,du),rot(rot(N,u),u));
  return {X1,X2,N,N1,N2}
 }
 function shape(D,radius){
    const {X1,X2,N,N1,N2}=D,a=minus(X1,scl(N1,radius)),b=minus(X2,scl(N2,radius)),v=norm(a),T=scl(a,div(one,v)),J=cross(T,N);
    const z=dot(a,b),K=div(norm(cross(a,b)),mul(v,sq(v))),U=div(dot(N,b),sq(v)),V=div(dot(J,b),sq(v));
    return {v,K,U,V,T,J,N,cos:div(dot(T,X1),norm(X1)),twist:div(dot(N1,J),v)}
 }
 return {jets,shape,phase,axes,cross,dot,norm,plus,minus,scl}
}
function audit(){
 const cfg=source.input,b=source.certifyCurrentMetric(cfg,1024,128);
 if(!b.defined)throw Error("frequency certificate");
 const {jets,shape,phase}=makeSpine(b,cfg),{pi,Q,I,div,scale,add,neg}=b.g;
 const center=div(scale(pi,121),I(48)),R=Q(87,100);
 const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])];
 function row(n,m,wid){
  const table={};
  const push=z=>{for(let k of ['v','K','U','V','twist','cos'])table[k]=k in table?hull(table[k],z[k]):z[k]};
  const ranges=[[-245,0,Math.ceil(n/6)],[0,1557,n]];
  let count=0;
  for(const [left,right,size] of ranges){
   const h=i=>Q(left*(size-i)+right*i,size*1000);
   let A=phase(h(0));
   for(let i=0;i<size;i++){
    const B=phase(h(i+1)),ph={h:[hull(h(i),h(i+1)),I(0),I(0)],om:[hull(A.om[0],B.om[0]),I(0),I(0)],peak:hull(A.peak,B.peak)};
    for(let j=-m;j<m;j++){
     const dx=hull(Q(wid*j,m*100000),Q(wid*(j+1),m*100000)),w=add(center,dx);
     push(shape(jets(w,ph),R));count++;
    }
    A=B;
   }
  }
  return {n,m,wid,count,table}
 }
 const sample=[];
 for(const q of [Q(-245,1000),Q(1557,1000)]){
   let z=shape(jets(center,phase(q)),R);
   sample.push({v:z.v,U:z.U,V:z.V,k:z.K,twist:z.twist})
 }
 const wide=row(72,50,20000),narrow=row(480,4,140);
 const A=wide.table,B=narrow.table;
 if(!(A.v[0]>4.969&&A.v[1]<5.917&&A.K[1]<.298&&B.v[0]>5.557&&B.K[1]<.262
    &&B.U[0]>.21976&&B.U[1]<.2602&&B.V[0]>-.02138&&B.V[1]<-.01761
    &&B.twist[0]>-.101&&B.twist[1]<.101&&sample[0].U[0]>.259&&sample[1].U[1]<.22245))throw Error("real spine");
 return {wide,narrow,sample}
}
if(require.main===module)console.log(JSON.stringify(audit(),null,2));
module.exports={makeSpine,audit};

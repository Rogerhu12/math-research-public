"use strict";
// Node, no arguments. All coordinates in units of the required rolling scale.
const Belt=.12;
const C = 2.012, H = 2.12, A = 2.0142, n = 4096;
const pad = 1e-8, min = Object.create(null);
const norm = (x,y) => Math.sqrt(x*x + y*y);
function check(tag,x) {
  if (!(x > pad)) throw new Error(tag + " " + x);
  min[tag] = Math.min(x, min[tag] === undefined ? Infinity : min[tag]);
}
function cs(z) {
  let c = 1, s = 1;
  for (let j=12;j>0;--j) {
    c = 1 - z*z*c/((2*j)*(2*j-1));
    s = 1 - z*z*s/((2*j)*(2*j+1));
  }
  return [c,z*s];
}
function bracket(a,h,L) {
  function f(v) {
    const [c,s] = cs(v);
    return h + C*v + norm(a-A+C*(1-c),H-h-C*s) - L;
  }
  let l = 0, r = 1.4;
  for (let i=0;i<40;++i) {
    let m = (l+r)/2;
    if (f(m) > 0) r=m; else l=m;
  }
  l -= 1e-7; r += 1e-7;
  check("angle",l);
  check("angle",1.4-r);
  check("root",-f(l));
  check("root",f(r));
  return [l,r];
}
function arm(a,b,h,g,L) {
  const lo = bracket(b,g,L)[0], hi = bracket(a,h,L)[1];
  const [c,s] = cs(lo), [d,f] = cs(hi);
  let x = a + C*(1-c) - pad, X = b + C*(1-d) + pad;
  let z = h + C*s - pad, Z = g + C*f + pad;
  check("height",H-Z-.01);
  return {a,b,h,g,x,X,z,Z,lo,hi,L,k:(x-A)/(H-z)-pad};
}

const S=1.001,V=.75,N=.29,J=1.865,R=.22,uy=.545,P=5.52;
const nodes=[[0,-0.312,-0.267],[0.06,-0.308,-0.258],[0.1,-0.302,-0.245],[0.2,-0.258,-0.21],[0.4,-0.16,-0.11],[0.6,-0.06,-0.016],[0.7,-0.01,0.035],[0.8,0.045,0.09],[0.85,0.08,0.12],[0.9,0.117,0.155],[0.95,0.16,0.19],[1,0.212,0.241]];
function diagonal(t) {
 const a=2.04+3.004*t,b=3.8225-1.8065*t;
 const q=(a+b-P-(J-V)*(1+N-norm(1,N)))/(a-J);
 return q*(2-q)/(2*(1-q));
}
function window(t) {
 const i=nodes.findIndex((p,i)=>i&&p[0]>=t),u=nodes[i-1],v=nodes[i],z=(t-u[0])/(v[0]-u[0]);
 return [diagonal(t),u[1]+z*(v[1]-u[1]),u[2]+z*(v[2]-u[2])];
}
function envelope(t,T,side=0) {
  const x=arm(2.04+3.004*t,2.04+3.004*T,Math.max(Belt,.015+.62*t),Math.max(Belt,.015+.62*T),4.04);
  const y=arm(3.8225-1.8065*T,3.8225-1.8065*t,uy,uy,2.945);
  const w=[window(t),window(T),...nodes.filter(v=>v[0]>t&&v[0]<T).map(v=>window(v[0]))];
  const m=diagonal(t)-pad,M=diagonal(T)+pad;
  const d=Math.min(...w.map(v=>v[side||1]))-pad,D=Math.max(...w.map(v=>v[side||2]))+pad;
  const c=y.a-N*(J-V)+m*J-pad,B=y.b-N*(J-V)+M*J+pad;
  const u=y.a-N*(J-V)-M*(x.b-J)-pad,U=y.b-N*(J-V)-m*(x.a-J)+pad;
  const k=(C*(1-cs(x.lo)[0])+.005)/(U+.016)-pad;
  const K=(C*(1-cs(x.hi)[0])+.005)/(u+.016)+pad;
  return {x,y,m,M,d,D,u,U,c,B,k,K};
}
function protect(t,T,doWidths) {
  const {x,y,m,M,d,D,u,c,B,k,K}=envelope(t,T);
  check("positive plane",k-.04);
  check("plane coefficient",.46-K);
  check("waist tips",u-.010);
  check("rigid sector",x.x+.005-K*y.b-1.86);
  check("secondary support",2.8*(m-N)-R+d);
  check("rise pair",N*(J-V)+m*(x.a-J)-Math.max(0,D)*(H-Belt)**2);
  if (x.Z>=y.z) {
    const v=k*y.k;
    check("x rise versus y slope",
      x.a+k*A+v*(H-x.g)+C*(1-norm(1,v))-x.X-.005);
  }
  if (y.Z>=x.z) {
    const v=m*x.k;
    check("y rise versus x slope",m*A+v*(H-y.g)+y.a+C*(1-norm(1,v))-B-Math.max(0,D)*(H-Belt)**2);
  }
  check("rise versus second diagonal",(m-N)*(x.a-J)-Math.max(0,D-R)*4);
  check("Y simultaneous",1+N*m-Math.max(0,D)*R*4.004**2);
  check("Y opposing",1+N*m-4*R*(M-N)*J);
  const h=Math.max(0,D);
  check("sloped plane with any positive normal",norm(1,m)-4.004*h);
  for(let j=0;j<2;j++){
    const p=j?y:x;
    for(let i=0;i<32;i++) {
      const [r,s]=cs(p.hi*i/32),[R,S]=cs(p.hi*(i+1)/32);
      const z=p.h+C*s-Belt,Z=p.g+C*S-Belt;
      const a=j?1:m;
      const extra=(1-K*M)*C*(1-r)-.016*K;
      if(j)check("Y curved rise",a*R+2*.22*z*s-4.004*.22);
      const dc=Math.min(0,d);
      const activeNeg=extra+K*dc*Z*Z;
      check("negative diagonal",Math.max(j?-1:activeNeg,a*R+2*dc*Z*S));
      if(h>0)for(let l=0;l<4;l++){
        const lo=h*l/4,hi=h*(l+1)/4;
        const active=extra+k*lo*z*z;
        check("positive diagonal",Math.max(j?-1:active,a*R+2*lo*z*s-4.004*hi));
      }
    }
  }
  if(!doWidths)return;
  for (let j=0;j<2;j++) {
    let arm=j?y:x;
    const p=arm.L+1.001*1.5707963267948966;
    const rad=arm.X-A,vert=H-arm.Z;
    const sinMax=rad/norm(rad,vert)+pad,cosMin=vert/norm(rad,vert)-pad;
    function angle(r,z) {
      let a=0,b=1.58;
      for(let k=0;k<30;k++){
        const v=(a+b)/2,[c,s]=cs(v);
        if(s*z>c*r)b=v;else a=v;
      }
      a-=1e-6;b+=1e-6;
      const [u,v]=cs(a),[w,y]=cs(b);
      check("angle signs",u*r-v*z);check("angle signs",y*z-w*r);
      return [a,b];
    }
    const q0=arm.L+1.001*angle(arm.x-A,H-arm.z)[0]-pad;
    const q1=arm.L+1.001*angle(rad,vert)[1]+pad;
    if(!j) {
      check("slope start",.50-(p-q0));
      check("slope end",arm.L-arm.g-C*arm.hi+p-q1-1.45);
    }
    let minimum=Infinity;
    function test(label,U,L,W) {
      // W bounds the width over the padded interval [U,L].
      let r=Math.min(arm.X,A+Math.max(0,q1-U)*sinMax+pad);
      if(j&&U<1.5) {
        const d=Math.min(1.4,Math.max(0,(L-arm.h)/(C-1.001)));
        r=Math.min(r,arm.b+C*(1-cs(d)[0])+pad);
      }
      let z=Math.max(arm.Z,H-Math.max(0,q0-L)*cosMin+pad);
      if(j&&L<=arm.h+(C-1.001)*arm.lo-pad)z=arm.g+C*cs(Math.max(0,(L-arm.h)/(C-1.001)))[1]+pad;
      const loz=U>arm.g+C*arm.hi?Math.max(0,H-Math.max(0,q1-U)):0;
      const c0=c+Math.min(0,d)*Math.max(0,z-Belt)**2+Math.max(0,d)*Math.max(0,loz-Belt)**2;
      const diag=j?Math.max(c0-r,c-y.b+Math.min(0,Math.max(0,d)*(arm.z-Belt)**2-arm.X+y.b)+Math.min(0,d)*4)-M*W:c0-M*r-W;
      const plane=j?x.x+.005-W-K*r:Math.max(0,x.x-r)+.005-K*W;
      const next=j?(U>2.945?y.a+N*(V-W)+R*(arm.z-Belt)**2-r:
                     Math.min(N*(V-W),y.a+N*(V-W)+R*(arm.z-Belt)**2-arm.X)):
                    y.a+N*(V-r)+R*Math.max(0,loz-Belt)**2-W;
      minimum=Math.min(diag,plane,next,minimum);
    }
    const step=1/1024;
    for(let i=0;i<Math.ceil(p/step);i++) {
      let U=i*step,V=Math.min(p,(i+1)*step),d=p-V;
      let W=j?Math.max(U<.541?.74:U<.78?.58:U<.92?.37:.22,Math.min(1.184,1.234-1.93*d)):
              Math.max(.009,Math.min(1.575,1.780-.47*d,3.79-2.39*d,3.58-2.43*d));
      test("clearance",U-pad,V+pad,W+pad);
    }
    check(j?"y clearance":"x clearance",minimum);
  }
}
function initialRadius() {
  const {x,y,m,k,D,B}=envelope(0,0);
  check("initial inward cut",-D);
  let far=0;
  const q=32768;
  for(let i=0;i<q;i++) {
    const l=H*i/q,h=H*(i+1)/q;
    function maximum(p) {
      const rise=Math.max(0,h-p.h);
      const cap=rise<2?p.b+C-Math.sqrt((C-rise)*(C+rise)):p.X;
      return Math.min(p.X,cap,A+(H-l)*(p.X-A)/(H-p.Z))+pad;
    }
    const F=[[1,0,maximum(x)],[0,1,maximum(y)],[1,k,x.X+.005+pad],
       [m,1,B+D*Math.max(0,l-Belt)**2+pad],[N,1,y.b+N*V+R*Math.max(0,h-Belt)**2+pad],[-1,0,0],[0,-1,0]];
    for(let j=0;j<7;j++)for(let i=0;i<j;i++) {
      const [a,b,c]=F[i],[d,e,f]=F[j],v=a*e-b*d;
      if(v===0)continue;
      check("initial determinants",Math.abs(v)-.1);
      const r=(c*e-b*f)/v,s=(a*f-c*d)/v;
      if(F.some(([a,b,c])=>a*r+b*s>c+pad))continue;
      far=Math.max(far,norm(norm(r,s),h));
    }
  }
  check("initial ball",3.996-far);
}
function roll(widths=true) {
  initialRadius();
  for (let i=0;i<n;i++) {
    const f=i<.01*n?16:i<.08*n||i>.99*n?4:1;
    for(let j=0;j<f;j++)protect((i+j/f)/n,(i+(j+1)/f)/n,widths);
  }
  return {n,min};
}


function plane(t,T,box,{o,u,wide,sub,add,mul,I}){
 const s=t=>Math.max(0,Math.min(1,(t-.82)/.03)),f=wide(s(t),s(T));
 const b=add(wide(box.x.a,box.x.b),mul(I(.6),[box.u,box.U]));
 return {o:add(o,mul(f,sub(I(.6),o))),u:add(u,mul(f,sub(b,u)))};
}
function gate(n=8192) {
 const margins={};
 function take(tag,x) {
   if(!(x>1e-7))throw Error([tag,x].join(","));
   margins[tag]=Math.min(margins[tag]??100,x);
 }
 for(let j=0;j<n;j++){
  const t=j/n,T=(j+1)/n,{x,y,u,m,M,k,K,d}=envelope(t,T);
  const b=C*(1-cs(x.hi)[0]);
  if(T>=.82){
   take("nonnegative d",d);
   take("new plane",.60*(u-.010)-b);
   take("crest order",y.z-x.Z);
  }
  if(t<=.85){
   const alpha=Math.max(0,(.501-x.h)/(C-S));
   take("before bend",x.lo-alpha);
   const extra=C*(1-cs(alpha)[0]),height=x.g+C*cs(alpha)[1];
   take("diagonal extension",u-M*extra+Math.min(0,d)*height*height-.401);
   take("old plane extension",C*(1-cs(x.lo)[0])+.005-K*.401-extra);
   if(T>=.82)take("new plane extension",.6*(u-.401)-extra);
  }else take("vertical",x.h-.501);
 }
 return {n,margins};
}


function verify(){return {roll:roll(),switching:gate()}}
if(require.main===module)console.log(JSON.stringify(verify()));
module.exports={envelope,plane,verify};
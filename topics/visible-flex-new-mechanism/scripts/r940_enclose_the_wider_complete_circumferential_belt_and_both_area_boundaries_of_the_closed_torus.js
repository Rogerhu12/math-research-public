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

const nodes=[[0,-0.255,-0.22],[0.002,-0.285,-0.225],[0.006,-0.305,-0.24],[0.012,-0.31,-0.24],[0.025,-0.31,-0.24],[0.079,-0.263,-0.18],[0.18,-0.26,-0.18],[0.25,-0.245,-0.16],[0.4,-0.205,-0.125],[0.55,-0.145,-0.08],[0.7,-0.065,0.005],[0.8,-0.005,0.085],[0.82,0.01,0.1],[0.9,0.08,0.155],[0.95,0.14,0.19],[1,0.2,0.229]];
function window(t) {
  const i=nodes.findIndex((p,i)=>i&&p[0]>=t),u=nodes[i-1],v=nodes[i],z=(t-u[0])/(v[0]-u[0]);
  return [Math.min(.435+5*t,.83,1.22-.7*t),u[1]+z*(v[1]-u[1]),u[2]+z*(v[2]-u[2])];
}
function envelope(t,T,side=0) {
  const x=arm(2.04+3.004*t,2.04+3.004*T,Math.max(Belt,.015+.62*t),Math.max(Belt,.015+.62*T),4.04);
  const y=arm(3.83-1.802*T,3.83-1.802*t,.30+.37*t,.30+.37*T,2.875);
  const w=[window(t),window(T),...nodes.filter(v=>v[0]>t&&v[0]<T).map(v=>window(v[0]))];
  const m=Math.min(...w.map(v=>v[0]))-pad,M=Math.min(.435+5*T,.83,1.22-.7*t)+pad;
  const d=Math.min(...w.map(v=>v[side||1]))-pad,D=Math.max(...w.map(v=>v[side||2]))+pad;
  const a=(.32+1.202*t)*.5*(1+m+norm(1,m))-pad;
  const b=(.32+1.202*T)*.5*(1+M+norm(1,M))+pad;
  const u=y.a-b,U=y.b-a,c=m*x.a+u-pad,B=M*x.b+U+pad;
  const k=(C*(1-cs(x.lo)[0])+.005)/(U+.016)-pad;
  const K=(C*(1-cs(x.hi)[0])+.005)/(u+.016)+pad;
  return {x,y,m,M,d,D,a,b,u,U,c,B,k,K};
}
function protect(t,T,doWidths) {
  const {x,y,m,M,d,D,a,u,c,B,k,K}=envelope(t,T);
  check("positive plane",k-.04);
  check("plane coefficient",.46-K);
  check("waist tips",Math.min(u-.009,c-y.b-M*1.082));
  check("rise pair",a-Math.max(0,D)*(H-Belt)**2);
  if (x.Z>=y.z) {
    const v=k*y.k;
    check("x rise versus y slope",
      x.a+k*A+v*(H-x.g)+C*(1-norm(1,v))-x.X-.005);
  }
  if (y.Z>=x.z) {
    const [r,s]=cs(y.hi);
    check("y slope sign",m*x.k-s/r);
    check("y rise versus x slope",m*(A+(H-y.Z)*x.k)+y.x-B-Math.max(0,D)*(H-Belt)**2);
  }
  const h=Math.max(0,D);
  check("sloped plane with any positive normal",norm(1,m)-4.004*h);
  for(let j=0;j<2;j++){
    const p=j?y:x;
    for(let i=0;i<32;i++) {
      const [r,s]=cs(p.hi*i/32),[R,S]=cs(p.hi*(i+1)/32);
      const z=p.h+C*s-Belt,Z=p.g+C*S-Belt;
      const a=j?1:m;
      const extra=(1-K*M)*C*(1-r)-.016*K;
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
    function test(label,U,V,W) {
      // W is an upper bound for the half width over [U,V].
      // Omit the auxiliary outward-rise estimate past the flat side.
      let r=Math.min(arm.X,A+Math.max(0,q1-U)*sinMax+pad);
      if(j&&U<1.5) {
        const d=Math.min(1.4,Math.max(0,(V-arm.h)/(C-1.001)));
        r=Math.min(r,arm.b+C*(1-cs(d)[0])+pad);
      }
      const z=Math.max(arm.Z,H-Math.max(0,q0-V)*cosMin+pad);
      const c0=c+Math.min(0,d)*Math.max(0,z-Belt)**2;
      const diag=j?c0-r-M*W:c0-M*r-W;
      const plane=j?x.x+.005-W-K*r:Math.max(0,x.x-r)+.005-K*W;
      minimum=Math.min(diag,plane,minimum);
    }
    const step=1/1024;
    for(let i=0;i<Math.ceil(p/step);i++) {
      let U=i*step,V=Math.min(p,(i+1)*step),d=p-V;
      let W=j?Math.max(wing(U),Math.min(1.184,1.234-1.93*d)):
              Math.max(.009,Math.min(1.575,1.780-.47*d,3.79-2.39*d,3.58-2.43*d));
      test("clearance",U-pad,V+pad,W+pad);
    }
    check(j?"y clearance":"x clearance",minimum);
  }
}
function wing(u) {
  const t=[0,.80,1,1.2,1.4,1.46],w=[1.082,1.082,.945,.63,.184,.012];
  for(let k=1;k<t.length;k++)
    if(u<=t[k])return w[k-1]+(w[k]-w[k-1])*(u-t[k-1])/(t[k]-t[k-1]);
  return .012;
}


function initialRadius() {
  const {x,y,m,k,D,B}=envelope(0,0);
  check("initial inward cut",-D);
  let far=0;
  const N=32768;
  for(let i=0;i<N;i++) {
    const l=H*i/N,h=H*(i+1)/N;
    function maximum(p) {
      const rise=Math.max(0,h-p.h);
      const cap=rise<2?p.b+C-Math.sqrt((C-rise)*(C+rise)):p.X;
      return Math.min(p.X,cap,A+(H-l)*(p.X-A)/(H-p.Z))+pad;
    }
    const F=[[1,0,maximum(x)],[0,1,maximum(y)],[1,k,x.X+.005+pad],
       [m,1,B+D*Math.max(0,l-Belt)**2+pad],[-1,0,0],[0,-1,0]];
    for(let j=0;j<6;j++)for(let i=0;i<j;i++) {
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


const {certify}=require("./r940_enclose_the_area_on_both_physical_edges_of_the_moving_rolling_torus.js");
const S=1.001;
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

function verify(){
 const geometry=roll(),arms=gate();
 const area=certify(1024,plane,0,{envelope,belt:Belt,target:31.051});
 return {geometry,arms,area};
}
if(require.main===module)console.log(JSON.stringify(verify()));
module.exports={verify,roll,gate,envelope,plane};

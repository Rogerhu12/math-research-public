"use strict";
// Node. No arguments prints a summary. To generate an OBJ use
// node SCRIPT.js .436 .5 surface.obj 1 direct
// or .640 as the angle control and area for the second correspondence.
// The refinement is a positive integer. Keep generated meshes out of git.
const [control=".436",phase=".5",file="",res="1",mode="direct"]=process.argv.slice(2);
const a=Number(control),time=Number(phase),ref=Number(res);
if(![.436,.640].includes(a)||!(time>=0&&time<=1)||!Number.isInteger(ref)||ref<1||
   !["direct","area"].includes(mode))throw Error("arguments");
const U=3.985,k=.998,r0=1.0015,eps=1e-5,pi=Math.PI;
const B=2*Math.sin(a)/k+(U-2*a/k)*Math.cos(a);
const A=Math.sqrt(U*U-B*B)+1.004;

// Convolution of a positive part with a compact unit bump.
// Use tabulated integrals of the kernel and of its first moment.
const N=16384*ref,step=2/N,I=new Float64Array(N+1),J=new Float64Array(N+1);
for(let j=1;j<=N;j++) {
  const x=(j-.5)*step-1,y=step*Math.exp(-1/(1-x*x));
  I[j]=I[j-1]+y; J[j]=J[j-1]+x*y;
}
function ramp(x,h,derivative=false) {
  if(x<=-h)return 0;
  if(x>=h)return derivative?1:x;
  const p=(x/h+1)/step,i=Math.min(N-1,Math.floor(p)),f=p-i;
  const m=(I[i]+f*(I[i+1]-I[i]))/I[N];
  return derivative?m:x*m-h*(J[i]+f*(J[i+1]-J[i]))/I[N];
}

// Eight-point Gauss integration, splitting at both ends of every smoothed knot.
const nodes=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363];
const weights=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
function advance(state,end,theta) {
  const [s,x,r,area]=state,h=(end-s)/2,mid=(end+s)/2;
  let dx=0,dr=0,dA=0;
  for(let j=0;j<4;j++)for(let sign of [-1,1]) {
    const t=mid+h*sign*nodes[j],p=theta(t),v=weights[j]*h;
    dx+=v*Math.sin(p); dr+=v*Math.cos(p);
    dA+=(end-t)*v*Math.cos(p);
  }
  return [end,x+dx,r+dr,area+(end-s)*r+dA];
}
function path(length,theta,breaks) {
  const knots=[...new Set([0,length,...breaks.filter(x=>x>0&&x<length)])].sort((a,b)=>a-b);
  const states=[[0,0,0,0]],grid=[0];
  for(let j=1;j<knots.length;j++)for(let m=1;m<=ref;m++) {
    const q=m===ref?knots[j]:knots[j-1]+(knots[j]-knots[j-1])*m/ref;
    grid.push(q);
    states.push(advance(states.at(-1),q,theta));
  }
  function at(s) {
    if(s<=0)return states[0];
    if(s>=length)return states.at(-1);
    let i=0,j=grid.length-1;
    while(j-i>1){const mid=(i+j)>>1;if(grid[mid]<s)i=mid;else j=mid}
    return advance(states[i],s,theta);
  }
  return {at,last:states.at(-1)};
}
const crown=r0*pi/2,turnLength=crown+2*eps,blur=eps/2;
const alpha=s=>(ramp(s-eps,blur)-ramp(s-eps-crown,blur))/r0;
const turnCuts=[eps-blur,eps+blur,eps+crown-blur,eps+crown+blur];
const turn=path(turnLength,s=>-alpha(s),turnCuts),m0=-turn.last[1];
const column=2*(A-m0),q1=U+turnLength,q2=q1+column,q3=q2+turnLength,total=q3+U;
function pulse(w,c) {
  const shear=1-2*eps/U;
  function knots(x,length) {
    const z=Math.min(length/2,c/k);
    return [x,x+z,x+length-z,x+length].map(v=>eps+shear*v);
  }
  const j=knots(0,w),l=knots(w,U-w);
  const value=(p,s)=>ramp(s-p[0],blur)-ramp(s-p[1],blur)-ramp(s-p[2],blur)+ramp(s-p[3],blur);
  const theta=s=>k*(value(j,s)-value(l,s))/shear;
  const cuts=[...j,...l].flatMap(x=>[x-blur,x+blur]);
  return {theta,cuts};
}
function meridian(t) {
  const w=U*(1-t);
  let lo=a-.01,hi=a===.436?.4932:.944;
  for(let j=0;j<52;j++){
    const b=(lo+hi)/2,F=pulse(w,b);
    if(path(U,F.theta,F.cuts).last[2]>B)lo=b;else hi=b;
  }
  const cap=(lo+hi)/2,F=pulse(w,cap);
  function angle(s) {
    if(s<=U)return F.theta(s);
    if(s<=q1)return -alpha(s-U);
    if(s<=q2)return -pi/2;
    if(s<=q3)return -pi+alpha(q3-s);
    return -pi-F.theta(s-q3);
  }
  const cuts=[U,q1,q2,q3,...F.cuts,...F.cuts.map(x=>q3+x),
    ...turnCuts.map(x=>U+x),...turnCuts.map(x=>q3-x)];
  const f=path(total,angle,cuts);
  const x0=-f.last[1]/2;
  if(Math.abs(f.at(U)[2]-B)>1e-8||Math.abs(f.last[2])>1e-8)throw Error("meridian closure");
  return {cap,x0,path:f};
}
const first=meridian(0),last=meridian(1),film=meridian(time);
if(Math.abs(film.path.last[3]-first.path.last[3])>1e-8)throw Error("area cancellation");

// Rounded square of quarter perimeter .006 in the transverse plane.
const side=.006,smooth=.01,steps=16*ref,angles=4*steps;
const beta=(s,d=false)=>pi*(ramp(s-.25,smooth,d)-ramp(s-.75,smooth,d));
function base() {
  const out=[],points=[],sub=64;
  let x=0,y=0;
  for(let i=0;i<steps;i++) {
    const s=i/steps;
    points.push([x,y,Math.cos(beta(s)),Math.sin(beta(s)),beta(s,true)/side]);
    for(let j=0;j<sub;j++) {
      const p=beta(s+(j+.5)/(steps*sub));
      x-=Math.sin(p)*side/(steps*sub); y+=Math.cos(p)*side/(steps*sub);
    }
  }
  for(let l=0;l<4;l++)for(let [u,v,n,m,h] of points) {
    u+=y;
    for(let j=0;j<l;j++){[u,v]=[-v,u];[n,m]=[-m,n]}
    out.push([u,v,n,m,h]);
  }
  if(Math.abs(x+y)>1e-9||out.some(p=>Math.hypot(p[0],p[1])>=.005))throw Error("base");
  return out;
}
const curve=base();
function material(q,h) {
  if(mode==="direct"||h===0||q===0||q===total||time===0||time===1)return q;
  const target=q+h*first.path.at(q)[3];
  let lo=0,hi=total;
  for(let i=0;i<46;i++){
    const v=(lo+hi)/2;
    if(v+h*film.path.at(v)[3]<target)lo=v;else hi=v;
  }
  return (lo+hi)/2;
}
const rows=[0];
function append(end,n) {
  const s=rows.at(-1);
  for(let j=1;j<=n*ref;j++)rows.push(j===n*ref?end:s+(end-s)*j/(n*ref));
}
append(U,48);append(q1,20);append(q2,24);append(q3,20);append(total,48);
const vertices=[],faces=[];
for(let q of rows)for(let [y,z,c,s,h] of curve) {
  const [,x,r]=film.path.at(material(q,h));
  vertices.push([x+film.x0,y+c*r,z+s*r]);
}
vertices.push([film.x0,0,0],[-film.x0,0,0]);
for(let j=0;j<angles;j++) {
  const k=(j+1)%angles;
  faces.push([vertices.length-2,j,k]);
  for(let i=0;i<rows.length-1;i++){
    const p=i*angles+j,q=i*angles+k;
    faces.push([p,p+angles,q],[p+angles,q+angles,q]);
  }
  const off=(rows.length-1)*angles;
  faces.push([vertices.length-1,off+k,off+j]);
}
const edges=new Map();
let area=0,volume=0;
for(let f of faces) {
  for(let i=0;i<3;i++){
    const p=f[i],q=f[(i+1)%3],key=Math.min(p,q)*vertices.length+Math.max(p,q);
    const e=edges.get(key)||[0,0]; e[0]++; e[1]+=p<q?1:-1; edges.set(key,e);
  }
  const [p,q,r]=f.map(i=>vertices[i]),u=q.map((x,i)=>x-p[i]),v=r.map((x,i)=>x-p[i]);
  const n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],size=Math.hypot(...n);
  if(!(size>1e-15))throw Error("degenerate face");
  area+=size/2;volume+=p.reduce((s,x,i)=>s+x*n[i],0)/6;
}
if(!(volume>0)||vertices.length-edges.size+faces.length!==2||
   [...edges.values()].some(([count,sum])=>count!==2||sum!==0))throw Error("mesh topology");
const obj=vertices.map(v=>"v "+v.map(x=>x.toFixed(10)).join(" ")+"\n").join("")+
  faces.map(f=>"f "+f.map(i=>i+1).join(" ")+"\n").join("");
if(file)require("node:fs").writeFileSync(file,obj);
const sha256=require("node:crypto").createHash("sha256").update(obj).digest("hex");
console.log(JSON.stringify({a,time,mode,ref,cap:film.cap,center:film.x0,
  marked:last.x0-first.x0,vertices:vertices.length,faces:faces.length,area,volume,bytes:obj.length,sha256}));

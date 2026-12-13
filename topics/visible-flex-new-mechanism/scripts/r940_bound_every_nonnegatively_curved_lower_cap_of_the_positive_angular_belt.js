'use strict';

const { profile, sin } = require('./r940_certify_all_supporting_normals_of_the_moving_positive_belt_before_closing_it_by_two_flat_polar_disks.js');

// In each quadrant use x>=0, y>=0 and depth d=-z>=0. Generate planes
// (a,b,c).(x,y,d)<=e with integer entries on the same 1e-6 scale.
function supportPlanes() {
  const n=65540,T=Math.PI/2,delta=T/n,U=1000000;
  const L=[],H=[],X=[],Y=[];
  let lo=0,hi=0,y=0;
  for(let i=0;i<=n;++i){
    L[i]=Math.max(0,lo-2e-9);H[i]=Math.min(T,hi+2e-9);Y[i]=y+2e-9;
    if(i===n)break;
    const w=profile(i*delta-1e-14,(i+1)*delta+1e-14);
    y+=delta*(sin(T-L[i])+2e-12);
    lo+=delta*(1/w[1]-1e-10); hi+=delta*(1/w[0]+1e-10);
  }
  let x=0,xLower=0,area=0;
  X[n]=2e-9;
  for(let i=n-1;i>=0;--i){
    area+=delta*Math.max(0,sin(T-H[i+1])-2e-12)*Math.max(0,xLower-2e-9);
    xLower+=delta*Math.max(0,sin(L[i])-2e-12);
    x+=delta*(sin(H[i+1])+2e-12);X[i]=x+2e-9;
  }
  const baseArea=4*1.05894**2*area-1e-8;
  const planes=[[-1,0,0,0],[0,-1,0,0],[0,0,-1,0]];
  let depth=3;
  function down(x){return Math.max(0,Math.floor(U*(x-1e-8)));}
  function up(x){return Math.ceil(U*(x+1e-8));}
  for(let j=0;j<=10;++j){
    const i=j*(n/10), th=i*delta;
    const W=profile(th-1e-14,th+1e-14), c=.06621*W[0], C=.06627*W[1];
    const w=Math.sqrt(1-C*C)-2e-10, v=Math.sqrt(1-c*c)+2e-10;
    const a=down(w*(sin(T-H[i])-2e-12));
    const b=down(w*(sin(L[i])-2e-12));
    const e=up(v*1.059*(X[i]*(sin(T-L[i])+2e-12)+Y[i]*(sin(H[i])+2e-12)));
    const lowerC=down(c);
    planes.push([a,b,lowerC,e]);
    depth=Math.min(depth,.303+(e-.303*U)/lowerC+1e-7);
  }
  planes.push([0,0,U,up(depth)]);
  return {planes,baseArea,depth};
}

const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b){const c=a%b;a=b;b=c;}return a||1n;}
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];

function vertices(planes){
  const points=new Map();
  for(let i=0;i<planes.length;++i)for(let j=i+1;j<planes.length;++j)for(let k=j+1;k<planes.length;++k){
    const a=planes[i],b=planes[j],c=planes[k];
    const u=cross(b,c),v=cross(c,a),w=cross(a,b);
    let d=dot(a,u); if(!d)continue;
    let xyz=u.map((val,t)=>val*a[3]+v[t]*b[3]+w[t]*c[3]);
    if(d<0n){d=-d;xyz=xyz.map(z=>-z);}
    if(planes.some(h=>dot(h,xyz)>d*h[3]))continue;
    const g=xyz.reduce(gcd,d);const p=[...xyz.map(z=>z/g),d/g];
    points.set(p.join(','),p);
  }
  return [...points.values()];
}
function turn(a,b,c){
  return (b[0]*a[2]-a[0]*b[2])*(c[1]*a[2]-a[1]*c[2])-
         (b[1]*a[2]-a[1]*b[2])*(c[0]*a[2]-a[0]*c[2]);
}
function chain(points){
  const q=[];
  for(const p of points){while(q.length>1&&turn(q[q.length-2],q[q.length-1],p)<=0n)q.pop();q.push(p);}
  q.pop();return q;
}
function faceUpper(normal,points){
  const k=abs(normal[0])>=abs(normal[1])&&abs(normal[0])>=abs(normal[2])?0:
          abs(normal[1])>=abs(normal[2])?1:2;
  const pp=points.filter(p=>dot(normal,p)===normal[3]*p[3])
    .map(p=>[p[(k+1)%3],p[(k+2)%3],p[3]]);
  if(pp.length<3)return 0;
  const sgn=v=>v<0n?-1:v>0n?1:0;
  pp.sort((a,b)=>sgn(a[0]*b[2]-b[0]*a[2])||sgn(a[1]*b[2]-b[1]*a[2]));
  const hull=chain(pp).concat(chain(pp.slice().reverse()));
  let m=0n,d=1n;
  for(let i=0;i<hull.length;++i){
    const a=hull[i],b=hull[(i+1)%hull.length];
    m=m*a[2]*b[2]+(a[0]*b[1]-a[1]*b[0])*d; d*=a[2]*b[2];
    const g=gcd(m,d);m/=g;d/=g;
  }
  const n2=dot(normal,normal),nrm=BigInt(Math.ceil(Math.sqrt(Number(n2))));
  if(nrm*nrm<n2)throw Error('integer root upper');
  const unit=1000000000000n;
  return Number(abs(m)*nrm*unit/(2n*d*abs(normal[k]))+1n)/Number(unit);
}
function verify(){
  const {planes,baseArea,depth}=supportPlanes();
  const h=planes.map(a=>a.map(BigInt)),p=vertices(h);
  // The x=0 and y=0 faces are internal to the full four-quadrant body.
  const surface=4*h.slice(2).reduce((a,b)=>a+faceUpper(b,p),0)+1e-9;
  return {vertices:p.length,depth,baseArea,surface,capUpper:surface-baseArea+1e-9};
}
if(require.main===module){const a=verify();console.log(a);if(a.capUpper>=5.08)process.exitCode=1;}
module.exports={verify};

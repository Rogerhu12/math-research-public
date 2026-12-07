'use strict';
const K=require('./c3_active');
function prolong(x,rad,J,JJ){
const total=2*rad+3,old=3*J+2,nn=3*JJ+2,a=Array(total*nn+1).fill(0);a[a.length-1]=x.at(-1);
for(let k=0;k<rad;k++)for(let j=0;j<old;j++){let idx=j<2*J+1?j+JJ-J:j+2*(JJ-J);
for(let b=0;b<5;b++)a[(2*k+b)*nn+idx]+=[1,4,6,4,1][b]*x[k*old+j]/8;}
return a;}
function diameter(pts){const d=(a,b)=>(a[0]-b[0])**2+(a[1]-b[1])**2+(a[2]-b[2])**2;let lo=0,ids=[0,0],boxes=0;function check(i,j){const z=d(pts[i],pts[j]);if(z>lo){lo=z;ids=[i,j];}}
for(let k=0;k<6;k++){const i=ids[k%2];for(let j=0;j<pts.length;j++)check(i,j);}
function box(ii){const a=[Infinity,Infinity,Infinity],b=[-Infinity,-Infinity,-Infinity];for(let i of ii)for(let j=0;j<3;j++){a[j]=Math.min(a[j],pts[i][j]);b[j]=Math.max(b[j],pts[i][j]);}const obj={a,b,n:ii.length};if(ii.length<16){obj.ii=ii;return obj;}const width=a.map((v,i)=>b[i]-v),j=width.indexOf(Math.max(...width));ii.sort((u,v)=>pts[u][j]-pts[v][j]);const m=ii.length>>1;obj.left=box(ii.slice(0,m));obj.right=box(ii.slice(m));return obj;}
function upper(u,v){let s=0;for(let k=0;k<3;k++)s+=Math.max(Math.abs(u.a[k]-v.b[k]),Math.abs(u.b[k]-v.a[k]))**2;return s;}
function walk(u,v){boxes++;if(upper(u,v)<lo*(1-1e-14))return;if(u.ii&&v.ii){for(const i of u.ii)for(const j of v.ii)check(i,j);return;}if(u===v){walk(u.left,u.right);walk(u.left,u.left);walk(u.right,u.right);return;}if(u.n<v.n){let t=v;v=u;u=t;}walk(u.left,v);walk(u.right,v);}
const top=box(pts.map((_,i)=>i));walk(top,top);return {D:Math.sqrt(lo),witness:ids.map(i=>pts[i]),boxes,n:pts.length};}
const base={originalSupport:true,N:72,Q:32,stride:2,rad:9,modes:2,steps:22,arc:true,Cmax:2.61,Rmax:1.88,label:.78,cw:.55,rw:3,sw:.4,speedFloor:.72,speedCost:2.4,lambda:.025,center:1.73};
function run(stage=4){let o=base,a=K.optimize(o),steps=[a.stats.length];if(stage>=2){o={...o,N:100,rad:21,modes:3,steps:28,cw:1.3,Cmax:2.64,sw:1.2,rw:1.3,Rmax:1.91,speedCost:2.5,lambda:.018,start:prolong(a.x,9,2,3)};a=K.optimize(o);steps.push(a.stats.length);}
if(stage>=3){o={...o,originalSupport:false,N:200,stride:7,knots:true,steps:20,cw:2.8,Cmax:2.53,sw:.55,rw:1.6,Rmax:1.90,peak:1.5,label:.77,lambda:.006,start:a.x};a=K.optimize(o);steps.push(a.stats.length);}
if(stage>=4){o={...o,N:240,steps:22,cw:4,Cmax:2.58,cpeak:.30,Dtarget:3.53,dweight:.45,sw:.12,support:.365,rw:.3,Rmax:2.03,peak:1.2,label:.745,lambda:.007,start:a.x};a=K.optimize(o);steps.push(a.stats.length);}
const fine={...o,N:stage===4?540:stage===3?360:240,Q:stage===4?128:64,stride:stage>=3?5:3,cloud:true};const E=K.evaluate(K.kernel(fine),a.x,fine),d=diameter(E.points);delete E.points;return {x:a.x,steps,fine:E,cloud:d,ratio:E.mark/d.D,CD:E.maxC*d.D};}
module.exports={run,prolong,diameter};if(require.main===module){const v=run(Number(process.argv[2]||4));delete v.x;console.log(JSON.stringify(v));}

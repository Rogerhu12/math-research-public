'use strict';
const R=require('./division_free_collar');
const World=require('./actual_collar_world');
const base={alpha:[1.5922131657251157,-2.064365740574431,-.5368999684811568,-1.2349666927591898],length:[.3729360050360481,.8094505766460499,.09452577752597652,.09987496467631035],w:[.09,.06144175539188474,.06144175539188474,.06491872703960173]};
const x=[.0009030509045543566,.0000023282962402341374];
function sample(d,t,J){let a=0,b=d.N;while(b-a>1){const m=(a+b)>>1;if(d.grid[2*m].tau<=t)a=m;else b=m;}const h=d.steps[a],w=Math.max(0,Math.min(1,(t-d.grid[2*a].tau)/h)),F=2*J+1,v=new Float64Array(F+J+1),G=[d.grid[2*a],d.grid[2*a+1],d.grid[2*a+2]],rot=G.map(g=>Math.sqrt(1-g.p*g.p)/g.r);const h0=(1+2*w)*(1-w)**2,h1=w*w*(3-2*w),u0=w*(1-w)**2*h,u1=-w*w*(1-w)*h;
for(let j=0;j<=Math.min(d.J,J);j++){const k=2*j,ns=[d.field[a][j]-(j?0:rot[0]),d.field[b][j]-(j?0:rot[2])],ls=[d.ell[a][j]-(j?0:G[0].K/rot[0]),d.ellMid[a][j]-(j?0:G[1].K/rot[1]),d.ell[b][j]-(j?0:G[2].K/rot[2])],ms=j?[d.field[a][d.J+j],d.field[b][d.J+j]]:[0,0],p=G[0].p,q=G[2].p,ha=u0*(G[0].lapse||1),hb=u1*(G[2].lapse||1);v[j]=h0*ns[0]+h1*ns[1]+ha*(p*(ls[0]-ns[0])+k*ms[0])+hb*(q*(ls[2]-ns[1])+k*ms[1]);if(j)v[J+j]=h0*ms[0]+h1*ms[1]+ha*(-k*ls[0]-2*p*ms[0])+hb*(-k*ls[2]-2*q*ms[1]);v[F+j]=(1-w)*(1-2*w)*ls[0]+4*w*(1-w)*ls[1]+w*(2*w-1)*ls[2];}
return v;}
function prolong(src,dst){const y=new Float64Array(dst.y.length);for(let i=0;i<=dst.N;i++){y.set(sample(src,dst.grid[2*i].tau,dst.J),i*dst.W);if(i<dst.N)y.set(sample(src,dst.grid[2*i+1].tau,dst.J).subarray(dst.F),i*dst.W+dst.V);}return y;}
function refine(d,sub=2){const grid=[],field=[],ell=[],mid=[],ellMid=[],steps=[];function put(t,end){let g=d.g.at(t),r=Math.sqrt(1-g.p*g.p)/g.r,y=sample(d,t,d.J);grid.push(g);y[0]+=r;y[d.F]+=g.K/r;(end?field:mid).push(Array.from(y.subarray(0,d.F)));(end?ell:ellMid).push(Array.from(y.subarray(d.F)));}
for(let i=0;i<d.N;i++){const h=d.steps[i]/sub;for(let j=0;j<sub;j++){const t=d.grid[2*i].tau+j*h;put(t,true);put(t+h/2,false);steps.push(h);}}put(d.grid.at(-1).tau,true);return {...d,N:steps.length,steps,grid,field,ell,mid,ellMid};}
const stages=[[7,8,14],[10,11,16],[14,15,20],[20,22,28],[24,25,32]];
function run(maxJ=24,report=console.log){let d;for(const [J,per,Nr] of stages){if(J>maxJ)break;const o={base,J,per,Nr,chart:[],newton:24};let y;
if(!d){for(const t of [.08,.18,.32,.50,.7,.85,1]){d=R.run(x,[.52*t,.257896227*t],{...o,chart:[1,2]},d?.y);}y=d.y;}else{const meta=R.run(x,[],{...o,evalOnly:1});y=prolong(d,meta);}
d=R.run(x,[],o,y);const g=World.audit(refine(d),{Q:J>=14?256:128,capSteps:J>=14?320:192});
report({J,per,Nr,retained:d.error,n2:d.field[0][1],n4:d.field[0][2],rawM:g.rawM,capG:g.cap.gram,rawG:g.max.G,gauss:g.max.Gauss,rawC:g.max.C,capC:g.cap.C,D:g.D,rawCD:g.CD,quarterRatio:g.quarterRatio,seamII:g.capSeamII,zSpread:g.zSpread,tilt:g.tilt,weld:g.weld});}return d;}
module.exports={run,base,x,sample,refine,prolong};

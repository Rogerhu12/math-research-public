'use strict';
const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs');
const S=require('./3f95_strong_waist_paired_base_samples.cjs');
const E=require('./3f95_strong_waist_paired_rayleigh_fixture.cjs');
function dots(a,b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
function cross(a,b){return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];}
const pl=(a,b,k)=>[a[0]+k*b[0],a[1]+k*b[1],a[2]+k*b[2]],sc=(a,s)=>[s*a[0],s*a[1],s*a[2]];
function lane(y,d){const a=3*d;return [y[a],y[a+1],y[a+2]];}
function angular(x,m){const a=[[1,0,0]];
 for(let k=1;k<=m;k++){const c=Math.cos(k*x),s=Math.sin(k*x);a.push([c,-k*s,-k*k*c],[s,k*c,-k*k*s]);}return a;}
function expand(radial,azimuth,v,w,b){
 const l=radial.length*azimuth.length;
 for(let i=0,k=0;i<radial.length;i++)for(const f of azimuth){const a=radial[i],d=a[1]*v;
 b[k]=a[0]*f[0];b[l+k]=d*f[0];b[2*l+k]=a[0]*f[1];b[3*l+k]=(a[2]*v*v+a[1]*w)*f[0];b[4*l+k]=d*f[1];b[5*l+k++]=a[0]*f[2];}
 return b;
}
function basis(p,n,m){
 const [s,v,w]=p.mer,ab=angular(s,n),cd=angular(p.u,m);
 return expand(ab,cd,v,w,new Float64Array(6*ab.length*cd.length));
}
function getB(g,j){
 if(!g.compact)return g.b[j];const z=g.b[j];return expand(z.r,z.a,z.v,z.w,g.work);
}
function data(model,cfg,rad,ang,nt,rs,us){
 const g={b:[],y:[],label:null,time:[],pos:[],compact:!!cfg.compact},rm=new Map(),am=new Map();
 const length=(2*cfg.nr+1)*(2*cfg.mu+1)*6;
 if(g.compact)g.work=new Float64Array(length);
 for(let i=0;i<nt;i++){const z=Math.cos(Math.PI*i/(nt-1)),t=(1-z)/2;
 const sample=S.samples(model,t,{}, {...cfg,rad,ang,rs,us});const tw=[1,z,2*z*z-1];for(let h=3;h<=(cfg.temporal??2);h++)tw.push(2*z*tw[h-1]-tw[h-2]);g.time.push(tw);
 if(i===0){g.label=sample.label;for(const p of sample.output){
  if(g.compact){const [s,v,w]=p.mer;
   if(!am.has(p.u))am.set(p.u,angular(p.u,cfg.mu));if(!rm.has(s))rm.set(s,angular(s,cfg.nr));
   g.b.push({r:rm.get(s),a:am.get(p.u),v,w,length});
  }else g.b.push(basis(p,cfg.nr,cfg.mu));g.pos.push([p.j,p.x,p.u]);}}
 const packed=new Float64Array(sample.output.length*18);
 g.y.push(sample.output.map((p,j)=>{const row=packed.subarray(18*j,18*j+18);row.set(p.y);return row;}));
 }return g;
}
function shape(y){
 const V=lane(y,1),U=lane(y,2),A=lane(y,3),M=lane(y,4),D=lane(y,5);
 const NN=cross(V,U),area=Math.hypot(...NN),n=sc(NN,1/area);
 const e=dots(V,V),f=dots(V,U),g=dots(U,U),l=dots(n,A),m=dots(n,M),d=dots(n,D);
 const h=Math.sqrt(e),p=1/h,s=1/Math.sqrt(g-f*f/e),q=-s*f/e;
 const a=p*p*l,b=p*(q*l+s*m),c=q*q*l+2*q*s*m+s*s*d;
 const angle=.5*Math.atan2(2*b,a-c),ca=Math.cos(angle),si=Math.sin(angle);
 const kv=[[-si,ca],[ca,si]].map(([w,z])=>{const x=p*w+q*z,y=s*z;return{x,y,val:l*x*x+2*m*x*y+d*y*y};});
 return {kv,n,area};
}
function material(g){
 const vals=[g.y[0],g.y.at(-1)].map(A=>Math.hypot(...[0,1,2].map(k=>g.label.reduce((s,j,i)=>s+(i%2?-1:1)*A[j][k]/4,0))));
 return Math.abs(vals[1]-vals[0]);
}
function scan(g,keep){
 let peak=-1,K=-1,minArea=1e4,maxRadius=0,wp,wk;const met=[],cur=[];
 for(let k=0;k<g.y.length;k++){
  const local=[],kap=[];
  for(let j=0;j<g.b.length;j++){const y=g.y[k][j],p0=g.y[0][j],V=lane(y,1),U=lane(y,2),v0=lane(p0,1),u0=lane(p0,2);
   const q=E.values(V,U,v0,u0);const sh=shape(y);minArea=Math.min(minArea,sh.area);
   if(k===0)maxRadius=Math.max(maxRadius,Math.hypot(y[0],y[1],y[2]));
   for(let i=0;i<2;i++){
    const e=Math.abs(q[i].lambda),v=Math.abs(sh.kv[i].val);
    if(k&&e>peak){peak=e;wp=[k,...g.pos[j]];}if(v>K){K=v;wk=[k,...g.pos[j]];}
    if(keep){if(k)local.push({k,j,i,val:e});kap.push({k,j,i,val:v});}}
  }
  if(keep){local.sort((a,b)=>b.val-a.val);kap.sort((a,b)=>b.val-a.val);met.push(...local.slice(0,32));cur.push(...kap.slice(0,16));}
 }
 return {peak,K,minArea,maxRadius,material:material(g),peakAt:wp,curvatureAt:wk,met,cur};
}
function row(g,it,isK){
 const {k,j,i}=it,y=g.y[k][j],p0=g.y[0][j],b=getB(g,j),n=b.length/6,gs=new Float64Array(n*3*g.time[k].length);
 function add(d,c,kt){for(let h=0;h<g.time[kt].length;h++){const wt=g.time[kt][h];
 for(let f=0;f<n;f++){const z=wt*b[d*n+f];for(let q=0;q<3;q++)gs[(h*n+f)*3+q]+=z*c[q];}}}
 const V=lane(y,1),U=lane(y,2),v=lane(p0,1),u=lane(p0,2);
 if(!isK){const q=E.values(V,U,v,u)[i],sign=Math.sign(q.lambda),a=q.x,c=q.y,T=pl(sc(V,a),U,c),t=pl(sc(v,a),u,c);
 add(1,sc(T,2*a*sign),k);add(2,sc(T,2*c*sign),k);
 add(1,sc(t,-2*a*sign*(1+q.lambda)),0);add(2,sc(t,-2*c*sign*(1+q.lambda)),0);
 }else{const sh=shape(y),q=sh.kv[i],a=q.x,c=q.y,sign=it.eigenvalue?1:Math.sign(q.val),A=lane(y,3),F=lane(y,4),D=lane(y,5);
 const T=pl(sc(V,a),U,c),acc=pl(pl(sc(A,a*a),F,2*a*c),D,c*c),t=sc(pl(acc,sh.n,-dots(sh.n,acc)),1/sh.area);
 add(1,sc(pl(cross(U,t),T,-2*q.val*a),sign),k);add(2,sc(pl(cross(t,V),T,-2*q.val*c),sign),k);
 add(3,sc(sh.n,sign*a*a),k);add(4,sc(sh.n,sign*2*a*c),k);add(5,sc(sh.n,sign*c*c),k);}
 return gs;
}
const vdot=(x,y)=>{let z=0;for(let i=0;i<x.length;i++)z+=x[i]*y[i];return z;};
function price(g,stats,cfg,pc,slack){
 const n=g[0].b[0].length/6,nw=n*9,vec=new Float64Array(nw);
 const metric=g.flatMap((q,i)=>stats[i].met.map(p=>[q,p])).sort((a,b)=>b[1].val-a[1].val);
 const cur=g.flatMap((q,i)=>stats[i].cur.map(p=>[q,p])).sort((a,b)=>b[1].val-a[1].val);
 const peak=metric[0][1].val,K=cur[0][1].val;
 const col=metric.slice(0,64).map(([q,p])=>[p.val,row(q,p,false)]),ka=cur.slice(0,60).map(([q,p])=>[p.val,row(q,p,true)]);
 const w=new Float64Array(nw);for(let h=0;h<3;h++)for(let r=0;r<=2*cfg.nr;r++)for(let m=0;m<=2*cfg.mu;m++)for(let j=0;j<3;j++){
 const a=(h*n+r*(2*cfg.mu+1)+m)*3+j;w[a]=1/(1+pc*(Math.ceil(r/2)**2+Math.ceil(m/2)**2)**2);}
 for(const [v,R] of col){const a=Math.exp(-24*(1-v/peak));for(let j=0;j<nw;j++)vec[j]-=a*w[j]*R[j];}
 let amp=Math.max(...vec.map(Math.abs));for(let j=0;j<nw;j++)vec[j]*=.025/amp;
 // Enforce the signed first-order curvature walls and predicted near-max metric decrease.
 for(let pass=0;pass<12;pass++)for(const [v,R,ub] of [...col.map(([v,r])=>[v,r,peak-.005]),...ka.map(([v,r])=>[v,r,K+slack])]){
 const excess=vdot(vec,R)-(ub-v);if(excess<0)continue;
 let z=0;for(let j=0;j<nw;j++)z+=w[j]*R[j]**2;
 for(let j=0;j<nw;j++)vec[j]-=1.01*excess/(z+1e-16)*w[j]*R[j];}
 return vec;
}
function actions(g,dir){
 const n=g.b[0].length/6;
 return g.time.map(tw=>{const c=new Float64Array(n*3);for(let h=0;h<tw.length;h++)for(let f=0;f<3*n;f++)c[f]+=tw[h]*dir[h*n*3+f];
 const packed=new Float64Array(18*g.b.length);return g.b.map((_,i)=>{const B=getB(g,i),s=packed.subarray(18*i,18*i+18);for(let d=0;d<6;d++)for(let f=0;f<n;f++){const w=B[d*n+f];for(let j=0;j<3;j++)s[3*d+j]+=w*c[3*f+j];}return s;});});
}
function move(g,act,s){for(let h=0;h<g.y.length;h++)for(let j=0;j<g.y[h].length;j++){const y=g.y[h][j],d=act[h][j];for(let q=0;q<18;q++)y[q]+=s*d[q];}}
function brief(s){return Object.fromEntries(Object.entries(s).filter(([k])=>!['met','cur'].includes(k)));}
function run(opts={}){
 const cfg={end:.64,N:64,M:21,degree:27,cells:32,sub:7,b4:.015,alpha:3.5,arcWidth:.56,nr:2,mu:4,...opts};
 const model=C.shooting(),spec=opts.grids||[[8,17,4,.317,.419],[10,21,5,.659,.117],[13,31,7,.289,.909]];
 const grids=spec.map(q=>data(model,cfg,...q)),fit=grids.slice(0,2);
 const initial=grids.map(g=>brief(scan(g,false))),history=[],nc=grids[0].b[0].length/6*9,all=new Float64Array(nc);
 for(let step=0;step<(opts.steps??6);step++){const obs=fit.map(g=>scan(g,true)),pm=Math.max(...obs.map(s=>s.peak)),pk=Math.max(...obs.map(s=>s.K));
  let won=false;
  for(const [pc,slack] of [[.08,-.004],[.25,0],[.7,0],[.02,0]]){const d=price(fit,obs,cfg,pc,slack),acts=fit.map(g=>actions(g,d));
   for(const a of [1,.7,.4,.2,.1,.04,.014]){for(let j=0;j<2;j++)move(fit[j],acts[j],a);const z=fit.map(g=>scan(g,false));
    if(Math.max(...z.map(s=>s.peak))<pm-1e-6&&Math.max(...z.map(s=>s.K))<pk+1e-5&&z.every(s=>s.minArea>.004&&s.material>.1*s.maxRadius+.001)){
      for(let j=0;j<nc;j++)all[j]+=a*d[j];move(grids[2],actions(grids[2],d),a);won=true;
      history.push({step,a,pc,slack,first:brief(z[0]),second:brief(z[1]),independent:brief(scan(grids[2],false))});break;}
    for(let j=0;j<2;j++)move(fit[j],acts[j],-a);}
   if(won)break;}
  if(!won)break;}
 return {cfg,spec,model,initial,history,nc,coefficients:all,certificate:false};
}
module.exports={run,data,scan,row,actions,move,brief,vdot,material,getB,shape};

'use strict';
const V=require('./c2_polarized_continuation'),R=require('./c2_polarized_radius');
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),bil=(x,y,K)=>x[3]*y[5]+x[5]*y[3]-2*x[4]*y[4]+2*K*(x[1]*y[1]+x[2]*y[2]),scal=(x,a)=>x.map(v=>v*a);
function solve(N,y){const n=N.length,sc=N.map((row,j)=>Math.sqrt(Math.max(1e-25,row[j]))),a=N.map((r,i)=>r.map((z,j)=>z/(sc[i]*sc[j]))),b=y.map((z,j)=>z/sc[j]);
 let order=Array.from({length:n},(_,i)=>i),rank=0,piv=[];
 for(let j=0;j<n;j++){let k=j;for(let i=j+1;i<n;i++)if(a[i][i]>a[k][k])k=i;
 if(a[k][k]<1e-10)break;for(let row of a)[row[k],row[j]]=[row[j],row[k]];[a[k],a[j]]=[a[j],a[k]];[b[k],b[j]]=[b[j],b[k]];[order[k],order[j]]=[order[j],order[k]];piv.push(a[j][j]);
 for(let i=j+1;i<n;i++){const f=a[i][j]/a[j][j];for(let h=j;h<n;h++)a[i][h]-=f*a[j][h];b[i]-=f*b[j];}rank++;}
 const t=new Float64Array(n);for(let j=rank-1;j>=0;j--){let f=b[j];for(let i=j+1;i<rank;i++)f-=a[j][i]*t[i];t[j]=f/a[j][j];}const x=Array(n).fill(0);t.forEach((z,i)=>x[order[i]]=z/sc[order[i]]);return {x,rank,piv};}
function run(which=0,nr=120,nq=64){
 const newFamily=which?require('./c2_polarized_curve_family'):null,w=which?require('./c2_polarized_joint_prices').base:V.word,grid=which?newFamily.call(()=>V.frozen(w,w.b,nr)):V.frozen(w,w.b,nr);
 function sample(rad,angular,off,fit){const n=6,normal=Array.from({length:n},()=>Array(n).fill(0)),rhs=Array(n).fill(0),rows=[];let mae=0,gb=0,aka=0,area=0,hmin=Infinity,gram=0,baseGrad=0,baseQ=0,worst=0,wheres=[];
 for(let i=1+off.rad;i<grid.s.length-1;i+=rad){const z=grid.s[i],ds=(grid.s[Math.min(i+rad,grid.s.length-1)].s-grid.s[Math.max(0,i-rad)].s)/2,model={...z,zbias:z.dir>0?0:grid.w.H};
 for(let j=0;j<angular;j++){const q=(j+off.q)*Math.PI/(2*angular),e=[[Math.cos(q),-Math.sin(q),0],[Math.sin(q),Math.cos(q),0],[0,0,1]],a=R.geom(model,w.b,q,1),b=R.geom(model,w.b,q,-1);
 const shift=which?1.75-1.256106348153049:0;for(const y of [a,b]){y.X[2]+=shift;y.height=[dot(y.X,y.X)/2,dot(y.X,y.U),dot(y.X,y.W),dot(y.U,y.U)+dot(y.X,y.A),dot(y.U,y.W)+dot(y.X,y.M),dot(y.W,y.W)+dot(y.X,y.N)];}const m=R.metric(a),m2=R.metric(b);hmin=Math.min(hmin,m.sigma,m2.sigma);const K=m.K,ad=m.root*ds*2*Math.PI/angular,fields=g=>e.map(E=>m.jet([g.X,g.U,g.W,g.A,g.M,g.N].map(v=>dot(v,E)))),ap=fields(a),bp=fields(b),u=m.jet(a.height.map((v,j)=>v-b.height[j])),Q=bil(u,u,K)/2;
 const vec=[bil(u,bp[2],K),bil(u,ap[2],K),bil(bp[0],ap[0],K),bil(bp[1],ap[1],K),bil(bp[2],ap[2],K),K];
 for(let k=0;k<n;k++){rhs[k]-=ad*vec[k]*Q;for(let l=0;l<n;l++)normal[k][l]+=ad*vec[k]*vec[l];}
 for(let g of [ap,bp])for(let x of g)mae=Math.max(mae,Math.abs(bil(x,x,K)/2-K));
 const grad=u[1]*u[1]+u[2]*u[2];rows.push({vec,Q,K,dA:ad,s:z.s,q});gb+=ad*K;aka+=ad*K*grad;area+=ad;baseQ+=ad*Q;
 for(let x of [a,b]){const [u,v]=[x.U,x.W];gram=Math.max(gram,Math.abs(dot(a.U,a.W)-dot(u,v)),Math.abs(dot(a.U,a.U)-dot(u,u)),Math.abs(dot(a.W,a.W)-dot(v,v)));}
 }}const result=fit||solve(normal,rhs);
 const cI=3/(8*Math.PI)*aka;let rms=0,sup=0,Qimax=0,costI=0;for(let p of rows){const res=p.Q+dot(result.x,p.vec),ri=p.Q-cI*p.K;costI+=p.dA*ri*ri;Qimax=Math.max(Qimax,Math.abs(ri));rms+=p.dA*res*res;if(Math.abs(res)>sup){sup=Math.abs(res);wheres=[p.s,p.q,p.K,res];}}
 return {rank:result.rank,piv:result.piv,x:result.x,rows:rows.length,area,hmin,curvatureIntegral:gb,trueCoordinatesGaussError:mae,endpointGramDifference:gram,center0IntegralC:cI,center0DirectC:baseQ/gb,center0RMS:Math.sqrt(costI/area),center0Sup:Qimax,relaxedRMS:Math.sqrt(rms/area),relaxedSup:sup,at:wheres};}
 const train=sample(2,nq,{rad:0,q:.25},null),test=sample(2,nq+3,{rad:1,q:.73},train),dense=sample(1,nq,{rad:0,q:.5},null);
 return {which,nr,nq,b:w.b,train,test,dense};}
module.exports={run};if(require.main===module)console.log(JSON.stringify(run(...process.argv.slice(2).map(Number))));
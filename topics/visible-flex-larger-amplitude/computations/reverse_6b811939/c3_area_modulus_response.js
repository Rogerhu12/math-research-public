'use strict';
const E=require('./c3_boundary_energy'),Z=require('./c3_signed_area_calibration'),B=require('./c3_bending_latitudes'),Per=require('./c3_protected_perimeter'),T=require('./c3_coherent_transport_movie'),F=require('./c3_marked_cartesian_collocation'),P=2*Math.PI/3,gg=[.5-Math.sqrt(1/12),.5+Math.sqrt(1/12)],dot=(a,b)=>a.reduce((s,z,i)=>s+z*b[i],0),eq=n=>Array.from({length:n+1},(_,i)=>i/n);
function data(a,w,time,o){
 const b=a.b,N=o.N,Q=o.Q,arc=o.arc,st=[...new Set([...eq(N).map(t=>b.L*t),b.mark,...(o.sites||[])])].sort((a,b)=>a-b),rows=[];
 for(const s of st){const cache=new Map(),g=(u,p)=>{if(u!==s)return a.body.geom(u,p);if(!cache.has(p))cache.set(p,a.body.geom(s,p));return cache.get(p);};
 const J=z=>[6,9,12,17,20,23].map(i=>z.slice(i,i+3));let r=0,rp=0,rpp=0;
 for(let j=0;j<arc;j++)for(const h of gg){const Y=J(g(s,P*(j+h)/arc)),[,,V,ss,sp,pp]=Y,v=Math.hypot(...V),n=V.map(x=>x/v),vs=dot(n,sp),vp=dot(n,pp);r+=v/(2*arc);rp+=vs/(2*arc);rpp+=((dot(sp,sp)-vs*vs)/v-dot(pp.map((x,k)=>(x-vp*n[k])/v),ss))/(2*arc);}
 const k=(1-Math.cos(Math.PI*time))/8,src=Per.normalize(B.ringGeom({b,g},s,w.x.map(x=>x*k),w.ms),s,{r,rp,rpp},arc,true);
 for(let j=0;j<Q;j++){const p=P*j/Q,q=J(g(s,p));rows.push({s,Y:time?J(src.at(s,p)):q});}
 }
 return {a,time,Q,st,rows};
}
function evaluate(d,widths,coeff,curves=false){
 const [b,c]=coeff,[w0,w1]=widths,{Q,st,a}=d,L=a.b.L,metrics=[],jv=[],n=d.rows.length,rows=[],gradA=[0,0],gradC=[0,0];let maxC=a.b.capC,minSupport=Math.min(...a.capSupport);
 for(const {s,Y} of d.rows){const W=Z.jets(Y,s,w0,b),v=Z.collar(s,w0),z=Z.collar(s,w1),X=Y[0].slice();X[2]-=2.4;
 W[0][2]+=c*z[0];W[1][2]+=c*z[1];W[3][2]+=c*z[2];const g=T.form(W),E=g[0],f=P*g[1],G=P*P*g[2],det=E*G-f*f,ds=Math.sqrt(det);
 if(!(ds>0))throw Error('singular physical shoulder');const U=W[1],V=W[2],Db=Y[1].map((u,i)=>v[0]*u+v[1]*X[i]),DQ=Y[2].map(u=>v[0]*u);
 const dg=[[2*dot(U,Db),P*(dot(V,Db)+dot(U,DQ)),2*P*P*dot(V,DQ)],[2*z[1]*U[2],P*z[1]*V[2],0]],i=metrics.length;metrics.push([E,f,G,ds]);rows.push({x:s/L,y:(i%Q)/Q,time:0,g:[L*L*E,L*f,G]});jv.push(dg);
 if(curves){const v=F.obs(W,g);maxC=Math.max(maxC,v.C);minSupport=Math.min(minSupport,dot(v.N,[W[0][0],W[0][1],W[0][2]-2.4]));}
 }
 const m={b:a.b,o:{Q},rows},S=E.assemble(m,0),fixed=new Float64Array(S.ng);for(let i=0;i<n;i++)fixed[i]=st[Math.floor(i/Q)]/L;
 const trial=E.cg(S,S.apply(fixed).map(u=>-u),i=>i>=Q&&i<n-Q,750),u=trial.x;
 for(let i=0;i<n;i++)u[i]+=fixed[i];const cap=dot(u,S.apply(u));
 for(let i=0;i<st.length-1;i++){const ds=st[i+1]-st[i],area=ds/(2*Q);
 for(let j=0;j<Q;j++){const k=(j+1)%Q,l=i*Q+j,h=l+Q,v=i*Q+k,r=v+Q;
 const tri=(ids,us,uy)=>{for(const id of ids){const [e,f,g,d]=metrics[id],a=(g*us-f*uy)/(d*d),b=(e*uy-f*us)/(d*d),energy=d*(a*us+b*uy);
 for(let k=0;k<2;k++){const [E,F,G]=jv[id][k],trace=(g*E-2*f*F+e*G)/(d*d);gradA[k]+=area*d*trace/2;gradC[k]+=area/3*(trace*energy/2-d*(a*a*E+2*a*b*F+b*b*G));}}};
 tri([l,h,r],(u[h]-u[l])/ds,(u[r]-u[h])*Q);tri([l,r,v],(u[r]-u[v])/ds,(u[v]-u[l])*Q);
 }}
 return {area:S.area,cap,gradA,gradC,CD0:maxC*a.actual.D0,support:minSupport,cg:trial.residual};
}
function solve(d,ref,widths,guess=[0,0]){
 let x=guess.slice(),hist=[];for(let k=0;k<8;k++){const r=evaluate(d,widths,x),v=r.area/ref.area-1,w=r.cap/ref.cap-1,
 [a,b]=r.gradA.map(z=>z/ref.area),[c,e]=r.gradC.map(z=>z/ref.cap),det=a*e-b*c,loss=Math.hypot(v,w);hist.push([k,...x,v,w,det]);
 if(loss<1e-11||Math.abs(det)<1e-10)break;const px=(b*w-e*v)/det,py=(c*v-a*w)/det;let yes=false;for(let f=1;f>=1/64;f/=2){const y=[x[0]+f*px,x[1]+f*py];if(Math.max(...y.map(Math.abs))>.035)continue;const z=evaluate(d,widths,y);
 if(Math.hypot(z.area/ref.area-1,z.cap/ref.cap-1)<loss){x=y;yes=true;break;}}
 if(!yes)break;}
 const r=evaluate(d,widths,x,true);return {x,history:hist,relativeArea:r.area/ref.area-1,relativeUnitCapacity:r.cap/ref.cap-1,CD0:r.CD0,support:r.support};
}
module.exports={data,evaluate,solve};

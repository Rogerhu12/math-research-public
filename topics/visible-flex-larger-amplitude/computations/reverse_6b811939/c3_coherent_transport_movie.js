'use strict';
// A single Cartesian map for all phases of the repaired C3 body.
// Scalars in A are common in the material chart, transported by a spatially
// constant rotation. Both A and B vanish to order two on the two cap rims.
const Field=require('./c3_marked_cartesian_collocation');
const Phase=require('./c3_direct_geometric_phase');
const Solve=require('./c3_frozen_arc_refine');
const PI=Math.PI, TAU=2*PI/3;
const dot=(u,v)=>u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const rot=(u,h)=>[Math.cos(h)*u[0]-Math.sin(h)*u[1],Math.sin(h)*u[0]+Math.cos(h)*u[1],u[2]];
const form=y=>[dot(y[1],y[1]),dot(y[1],y[2]),dot(y[2],y[2])];
const delta=(t,E,F,G)=>{const [e,f,g]=t,det=e*g-f*f,a=E/e;return [a,Math.SQRT2*(F-f*a)/Math.sqrt(det),(e*G-2*f*F+f*f*a)/det];};
function deformation(y,cols,x){const Y=y.map(v=>v.slice());for(const [i,J] of cols)if(x[i])for(let k=0;k<6;k++)for(let a=0;a<3;a++)Y[k][a]+=x[i]*J[k][a];return Y;}
function radialGrid(b,N,full=false){const st=full?b.st:Array.from({length:N+1},(_,i)=>b.L*i/N);return [...new Set([...st,b.mark,0,b.L])].sort((a,c)=>a-c);}
function parts(J,K,M){const a=Field.dims(J,K,true),b=Field.dims(J,K,false);return {a,b,na:a.length,nb:b.length,n:a.length+M*b.length};}
function prepare(b,geom,opts={}){
 const o={N:32,Q:18,J:2,K:7,M:2,lambda:1,cw:7,cdGoal:9.8,phases:[0,.25,.5,.75,1],...opts};
 if(o.phases[0]!==0||!(o.D>0)||o.Q%2)throw Error('Provide initial phase, empirical reference diameter and even angular count');
 const {a,b:bb,na,nb,n}=parts(o.J,o.K,o.M),st=radialGrid(b,o.N,o.full),pts=[];
 for(const s of st){const ck=Phase.clock(geom,s);for(let j=0;j<o.Q;j++){const p=TAU*j/o.Q,A=Field.col(s,p,0,b.L,b.mark,o.K,a),B=Field.col(s,p,0,b.L,b.mark,o.K,bb);
 const ph=o.phases.map(u=>{const h=PI*u/3,z=ck.at(p+h).v,y=[z.X,z.U,z.V,z.ss,z.sp,z.pp];
return {u,h,y:y.map(v=>rot(v,-h))};});
 pts.push({s,p,j,A,B,ph,t0:form(ph[0].y)});}}
 const weights=o.phases.map((u)=>Array.from({length:o.M},(_,i)=>bb.map((mode)=>{if(!u)return 0;const even=!!mode[3]===(mode[1]===2),w=even?1-Math.cos((i+1)*Math.PI*u):Math.sin((i+1)*Math.PI*u);return w;})));
 return {b,o,pts,n,na,nb,st,weights};}
function normRow(t,U,V,Ds,Dp){return delta(t,2*dot(U,Ds),dot(U,Dp)+dot(V,Ds),2*dot(V,Dp));}
function evaluate(m,x,linear=false){const {n,o}=m,H=linear?Array.from({length:n},()=>new Float64Array(n)):null,bvec=linear?new Float64Array(n):null;
 const phases=o.phases.map(u=>({u,g:0,gAt:null,C:m.b.capC,cAt:null,area:Infinity,det:Infinity,support:Infinity,sq:0}));let loss=0,rsq=0,crsq=0;const limit=o.cdGoal/o.D;
 for(const pt of m.pts){const A=Array.from({length:6},()=>[0,0,0]);for(const [id,J] of pt.A)if(x[id])for(let v=0;v<6;v++)for(let dim=0;dim<3;dim++)A[v][dim]+=x[id]*J[v][dim];
 const Y0=pt.ph[0].y.map((r,v)=>r.map((y,d)=>y+A[v][d])),target=form(Y0);
 for(let k=0;k<pt.ph.length;k++){const s=pt.ph[k],h=(o.lambda-1)*s.h,Y=s.y.map((r,v)=>{const a=rot(A[v],h);return r.map((y,d)=>y+a[d]);});
 for(const [id,J] of pt.B){let w=0;for(let l=0;l<o.M;l++)w+=m.weights[k][l][id]*x[m.na+m.nb*l+id];if(w)for(let v=0;v<6;v++)for(let d=0;d<3;d++)Y[v][d]+=w*J[v][d];}
 const actual=Field.obs(Y,target),t=form(Y),r=delta(pt.t0,t[0]-target[0],t[1]-target[1],t[2]-target[2]),rr=dot(r,r),w=1+28*actual.gram**2,cr=o.cw*Math.max(0,actual.C-limit),report=phases[k];loss+=w*rr+cr*cr;rsq+=dot(actual.j,actual.j)+actual.j[1]**2;crsq+=cr*cr;report.sq+=dot(actual.j,actual.j)+actual.j[1]**2;
 if(actual.gram>report.g){report.g=actual.gram;report.gAt=[pt.s,pt.p];}if(actual.C>report.C){report.C=actual.C;report.cAt=[pt.s,pt.p];}
 report.area=Math.min(report.area,actual.area);report.det=Math.min(report.det,actual.det);report.support=Math.min(report.support,dot(actual.N,[Y[0][0],Y[0][1],Y[0][2]-2.4]));
 if(!linear)continue;const curvature=cr?Field.directions(Y,actual,target):null,dr=[],u=rot(Y[1],-h),v=rot(Y[2],-h),du=u.map((a,i)=>a-Y0[1][i]),dv=v.map((a,i)=>a-Y0[2][i]);
 for(const [id,V] of pt.A){const row=normRow(pt.t0,du,dv,V[1],V[2]);dr.push([id,row,curvature?o.cw*curvature(V.map(z=>rot(z,h)))[3]:0]);}
 const br=pt.B.map(([id,V])=>[id,normRow(pt.t0,Y[1],Y[2],V[1],V[2]),curvature?o.cw*curvature(V)[3]:0]);
 for(let l=0;l<o.M;l++)for(const [id,row,dc] of br){const t=m.weights[k][l][id];if(t)dr.push([m.na+l*m.nb+id,row.map(v=>t*v),dc*t]);}
 for(let a=0;a<dr.length;a++){const [id,row,c]=dr[a],hr=H[id];bvec[id]-=w*dot(row,r)+c*cr;for(let l=0;l<=a;l++){const [j,v,cv]=dr[l];hr[j]+=w*dot(row,v)+c*cv;}}}}
 const count=m.pts.length*o.phases.length;for(const p of phases){p.rms=Math.sqrt(p.sq/m.pts.length);delete p.sq;}
 return {loss:loss/count,rms:Math.sqrt(rsq/count),curvatureLoss:crsq/count,g:Math.max(...phases.map(p=>p.g)),C:Math.max(...phases.map(p=>p.C)),minArea:Math.min(...phases.map(p=>p.area)),minDet:Math.min(...phases.map(p=>p.det)),phases,...(linear?{H,b:bvec}:{})};}
function fit(m,steps=10,x=Array(m.n).fill(0),emit=()=>{}){
 let mu=.0008,r=evaluate(m,x),initial=r,history=[];for(let it=0;it<steps;it++){const J=evaluate(m,x,true);let ok=false;
 for(let k=0;k<4&&!ok;k++){const d=Solve.factor(J.H,m.n-1,mu)(J.b),top=Math.min(1,.025/Math.max(1e-12,...d.map(Math.abs)));
 for(let f=top;f>=top/32;f/=2){const w=x.map((v,i)=>v+f*d[i]);let q;try{q=evaluate(m,w);}catch{continue;}if(q.loss<r.loss*(1-1e-8)&&q.minArea>.65){x=w;r=q;mu=Math.max(.000001,mu*.5);history.push([it,f,q.loss,q.rms,q.g,q.C*m.o.D]);emit(history.at(-1));ok=true;break;}}if(!ok)mu*=6;}
 if(!ok)break;}return {x,history,initial,final:r};}
module.exports={parts,prepare,fit,evaluate,deformation,form,rot,radialGrid};
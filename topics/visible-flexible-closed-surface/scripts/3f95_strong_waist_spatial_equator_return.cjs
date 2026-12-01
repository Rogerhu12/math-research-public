'use strict';
// Return the two independently integrated wings to the literal R447 zero exterior.
// The only new position lies on the outer charts, v > inner, above taper .21.
const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs');
const PI=Math.PI,D=.045,p=1.12**4,eps=.0025,zz=v=>v*v-D*v+2*D**2/7;
function advance(model,start,Y,end){const steps=Math.ceil(Math.abs(end-start)/.0008),h=steps?(end-start)/steps:0;let [P,B]=Y; const d=(v,p,b)=>{const g=C.radial(v,model.beta,p,b);return [g.Pv,g.barv];};
 for(let i=0;i<steps;i++){const x=start+i*h,[a,b]=d(x,P,B),[c,e]=d(x+h/2,P+h*a/2,B+h*b/2),[f,k]=d(x+h/2,P+h*c/2,B+h*e/2),[g,j]=d(x+h,P+h*f,B+h*k);P+=h*(a+2*c+2*f+g)/6;B+=h*(b+2*e+2*k+j)/6;}return[P,B];}
function shape(model,v,P,B){
 const beta=model.beta,w=Math.sqrt(2-v*v),y=v*w,yp=2*(1-v*v)/w,ypp=2*v*(1-v*v)/w**3-4*v/w,ry=.75+6*beta*y**5,r=1.12+.75*y+beta*y**6,rv=ry*yp,rw=ry*ypp+30*beta*y**4*yp**2;
 const f=zz(v),fp=2*v-D,be=f/fp,al=2*f/fp**2,Pv=8*(rv*al-rw*be)*B/r;
 const x=(v-.806)/.1,q=Math.max(0,1-x*x),cap=.0005;return {
 r:[r+cap*q**3,rv-60*cap*x*q*q,rw+(q?cap*(-6+36*x*x-30*x**4)/.01:0)],
 z:[1.25*(zz(1)-f),-1.25*fp,-2.5],
 b:[-1.25*p*f*B,-1.25*p*fp*P,-1.25*p*(2*P+fp*Pv)],
 c:[p*(r*P+8*rv*be*B)/3,3*p*rv*P,3*p*(rw*P+rv*Pv)]};
}
function baseRow(model,v,Y,sgn,t,degree){if(v<.209999999999)throw Error('outer shoulder amplitude is not one');const q=shape(model,v,...Y),h=PI*t/3,rows=[];
 for(let j=0;j<3;j++){const [X,Y,Z]=Array.from({length:3},()=>new Float64Array(2*degree+1));
 const xy=(amp,k,ph)=>{let n=2*Math.abs(k)-1,s=Math.sign(k);X[n]+=amp*Math.cos(ph);X[n+1]-=s*amp*Math.sin(ph);Y[n]+=amp*Math.sin(ph);Y[n+1]+=s*amp*Math.cos(ph);};
 const a=-3*eps*q.b[j],b=eps*q.b[j];xy(q.r[j],1,0);xy((a+b)/2,4,-3*h);xy((a-b)/2,-2,3*h);
 Z[0]=-sgn*q.z[j];Z[5]=-sgn*eps*q.c[j]*Math.cos(3*h);Z[6]=-sgn*eps*q.c[j]*Math.sin(3*h);
 rows.push([X,Y,Z]);}
 return rows;
}
function blendRows(delta,x,h){const pol=[[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]];
 return Array.from({length:3},(_,der)=>Array.from({length:3},(_,j)=>{const out=new Float64Array(delta[0][j].length);
 for(let i=0;i<3;i++){let w=0;for(let a=5;a>=der;a--)w=w*x+pol[i][a]*(der===2?a*(a-1):der===1?a:1);w*=h**(i-der);
 for(let k=0;k<out.length;k++)out[k]+=w*delta[i][j][k];}return out;}));}
function prepare(f,inner=.21){if(inner<.21||inner>=f.end)throw Error('out-of-domain patch');const y=[f.rows[f.cells].P,f.rows[f.cells].bar],newr=C.evaluateRows(f,f.end),old=baseRow(f.model,f.end,y,f.sgn,f.t,f.degree);
 const delta=newr.map((r,d)=>r.map((a,j)=>a.map((x,k)=>x-old[d][j][k])));
 return {f,inner,delta};}
function row(q,v,Y){const {f,inner,delta}=q;if(v>=f.end)return C.evaluateRows(f,v);
 const a=baseRow(f.model,v,Y,f.sgn,f.t,f.degree);if(v<=inner)return a;
 const b=blendRows(delta,(v-inner)/(f.end-inner),f.end-inner);return a.map((r,d)=>r.map((arr,j)=>arr.map((x,k)=>x+b[d][j][k])));}
function sampler(vrows,n,offset=.317){const d=(v,w)=>v[0]*w[0]+v[1]*w[1]+v[2]*w[2];
 let peak=0,curv=0,lowest=Infinity,where=[],kw=[],branch=Infinity,branchAt=[];for(let j=0;j<n;j++){const u=2*PI*(j+offset)/n,kmax=(vrows[0].r[0][0].length-1)/2,ang=[];for(let k=0;k<=kmax;k++)ang.push([Math.cos(k*u),Math.sin(k*u)]);
 for(const {r,g,v} of vrows){const six=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]].map(([n,dd])=>r[n].map(c=>{let x=dd?0:c[0];for(let k=1;k<=kmax;k++){const ca=ang[k][0],sa=ang[k][1],a=c[2*k-1],b=c[2*k];x+=dd===0?a*ca+b*sa:dd===1?k*(b*ca-a*sa):-k*k*(a*ca+b*sa);}return x;}));
 const [,V,U,A,B,Cc]=six,E=d(V,V),F=d(V,U),G=d(U,U),det=E*G-F*F,area=Math.sqrt(det),normal=[V[1]*U[2]-V[2]*U[1],V[2]*U[0]-V[0]*U[2],V[0]*U[1]-V[1]*U[0]].map(x=>x/area);
 const e=E/g.e**2-1,h=G/g.f**2-1,ff=F/(g.e*g.f),err=(Math.abs(e+h)+Math.hypot(e-h,2*ff))/2;
 const L=d(A,normal),M=d(B,normal),N=d(Cc,normal),tr=(G*L-2*F*M+E*N)/det,kg=(L*N-M*M)/det,disc=Math.sqrt(Math.max(0,tr*tr-4*kg)),K=(Math.abs(tr)+disc)/2;
 if(err>peak){peak=err;where=[v,u];}if(K>curv){curv=K;kw=[v,u];}lowest=Math.min(lowest,det);if(g.K>.0001 && (Math.abs(tr)-disc)/2<branch){branch=(Math.abs(tr)-disc)/2;branchAt=[v,u,g.K];}
 }}return{peak,curv,lowest,where,kw,branch,branchAt};}
function observe(q,N,M){let x=1,Y=[0,q.f.model.bar];const rows=[];for(let j=0;j<=N;j++){const v=q.inner+(1-q.inner)*(1-j/N);Y=advance(q.f.model,x,Y,v);rows.push({g:C.radial(v,q.f.model.beta,...Y),v,r:row(q,v,Y)});x=v;}return sampler(rows,M);}
module.exports={advance,shape,baseRow,blendRows,prepare,row,observe,sampler};
if(require.main===module){const m=C.shooting(),[inner=.21,end=.82,N=128,M=42,degree=53,cells=40]=process.argv.slice(2).map(Number);for(const t of [0,.25,.5,.75,1])for(const sgn of [-1,1]){
 const f=C.produce(m,t,sgn,{end,N,M,degree,cells,sub:8}),b=prepare(f,inner);console.log(JSON.stringify({t,sgn,inner,end,N,M,degree,cells,...observe(b,113,149)}));}}

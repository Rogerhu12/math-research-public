"use strict";
const fs=require('fs'),path=require('path'),crypto=require('crypto'),hash=s=>crypto.createHash('sha256').update(s).digest('hex');
function shapeGradient(D,W,coneWeight=0){
 const {x,y,m}=D,{points,tangents,records}=W,nx=x.length,ny=y.length;
 const Z=()=>[0,0],gp=x.map(()=>y.map(Z)),gu=x.map(()=>y.map(Z));
 const dot=(a,b)=>a.reduce((s,q,i)=>s+q*b[i],0),left=y.findIndex(q=>Math.abs(q-.0046172)<1e-12),right=y.findIndex(q=>Math.abs(q-.0050828)<1e-12);
 const dRule=i=>{const ids=i===0?[0,1,2]:i===nx-1?[nx-3,nx-2,nx-1]:[i-1,i,i+1];return ids.map((k,j)=>{const a=ids[(j+1)%3],b=ids[(j+2)%3];return [k,(2*x[i]-x[a]-x[b])/((x[k]-x[a])*(x[k]-x[b]))];});};
 const d=x.map((q,i)=>dRule(i)),dd=d.map(row=>row.map(([k],j)=>[k,2/((x[k]-x[row[(j+1)%3][0]])*(x[k]-x[row[(j+2)%3][0]]))])),arr=[],gc=x.map(()=>new Float64Array(ny));
 for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){if(j>left&&j<right)continue;
 const U=tangents[i][j],V=[0,1,2].map(k=>d[i].reduce((s,[a,b])=>s+b*points[a][j][k],0));
 const [e,f,g]=m[j][i],s=g-f*f/e,phi=f/e,re=(dot(V,V)-e)/e,rf=(dot(V,U)-f-f*re)/Math.sqrt(e*s),rg=(dot(U,U)-g-phi*(2*(dot(V,U)-f)-f*re))/s;
 const peak=(Math.abs(re+rg)+Math.hypot(re-rg,2*rf))/2,wx=(x[Math.min(nx-1,i+1)]-x[Math.max(0,i-1)])/2,wy=(y[Math.min(ny-1,j+1)]-y[Math.max(0,j-1)])/2,w=wx*wy*(1+Math.min(64,(peak/7e-5)**2));
 const tG=rg/s,tF=2*rf/Math.sqrt(e*s)-2*phi*tG,tE=(re-2*f*rf/Math.sqrt(e*s)+phi*f*tG)/e;
 if(coneWeight&&D.kg[i][j]>.001){const R=m[j][i],z=V[2],zz=U[2],a=dd[i].reduce((s,[k,b])=>s+b*points[k][j][2],0),b=d[i].reduce((s,[k,p])=>s+p*tangents[k][j][2],0),c=W.seconds[i][j][2],
   h=[a,b,c].map((v,k)=>v-R[5+2*k]*z-R[6+2*k]*zz),sg=Math.sign(h[2])||1,aa=sg*h[0]/e,bb=sg*(h[1]-phi*h[0])/Math.sqrt(e*s),cc=sg*(h[2]-2*phi*h[1]+phi**2*h[0])/s;
  const lambda=(aa+cc-Math.hypot(aa-cc,2*bb))/2,loss=Math.max(0,D.kg[i][j]/9.03-lambda);
  if(loss){const phi2=.5*Math.atan2(2*bb,aa-cc)+Math.PI/2,by=Math.sin(phi2)/Math.sqrt(s),bx=Math.cos(phi2)/Math.sqrt(e)-phi*by,cs=[bx*bx,2*bx*by,by*by],g0=cs.reduce((p,q,k)=>p+q*R[5+2*k],0),g1=cs.reduce((p,q,k)=>p+q*R[6+2*k],0),amp=-sg*coneWeight*wx*wy*loss;
   for(const [k,p] of dd[i])gp[k][j][1]+=amp*cs[0]*p;
   for(const [k,p] of d[i]){gu[k][j][1]+=amp*cs[1]*p;gp[k][j][1]-=amp*g0*p;}
   gc[i][j]+=amp*cs[2];gu[i][j][1]-=amp*g1;
  }}
 for(let k=0;k<2;k++){const q=w*(2*tE*V[k+1]+tF*U[k+1]);for(const [a,b] of d[i])gp[a][j][k]+=b*q;gu[i][j][k]+=w*(2*tG*U[k+1]+tF*V[k+1]);}
 }
 for(let i=0;i<nx;i++)for(let side=0;side<2;side++){
 const v=records[2*i+side].control,j0=side?right:left,edge=side?ny-1:0,dir=side?1:-1,ids=Array.from({length:Math.abs(edge-j0)+1},(_,k)=>j0+dir*k),lengthY=ids.length,n=v.length,l=Math.abs(y[edge]-y[j0]),du=Array.from({length:n-1},(_,k)=>Math.abs(y[ids[2*k+2]]-y[ids[2*k]])),w=Array(lengthY).fill(0),omega=Array(n).fill(0),z=ids.map(j=>tangents[i][j][2]/m[j][i][3]),yy=ids.map(j=>Math.sqrt(Math.max(.01,1-(tangents[i][j][0]/m[j][i][3])**2-(tangents[i][j][2]/m[j][i][3])**2)));
 for(let h=0;h<n-1;h++){w[2*h]+=du[h]/6;w[2*h+1]+=du[h]*2/3;w[2*h+2]+=du[h]/6;omega[h]+=du[h]/2;omega[h+1]+=du[h]/2;}
 const P=ids.map(j=>gp[i][j].slice()),U=ids.map(j=>gu[i][j].slice());
 for(let j=lengthY-3;j>=0;j-=2){const h=dir*du[j/2];for(let k=0;k<2;k++){const a=P[j+1][k],b=P[j+2][k];U[j][k]+=h*(5*a/24+b/6);U[j+1][k]+=h*(a/3+2*b/3);U[j+2][k]+=h*(-a/24+b/6);P[j][k]+=a+b;}}
 function adj(a){const b=Array(n).fill(0);let s=a.at(-1);for(let j=n-2;j>=0;j--){const t=a[2*j+1],h=du[j];b[j]+=h*(s/2+3*t/8);b[j+1]+=h*(s/2+t/8);s+=t+a[2*j];}return b;}
 const grad=adj(U.map((q,j)=>m[ids[j]][i][3]*(q[1]-z[j]*q[0]/yy[j])+gc[i][ids[j]]*m[ids[j]][i][4]));for(let k=0;k<ids.length;k++){const h=dir*gc[i][ids[k]]*m[ids[k]][i][3];if(k%2){grad[(k-1)/2]+=.5*h;grad[(k+1)/2]+=.5*h;}else grad[k/2]+=h;}const a0=omega,a1=adj(ids.map((k,j)=>w[j]*m[k][i][3])),a2=adj(ids.map((k,j)=>w[j]*m[k][i][3]*z[j]/yy[j]));
 // Restrict the tangent space to true signs and bounded curvature while retaining both endpoint moments.
 const slack=v.map((q,j)=>{if(!j||j===n-1)return 0;let k=ids[2*j],p=D.guard[i][k]>-.00006?Math.abs(q)*.7:8.9;
 return Math.max(0,Math.min(.85,8.9-Math.abs(q),p))**2;});
 const cov=[a0,a1,a2].map(row=>row.map((q,j)=>q/omega[j])),wgt=slack.map((v,j)=>v*omega[j]),orth=[];
 for(const c of cov){const a=c.slice();for(const b of orth){const h=dot(a.map((q,j)=>q*wgt[j]),b);for(let j=0;j<n;j++)a[j]-=h*b[j];}
 const h=Math.sqrt(dot(a.map((q,j)=>q*wgt[j]),a));if(h>1e-16)orth.push(a.map(q=>q/h));}
 const b=grad.map((q,j)=>-q/omega[j]);for(const a of orth){const h=dot(b.map((q,j)=>q*wgt[j]),a);for(let j=0;j<n;j++)b[j]-=h*a[j];}
 const step=b.map((q,j)=>q*slack[j]);arr.push({step,base:v,slack,i,side});
 }
 const mx=Math.max(...arr.map(a=>Math.max(...a.step.map((q,j)=>Math.abs(q)/(Math.sqrt(a.slack[j])||1)))));
 return arr.map(a=>a.step.map(q=>q/(mx||1)));
}
function target(X,Y){
 const S=ref.source(),R=Array.from({length:X.length},()=>Y.map(()=>new Float64Array(11)));
 for(let h=0;h<48;h++){const p=atlas.nativePhase(S,h*Math.PI/48,Y,4,5);for(let i=0;i<X.length;i++){
  const B=p.sample(X[i]);for(let j=0;j<Y.length;j++){const [,V,U,A,Bx,C]=B[j],q=R[i][j],products=[dot(V,V),dot(V,U),dot(U,U),dot(A,C),dot(Bx,Bx),dot(A,V),dot(A,U),dot(Bx,V),dot(Bx,U),dot(C,V),dot(C,U)];for(let l=0;l<11;l++)q[l]+=products[l]/48;}
 }}
 const kg=X.map(()=>Array(Y.length)),m=Y.map((y,j)=>X.map((x,i)=>{const q=R[i][j],[e,f,g]=q,det=e*g-f*f,sub=(a,b,c,d)=>(g*a*c-f*(a*d+b*c)+e*b*d)/det;
  kg[i][j]=(q[3]-q[4]-sub(q[5],q[6],q[9],q[10])+sub(q[7],q[8],q[7],q[8]))/det;
  return [e,f,g,Math.sqrt(g),q[10]/Math.sqrt(g),...[[q[5],q[6]],[q[7],q[8]],[q[9],q[10]]].flatMap(([u,v])=>[(g*u-f*v)/det,(e*v-f*u)/det])];
 }));return {x:X,y:Y,m,kg};
}
function build(){
 const file='3f95_strong_unequal_packet_stencil_cooriented_wings.cjs',raw=fs.readFileSync(path.join(__dirname,file),'utf8');
 if(hash(raw)!=='cb2a7f396a9d691c9c6f54e5611551fe2675410ff786443ee42a32fafa0b3678')throw Error('stencil source');
 const start=raw.indexOf("module.exports=Function(");
 if(start<0)throw Error('source return');
 let s=Function('module','require','__dirname',raw.slice(0,start)+'return complete;')({},require,__dirname);
 if(hash(s)!=='2b1040178acf3c9da74c2cc66a38107ff67cac892b7e210ee439a0a4f08c0f86')throw Error('raw field');
 function once(a,b){if(s.split(a).length!==2)throw Error(a);s=s.replace(a,b);}
 once('const sol=fit({',"const sol=options.given?(()=>{const v=options.given[2*i+side],z=[T[2]];for(let j=0;j<v.length-1;j++){const x=z.at(-1),h=ys[2*j+2]-ys[2*j];z.push(x+h*(3*v[j]+v[j+1])/8,x+h*(v[j]+v[j+1])/2);}return {z,v,min:0,max:0,alpha:0,cross:[0,0]};})():fit({");
 once('function center(nx,nfit)',shapeGradient.toString()+'\nfunction center(nx,nfit)');
 const a=s.indexOf('function target(X,Y){'),b=s.indexOf('function make(nx=64',a);
 if(a<0||b<0)throw Error('metric source');
 s=s.slice(0,a)+target.toString()+'\n'+s.slice(b);
 once(' function phase(t,opt={}){',' let baseline=null;function phase(t,opt={}){');
 once('  for(let z=0;z<=widths.length;z++){','  if(baseline&&baseline.t===t)w=baseline.w;else for(let z=0;z<=widths.length;z++){');
 once('  const rows=X.map',"  baseline={t,w};if(opt.shapeAlpha){const direction=shapeGradient({...D,guard:kg},w,opt.coneWeight||0),given=w.records.map((r,k)=>r.control.map((v,j)=>v+opt.shapeAlpha*direction[k][j]));w=smoothCappedWings(D,v,ajet4,{kg,grid,cap:8.9,given});}\n"+'  const rows=X.map');
 if(hash(s)!=='ecc6084a41072573e29299333e16ff8d4bd2b328ad2bda8359077384fa023a30')throw Error('assembled physical field');
 return Function('module','require','__dirname',s+'\nreturn module.exports;')({},require,__dirname);
}
module.exports=build();

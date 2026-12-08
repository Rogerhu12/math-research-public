'use strict';
const P=require('./c3_polar_pair_redesign'),{FFT}=require('./r389_receiver_core');
const dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2],cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]];
const ranges=[[0,.065],[0,.15],[.025,.24],[.09,.35],[.18,.49],[.28,.59],[.38,.69],[.46,.77],[.55,.86],[.65,.95],[.75,1],[.86,1],[.945,1]];
function bump(u,n){const v=u*(1-u),p=1-2*u;return n===0?64*v**3:n===1?192*v*v*p:384*v*(p*p-v);}
function prep(x,read,o={}){
 const Q=o.Q||64,ft=new FFT(Q),r=[],g=P.setup({q:Q,rad:o.rad||56,steps:o.steps||96,N:120,wave:true,collect:v=>{for(const b of v)r.push({s:b.s,base:b.y});}},read)(x),n=r.length,L=r.at(-1).s,cs=Array.from({length:Q},(_,j)=>[Math.cos(2*Math.PI*j/Q),Math.sin(2*Math.PI*j/Q)]),J=6;
 for(const row of r){const op=(n,k)=>[0,1,2].map(i=>ft.op(row.base.map(z=>z[n][i]),k)),dq=op(0,1),sq=op(1,1),qq=dq.map(z=>ft.op(z,1));row.U=row.base.map((v,j)=>[v[1],dq.map(a=>a[j]),v[2],sq.map(a=>a[j]),qq.map(a=>a[j])]);}
 let dirs=o.dirs||ranges.map(([a,b])=>{const mid=L*(a+b)/2,row=r.reduce((a,b)=>Math.abs(a.s-mid)<Math.abs(b.s-mid)?a:b);let cr=0,cz=0;for(let j=0;j<Q;j++){const n=cross(row.U[j][0],row.U[j][1]),nn=Math.hypot(...n);cr+=(n[0]*cs[j][0]+n[1]*cs[j][1])/nn;cz+=n[2]/nn;}const z=Math.hypot(cr,cz);return [cr/z,cz/z];});
 const harmon=Array.from({length:Q},(_,j)=>Array.from({length:J},(_,m)=>{const th=2*Math.PI*j/Q,k=3*m,c=Math.cos(k*th);return [c,-k*Math.sin(k*th),-k*k*c];}));
 const station=(s)=>{const a=[];ranges.forEach(([l,u],i)=>{const t=(s/L-l)/(u-l);if(!(t>0&&t<1))return;const w=L*(u-l);a.push([i,...[0,1,2].map(n=>bump(t,n)*w**(2-n)/24),...dirs[i]]);});return a;};for(const a of r)a.part=station(a.s);
 function direction(k,j,m){const [i,b,bs,bss,cr,cz]=k,[c,g,gg]=harmon[j][m],[ox,oy]=cs[j];
 return [[bs*cr*c*ox,bs*cr*c*oy,bs*cz*c],[b*cr*(g*ox-c*oy),b*cr*(g*oy+c*ox),b*cz*g],[bss*cr*c*ox,bss*cr*c*oy,bss*cz*c],[bs*cr*(g*ox-c*oy),bs*cr*(g*oy+c*ox),bs*cz*g],[b*cr*((gg-c)*ox-2*g*oy),b*cr*((gg-c)*oy+2*g*ox),b*cz*gg]];}
 const nctrl=J*ranges.length;
 function field(z,linearize=false){const H=linearize?Array.from({length:nctrl},()=>new Float64Array(nctrl)):null,b=linearize?new Float64Array(nctrl):null,T=o.target||9.92/g.w.D;
 let C=0,loss=0,act=0,csites=[],maxdisp=0;for(const row of r)for(let j=0;j<Q;j++){const jets=row.U[j].map(x=>x.slice()),spt=[];let dr=0,dz=0;
 for(const k of row.part)for(let m=0;m<J;m++){const i=k[0]*J+m,val=z[i],v=direction(k,j,m);dr+=val*k[1]*k[4]*harmon[j][m][0];dz+=val*k[1]*k[5]*harmon[j][m][0];
 if(val!==0)for(let n=0;n<5;n++)for(let d=0;d<3;d++)jets[n][d]+=val*v[n][d];if(linearize)spt.push([i,v]);}maxdisp=Math.max(maxdisp,Math.hypot(dr,dz));
 const [u,v,a,bv,c]=jets,E=dot(u,u),F=dot(u,v),G=dot(v,v),det=E*G-F*F,N=cross(u,v).map(x=>x/Math.sqrt(det)),ell=dot(N,a),m=dot(N,bv),n=dot(N,c);
 const d0=1/Math.sqrt(E),d1=1/Math.sqrt(G-F*F/E),d2=-d1*F/E,S=ell/E,B=d0*(d2*ell+d1*m),D=d2*d2*ell+2*d2*d1*m+d1*d1*n,mean=(S+D)/2,rad=Math.hypot((S-D)/2,B),phi=.5*Math.atan2(2*B,S-D);
 for(let h=0;h<2;h++){const kap=mean+(h?-rad:rad),val=Math.abs(kap),price=val-T;if(val>C){C=val;csites=[row.s,j,Q];}if(price<=0)continue;
 const w=1;loss+=w*price*price;act++;if(!linearize)continue;
 const angle=phi+h*Math.PI/2,vs=d0*Math.cos(angle)+d2*Math.sin(angle),vq=d1*Math.sin(angle),T1=u.map((v1,k)=>vs*v1+vq*v[k]),T2=a.map((v,k)=>vs*vs*v+2*vs*vq*bv[k]+vq*vq*c[k]),p=dot(u,T2),q=dot(v,T2),gu=(G*p-F*q)/det,gv=(E*q-F*p)/det;
 const dl=[N.map((a,d)=>-gu*a-2*kap*vs*T1[d]),N.map((a,d)=>-gv*a-2*kap*vq*T1[d]),N.map(a=>a*vs*vs),N.map(a=>a*2*vs*vq),N.map(a=>a*vq*vq)];
 let jac=spt.map(([i,v])=>[i,Math.sign(kap)*v.reduce((s,v,k)=>s+dot(dl[k],v),0)]);for(let [i,di] of jac){b[i]-=di*w*price;for(let [j,dj] of jac)H[i][j]+=w*di*dj;}}
 }
 return {C,loss:loss/(n*Q),act,csites,maxdisp,H,b};}
 function local(z){return (s,LL,angles,world)=>{const active=station(s);for(const [j,q] of angles.entries()){const [ox,oy]=[Math.cos(q),Math.sin(q)];for(const k of active){let c=0;for(let m=0;m<J;m++)c+=z[k[0]*J+m]*Math.cos(3*m*q);
 for(let d=0;d<3;d++){const v=c*k[1+d];world[j][d][0]+=v*k[4]*ox;world[j][d][1]+=v*k[4]*oy;world[j][d][2]+=v*k[5];}}}};}
 return {field,dirs,local,nctrl,count:n*Q,base:g.w,rows:r,direction,J};}
function solve(A,b){const n=b.length;for(let i=0;i<n;i++){let k=i;for(let j=i+1;j<n;j++)if(Math.abs(A[j][i])>Math.abs(A[k][i]))k=j;[A[i],A[k]]=[A[k],A[i]];[b[i],b[k]]=[b[k],b[i]];for(let j=i+1;j<n;j++){const t=A[j][i]/A[i][i];for(let k=i;k<n;k++)A[j][k]-=t*A[i][k];b[j]-=t*b[i];}}for(let i=n-1;i>=0;i--){for(let j=i+1;j<n;j++)b[i]-=A[i][j]*b[j];b[i]/=A[i][i];}return b;}
function fit(x,read,opts={}){const A=prep(x,read,opts);let z=Array(A.nctrl).fill(0),logs=[];for(let it=0;it<(opts.iters||12);it++){const b=A.field(z,true),D=b.H.map((v,i)=>v[i]),l=.04;for(let i=0;i<z.length;i++)b.H[i][i]+=l*(1+D[i]);const v=solve(b.H,b.b);let hit=false;for(const f of [1,.5,.25,.125]){let trial=z.map((a,i)=>Math.max(-.9,Math.min(.9,a+f*v[i]))),g=A.field(trial);if(g.loss<b.loss*(1-1e-7)){z=trial;delete g.H;delete g.b;logs.push(g);hit=true;break;}}if(!hit||b.loss<1e-15)break;}return {z,dirs:A.dirs,logs,target:opts.target||9.92/A.base.D};}
module.exports={prep,fit,solve};

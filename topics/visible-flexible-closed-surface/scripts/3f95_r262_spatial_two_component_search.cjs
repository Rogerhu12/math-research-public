'use strict';
const PI=Math.PI,TAU=2*PI, cs=[.09,.19,.30,.40,.50,.60,.70,.81,.91],N=351,H=Float64Array;
function mer(s){
 const m=Math.min(s,1-s),z=Math.min(m/.02,1),al=PI/.98*(m<.02?.02*z**4*(2.5-3*z+z*z):m-.01);
 const rs=Math.sin(al),zs=Math.cos(al)*(s>.5?-1:1),k=PI/.98*z**3*(10-15*z+6*z*z),
 kp=PI/.0196*30*z*z*(1-z)**2*(s>.5?-1:1);
 const core=v=>-.98/PI*Math.cos(PI/.98*(v-.01)),f=v=>Math.sin(PI/.98*.02*(v/.02)**4*(2.5-3*v/.02+(v/.02)**2));
 let r=core(Math.max(m,.02));if(m<.02){const h=(.02-m)/12;for(let j=0;j<12;j++)r-=h/6*(f(m+h*j)+4*f(m+h*(j+.5))+f(m+h*(j+1)));}
 return [s>.5?-r:r,rs,zs,k,kp];
}
const EP=.025, pulseA=.245,pulseB=.805,pulseC=1.295;
let km=0;for(let n=0;n<9;n++){let f=1;for(let k=1;k<=2*n;k++)f*=k;km+=(-1)**n*EP**(2*n)/f*(15/8)*(1/(2*n+1)-2/(2*n+3)+1/(2*n+5));}
const ratio=(Math.cos(pulseA)-Math.cos(pulseB))/Math.cos(pulseC),pos=1/(km*(Math.sin(pulseB)-Math.sin(pulseA))-ratio*(1-km*Math.sin(pulseC))),neg=pos*ratio;
function cp(x){const z=Math.max(-1,Math.min(1,x/EP));return [.5+15/16*(z-2*z**3/3+z**5/5),EP*(z/2+15/16*(z*z/2-z**4/6+z**6/30)+5/32)+Math.max(0,x-EP),15/(16*EP)*(1-z*z)**2];}
function pulse(a){
 const sec=Math.floor(a/(PI/2)+1e-13)%4,v=Math.asin(Math.abs(Math.sin(a))),m=f=>{const l=cp(f-pulseA),n=cp(f-pulseB),p=cp(f-pulseC);return l.map((x,j)=>pos*(x-n[j])-neg*p[j]);},z=m(v);
 return [sec<2?-z[0]:z[0],sec%3?z[2]:-z[2],sec%3?z[1]-2*m(PI/2)[1]:-z[1]];
}
function grid(nr,na,offset=0,times=[1]){
 const rr=new Set(Array.from({length:nr+1},(_,i)=>i/nr));for(let i=1;i<=10;i++){rr.add(i*.002);rr.add(1-i*.002);}
 const rads=Array.from(rr).sort((a,b)=>a-b),AA=Array.from({length:na},(_,j)=>(j+offset)*TAU/na),pts=[];
 const ag=AA.map(a=>{let T=[[],[],[]];for(let h=0;h<13;h++){const l=h<=6?h:h-6,v=l*a-(h>6?PI/2:0),co=Math.cos(v),si=Math.sin(v);T[0].push(co);T[1].push(-l*si);T[2].push(-l*l*co);}return {T,p:pulse(a),a};});
 for(const s of rads){const [r,rs,zs,k,kp]=mer(s),rsd=[];for(let j=0;j<9;j++){const c=cs[j],h=Math.min(.17,c,1-c),y=(s-c)/h,v=1-y*y;if(v<=0)continue;rsd.push([j,v**4,-8*y*v**3/h,(-8*v**3+48*y*y*v*v)/h**2]);}for(const t of times)for(const o of ag){const [p,dp,S]=o.p,F=1-r;pts.push({s,t,r,rs,zs,k,kp,rsd,F,m:F+.15*t*p,dm:.15*t*dp,w:-.15*t*rs*(S+.636)/F,T:o.T,a:o.a});}}
 return pts;
}
function jet(z,x){
 const f=new H(18),T=z.T;
 for(const [j,R,Rs,Rss] of z.rsd)for(let g=0;g<3;g++){let v=0,va=0,vaa=0,k0=g*117+13*j,s0=6*g;
 for(let k=0;k<13;k++){const c=x[k0+k];v+=c*T[0][k];va+=c*T[1][k];vaa+=c*T[2][k];}
 f[s0]+=R*v;f[s0+1]+=Rs*v;f[s0+2]+=R*va;f[s0+3]+=Rss*v;f[s0+4]+=Rs*va;f[s0+5]+=R*vaa;}
 for(let i=0;i<18;i++)f[i]*=z.t;return f;
}
function calc(z,f){
 const [b,bs,ba,bss,bsa,baa,ph,ps,pa,_,_a,_b,d,ds,da,dss,dsa,daa]=f,{rs,zs,k,kp,m,dm,F}=z;
 const den=m+F*pa,w=z.w-F*ps,ut=m+zs*b-rs*d,v=1+k*b+ds,vn=bs-k*d,
 ux=da/den,uy=ba/den,uz=ut/den,vx=v+w*ux,vy=vn+w*uy,vz=w*uz,
 E=vx*vx+vy*vy+vz*vz-1,G=ux*ux+uy*uy+uz*uz-1,M=vx*ux+vy*uy+vz*uz,gap=Math.hypot(E-G,2*M);
 let ne=-vn/v,nt=-(ba+ne*da)/ut,nn=1/Math.hypot(1,ne,nt);ne*=nn;nt*=nn;
 const is=v*v+vn*vn,ia=da*da+ba*ba+ut*ut,if0=v*da+vn*ba,
 l=ne*(kp*b+2*k*bs+dss-k*k*d)+nn*(bss-k*(1+k*b)-kp*d-2*k*ds),
 mx=ne*(k*ba+dsa)+nn*(bsa-k*da)+nt*(-rs*v+zs*vn),
 c=ne*(daa+ut*rs)+nn*(baa-ut*zs)+nt*(dm+2*zs*ba-2*rs*da),
 det=is*ia-if0*if0,tr=(ia*l+is*c-2*if0*mx)/det,dkg=(l*c-mx*mx)/det,kgap=Math.sqrt(Math.max(0,tr*tr-4*dkg));
 return [(E+G+gap)/2,(-E-G+gap)/2,(tr+kgap)/2,(-tr+kgap)/2,den];
}
function all(pts,x){const vals=[],pk=[-Infinity,-Infinity,-Infinity,-Infinity],at=[];
 for(let i=0;i<pts.length;i++){const row=calc(pts[i],jet(pts[i],x));vals.push(row);for(let k=0;k<4;k++)if(row[k]>pk[k]){pk[k]=row[k];at[k]=i;}}
 return {vals,pk,at,gram:Math.max(pk[0],pk[1]),K:Math.max(pk[2],pk[3])};
}
const inner=(a,b)=>{let v=0;for(let i=0;i<N;i++)v+=a[i]*b[i];return v;};
function grad(z,x,k){const q=jet(z,x),direction=new H(N),dv=new H(18),eps=2e-7;
 for(let i=0;i<18;i++){if(i>=6&&i<=11&&i!==7&&i!==8)continue;const orig=q[i];q[i]=orig+eps;const a=calc(z,q)[k];q[i]=orig-eps;dv[i]=(a-calc(z,q)[k])/(2*eps);q[i]=orig;}
 for(let g=0;g<3;g++)for(const [j,R,Rs,Rss] of z.rsd)for(let l=0;l<13;l++){const i=g*6,[v,vs,vss]=[z.T[0][l],z.T[1][l],z.T[2][l]];
 direction[g*117+j*13+l]=z.t*(v*(R*dv[i]+Rs*dv[i+1]+Rss*dv[i+3])+vs*(R*dv[i+2]+Rs*dv[i+4])+vss*R*dv[i+5]);}
 return direction;
}
function rows(pts,x,obs,cap){const cand=[],v=obs.vals;
 for(let k=0;k<4;k++){const ids=pts.map((_,i)=>i).sort((i,j)=>v[j][k]-v[i][k]),seen=new Set();let count=0;
 for(const i of ids){const z=pts[i],h=Math.floor(z.s*50)*1000+Math.floor(z.a/TAU*40);if(seen.has(h))continue;seen.add(h);
 const a=v[i][k],scale=k<2?1:.03,vt=k<2?a:obs.gram+scale*(a-cap);
 if(count>0&&vt<obs.gram-.012)break;const g=grad(z,x,k);for(let j=0;j<N;j++)g[j]*=scale;
 cand.push({g,v:vt,site:i,k});if(++count===140)break;}}
 return cand;}
function direction(R,gm,mu){
 // Solve the dual of min max_i(v_i+g_i.d)+|d|²/(2mu), by pairwise
 // mass transfer. All signed eigenrows retain their physical scale.
 let best=0;for(let i=1;i<R.length;i++)if(R[i].v>R[best].v)best=i;
 let mix=new H(R.length),dir=R[best].g.slice(),ng=R.length;mix[best]=1;
 for(let iter=0;iter<500;iter++){let i0=0,j0=0,max=-1e4,min=1e4;for(let i=0;i<ng;i++){let val=R[i].v-mu*inner(dir,R[i].g);if(val>max){max=val;i0=i;}if(mix[i]>1e-13&&val<min){min=val;j0=i;}}
 if(max-min<1e-7||i0===j0)break;
 let a=R[i0].g,b=R[j0].g,norm=0;for(let j=0;j<N;j++)norm+=(a[j]-b[j])**2;
 let step=Math.min(mix[j0],(max-min)/Math.max(1e-12,mu*norm));mix[j0]-=step;mix[i0]+=step;for(let j=0;j<N;j++)dir[j]+=step*(a[j]-b[j]);}
 for(let i=0;i<N;i++)dir[i]*=-mu;return dir;
}
function optimize(x,opts={},fn=()=>{}){
 const {nr=78,na=132,iters=10,cap=3.59}=opts,pts=grid(nr,na),guard=grid(88,156,.33,[.5,1]);
 let a=all(pts,x),b=all(guard,x),best=Math.max(a.gram,b.gram);
 const log=[];for(let n=0;n<iters;n++){const R=rows(pts,x,a,cap).concat(rows(guard,x,b,cap));let selected=null;
 for(const mu of [.0007,.003,.012]){const d=direction(R,best,mu);for(const scale of [1,.5,.25,.125,.0625]){
 const z=H.from(x,(v,k)=>v+scale*d[k]),h=all(pts,z);if(h.K>=cap||h.gram>=best)continue;const j=all(guard,z),g=Math.max(h.gram,j.gram);
 if(j.K<cap&&g<best-1e-8&&(!selected||g<selected.g))selected={g,z,h,j,mu,scale};}}
 if(!selected)break;const q=selected;x=q.z;a=q.h;b=q.j;best=q.g;const v=[n+1,best,Math.max(a.K,b.K),q.mu,q.scale];log.push(v);fn(v);}
 return {x:Array.from(x),log,peak:best,curvature:Math.max(a.K,b.K)};
}
module.exports={grid,jet,calc,all,rows,grad,direction,optimize};

if(require.main===module){
 const fs=require('fs'),path=require('path'),crypto=require('crypto');
 const file=path.join(__dirname,'3f95_r262_spatial_corrected_shoulder_proof.py');
 const raw=fs.readFileSync(file),sha=b=>crypto.createHash('sha256').update(b).digest('hex');
 if(sha(raw)!=='5f41ef949faa7f5a0fb36971268a0b7f15e5d126b46fb46c4428a73cc11d9b77')throw Error('Different true R399 input');
 const cp=JSON.parse(raw.toString('utf8').split('COEFFICIENTS=np.array(')[1].split(",dtype='<f8')")[0]);
 const v=optimize(cp.flat(2).concat(Array(117).fill(0)),{nr:73,na:117,iters:6,cap:3.59},r=>console.log(JSON.stringify(r)));
 const b=Buffer.alloc(v.x.length*8);v.x.forEach((n,i)=>b.writeDoubleLE(n,8*i));
 console.log(JSON.stringify({shape:[3,9,13],controls_sha256:sha(b),reference_controls:'89d791dd5a573fd50040ce7c6fd253a9b8f4782ccc843197a069cb878d4bd324',comparison_gram:v.peak,comparison_curvature:v.curvature,accepted:v.log.length,actual_registered:'5f23226977799075e164c1e94e9962971934758545b74ba7f0ab5daa7555318b'}));
 if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(v.x)+'\n',{flag:'wx'});
}

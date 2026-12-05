export function weakLeaves(v,L,tab,jids,W=1024){
const ax=L.buildTrig(W/2),Q=2**82,nw=W/2+1,pi=3.141592653589794,bandL=.08,bandR=.5,ell=bandR-bandL,y1=.04000786875623167;
function box(x,y){const e=4e-14*(1+Math.max(Math.abs(x),Math.abs(y)));return [x-e,y+e];}
const P=(a,b)=>box(a[0]+b[0],a[1]+b[1]),N=a=>[-a[1],-a[0]],S=(a,b)=>P(a,N(b)),M=(a,b)=>{const z=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return box(Math.min(...z),Math.max(...z));},D=(a,b)=>{if(b[0]<=0)throw Error("nonpositive divisor");return M(a,box(1/b[1],1/b[0]));},C=x=>[x,x],abs=a=>Math.max(-a[0],a[1]),sq=a=>box(a[0]*a[1]<=0?0:Math.min(a[0]*a[0],a[1]*a[1]),Math.max(a[0]*a[0],a[1]*a[1]));
function ff(a,m,im){const x=new Float64Array(W),y=new Float64Array(W);
 for(let j=-m;j<=m;j++)x[(j+W)%W]=Number(a[j+m])/Q;
 for(let i=1,t=0;i<W;i++){let h=W>>1;while(t&h){t^=h;h>>=1;}t^=h;if(i<t){const z=x[i];x[i]=x[t];x[t]=z;}}
 for(let l=2;l<=W;l*=2){let h=l/2,step=W/l;for(let j=0;j<W;j+=l)for(let k=0;k<h;k++){const a=j+k,b=a+h,n=k*step,c=ax.co[n],s=ax.si[n],p=c*x[b]-s*y[b],q=c*y[b]+s*x[b];x[b]=x[a]-p;y[b]=y[a]-q;x[a]+=p;y[a]+=q;}}
 return (im?y:x).slice(0,nw);}

function field(p,odd){let rest=0n,slope=0n;for(let k=0;k<p.r.length;k++)for(let j=-p.m;j<=p.m;j++){const c=L.ab(p.r[k][j+p.m]);if(k)rest+=c;slope+=BigInt(Math.abs(j))*c;}
 const c=p.m?ff(p.r[0],p.m,odd):[Number(p.r[0][0])/Q],e=p.err+(Number(rest)/Q+pi/W*Number(slope)/Q)*(1+1e-12)+2e-11*(1+p.norm);
 return j=>{const z=c[p.m?j:0];return box(z-e,z+e);};}
const rows=[];
for(const j of jids){if(j+1>=v.weights.length)throw Error("weight index");const left=Math.max(v.weights[j][0],y1),right=Math.min(v.weights[j+1][0],bandR);if(right<=left)continue;
 const n=Math.floor(j/5),a0=v.nodes[n],a1=v.nodes[n+1],m=Math.max(a0.u.length,a1.u.length),pad=n=>({...n,...Object.fromEntries(['u','uy','uyy'].map(k=>[k,Array.from({length:m},(_,i)=>n[k][i]||0)]))}),seg=L.onSegment(pad(a0),pad(a1),null);
 const cuts=[left,...[a0.y,a1.y,bandL].filter(y=>y>left&&y<right),right].sort((a,b)=>a-b);
 for(let ix=0;ix<cuts.length-1;ix++){const l=cuts[ix],r=cuts[ix+1];if(l===r)continue;
 if(l<a0.y-1e-15||r>a1.y+1e-15)throw Error("Hermite seam "+j);const mt=L.metricLocal(tab,L.fi(l),L.fi(r)),[a,vv,K,Kp]=['a','v','K','Kp'].map(k=>field(mt[k],false)(0)),a2=sq(a),geom=P(sq(vv),M(a2,K)),b=D(vv,a),denG=S(C(1),sq(vv));if(!(denG[0]>0&&K[0]>0))throw Error("gauge");const rho=a[1]*K[1]/denG[0]**1.5*(1+1e-12)+1e-12,weight=Math.max(v.weights[j][1],v.weights[j+1][1])+2e-13,grow=a[1]*(weight+rho*2.75903e-7)*(1+1e-12)+1e-14,ht=D(S(C(4),geom),a2);
 if(r<=bandL){rows.push({j,l,r,grow,g:abs(ht),q:0,E:0,inv:0,eta2:0});continue;}
 const z=box((l-bandL)/ell,(r-bandL)/ell),mid=(z[0]+z[1])/2,k=Math.max(0,Math.min(W,Math.round(mid*W))),wid=2*pi*(Math.abs(mid-k/W)+(z[1]-z[0])/2)+1e-12,hc=box(ax.co[k]-wid,ax.co[k]+wid),hs=box(ax.si[k]-wid,ax.si[k]+wid),h=D(S(C(1),hc),C(ell)),hp=M(C(2*pi/ell**2),hs),H=P(S(C(1),z),D(hs,C(2*pi))),eta2=Math.max(0,(1-hc[0])/2)+1e-12,eta=Math.sqrt(eta2)+1e-12,etap=pi/ell*Math.sqrt(Math.max(0,(1+hc[1])/2))+1e-12;
 const sec=L.section(seg,L.fi(l),L.fi(r)),F=['U','Uy','Uyy','IB','IBy','Bt','mean','mean_y'].map((k,i)=>field(sec[k],i===3||i===4));
 let avg=0,maxA=0,maxC=0,maxE=0,maxI=0,minA=Infinity;
 for(let ii=0;ii<nw;ii++){const [u,uy,uyy,B,by,bt,mean,my]=F.map(g=>g(ii)),A=P(P(mean,M(M(C(2),vv),u)),M(a,uy)),Ay=P(P(S(my,M(M(C(2),M(a,K)),u)),M(M(C(3),vv),uy)),M(a,uyy)),At=P(M(M(C(2),vv),B),M(a,by)),Dr=P(K,sq(B)),Dy=P(Kp,M(M(C(2),B),by)),cc=D(Dr,A),d=D(cc,A),e=D(B,A),d_y=S(D(Dy,sq(A)),D(M(M(C(2),d),Ay),A)),e_t=D(S(bt,M(e,At)),A);
 const ph=box(ax.co[ii]-pi/W-1e-12,ax.co[ii]+pi/W+1e-12),phd=M(C(-2),box(ax.si[ii]-pi/W-1e-12,ax.si[ii]+pi/W+1e-12));
 const mult=P(P(M(hp,d),M(h,S(S(d_y,b),D(M(C(2),e_t),a)))),M(H,ht)),g=S(M(mult,ph),D(M(M(M(C(2),h),e),phd),a)),err=S(P(M(vv,cc),M(a,S(D(Dy,A),M(d,Ay)))),P(bt,M(vv,A)));
 avg+=(ii===0||ii===nw-1?.5:1)*abs(g);minA=Math.min(minA,A[0]);maxA=Math.max(maxA,A[1]);maxC=Math.max(maxC,cc[1]);maxE=Math.max(maxE,abs(err));maxI=Math.max(maxI,D(C(1),M(a,A))[1]);}
 const term=(2*etap*(7.27+maxC)/2+abs(b)*eta*(7.27+maxA)/2)**2/K[0];rows.push({j,l,r,grow,g:2/W*avg*(1+1e-12)+1e-12,q:term*(1+1e-12)+1e-12,E:maxE,inv:maxI,minA,eta2});}}
return rows;}


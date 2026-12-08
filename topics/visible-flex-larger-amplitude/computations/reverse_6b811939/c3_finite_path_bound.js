'use strict';
const A=require('./threefold_interval_v2'),P=require('./c3_finite_cap_enclosure');
const {B,unit,zero,frac,add,sub,mul,div,idiv,neg,hull,sqrt,out,max}=A,{exact,trig,pi}=P;
const plus=(...x)=>x.reduce(add,zero),times=(...v)=>v.reduce(mul,unit),sc=(v,k)=>mul(v,frac(k));
function cv(a,b,n){let v=zero;for(let j=0;j<=n;j++)v=add(v,mul(a[j],b[n-j]));return v;}
function poly(a,x){let v=zero;for(let i=a.length-1;i>=0;i--)v=add(mul(v,x),a[i]);return v;}
function jet(c,x,N){let a=c.slice(),t=[];for(let i=0;i<=N;i++){t.push(poly(a,x));a=a.slice(1).map((v,j)=>mul(v,frac(j+1,i+1)));}return t;}
function scjets(t,N){const [c0,s0]=trig(t[0]),c=[c0],s=[s0];for(let j=1;j<=N;j++){let v=zero,w=zero;for(let i=1;i<=j;i++){const u=sc(t[i],i);v=sub(v,mul(u,s[j-i]));w=add(w,mul(u,c[j-i]));}c.push(idiv(v,j));s.push(idiv(w,j));}return [c,s];}
function zone(t0,t1,k0,k1,L,part){const d=exact(.12),k=div(sub(div(sub(t1,t0),L),idiv(mul(d,add(k0,k1)),2)),sub(unit,d));
 const smooth=(t,a,b,scale)=>[t,mul(scale,a),zero,zero,times(frac(5,2),scale,sub(b,a)),times(frac(-3),scale,sub(b,a)),times(scale,sub(b,a))];
 const h=mul(d,L);if(part===0)return [smooth(t0,k0,k,h),h];if(part===1){const width=mul(L,sub(unit,sc(d,2)));return [[add(t0,idiv(times(h,add(k0,k)),2)),mul(width,k)],width];}
 const a=smooth(t1,k1,k,neg(h)),j=jet(a,unit,6).map((v,i)=>i%2?neg(v):v);return [j,h];}
function coeff(y,theta,u,D,N){
 const th=jet(theta,u,N),[c,s]=scjets(th,N),R=y.map(x=>[x]),bs=[],fs=[];
 for(let j=0;j<N;j++){let vb=plus(sc(cv(c,R[2],j),-8),sc(cv(s,R[3],j),3));for(let i=1;i<=j;i++)vb=sub(vb,mul(R[0][i],bs[j-i]));bs[j]=div(vb,R[0][0]);
 let vf=sc(cv(c,bs,j),3);for(let i=1;i<=j;i++)vf=sub(vf,mul(s[i],fs[j-i]));fs[j]=div(vf,s[0]);
 const a=[c[j],s[j],bs[j],fs[j]];for(let i=0;i<4;i++)R[i].push(idiv(mul(D,a[i]),j+1));}
 return R;}
function propagate(initial,words,subdiv,order=7){
 let y=initial.slice(),origin=zero;const full=[];
 for(const [theta,D] of words){const count=subdiv[full.length?full[full.length-1].z+1:0],h=frac(1,count),pos=full.length?full[full.length-1].z+1:0;
 for(let k=0;k<count;k++){const u=frac(k,count),v=frac(k+1,count),range=hull(u,v),start=coeff(y,theta,u,D,1);let box=y.map((a,i)=>hull(a,add(a,mul([0n,h[1]],start[i][1])))),ok=false;
 for(let n=0;n<12;n++){box=box.map(x=>{const r=(x[1]-x[0])/8n+8n;return [x[0]-r,x[1]+r];});const a=coeff(box,theta,range,D,1),cover=y.map((p,i)=>add(p,mul([0n,h[1]],a[i][1])));if(cover.every((p,i)=>p[0]>=box[i][0]&&p[1]<=box[i][1])){ok=true;break;}box=box.map((p,i)=>hull(p,cover[i]));}
 if(!ok)throw Error('Picard shoulder '+[pos,k]);const left=coeff(y,theta,u,D,order-1),rem=coeff(box,theta,range,D,order);full.push({z:pos,s:add(origin,mul(D,range)),h:mul(D,h),y:box,theta,u:range,D});
 y=y.map((_,i)=>{let p=rem[i][order];for(let n=order-1;n>=0;n--)p=add(left[i][n],mul(h,p));return p;});
 if(y.some(x=>x[1]-x[0]>B/10000n))throw Error('shoulder wrapping');}
 origin=add(origin,D);}return {full,y,length:origin};}
const herm=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]].map(a=>a.map(exact)),
 plusv=(...v)=>v[0].map((_,d)=>plus(...v.map(x=>x[d]))),sm=(v,a)=>v.map(x=>mul(x,a)),negative=v=>v.map(neg),pv=p=>({p,k:p.slice(1).map((v,j)=>sc(v,j+1))});
function frame(y,th,u,D,pos,q,eps,H,L,mode=0){const data=coeff(y,th,u,D,2),c=q[0],s=q[1],[cs,ss]=q[3];
 const jets=data[0].map((_,j)=>data.map(a=>div(sc(a[j],j===2?2:1),j===2?mul(D,D):j===1?D:unit)));
 return jets.map(([r,z,b,f],j)=>{const R=sub(r,times(frac(3),eps,b,cs)),T=times(eps,b,ss),Z=sub(j===0?sub(H,z):neg(z),times(eps,f,cs));return [sub(mul(c,R),mul(s,T)),add(mul(s,R),mul(c,T)),Z];});}
function length(x,base,cap,counts=[140,440,140,140,440,140]){
 const [tS,_,mu,arcS,zS,zN,bS,lam,H0,south]=base,ref=base[11],y0=['r','z','B','f'].map(k=>exact(south[k])),H=exact(H0),eps=exact(.19);
 const lh=[exact(.82),exact(.76)],L=add(...lh),t0=[exact(tS),exact(2.24),exact(ref[0])],k0=[exact(south.k),zero,exact(ref[1])],w=[];
 for(let j=0;j<2;j++)for(let i=0;i<3;i++)w.push(zone(t0[j],t0[j+1],k0[j],k0[j+1],lh[j],i));
 const ray=mul(pi,frac(3,16)),cs=trig(ray),q=[...cs,0,trig(sc(ray,3))],modes=Array.from({length:5},(_,i)=>trig(times(frac(3*i),ray))),v=propagate(y0,w,counts);
 const ge=[...frame(y0,w[0][0],zero,w[0][1],0,q,eps,H,L),...frame(v.y,w[5][0],unit,w[5][1],1,q,eps,H,L)];
 const delta=ge.map((u,j)=>sm(plusv(cap[j],negative(u)),j%3===0?unit:j%3===1?L:mul(L,L)));
 const p0=[[1],[-1,2],[1,-6,6],[-1,12,-30,20]].map(v=>pv(v.map(exact))),baseAng=[];
 for(let k=0;k<4;k++){const i=3+14*k;let R=exact(x[i]),Z=exact(x[i+1]),T=zero;for(let j=1;j<5;j++){const a=i+3*j-1;R=add(R,mul(exact(x[a]),modes[j][0]));T=add(T,mul(exact(x[a+1]),modes[j][1]));Z=add(Z,mul(exact(x[a+2]),modes[j][0]));}
 baseAng.push([sub(mul(cs[0],R),mul(cs[1],T)),add(mul(cs[1],R),mul(cs[0],T)),Z]);}
 const dHerm=herm.map(p=>pv(p).k);let total=zero,maxSpeed=zero;
 for(const a of v.full){
 const t=div(a.s,L),F=frame(a.y,a.theta,a.u,a.D,0,q,eps,H,L)[1],v0=mul(t,sub(unit,t)),b0=sc(times(v0,v0,v0),64),b1=sc(times(v0,v0,sub(unit,sc(t,2))),192);
 for(let k=0;k<4;k++){const weight=div(add(mul(b1,poly(p0[k].p,t)),mul(b0,poly(p0[k].k,t))),L);for(let d=0;d<3;d++)F[d]=add(F[d],mul(baseAng[k][d],weight));}
 for(let i=0;i<6;i++){const z=div(poly(dHerm[i],t),L);for(let d=0;d<3;d++)F[d]=add(F[d],mul(delta[i][d],z));}
 const vel=sqrt(F.reduce((z,x)=>{const b=max([x[1],-x[0]]);return add(z,mul([b,b],[b,b]));},zero));total=add(total,mul(a.h,vel));maxSpeed=hull(maxSpeed,vel);}
 return {upper:out(total)[1],upperNumerator:String(total[1]),maxSpeed:out(maxSpeed)[1],steps:v.full.length,yfinal:v.y.map(out)};}
module.exports={length,propagate,zone};

// Directed binary64 enclosures. All algebra below is finite with magnitude below 1e100.
// The slack factor is over 8 ulps including the endpoint padding operation.
const fuzz=x=>(1+Math.abs(x))*2**-48,down=x=>x-fuzz(x),up=x=>x+fuzz(x),box=x=>[down(x),up(x)],unit=[0,1];
const plus=(x,y)=>[down(x[0]+y[0]),up(x[1]+y[1])],minus=(x,y)=>[down(x[0]-y[1]),up(x[1]-y[0])],times=(x,y)=>{let a=x[0]*y[0],b=x[0]*y[1],c=x[1]*y[0],d=x[1]*y[1];return [down(Math.min(a,b,c,d)),up(Math.max(a,b,c,d))];},divi=(x,y)=>{if(y[0]<=0&&y[1]>=0)throw Error('divisor');return times(x,[down(1/y[1]),up(1/y[0])]);},absmax=x=>up(Math.max(Math.abs(x[0]),Math.abs(x[1]))),absmin=x=>Math.max(0,down(Math.max(x[0],-x[1]))),square=x=>[Math.max(0,down(absmin(x)**2)),up(absmax(x)**2)],sumR=a=>a.reduce((v,p)=>plus(v,p),[0,0]),hullR=a=>[Math.min(...a.map(x=>x[0])),Math.max(...a.map(x=>x[1]))],widen=(a,e)=>[down(a[0]-e),up(a[1]+e)];
function sqrtR(a){if(a[0]<0)throw Error('negative root');const l=Math.max(0,Math.sqrt(a[0])-2e-13),h=Math.sqrt(a[1])+2e-13;if(l&&up(l*l)>a[0]||down(h*h)<a[1])throw Error('unverified sqrt');return [l,h];}
function rootForSmall(a){if(a[0]<0)throw Error('negative small root');const p=Math.sqrt(a[0]),q=Math.sqrt(a[1]),l=Math.max(0,p-1e-11),h=q+1e-11;if(l&&l*l*(1+1e-14)>a[0]||h*h*(1-1e-14)<a[1])throw Error('square root check');return [l,h];}
function smallExp(x){if(x[0]<-.31||x[1]>.01)throw Error('exp interval');let s=[1,1];for(let j=18;j>0;j--)s=plus([1,1],divi(times(s,x),[j,j]));return widen(s,2e-20);}
function southFloatW(t){let e=smallExp(divi(box(t),[16,16]));for(let k=0;k<4;k++)e=square(e);const u0=rootForSmall(minus([1,1],square(box(.998))));return divi(times([2,2],e),plus(plus([1,1],u0),times(minus([1,1],u0),square(e))));}
function sineCosPoint(x){let a=divi(x,[256,256]);if(absmax(a)>.55)throw Error('trig argument');let q=times([-1,-1],square(a)),st=a,ct=[1,1],ss=st,cc=ct;for(let j=1;j<=9;j++){ct=divi(times(ct,q),[(2*j)*(2*j-1),(2*j)*(2*j-1)]);st=divi(times(st,q),[(2*j)*(2*j+1),(2*j)*(2*j+1)]);ss=plus(ss,st);cc=plus(cc,ct);}ss=widen(ss,2e-20);cc=widen(cc,2e-20);for(let k=0;k<8;k++){let S=times([2,2],times(ss,cc)),C=minus(square(cc),square(ss));ss=[Math.max(-1,S[0]),Math.min(1,S[1])];cc=[Math.max(-1,C[0]),Math.min(1,C[1])];}return [ss,cc];}
function trigs(l,h,J=32){const m=(l+h)/2,rad=up(Math.max(m-l,h-m)),co=[[1,1]],si=[[0,0]];for(let j=1;j<J;j++){let [S,C]=sineCosPoint(times([3*j,3*j],box(m))),d=up(3*j*rad);C=widen(C,d);S=widen(S,d);co.push([Math.max(-1,C[0]),Math.min(1,C[1])]);si.push(times([-3*j,-3*j],[Math.max(-1,S[0]),Math.min(1,S[1])]));}return [co,si];}
function rowsOf(nodes,i,dt){
 let V=[],P=[];for(let j=0;j<129;j++){const x=nodes[i][j],y=nodes[i+1][j],b0=box(x[0]),b5=box(y[0]),b1=plus(b0,divi(times(dt,box(x[1])),[5,5])),b4=minus(b5,divi(times(dt,box(y[1])),[5,5])),b2=plus(minus(times([2,2],b1),b0),divi(times(square(dt),box(x[2])),[20,20])),b3=plus(minus(times([2,2],b4),b5),divi(times(square(dt),box(y[2])),[20,20])),B=[b0,b1,b2,b3,b4,b5];
 V.push(B);P.push(B.slice(1).map((v,k)=>divi(times([5,5],minus(v,B[k])),dt)));}return {V,P};
}
function splitRow(B,x){let A=B.slice(),L=[A[0]],R=[A.at(-1)],y=minus([1,1],x);while(A.length>1){A=A.slice(1).map((p,k)=>plus(times(y,A[k]),times(x,p)));L.push(A[0]);R.unshift(A.at(-1));}return [L,R];}
function half(B){let A=B.slice(),L=[A[0]],R=[A.at(-1)];while(A.length>1){A=A.slice(1).map((p,k)=>{let l=(A[k][0]+p[0])*.5,h=(A[k][1]+p[1])*.5;return [down(l),up(h)];});L.push(A[0]);R.unshift(A.at(-1));}return [L,R];}
function axisCoeffs(R,wide){const fold=(M)=>M[0].map((_,k)=>sumR(M.map((B,j)=>wide&&j%2?[-B[k][1],-B[k][0]]:B[k])));return [fold(R.V),fold(R.P)];}
function angularCoeffs(R,tr,J=32){const make=(M,w,kind)=>M[0].map((_,k)=>{let s=[0,0],e=0;for(let j=0;j<129;j++){if(j<J)s=plus(s,times(w[j],M[j][k]));else e=up(e+absmax(M[j][k])*(kind?3*j:1));}return widen(s,e);});return [make(R.V,tr[0],false),make(R.P,tr[0],false),make(R.V,tr[1],true)];}
function ranged(A,s,e){if(s<=0&&e>=1)return A;const right=s<=0?A:splitRow(A,box(s))[1];if(e>=1)return right;return splitRow(right,divi(minus(box(e),box(s)),minus([1,1],box(s))))[0];}
function unhexR(s){const b=new DataView(new ArrayBuffer(8));b.setBigUint64(0,BigInt('0x'+s));return b.getFloat64(0);}

function axisIntegral(nodes,ts,wLadder){
 const mw=(l,h)=>{const z=h<0?[southFloatW(l)[0],southFloatW(h)[1]]:wLadder(l,h);return [down(z[0]*(1-.000105)),up(z[1]*(1+.000105))];};
 const cuts=[.5528,.5544,(ts[393]+ts[394])*.5],signed=[false,false,true],out=[];
 for(let j=0;j<3;j++){let total=[0,0];for(let i=0;i+1<ts.length&&ts[i]<cuts[j];i++){const h=Math.min(cuts[j],ts[i+1]),l=ts[i],dt=minus([ts[i+1],ts[i+1]],[l,l]),R=rowsOf(nodes,i,dt);let [V,P]=axisCoeffs(R,signed[j]);if(h<ts[i+1]){const f=divi(minus(box(h),box(l)),dt);V=splitRow(V,f)[0];P=splitRow(P,f)[0];}
 const walk=(ll,hh,V,P,d)=>{if(d>0){const vm=half(V),pm=half(P),m=(ll+hh)*.5;walk(ll,m,vm[0],pm[0],d-1);walk(m,hh,vm[1],pm[1],d-1);return;}const w=mw(down(ll),up(hh)),rad=sqrtR(times([2,2],hullR(V))),rt=widen(divi(hullR(P),rad),up(.0001*w[1])),rtSet=widen(rad,.00010000000001),z=divi(rootForSmall(minus(square(w),square(rt))),rtSet),width=minus(box(hh),box(ll));total=plus(total,times(width,z));};
 const depth=Math.max(0,Math.ceil(Math.log2((h-l)/.00009)));walk(l,h,V,P,depth);}
 out.push(total);}
 const d0=widen(minus(out[2],out[0]),.000028000001),d1=widen(minus(out[2],out[1]),.000028000001);return {integrals:out,lowDifference:d0,highDifference:d1};}

function localCertificate(nodes,ts,ladder,nang=256){
 const c=.64,bands=[[.18,.29,.43],[.29,.44,.60],[.44,.52,.70],[.52,.85,.76]],p0=[.5528,.5544],rp=[1.1397,1.1402],quadLimit=.2108;
 const wr=m=>[down(m[0]*(1-.000105)),up(m[1]*(1+.000105))];
 const F=t=>sumR(bands.map(([l,r,v])=>times(box(v),[down(Math.max(0,Math.min(t,r)-l)),up(Math.max(0,Math.min(t,r)-l))])));
 const pRange=[F(p0[0])[0],F(p0[1])[1]],ex=down(Math.min(pRange[0],F(.85)[0]-pRange[1],.64*.32)),sn=x=>down(x-x*x*x/6),outs=down(rp[0]*sn(ex)),tri=Array.from({length:nang},(_,j)=>trigs(down(.32*j/nang),up(.32*(j+1)/nang)));
 let accepted=0,depth=0,minRoom=1,radius2Upper=0,minDist=1e9,src=null;
 for(let i=0;i<ts.length-1;i++){const l=ts[i],h=ts[i+1],dt=minus(box(h),box(l)),R=rowsOf(nodes,i,dt);
 for(let k=0;k<=5;k++)radius2Upper=Math.max(radius2Upper,up(2*up(R.V[0][k][1]+sumR(R.V.slice(1).map(b=>[0,absmax(b[k])]))[1])));
 if(i===393){const A=axisCoeffs(R,true)[0];const v=half(A)[0].at(-1);src=widen(sqrtR(times([2,2],v)),.00010000000001);}
 if(h<.18||l>.85)continue;const bandbounds=bands.filter(([a,b])=>h>=a-1e-11&&l<=b+1e-11).map(q=>q[2]),b=Math.max(...bandbounds),tail=[];
 for(const [M,der] of [[R.V,false],[R.P,false],[R.V,true]]){const z=M[0].map((_,k)=>{let e=0;for(let j=32;j<129;j++)e=up(e+absmax(M[j][k])*(der?3*j:1));return e;});tail.push(z);}
 for(let j=0;j<nang;j++){const lo=down(.32*j/nang),co=tri[j][0],si=tri[j][1];
 const S=[R.V,R.P,R.V].map((M,y)=>M[0].map((_,k)=>{let q=[0,0],kz=y===2?si:co;for(let j=0;j<32;j++)q=plus(q,times(kz[j],M[j][k]));return widen(q,tail[y][k]);}));
 const walk=(a,h,S,d)=>{const rad=sqrtR(times([2,2],hullR(S[0]))),w=wr(ladder(down(a),up(h))),rt=absmax(widen(divi(hullR(S[1]),rad),up(.0001*w[1]))),rh=absmax(widen(divi(hullR(S[2]),rad),up(.0001*w[1]))),r=widen(rad,.00010000000001),W=down(w[0]*w[0]),X=down(W-up((b*r[1])**2)),Y=down(W-up((c*r[1])**2));
 const room=X>0&&Y>0?down(1-up(rt*rt/X)-up(rh*rh/Y)):-1,fr=[F(a)[0],F(h)[1]],lat=absmin(minus(fr,pRange)),ang=rootForSmall(plus(square([lat,lat]),square(times(box(c),[Math.max(0,lo),Math.max(0,lo)]))))[0],psi=Math.max(0,Math.min(ang,ex)),dr=absmin(minus(r,rp)),dist=rootForSmall(plus(square([dr,dr]),times(times(times([4,4],box(r[0])),box(rp[0])),square(box(sn(psi/2))))))[0];
 if(room>0&&dist>quadLimit){minRoom=Math.min(minRoom,room);minDist=Math.min(minDist,dist);accepted++;depth=Math.max(depth,d);return;}
 if(d>=9)throw Error(JSON.stringify({i,j,a,h,b,lo,room,dist,d}));const H=S.map(half),m=(a+h)/2;walk(a,m,H.map(k=>k[0]),d+1);walk(m,h,H.map(k=>k[1]),d+1);};walk(l,h,S,0);}
 }if(!(src[0]>=rp[0]&&src[1]<=rp[1]&&outs>quadLimit))throw Error('source radius or angular escape');
 return {accepted,depth,minRoom,minDist,outside:outs,escape:ex,cutRadius:sqrtR([radius2Upper,radius2Upper])[1],sourceRadius:src};}

export {axisIntegral, localCertificate};


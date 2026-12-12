'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const params={"radius":[110712,50000],"requiredRoll":[357,500],"anchor":[197,256],"poseColumns":["dx","dy","dz","ax","ay"],"poseDenominator":100000,"poses":[[-42929,-8872,-53897,-39567,-47963],[-22991,-9583,-25046,-21353,-59968],[-9590,-19808,-23372,-11923,-65152],[-547,-19700,-13326,458,-63136],[4934,-10753,-43465,-1693,-43051],[173,-32017,-44917,-7189,-51373],[-1620,-29204,-46784,-9946,-45866],[-2548,-9631,-6734,3645,-41567],[-2548,12045,30317,7594,-34404],[-3999,15043,39951,-1299,-16359],[-4669,13911,67366,16613,-17974],[-3550,18347,86574,13409,-27258],[-1910,28588,70813,260,-40759]],"frameDenominator":100000,"frame":[[199540,0],[19195,-41385],[-11182,-35600],[-9457,-10713],[-6742,-2219],[-836,-2103]]};
const marking=[{"sign":1,"entries":[[29,292241],[80,209445],[135,290236],[186,208077]]},{"sign":-1,"entries":[[18,181361],[32,309098],[35,10538],[128,180639],[138,303453],[141,14911]]}];
function certifyScrewEndpoints(g,profile,witness,N=147456,thetaNumerator=2,thetaDenominator=5){
 const {I,Q,one,zero,pi,add,sub,mul,div,root,sq,scale,neg}=g,P0=Q(12,5),b=Q(8,5),p=Q(7,20),L=Q(7,20),h=Q(5,4),pi2=div(pi,I(2)),twopi=scale(pi,2),dt=div(scale(pi,4),I(N));
 if(N%72)throw Error('grid must include all markings');
 function trig(x,cosine){
  const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
  const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
  const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
  let y=co?one:m,a=y;for(let i=1;i<=8;i++){const l=2*i+(co?0:1);a=div(mul(a,z),I((l-1)*l));y=(i%2?sub:add)(y,a);}
  const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];return sign>0?v:neg(v);
 }
 const tw=Q(thetaNumerator,thetaDenominator),power7=x=>mul(x,mul(sq(x),sq(sq(x)))),shift=x=>mul(tw,power7(x));const dn=2n**43n;
 function signD(q){const zz=dn*dn-q*q,zd=-2n*q*dn,B=dn*dn+q*q,Bd=2n*q*dn,P=12n*B-10n*q*dn,Pd=12n*Bd-10n*dn*dn,M=25n*zz*zz+64n*q*q*B,Md=50n*zz*zd+64n*(2n*q*dn*B+q*q*Bd),D=16n*P*P-625n*B*B,Dd=32n*P*Pd-1250n*B*Bd;return (2n*Pd*zz+2n*zd*P)*D*M-P*zz*(Dd*M+D*Md);}
 let lo=0n,hi=dn*2n/5n+1n;while(hi-lo>1n){const m=(lo+hi)>>1n;if(signD(m)>0n)lo=m;else hi=m;}const peak=[Q(Number(lo),Number(dn))[0],Q(Number(hi),Number(dn))[1]],bb=add(one,sq(peak)),cp=div(sub(one,sq(peak)),bb),rp=sub(P0,div(scale(peak,2),bb)),gm=add(sq(cp),div(mul(sq(b),sq(peak)),bb)),om=root(div(mul(sq(rp),sq(cp)),mul(sub(sq(rp),sq(h)),gm)));
 const at=new Set(witness.flatMap(q=>q.entries.map(z=>Math.floor(z[0]/3)))),world0={},world1={};let U=zero,Z=zero,Dmax=0,terminalRadius=0;const center=[Q(-55,1000),Q(-6,10),Q(2431,1000)];
 function save(j,w){
   const cs=trig(w,true),ss=trig(w,false),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true),raw=add(P0,ss),rf=div(root(sub(sq(raw),sq(h))),om),uc=add(mul(scale(p,2),sh),shift(sh)),zc=mul(scale(b,2),sub(one,ch));
   for(let d=0;d<3;d++){const s=scale(L,d-1),angle=add(s,uc),idx=3*j+d;world0[idx]=[mul(raw,trig(angle,true)),mul(raw,trig(angle,false)),zc];const u=add(add(s,U),shift(sh)),a=mul(om,u);world1[idx]=[mul(rf,trig(a,true)),mul(rf,trig(a,false)),add(Z,mul(h,u))];}
 }
 for(let i=0;i<N;i++){
  const st=scale(dt,i),next=scale(dt,i+1),w=[st[0],next[1]],w2=div(w,I(2)),sh=trig(w2,false),ch=trig(w2,true),raw=add(P0,trig(w,false)),cp=trig(w,true),E=sq(raw),gap=sub(E,sq(h)),slope=div(mul(raw,cp),mul(om,root(gap))),K=add(sq(cp),mul(sq(b),sq(sh))),def=sub(K,sq(slope));
  if(i%(N/72)===0&&at.has(i/(N/72)))save(i/(N/72),st);
  if(i%(N/576)===0){
   const rc=div(root(sub(sq(add(P0,trig(st,false))),sq(h))),om);
   for(let j=0;j<=48;j++){const ss=add(neg(L),mul(scale(L,2),Q(j,48))),uu=add(add(ss,U),shift(trig(div(st,I(2)),false))),phi=mul(om,uu),xyz=[mul(rc,trig(phi,true)),mul(rc,trig(phi,false)),add(Z,mul(h,uu))],dst=root(xyz.reduce((a,z,k)=>add(a,sq(sub(z,center[k]))),zero));terminalRadius=Math.max(terminalRadius,dst[1]);}
  }
  let v=root(mul(div(E,gap),[Math.max(0,def[0]),Math.max(0,def[1])]));const sgn=add(sh,mul(peak,ch));if(sgn[1]<0)v=neg(v);else if(sgn[0]<=0)v=[-v[1],v[1]];
  const dU=sub(mul(p,ch),div(mul(h,v),E));U=add(U,mul(dt,dU));Z=add(Z,mul(dt,v));
  // The original angle is monotone in s, with total magnitude less than pi.
  const rcen=Q(249,100),xm=I(Math.max(-sh[0],sh[1])),ang=add(add(L,mul(scale(p,2),xm)),shift(xm)),cc=trig(ang,true),H=mul(scale(b,2),ch);
  const d2=add(add(sq(sub(raw,rcen)),mul(scale(mul(raw,rcen),2),sub(one,cc))),sq(H));Dmax=Math.max(Dmax,scale(root(d2),2)[1]);
 }
 function ldl(A){for(let i=0;i<A.length;i++){const pivot=A[i][i];if(pivot[0]<=0)return false;for(let j=i+1;j<A.length;j++)for(let k=j;k<A.length;k++){A[k][j]=sub(A[k][j],div(mul(A[k][i],A[j][i]),pivot));A[j][k]=A[k][j];}}return true;}
 function witnessTest(row){
  const sum=row.entries.reduce((a,q)=>a+q[1],0),weights=row.entries.map(([i,v])=>[i,Q(v,sum)]),m=[0,1,2].map(()=>[zero,zero]),E=weights.map(([idx,w])=>{const x=world0[idx],v=world1[idx],y=[row.sign<0?neg(v[0]):v[0],v[1],v[2]];for(let j=0;j<3;j++){m[j][0]=add(m[j][0],mul(w,x[j]));m[j][1]=add(m[j][1],mul(w,y[j]));}return {x,y,w};});
  let en=zero,H=Array.from({length:3},()=>[zero,zero,zero]);for(const {x,y,w} of E){let a=x.map((z,j)=>sub(z,m[j][0])),b=y.map((z,j)=>sub(z,m[j][1]));for(let j=0;j<3;j++){en=add(en,mul(w,add(sq(a[j]),sq(b[j]))));for(let k=0;k<3;k++)H[j][k]=add(H[j][k],mul(w,mul(a[j],b[k])));}}
  const [[aa,d,e],[f,bb,i],[j,k,c]]=H,M=[[add(add(aa,bb),c),sub(i,k),sub(j,e),sub(d,f)],[sub(i,k),sub(sub(aa,bb),c),add(d,f),add(e,j)],[sub(j,e),add(d,f),sub(sub(bb,aa),c),add(i,k)],[sub(d,f),add(e,j),add(i,k),sub(sub(c,aa),bb)]];
  let lb=0,ub=4;for(let z=0;z<45;z++){let p=(lb+ub)/2,lim=div(sub(en,sq(I(p))),I(2)),K=M.map((r,j)=>r.map((v,k)=>j===k?sub(lim,v):neg(v)));if(ldl(K))lb=p;else ub=p;}
  return {sign:row.sign,numberOfMarkedFeet:weights.length,certifiedFloor:lb};
 }
 const pay=witness.map(witnessTest),rest=add(mul(add(P0,one),div(L,I(48))),mul(root(add(add(one,sq(b)),sq(mul(add(P0,one),add(p,mul(scale(tw,3.5),Q(1,4))))))),div(twopi,I(576)))),Dend=scale(add(I(terminalRadius),rest),2),phi0=add(add(L,mul(scale(p,2),trig(div(pi,I(6)),false))),shift(trig(div(pi,I(6)),false))),cz=mul(scale(b,4),trig(div(pi,I(6)),true)),cy=scale(mul(add(P0,trig(div(pi,I(3)),false)),trig(phi0,false)),2),DinitLower=root(add(sq(cz),sq(cy))),dH=div(sub(DinitLower,Dend),I(2));return{twist:tw,pitch:h,initialDiameterLower:DinitLower[0],terminalDiameterUpper:Dend[1],unmarkedHausdorffFloor:dH[0],turningFrequency:om,signedMaximumCoordinate:peak,diameterUpper:Dmax,closureU:U,closureZ:Z,marked:pay,cells:N,paid:pay.every(z=>z.certifiedFloor>.3*Dmax)};
}

function certifyEmbeddedScrew(g,N=1024,H=48,i0=0,i1=H,thetaNumerator=2,thetaDenominator=5){
 const {I,one,zero,Q,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2)),dt=div(scale(pi,4),I(N));
 function trig(x,cosine){
  const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
  const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
  const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
  let y=co?one:m,a=y;for(let i=1;i<=8;i++){const l=2*i+(co?0:1);a=div(mul(a,z),I((l-1)*l));y=(i%2?sub:add)(y,a);}
  const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];return sign>0?v:neg(v);
 }
 const tw=Q(thetaNumerator,thetaDenominator),power7=x=>mul(x,mul(sq(x),sq(sq(x)))),B=Q(8,5),P=Q(7,20),r0=Q(12,5),half=N/2,span=scale(P,2),grid=[];
 const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])],abs=a=>Math.max(a[0],-a[1]),loabs=a=>Math.max(0,a[0],-a[1]);
 function rootAt(j){
   if(j===0)return {x:zero,om:one};
   const d=2n**40n,J=BigInt(j),H0=BigInt(H);
   function s(x){const B=d*d+x*x,Bd=2n*x*d,P=12n*B-10n*x*d,Pd=12n*Bd-10n*d*d,z=d*d-x*x,zd=-2n*x*d,M=25n*z*z+64n*x*x*B,Md=50n*z*zd+64n*(2n*x*d*B+x*x*Bd),D=16n*P*P*H0*H0-625n*J*J*B*B,Dd=32n*P*Pd*H0*H0-1250n*J*J*B*Bd;return (2n*Pd*z+2n*zd*P)*D*M-P*z*(Dd*M+D*Md);}
   let a=0n,b=d*2n/5n+1n;while(b-a>1n){const x=(a+b)/2n;if(s(x)>0n)a=x;else b=x;}
   const x=[Q(Number(a),Number(d))[0],Q(Number(b),Number(d))[1]],den=add(one,sq(x)),co=div(sub(one,sq(x)),den),rr=sub(r0,div(scale(x,2),den)),K=add(sq(co),div(mul(sq(B),sq(x)),den)),pitch=Q(5*j,4*H),om=root(div(mul(sq(rr),sq(co)),mul(sub(sq(rr),sq(pitch)),K)));return{x,om};
 }
 for(let j=0;j<half;j++){const w=[scale(dt,j)[0],scale(dt,j+1)[1]],c=trig(w,true),s=trig(w,false),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true),rr=add(r0,s),E=sq(rr),K=add(sq(c),mul(sq(B),sq(sh)));grid.push({c,s,sh,ch,rr,E,K});}
 const budget={maxTurns:0,minSeparation:Infinity,unresolved:0,first:[],angles:0,xCells:0,strict:0,local:0,N,H};
 for(let jh=i0;jh<i1;jh++){const h=hull(Q(5*jh,4*H),Q(5*(jh+1),4*H)),a=rootAt(jh),b=rootAt(jh+1),om=hull(a.om,b.om),xx=hull(a.x,b.x),S=[];let U=zero,Z=zero;
   for(let i=0;i<half;i++){const {c,s,sh,ch,rr,E,K}=grid[i],gap=sub(E,sq(h)),dr=div(mul(rr,c),mul(om,root(gap))),dd=sub(K,sq(dr)),slope=root(mul(div(E,gap),I(Math.max(0,dd[0]),Math.max(0,dd[1])))),flag=add(sh,mul(xx,ch)),v=flag[0]>=0?slope:flag[1]<=0?neg(slope):[-slope[1],slope[1]],u=sub(mul(P,ch),div(mul(h,v),E)),un=add(U,mul(u,dt)),zn=add(Z,mul(v,dt));
     S.push([add(U,mul(I(0,dt[1]),u)),add(Z,mul(I(0,dt[1]),v)),flag[0]>=0?1:flag[1]<=0?-1:0]);U=un;Z=zn;
   }
   for(let i=0;i<half;i++)S.push([sub(U,S[i][0]),sub(Z,S[i][1]),-S[i][2]]);
   for(let k=0;k<N;k++){const x=grid[k%half].sh;S[k][0]=add(S[k][0],mul(tw,power7(k<half?x:neg(x))));}let ur=[Math.min(...S.map(a=>a[0][0])),Math.max(...S.map(a=>a[0][1]))],turns=div(mul(om,add(span,sub(I(ur[1]),I(ur[0])))),scale(pi,2))[1];budget.maxTurns=Math.max(budget.maxTurns,turns);if(turns>=1)budget.angles++;
   for(let i=0;i<N;i++){for(const [k,reflection] of [[(i+half)%N,false],[(N+N/4-i-1)%N,true],[(2*N-N/4-i-1)%N,true]]){
      let gap=Math.min(Math.abs(k-i),N-Math.abs(k-i));if((S[i][2]!==0&&S[i][2]===S[k][2])||(reflection&&gap+1<=N/32)){budget.local++;continue;}
      const du=sub(S[k][0],S[i][0]),dz=sub(S[k][1],S[i][1]),m=Math.max(sub(I(loabs(du)),span)[0],loabs(dz));
      budget.minSeparation=Math.min(m,budget.minSeparation);budget.xCells++;if(m>0)budget.strict++;else{budget.unresolved++;if(budget.first.length<9)budget.first.push([jh,i,k]);}
   }}
 }return budget;
}

function certifyObliqueControlAxes(g,params){
 const {I,Q,one,zero,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2)),twopi=scale(pi,2),R=Q(...params.requiredRoll),a=Q(...params.radius),q=Q(1,16);
 function trig(x,cosine){
  const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
  const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
  const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
  let y=co?one:m,a=y;for(let i=1;i<=8;i++){const l=2*i+(co?0:1);a=div(mul(a,z),I((l-1)*l));y=(i%2?sub:add)(y,a);}
  const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];return sign>0?v:neg(v);
 }
 const ids=[131,52,176,80,18,162],rows=[];let peak=0,minPositive=1e9,minNegative=1e9;
 function angle(w){let v=w,d=one;for(let k=0;k<params.frame.length;k++){const c=Q(params.frame[k][0],1e5),s=Q(params.frame[k][1],1e5),cw=trig(scale(w,k),true),sw=trig(scale(w,k),false);v=add(v,add(mul(c,cw),mul(s,sw)));d=add(d,scale(sub(mul(s,cw),mul(c,sw)),k));}return{v,d};}
 for(let id of ids){const w=mul(twopi,Q(id,192)),c=trig(w,true),s=trig(w,false),{v}=angle(w),cb=trig(v,true),sb=trig(v,false),V=[sub(mul(sb,c),mul(q,s)),add(mul(sb,s),mul(q,c)),neg(cb)];rows.push([...V,neg(mul(mul(a,s),cb)),mul(mul(a,c),cb),mul(a,q)]);}
 function determinant(M){if(M.length===1)return M[0][0];let r=zero;for(let k=0;k<M.length;k++){const x=mul(M[0][k],determinant(M.slice(1).map(l=>l.filter((z,i)=>i!==k))));r=k%2?sub(r,x):add(r,x);}return r;}
 const det=determinant(rows);if(det[0]<=0&&det[1]>=0)throw Error('unresolved moment rank');const mu=div(a,R);
 for(let i=0;i<16384;i++){const w=[scale(twopi,i/16384)[0],scale(twopi,(i+1)/16384)[1]],{v,d}=angle(w),c=trig(v,true),y=sub(mul(sq(q),c),scale(mul(q,d),2)),normT=I(Math.max(-add(neg(c),y)[0],add(neg(c),y)[1])),dif=sub(neg(c),y),foc=div(mul(R,add(normT,root(add(sq(dif),scale(sq(d),4))))),scale(a,2));peak=Math.max(peak,foc[1]);
 for(let sig of [-1,1]){const d1=add(mu,scale(neg(c),sig)),d2=add(mu,scale(y,sig)),off=scale(d,sig),deter=sub(mul(d1,d2),sq(off)),den=add(add(d2,scale(mul(q,off),2)),mul(sq(q),d1)),width=div(deter,den)[0];if(sig===-1)minPositive=Math.min(minPositive,width);else minNegative=Math.min(minNegative,width);}}
 if(peak>=1||minNegative<=0||minPositive<=0)throw Error('no common focal-control interval');return{turnSites:ids,denominator:192,obliqueRulingSlope:[1,16],sixBySixMomentDeterminant:det,obliqueFocalFractionUpper:peak,uniformNegativeControlMagnitude:minNegative,uniformPositiveControlMagnitude:minPositive,angleCells:16384};
}

function initialBridgePairReceipts(g,params){
 const {I,Q,one,zero,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2)),twopi=scale(pi,2),fourpi=scale(pi,4);
 function trig(x,cosine){
  const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
  const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
  const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
  let y=co?one:m,a=y;for(let i=1;i<=8;i++){const l=2*i+(co?0:1);a=div(mul(a,z),I((l-1)*l));y=(i%2?sub:add)(y,a);}
  const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];return sign>0?v:neg(v);
 }
 const a=Q(...params.radius),R=Q(...params.requiredRoll),strong=Q(718,1000),L=Q(7,20),B=Q(8,5),p=Q(7,20),r0=Q(12,5);
 const dot=(a,b)=>add(add(mul(a[0],b[0]),mul(a[1],b[1])),mul(a[2],b[2]));
 const plus=(a,b,k=one)=>a.map((x,i)=>add(x,mul(k,b[i]))),minus=(a,b)=>a.map((x,i)=>sub(x,b[i]));
 const norm=v=>root(v.map(sq).reduce(add)),unit=v=>{const z=norm(v);return v.map(x=>div(x,z));};
 const cross=(a,b)=>[0,1,2].map(i=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
 const cacheW=new Map(),cacheWorld=new Map(),cacheC=new Map();
 function mer(v){if(cacheW.has(v))return cacheW.get(v);const w=scale(fourpi,v),c=trig(w,true),s=trig(w,false),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true),r=add(r0,s),vel=mul(B,sh),u=mul(p,ch),U=mul(scale(p,2),sh),Z=mul(scale(B,2),sub(one,ch)),K=add(sq(c),sq(vel)),norm=root(K);const m={c,s,r,vel,u,U,Z,nr:neg(div(vel,norm)),nz:div(c,norm)};cacheW.set(v,m);return m;}
 function world(v,s){const key=v+','+s;if(cacheWorld.has(key))return cacheWorld.get(key);const m=mer(v),ph=add(scale(L,s),m.U),c=trig(ph,true),si=trig(ph,false),d=mul(m.r,m.u),P=[mul(m.r,c),mul(m.r,si),m.Z],N=[mul(m.nr,c),mul(m.nr,si),m.nz],T=unit([sub(mul(m.c,c),mul(d,si)),add(mul(m.c,si),mul(d,c)),m.vel]);const w={P,N,T};cacheWorld.set(key,w);return w;}
 const foot=world(params.anchor[0]/params.anchor[1],0),y=unit(cross(foot.N,foot.T)),z=foot.N,v=params.poses[0].map(q=>Q(q,params.poseDenominator));
 const t=unit(plus(plus(foot.T,y,v[3]),z,v[4])),e1=unit(plus(y,t,neg(dot(t,y)))),e2=cross(t,e1),O=plus(plus(plus(foot.P,e1,v[0]),e2,v[1]),t,v[2]);
 function circle(v){if(cacheC.has(v))return cacheC.get(v);const w=scale(twopi,v);let beta=w;for(let k=0;k<params.frame.length;k++){const [c,s]=params.frame[k],kw=scale(w,k);beta=add(beta,add(mul(Q(c,params.frameDenominator),trig(kw,true)),mul(Q(s,params.frameDenominator),trig(kw,false))));}
 const e=plus(e1.map(x=>mul(x,trig(w,true))),e2,trig(w,false)),P=plus(O,e,a),N=plus(e.map(x=>mul(x,trig(beta,true))),t,trig(beta,false)),b={P,N};cacheC.set(v,b);return b;}
const materialPoint=circle(122/128).P,firstPoint=world(95/128,1).P,q0=world(33/128,-1).P,d1=norm(minus(materialPoint,firstPoint)),d2=norm(minus(materialPoint,q0)),k=Q(6959,10000),alpha=Q(1000002,1000000);if(Math.max(d1[1],d2[1])>=2*k[0])throw Error('outside reach gate');const upper=mul(mul(alpha,div(pi,I(2))),add(d1,d2));return{initialCircleStation:[122,128],oldSources:[[95,128,1],[33,128,-1]],first:d1,second:d2,lowerRollingRadius:k,maximumTerminalChordIfThisInitialPointExists:upper};}

function terminalBridgePairReceipt(g,params,N=73728){
 const {I,Q,one,zero,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2)),dt=div(scale(pi,4),I(N)),B=Q(8,5),P=Q(7,20),r0=Q(12,5),h=Q(5,4);
 function trig(x,cosine){
  const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
  const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
  const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
  let y=co?one:m,a=y;for(let i=1;i<=8;i++){const l=2*i+(co?0:1);a=div(mul(a,z),I((l-1)*l));y=(i%2?sub:add)(y,a);}
  const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];return sign>0?v:neg(v);
 }
  const dn=2n**43n;
 function signD(q){const zz=dn*dn-q*q,zd=-2n*q*dn,B=dn*dn+q*q,Bd=2n*q*dn,P=12n*B-10n*q*dn,Pd=12n*Bd-10n*dn*dn,M=25n*zz*zz+64n*q*q*B,Md=50n*zz*zd+64n*(2n*q*dn*B+q*q*Bd),D=16n*P*P-625n*B*B,Dd=32n*P*Pd-1250n*B*Bd;return (2n*Pd*zz+2n*zd*P)*D*M-P*zz*(Dd*M+D*Md);}
 let lo=0n,hi=dn*2n/5n+1n;while(hi-lo>1n){const m=(lo+hi)>>1n;if(signD(m)>0n)lo=m;else hi=m;}const peak=[Q(Number(lo),Number(dn))[0],Q(Number(hi),Number(dn))[1]],bb=add(one,sq(peak)),cp=div(sub(one,sq(peak)),bb),rp=sub(r0,div(scale(peak,2),bb)),gm=add(sq(cp),div(mul(sq(B),sq(peak)),bb)),om=root(div(mul(sq(rp),sq(cp)),mul(sub(sq(rp),sq(h)),gm)));

 const stations=[{i:95*N/128,s:Q(7,20)},{i:33*N/128,s:Q(-7,20)}],dots=[];
 let U=zero,Z=zero;function mer(w){const c=trig(w,true),s=trig(w,false),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true),rr=add(r0,s),E=sq(rr),gap=sub(E,sq(h)),rad=div(root(gap),om),rp=div(mul(rr,c),mul(om,root(gap))),K=add(sq(c),mul(sq(B),sq(sh))),bo=sub(K,sq(rp)),flag=add(sh,mul(peak,ch)),raw=root(mul(div(E,gap),I(Math.max(0,bo[0]),Math.max(0,bo[1])))),v=flag[0]>=0?raw:flag[1]<=0?neg(raw):[-raw[1],raw[1]],u=sub(mul(P,ch),div(mul(h,v),E));return{c,rr,rad,rp,v,u};}
 const dot=(a,b)=>a.map((x,i)=>mul(x,b[i])).reduce(add),norm=a=>root(a.map(sq).reduce(add)),unit=a=>{const n=norm(a);return a.map(x=>div(x,n));},plus=(a,b,c=one)=>a.map((x,i)=>add(x,mul(c,b[i]))),minus=(a,b)=>a.map((x,i)=>sub(x,b[i])),cross=(a,b)=>[0,1,2].map(i=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
 for(let k=0;k<=stations[0].i;k++){const t=scale(dt,k);for(let j=0;j<stations.length;j++)if(k===stations[j].i){const m=mer(t),s=stations[j].s,c=trig(mul(om,add(U,s)),true),sn=trig(mul(om,add(U,s)),false),q=mul(om,m.rad),d=mul(q,m.u),n0=neg(mul(q,m.v)),n1=neg(mul(h,m.rp)),X=[mul(m.rad,c),mul(m.rad,sn),add(Z,mul(h,add(s,U)))],T=unit([sub(mul(m.rp,c),mul(d,sn)),add(mul(m.rp,sn),mul(d,c)),add(m.v,mul(h,m.u))]),N0=unit([sub(mul(n0,c),mul(n1,sn)),add(mul(n0,sn),mul(n1,c)),mul(q,m.rp)]);dots[j]={X,T,N:N0,m,phi:mul(om,add(s,U)),height:add(Z,mul(h,add(s,U))),station:t};}
 if(k===stations[0].i)break;const m=mer([t[0],scale(dt,k+1)[1]]);U=add(U,mul(m.u,dt));Z=add(Z,mul(m.v,dt));}
 const D=sub(dots[0].phi,dots[1].phi),H=sub(dots[0].height,dots[1].height),a=dots[0].m.rad,b=dots[1].m.rad;return{terminalChord:root(add(add(sq(sub(a,b)),sq(H)),scale(mul(mul(a,b),sub(one,trig(D,true))),2))),cells:N};}
function proof(){
 const g=geometry(100,0,true);
 const endpoint=certifyScrewEndpoints(g,null,marking,147456,2,5),embedded=certifyEmbeddedScrew(g,1024,48,0,48,2,5),controls=certifyObliqueControlAxes(g,params),initialTriple=initialBridgePairReceipts(g,params),lastTriple=terminalBridgePairReceipt(g,params,18432);
 if(!endpoint.paid||endpoint.unmarkedHausdorffFloor<=.00954||embedded.angles||embedded.unresolved||controls.sixBySixMomentDeterminant[0]<=0||initialTriple.maximumTerminalChordIfThisInitialPointExists[1]>=lastTriple.terminalChord[0])throw Error('incomplete certificate');
 return{endpoint,embedded,controls,initialTriple,lastTriple};
}
if(require.main===module)console.log(JSON.stringify(proof(),null,2));
module.exports={proof};

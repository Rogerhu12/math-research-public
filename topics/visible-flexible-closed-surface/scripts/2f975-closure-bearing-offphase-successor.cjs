'use strict';
// Evaluate the directed off-endpoint normal curvature and both principal values on a named physical input.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const I=require('./3f95_short_waist_r433_opening_volterra.cjs').fixedPoint;
const {profile,dyadic,fromDyadic}=require('./2f975-closure-bearing-size.cjs');
const {frac:F,scale:S,add,sub,mul,div,times,sqr,sqrt,power}=I,zero=F(0),one=F(1),end=F(116,125),split=F(9,200);
const max=(a,b)=>a>b?a:b,abs=x=>[x[0]>0n?x[0]:x[1]<0n?-x[1]:0n,max(-x[0],x[1])];
const dot=(v,w)=>v.reduce((s,x,i)=>add(s,mul(x,w[i])),zero),norm=v=>sqrt(v.map(sqr).reduce(add,zero));
const cross=(v,w)=>[0,1,2].map(i=>sub(mul(v[(i+1)%3],w[(i+2)%3]),mul(v[(i+2)%3],w[(i+1)%3])));
const lin=(...terms)=>terms[0][1].map((_,i)=>terms.reduce((s,[w,v])=>add(s,mul(w,v[i])),zero));
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
function jerk(v,outer,early){
 const sg=outer?1:-1,b=outer?[F(-3883029695,1e10)[0],F(-3883029692,1e10)[1]]:F(1,5),w=sqrt(sub(F(2),sqr(v))),t=sub(one,sqr(v));
 const y=times(sg,mul(v,w)),yp=times(2*sg,div(t,w)),ypp=times(sg,sub(times(2,div(mul(v,t),power(w,3))),times(4,div(v,w))));
 const yppp=times(sg,sub(add(div(sub(F(2),times(10,sqr(v))),power(w,3)),div(times(6,mul(sqr(v),t)),power(w,5))),div(F(4),w)));
 const ry=add(F(3,4),times(6,mul(b,power(y,5))));
 const r3=add(mul(ry,yppp),add(times(90,mul(mul(b,power(y,4)),mul(yp,ypp))),times(120,mul(mul(b,power(y,3)),power(yp,3)))));
 const x=div(v,split),z3=early?mul(F(-75),div(mul(sqr(x),sqr(sub(one,x))),split)):zero;
 return [r3,z3];
}
function integral(l,h,outer,early,N){
 const step=div(sub(h,l),F(N));let result=zero;
 for(let j=0;j<N;j++){
  const p=add(l,times(j,step)),q=add(l,times(j+1,step)),v=[p[0],q[1]],mid=div(add(p,q),F(2));
  const a=profile(v,outer,early),speed=norm(a[1]),s0=norm(profile(mid,outer,early)[1]),t=jerk(v,outer,early);
  const second=sub(div(add(dot(a[1],t),dot(a[2],a[2])),speed),div(sqr(dot(a[1],a[2])),power(speed,3)));
  result=add(result,add(mul(step,s0),mul(div(power(step,3),F(24)),second)));
 }
 return result;
}
function angles(size){let c=zero;for(let i=0;i<Math.log2(size)-2;i++)c=sqrt(div(add(one,c),F(2)));const s=sqrt(sub(one,sqr(c))),r=[[one,zero]];
 for(let j=1;j<size;j++){const [x,y]=r[j-1];r.push([sub(mul(c,x),mul(s,y)),add(mul(s,x),mul(c,y))]);}return r;}
function waves(k,der,R,n){return Array.from({length:n},(_,f)=>{if(!f)return der?zero:one;const m=Math.ceil(f/2),tr=R[(m*k+(R.length/4)*der)%R.length];return times(m**der,tr[f%2?0:1]);});}
function data(raw,der,k,u,t,R){const w=waves(k,u,R,207);return [0,1,2].map(a=>w.reduce((s,x,f)=>{
 const index=l=>((((13*17+l)*3+der)*3+a)*207+f);
 if(Array.isArray(t)){let val=zero;for(let l=0;l<17;l++)val=add(val,mul(t[l],fromDyadic(dyadic(raw,index(l)))));return add(s,mul(x,val));}
 let n=0n;for(let l=0;l<17;l++)n+=BigInt(t&&l%2?-1:1)*dyadic(raw,index(l));return add(s,mul(x,fromDyadic(n)));},zero));}
function product(v,w){return [mul(v[0],w[0]),add(mul(v[0],w[1]),mul(v[1],w[0])),add(add(mul(v[0],w[2]),times(2,mul(v[1],w[1]))),mul(v[2],w[0]))];}
function poly(c,y,d){let out=zero;for(let k=c.length-1;k>=d;k--)out=add(mul(out,y),times(d===0?1:d===1?k:k*(k-1),c[k]));return out;}
function base(raw,sg,v,k,u,t,R){
 const edge=profile(end,true,false),[r0,z0]=edge[0];const phi=waves(k,u,R,3),er=[phi[1],phi[2],zero],ez=[zero,zero,u?zero:one];
 const tops=[0,1,2].map(d=>data(raw[0],d,k,u,t,R)),lows=[0,1,2].map(d=>data(raw[1],d,k,u,t,R));
 const A=lin([F(1,2),tops[0]],[F(1,2),lows[0]],[times(-1,r0),er]);
 const B=lin([div(one,times(2,z0)),tops[0]],[div(F(-1),times(2,z0)),lows[0]],[F(-1),ez]);
 function transfer(p){const r=p.map(j=>j[0]),z=p.map(j=>times(sg,j[1])),ratio=r.map(x=>div(x,r0));const qa=product(ratio,ratio),qb=product(z,ratio);
  return r.map((x,d)=>lin([x,er],[z[d],ez],[qa[d],A],[qb[d],B]));}
 const J=transfer(edge),tr=sg===1?tops:lows,delta=[1,2].map(d=>lin([one,tr[d]],[F(-1),J[d]])),Y=transfer(profile(v,true,false)),y=div(v,end);
 const masks=[[zero,zero,zero,F(-4),F(7),F(-3)],[zero,zero,zero,F(1,2),F(-1),F(1,2)]];
 return Y.map((vec,d)=>lin([one,vec],...masks.map((c,i)=>[mul(div(power(end,i+1),power(end,d)),poly(c,y,d)),delta[i]])));
}
function controlRows(buf,level,k,u,R,weights){const [s,m,td]=level,nf=2*m+1,nr=s-1,w=waves(k,u,R,nf);
 return Array.from({length:nr+6},(_,i)=>[0,1,2].map(a=>{if(i<3||i>=nr+3)return zero;
  return w.reduce((sum,q,f)=>{const index=l=>((l*nr+i-3)*nf+f)*3+a;
   let v=zero;for(let l=0;l<=td;l++)v=add(v,mul(weights[l],fromDyadic(dyadic(buf,index(l)))));return add(sum,mul(q,v));},zero);}));}
function spline(q,rows,spans){let degree=5,knots=[...Array(5).fill(zero),...Array.from({length:spans+1},(_,i)=>F(i,spans)),...Array(5).fill(one)];const output=[];
 for(let d=0;d<=2;d++){
  const k=knots.findIndex((x,i)=>i>degree&&x[0]>q[1])-1;if(k<degree||knots[k][1]>q[0])throw Error('point crosses knot');
  const v=rows.slice(k-degree,k+1);
  for(let j=1;j<=degree;j++)for(let i=degree;i>=j;i--){const a=k-degree+i;const w=div(sub(q,knots[a]),sub(knots[a+degree+1-j],knots[a]));v[i]=lin([sub(one,w),v[i-1]],[w,v[i]]);}
  output.push(v[degree]);if(d===2)break;
  rows=rows.slice(1).map((r,i)=>lin([div(F(degree),sub(knots[i+degree+1],knots[i+1])),lin([one,r],[F(-1),rows[i]])]));knots=knots.slice(1,-1);degree--;
 }
 return output;
}
function run(dir,file,N,expected,level){
 const C=fs.readFileSync(file),id=hash(C),ang=54;
 if(id!==expected||level.length!==3||!level.every(n=>Number.isSafeInteger(n)&&n>0)||C.length!==(level[0]-1)*(2*level[1]+1)*(level[2]+1)*3*8)throw Error('field identity or shape');
 const ids=['ed48d7a8020ee7eb9476977d505ebe6d292dbcc4ac2f9c311621618eab7f49d6','cc67bf3165f05bcf44013f096662665bb20875267ce6fceae96ac310fb04d75f'];
 const raw=[-1,1].map((s,i)=>{const b=fs.readFileSync(path.join(dir,'trace-'+s+'.bin'));if(hash(b)!==ids[i])throw Error('foreign trace');return b;});
 const R=angles(1024),q0=F(29,64),v=F(221,256),parts=[[zero,split,true,true],[split,q0,true,false],[q0,v,true,false],[v,end,true,false],[zero,split,false,true],[split,one,false,false]].map(r=>integral(...r,N));
 const L=times(2,add(F(3,25),parts.reduce(add,zero))),qcut=div(add(parts[2],parts[3]),L);
 const initial=(sgn,k,q)=>lin([one,base(raw,sgn,q0,k,0,0,R)[0]],[one,spline(q,controlRows(C,level,k,0,R,Array(17).fill(one)),level[0])[0]]);
 const upper=initial(1,ang*16,qcut),lower=initial(-1,(ang*16+512)%1024,sub(one,qcut)),chord=norm(lin([one,upper],[F(-1),lower]));
 const k=835,Tw=Array.from({length:17},(_,l)=>R[(352*l)%1024][0]),q=sub(one,div(parts[3],L));const p=profile(v,true,false),speed=norm(p[1]),qv=div(speed,L),qvv=div(dot(p[1],p[2]),mul(speed,L));
 const T=[0,1,2].map(u=>base(raw,-1,v,k,u,Tw,R)),P=[0,1,2].map(u=>spline(q,controlRows(C,level,k,u,R,Tw),level[0]));
 const V=lin([one,T[0][1]],[qv,P[0][1]]),U=lin([one,T[1][0]],[one,P[1][0]]),A=lin([one,T[0][2]],[qvv,P[0][1]],[sqr(qv),P[0][2]]),M=lin([one,T[1][1]],[qv,P[1][1]]),D=lin([one,T[2][0]],[one,P[2][0]]);
 const n=cross(V,U),t=lin([F(32),V],[F(6),U]),acc=lin([F(1024),A],[F(384),M],[F(36),D]),curv=div(abs(dot(n,acc)),mul(norm(n),dot(t,t))),KD=mul(curv,chord),rr=div(one,KD);
 const nh=lin([div(one,norm(n)),n]),E=dot(V,V),Fuv=dot(V,U),h=div(one,sqrt(E)),l=times(-1,div(mul(Fuv,h),norm(n))),z=div(one,mul(h,norm(n)));
 const a=dot(A,nh),b=dot(M,nh),d=dot(D,nh),a0=mul(sqr(h),a),b0=mul(h,add(mul(l,a),mul(z,b))),d0=add(add(mul(sqr(l),a),times(2,mul(mul(l,z),b))),mul(sqr(z),d));
 const K=add(abs(div(add(a0,d0),F(2))),norm([div(sub(a0,d0),F(2)),b0]));
 const fmt=(x,upper)=>String((x*10n**12n+(upper?S-1n:0n))/S),twice=a=>a.map((x,i)=>fmt(x,i));
 return {id,N,initialAnglesOver64:[ang,(ang+32)%64],initialV:'29/64',initialChord:twice(chord),chart:5,v:'221/256',u_over_2pi:'835/1024',cosine_time:'11*pi/16',directions:[32,6],curvature:twice(curv),max_abs_principal:twice(K),KD:twice(KD),reach_over_D_upper:fmt(rr[1],true),units:'1e-12'};
}
if(require.main===module)console.log(JSON.stringify(run(process.argv[2],process.argv[3],Number(process.argv[4]),process.argv[5],process.argv.slice(6).map(Number))));

"use strict";
// All local derivatives use scalar Taylor coefficients in the material longitude.
function capToCone(box, input, n, requestedWidth) {
const {q,Q,fl,dec,SCALE,trig}=box, z=q(0),o=q(1),negQ=a=>q(-1).mul(a),
v0=x=>[x,z,z,z,z],num=v=>v0(q(v)),one=num(1),sub=(a,b)=>a.map((x,i)=>x.sub(b[i])),add=(a,b)=>a.map((x,i)=>x.add(b[i])),
sc=(a,b)=>a.map(x=>x.mul(b)),neg=a=>sc(a,q(-1)),mul=(a,b)=>a.map((_,i)=>a.slice(0,i+1).reduce((s,x,j)=>s.add(x.mul(b[i-j])),z)),
div=(a,b)=>{let c=[];for(let i=0;i<5;i++){let w=a[i];for(let j=1;j<=i;j++)w=w.sub(b[j].mul(c[i-j]));c.push(w.div(b[0]));}return c;},
sqrt=a=>{let c=[a[0].sqrt()];for(let i=1;i<5;i++){let w=a[i];for(let j=1;j<i;j++)w=w.sub(c[j].mul(c[i-j]));c.push(w.div(q(2).mul(c[0])));}return c;},
dt=a=>[a[1],a[2].mul(q(2)),a[3].mul(q(3)),a[4].mul(q(4)),z],dot=(a,b)=>a.reduce((s,x,i)=>add(s,mul(x,b[i])),num(0)),
cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))],
cmul=(a,b)=>a.map(x=>mul(x,b)),vmul=(a,b)=>a.map(x=>sc(x,b)),vsub=(a,b)=>a.map((x,i)=>sub(x,b[i])),vadd=(a,b)=>a.map((x,i)=>add(x,b[i])),
norm=x=>x.reduce((v,t)=>v.add(t[0].abs().pow(2)),z).sqrt(),R=q(...input.R),W=q(...input.W),E=o.add(W.pow(2)),S=E.sqrt(),eta=q(input.turn,10n**18n),error=v0(Q.box(-eta.h,eta.h)),
M=input.words[0].length-1,coeff=input.words.map(a=>a.map(([l,h])=>Q.box(BigInt(l),BigInt(h)))),fix=trig(n),h=q(355,113*n),trigerr=dec('.000000000000001'),
cos=fix.C.map(x=>fl(x).add(Q.box(-trigerr.h,trigerr.h))),sin=fix.B.map(x=>fl(x).add(Q.box(-trigerr.h,trigerr.h))),powers=Array.from({length:8},(_,j)=>Array.from({length:M+1},(_,k)=>q((BigInt(2*k))**BigInt(j)))),
Lips=coeff.map(c=>Array.from({length:7},(_,j)=>c.reduce((s,x,k)=>s.add(x.abs().mul(powers[j+1][k])),z).mul(h)));
const maxima={},mins={};
function maximum(k,v){if(maxima[k]===undefined||v.h>maxima[k])maxima[k]=v.h;}
function minimum(k,v){if(mins[k]===undefined||v.l<mins[k])mins[k]=v.l;}
for(let i=0;i<n/4+1;i++){function jet(row,d){let a=[];for(let j=d;j<d+5;j++){const tr=j%2?sin:cos,sgn=(j%4===0||j%4===3)?1:-1,base=coeff[row].reduce((s,x,k)=>s.add(x.mul(powers[j][k]).mul(tr[(2*k*i)%n])),z).mul(q(sgn)),l=Lips[row][j];a.push(base.add(Q.box(-l.h,l.h)).div(q([1,1,2,6,24][j-d])));}return a;}
 const s=jet(1,0),sr=jet(2,0),tau=sc(jet(0,1),o.div(R)),v=sc(jet(0,2),o.div(R)),Taur=sc(sub(jet(1,1),tau),o.div(R)),l=sqrt(sub(one,mul(tau,tau))),lsq=mul(l,l),a=neg(div(mul(s,tau),l)),b=sqrt(sub(v0(E),div(mul(s,s),lsq))),omega=div(add(one,div(mul(s,v),lsq)),sqrt(sub(sc(lsq,E),mul(s,s)))),om=add(omega,error);
 const dV=x=>[sub(dt(x[0]),mul(om,x[1])),add(dt(x[1]),mul(om,x[0])),dt(x[2])],
 C=[l,num(0),tau],A=vmul([a,neg(b),s],o.div(S)),normal=cross(C,A),DC=dV(C),n0=sc(dot(DC,normal),R),pstar=v0(negQ(R.div(S))),gap=sc(mul(mul(l,b),error),R.div(S)),p=sub(pstar,gap),
 ntMag=sqrt(sub(mul(n0,n0),mul(gap,add(p,pstar)))),nt=n0[0].l>0n?ntMag:n0[0].h<0n?neg(ntMag):null;if(!nt)throw Error('Unresolved normal curvature at angular cell '+i);
 const x=div(gap,add(n0,nt)),xx=mul(x,x),den=add(one,xx),sinA=div(sc(x,q(2)),den),cosDiff=div(sc(xx,q(-2)),den),dA=vadd(cmul(A,cosDiff),cmul(normal,sinA)),Ac=vadd(A,dA),Nc=cross(C,Ac),mc=dot(dV(Ac),Nc),nc=sc(nt,o.div(R)),shear=neg(div(mc,nc)),bprime=shear[1];
 const ar=sub(neg(div(mul(sr,tau),l)),div(mul(s,Taur),mul(lsq,l))),
 br=neg(div(add(div(mul(s,sr),lsq),div(mul(mul(mul(s,s),tau),Taur),mul(lsq,lsq))),b)),
 conn=div(sub(mul(a,omega),dt(b)),sc(l,R)),Xrr=[add(ar,mul(b,conn)),sub(mul(a,conn),br),sr],Yrr=cmul(Nc,sc(div(mul(mc,mc),nt),E)),e1=vmul(dA,negQ(S)),e2=vsub(Xrr,Yrr);
 maximum('cone_curvature',nt[0].abs().mul(o.add(shear[0].abs().pow(2))).div(R.pow(2)));maximum('shear',shear[0].abs());minimum('shear_prime',bprime);maximum('e1',norm(e1));maximum('e1_theta',norm(dV(e1)));maximum('e2',norm(e2));maximum('e2_theta',norm(dV(e2)));maximum('e1_theta2',norm(dV(dV(e1))));maximum('e2_theta2',norm(dV(dV(e2))));
 const wr=q(...requestedWidth),ratio=R.div(R.add(wr)),B2=shear[0].abs().pow(2),g=o.sub(ratio.pow(2)),second=o.add(g.mul(B2)).sqrt(),factor=g.div(second.mul(second.add(ratio)));
 const lowerJ=bprime.l<0n?o.add(S.mul(bprime).mul(factor)):o;minimum('cone_J',lowerJ);
}
const width=q(...requestedWidth),data={};
// In the shear formula the nonnegative factor is at most one for all outward radii.
mins.unbounded_cone_J=o.add(S.mul(Q.box(mins.shear_prime<0n?mins.shear_prime:0n,0n))).l;
if(mins.unbounded_cone_J<=0n)throw Error('Could not certify the entire outward ruling');for(const [k,t] of Object.entries(maxima))data[k]=Q.box(t,t);
const minJ=Q.box(mins.cone_J,mins.cone_J);if(minJ.l<=0n)throw Error('Nonpositive cone Jacobian on requested width '+String(Number(minJ.l)/Number(SCALE)));
let w=width,delta;for(let j=0;j<100;j++){const dr=q(23,8).mul(data.e1).add(q(31,16).mul(w).mul(data.e2)),du=w.mul(data.e1_theta.add(w.mul(data.e2_theta).div(q(2)))).div(R);
delta=dr.add(du);if(delta.h<dec('.00000035').l)break;w=w.div(q(2));}if(delta.h>=dec('.00000035').l)throw Error('No correction collar');
const deltaGram=q(2).mul(delta).add(delta.pow(2));const proj=q(BigInt(input.proj),10n**18n).add(S.sub(o)).add(data.e1).add(S.sub(o).mul(q(11,7))).add(S.sub(o)).add(delta);
if(deltaGram.h>=q(1,1000000).l)throw Error('Cone collar exceeds the metric tolerance');
if(proj.h>=o.l)throw Error('Lost projected embedding');
// The cone metric is E dr^2+r^2 dtheta^2. Bound the covariant
// second derivative of C=h*alpha(d/h)*e1+h^2*beta(d/h)*e2.
// alpha=u*(1-10u^3+15u^4-6u^5), beta=u*alpha/2.
// Absolute coefficient sums: alpha=(32,152,600), beta=(16,92,452).
const rr=q(600).mul(data.e1).div(w).add(q(452).mul(data.e2));
const rt=q(152).mul(data.e1_theta).add(q(92).mul(w).mul(data.e2_theta)).div(R)
 .add(q(32).mul(w).mul(data.e1_theta).add(q(16).mul(w.pow(2)).mul(data.e2_theta)).div(R.pow(2)));
const tt=q(32).mul(w).mul(data.e1_theta2).add(q(16).mul(w.pow(2)).mul(data.e2_theta2)).div(R.pow(2))
 .add(q(152).mul(data.e1).add(q(92).mul(w).mul(data.e2)).div(R));
const extra=Q.box(rr.h>tt.h?rr.h:tt.h,rr.h>tt.h?rr.h:tt.h).add(rt);
const curvature=data.cone_curvature.add(extra).div(o.sub(deltaGram));
if(curvature.h>=o.l)throw Error('The complete cone collar curvature is not below one');
maxima.complete_cone_collar_curvature=curvature.h;
maxima.covariant_second_correction=extra.h;
const toHi=v=>((v*10n**18n+SCALE-1n)/SCALE).toString(),toLo=v=>(v*10n**18n/SCALE-(v<0n&&v*10n**18n%SCALE?1n:0n)).toString();
return {cells_quarter:n/4+1,width:requestedWidth,correction_width_lower_at_1e18:toLo(w.l),upper_at_1e18:Object.fromEntries([...Object.entries(maxima),['collar_gram',deltaGram.h],['projected_DP_minus_I',proj.h]].map(([k,v])=>[k,toHi(v)])),lower_at_1e18:Object.fromEntries(Object.entries(mins).map(([k,v])=>[k,toLo(v)]))};
}
if(require.main===module){
 const fs=require('fs'),path=require('path'),[guard,input,n,p,d]=process.argv.slice(2),packet=JSON.parse(fs.readFileSync(input));
 if(!Number.isSafeInteger(+n)||+n<32||(+n&(+n-1))!==0||+p<=0||+d<=0)throw Error('Positive width and dyadic angular grid required');
 console.log(JSON.stringify({field:packet.field,certificate:capToCone(require(path.resolve(guard)),packet,+n,[+p,+d])}));
}

'use strict';
const I=require('./threefold_interval_v2'),polar=require('./c3_finite_cap_enclosure'),band=require('./c3_cap_height_band');
const {zero,unit,B,add,sub,mul,div,idiv,hull,frac,max,min,sqrt,out,neg}=I,dy=polar.exact;
const mag=x=>max([-x[0],x[1]]),sq=x=>[x[0]<=0n&&x[1]>=0n?0n:min([mul([x[0],x[0]],[x[0],x[0]])[0],mul([x[1],x[1]],[x[1],x[1]])[0]]),mul([mag(x),mag(x)],[mag(x),mag(x)])[1]],iv=(l,r)=>[l[0],r[1]],ck=(c,x)=>mul(frac(c),x);
function expPoint(v){const w=idiv([v,v],32);if(mag(w)>B/4n)throw Error('exp range');let a=unit,s=unit;
 for(let k=1;k<=19;k++){a=idiv(mul(a,w),k);s=add(s,a);}let rem=2n*mag(idiv(mul(a,w),20));s=add(s,[-rem,rem]);for(let j=0;j<5;j++)s=sq(s);return s;}
function exp(x){return [expPoint(x[0])[0],expPoint(x[1])[1]];}
function coeff(a,b,h){
 const c0=a[0],c1=mul(h,a[1]),hh=sq(h),c2=idiv(mul(hh,a[2]),2);
 const d=sub(b[0],add(c0,add(c1,c2))),e=sub(mul(h,b[1]),add(c1,ck(2,c2))),f=idiv(sub(mul(hh,b[2]),ck(2,c2)),2);
 return [c0,c1,c2,add(sub(ck(10,d),ck(4,e)),f),sub(add(ck(-15,d),ck(7,e)),ck(2,f)),add(sub(ck(6,d),ck(3,e)),f)];}
function poly(a,t,h){const v=[];for(let k=0;k<3;k++){let s=zero;for(let i=a.length-1;i>=k;i--)s=add(mul(s,t),ck(k===0?1:k===1?i:i*(i-1),a[i]));v.push(k===0?s:k===1?div(s,h):div(s,sq(h)));}return v;}
function capped(w,s,h,c){const d=c===0?s:sub(s,h),dist=c===0?d:neg(d),u0=div(dist,w);
 if(u0[0]>=B)return [unit,zero,zero,d];const t=[max([0n,u0[0]]),min([B,u0[1]])],a=sub(unit,t),r=mul(mul(sq(t),t),add(frac(10),mul(t,add(frac(-15),ck(6,t))))),p=div(ck(c===0?30:-30,mul(sq(t),sq(a))),w),pp=div(ck(60,mul(mul(t,a),sub(unit,ck(2,t)))),sq(w));return [r,p,pp,d];}
function mix(x,c,w){const [v,p,pp,d]=w;if(v[0]===B&&v[1]===B&&p[0]===0n&&p[1]===0n&&pp[0]===0n&&pp[1]===0n)return x;const f=[add(c[0],mul(d,add(c[1],idiv(mul(d,c[2]),2)))),add(c[1],mul(d,c[2])),c[2]],a=x.map((t,i)=>sub(t,f[i]));return [add(f[0],mul(v,a[0])),add(f[1],add(mul(p,a[0]),mul(v,a[1]))),add(f[2],add(mul(pp,a[0]),add(ck(2,mul(p,a[1])),mul(v,a[2]))))];}
function cap(par,lambda,sgn){
 const [co,b0,S]=par,z=polar.radial(co,b0,S).y,[r,p,b]=z,g=div(unit,sqrt(sub(unit,mul(dy(co),sq(r))))),a=mul(r,b),K=mul(sq(g),sub(sq(g),sq(a))),R=mul(r,lambda),pw=ck(sgn,p),u=div(pw,R),cur=div(K,sq(lambda));
 const d1=ck(2,u),d2=ck(-2,add(cur,sq(u))),n=div(a,lambda),m=ck(sgn,mul(g,n));return {R,d1,d2,V:mul(sq(R),sub(n,m)),axChord:mul(lambda,add(z[5],z[9]))};}
function certify(g,N=12){
 const S=cap(band.input.S,dy(band.input.lambda),1),Ncap=cap(band.input.N,unit,-1),c=frac(207,100),delta=frac(1,100000000),bands=g.ends.map((e,i)=>{const q=i?Ncap:S,a=e.map(v=>add(dy(v),[-delta[1],delta[1]]));
 if(expPoint(a[0][0])[1]>sq(q.R)[0]||expPoint(a[0][1])[0]<sq(q.R)[1]||q.d1[0]<a[1][0]||q.d1[1]>a[1][1]||q.d2[0]<a[2][0]||q.d2[1]>a[2][1])throw Error('analytic polar germ escaped');return a;});
 if(mul(S.axChord,c)[0]<=frac(10)[1]||S.V[1]>=0n||Ncap.V[0]<=0n)throw Error('polar frame orientation or diameter');
 const L=dy(g.L),width=dy(g.width),nodes=g.knots.map(row=>row.map(dy));let tail=zero,capMax=zero,lok=8n*B,hik=-8n*B,crossings=0,boxes=0;
 for(let i=nodes.length-2;i>=0;i--){const a=nodes[i],b=nodes[i+1],h=sub(b[0],a[0]),C=[coeff(a.slice(1,4),b.slice(1,4),h),coeff(a.slice(4,7),b.slice(4,7),h)],ds=idiv(h,N);
  for(let j=N-1;j>=0;j--){const t=iv(frac(j,N),frac(j+1,N)),s=add(a[0],mul(h,t)),side=s[1]<L[0]/2n?0:1,w=capped(width,s,L,side),e=mix(poly(C[0],t,h),[zero,zero,zero],w),f=mix(poly(C[1],t,h),bands[side],w),x=exp(idiv(e[0],2)),r=exp(idiv(f[0],2)),p=idiv(div(mul(f[1],r),x),2),K=neg(div(add(idiv(f[2],2),idiv(mul(f[1],sub(f[1],e[1])),4)),sq(x)));
   lok=min([lok,K[0]]);hik=max([hik,K[1]]);if(mag(K)>sq(c)[0])throw Error('wide interval Gaussian bound '+i+'/'+j);
   const H=div(add(sq(c),K),ck(2,c)),M=K[0]>0n?div(ck(2,sub(H,sqrt(K))),polar.pi):div(ck(4,H),polar.pi);
   if(K[0]<=0n&&K[1]>=0n)crossings++;const rate=div(x,r),dT=mul(rate,ds),atten=exp(ck(-3,tail)),gp=add(frac(3),p),wt=ck(2,mul(mul(ds,x),r));
   const cost=mul(mul(wt,[0n,mag(gp)]),mul(M,atten));capMax=add(capMax,[0n,cost[1]]);tail=add(tail,dT);boxes++;
  }
 }
 const lhs=sub(Ncap.V,mul(exp(ck(-3,tail)),S.V)),gap=sub(lhs,capMax);
 if(!(gap[0]>0n))throw Error('unresolved '+JSON.stringify([out(lhs),out(capMax),out(gap),boxes]));
 return {N,boxes,crossings,southDiameter:out(S.axChord),C:2.07,K:out([lok,hik]),tau:out(tail),required:out(lhs),maximum:out(capMax)[1],margin:out(gap)[0],capGermLogJetSlack:'1e-8'};
}
module.exports={certify};
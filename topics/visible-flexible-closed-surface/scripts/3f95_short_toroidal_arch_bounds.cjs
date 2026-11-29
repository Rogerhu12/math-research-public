'use strict';
// All scalar enclosures below use only directed-error arithmetic on finite
// small IEEE doubles. trigonometric values use interval Taylor series.
const pad=2**-46,pt=x=>[x,x],hull=(x,y)=>[Math.min(x[0],y[0]),Math.max(x[1],y[1])];
function ball(a,b){const d=pad*Math.max(1,Math.abs(a),Math.abs(b));return [a-d,b+d]}
const dec=x=>ball(x,x),add=(a,b)=>ball(a[0]+b[0],a[1]+b[1]),neg=a=>[-a[1],-a[0]],
 sub=(a,b)=>add(a,neg(b));
function mul(a,b){const x=a[0]*b[0],y=a[0]*b[1],z=a[1]*b[0],w=a[1]*b[1];return ball(Math.min(x,y,z,w),Math.max(x,y,z,w))}
function div(a,b){if(b[0]<=0)throw Error('positive denominator required');return mul(a,ball(1/b[1],1/b[0]))}
const sq=a=>{const v=mul(a,a);return [a[0]<=0&&a[1]>=0?0:v[0],v[1]]},
 scale=(c,x)=>mul(pt(c),x),one=pt(1),zero=pt(0),pi=[3.141592653589792,3.141592653589795],
 U=div(pi,pt(3)),rise=(x,c)=>ball(x[0]-c,x[1]+c),mid=(x,y)=>scale(.5,add(x,y)),
 dot=(a,b)=>a.reduce((s,v,i)=>add(s,mul(v,b[i])),zero),
 cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))];
function sqrt(a){
 if(a[0]<=0)throw Error('strict positive square required');
 const z=ball(Math.sqrt(a[0]),Math.sqrt(a[1]));
 if(sq(pt(z[0]))[1]>a[0]||sq(pt(z[1]))[0]<a[1]){
  const zz=ball(z[0]-2e-12,z[1]+2e-12);
  if(zz[0]<=0||sq(pt(zz[0]))[1]>a[0]||sq(pt(zz[1]))[0]<a[1])throw Error('sqrt verification');
  return zz;
 }
 return z
}
function sincos(a){
 // Reduce a point enclosure, then reinstate its radius by the global
 // one-Lipschitz bound. The chosen Taylor argument satisfies |x|<.81.
 const center=(a[0]+a[1])/2,radius=Math.max(center-a[0],a[1]-center)+4e-14;
 const k=Math.round(center/(Math.PI/2)),x=sub(pt(center),scale(k/2,pi)),xx=neg(sq(x));
 if(Math.max(-x[0],x[1])>.81)throw Error('trig reduction');
 let C=one,S=x,c=one,s=x;
 for(let j=1;j<=10;j++){
  c=div(mul(xx,c),pt((2*j-1)*(2*j)));C=add(C,c);
  s=div(mul(xx,s),pt((2*j)*(2*j+1)));S=add(S,s);
 }
 // Taylor remainders <=.81^21/21! < 1e-20; pad dominates.
 C=rise(C,radius+2e-14);S=rise(S,radius+2e-14);
 return [[S,C],[C,neg(S)],[neg(S),neg(C)],[neg(C),S]][((k%4)+4)%4]
}
function integrate(end,n,fn,maxSecond){
 // fn returns pairs. The componentwise midpoint remainder per cell is
 // h^3 max|f''|/24. Symmetric outward enclosure includes exact nodes.
 const step=div(end,pt(n)),width=step[1],rem=div(scale(maxSecond,mul(sq(step),step)),pt(24))[1];
 let sum=[zero,zero];const nodes=[sum],cells=[],centers=[];
 for(let j=0;j<n;j++){
  const arg=scale(j+.5,step),val=fn(arg);
  const half=scale(.5,step),quarter=scale(j+.25,step),atq=fn(quarter);
  centers.push(sum.map((z,k)=>add(z,rise(mul(half,atq[k]),rem/7.99999999999+2e-15))));
  const increment=val.map(v=>rise(mul(step,v),rem));
  const next=sum.map((z,k)=>add(z,increment[k]));
  // On the full cell, integration from the nearest of its two endpoints
  // traverses at most half a cell; both integrands have magnitude <=1.
  cells.push(sum.map((z,k)=>rise(hull(z,next[k]),width*.500000000001+1e-14)));
  sum=next;nodes.push(sum);
 }
 return {nodes,cells,centers,total:sum,step}
}
function smooth(t){const t2=sq(t);return mul(mul(t2,t),add(pt(10),mul(t,sub(scale(6,t),pt(15)))))}
const S=t=>hull(smooth(pt(t[0])),smooth(pt(t[1])));
const unit=x=>[Math.max(0,Math.min(1,x[0])),Math.max(0,Math.min(1,x[1]))];
function alpha(x,kind){
 if(kind==='pairs'||(typeof kind==='object'&&'p' in kind)){
  const p=dec(kind==='pairs'?-.14:kind.p),q=dec(kind==='pairs'?.02:kind.q),[s3,c3]=sincos(scale(3,x)),[s6,c6]=sincos(scale(6,x));
  return [add(x,add(mul(p,s3),mul(q,s6))),add(one,add(scale(3,mul(p,c3)),scale(6,mul(q,c6))))];
 }
 const tau=dec(Number(kind)),k=dec(.63),u0=dec(.89),w=[.05523651221770,.05523651221790];
 const A=div(mul(sub(one,k),U),sub(sub(U,u0),scale(.5,w)));
 const us=sub(x,u0),y=unit(div(us,w));
 const y5=mul(mul(sq(y),sq(y)),y);
 function hor(v,co){let q=pt(co.at(-1));for(let i=co.length-2;i>=0;i--)q=add(pt(co[i]),mul(v,q));return q}
 function smooth9(y){const v=mul(mul(sq(y),sq(y)),y);return mul(v,hor(y,[126,-420,540,-315,70]))}
 function integ(y){const z=mul(mul(sq(y),sq(y)),sq(y));return mul(w,mul(z,hor(y,[21,-60,67.5,-35,7])))}
 const limited=hull(integ(pt(y[0])),integ(pt(y[1])));
 const I=us[1]<=0?zero:us[0]>=w[1]?sub(us,scale(.5,w)):
         us[1]>=w[0]?hull(limited,sub([Math.max(us[0],w[0]),us[1]],scale(.5,w))):limited;
 const v=add(mul(k,x),mul(A,I));
 const K=add(k,mul(A,hull(smooth9(pt(y[0])),smooth9(pt(y[1])))));
 return [add(mul(sub(one,tau),x),mul(tau,v)),add(sub(one,tau),mul(tau,K))]
}
function angular(n,kind,centerOnly=false){
 const b=dec(.45),st=div(U,pt(n)),int=integrate(U,n,x=>sincos(alpha(x,kind)[0]),(kind==='pairs'||(typeof kind==='object'&&'p' in kind))?6:180);
 const [sU,cU]=sincos(U);
 const A=mul(b,add(int.total[0],mul(div(cU,sU),int.total[1])));
 const rows=[];
 for(let j=0;j<n;j++){
  const x=centerOnly?scale(j+.5,st):hull(scale(j,st),scale(j+1,st)),[sx,cx]=sincos(x),[s,c]=(centerOnly?int.centers:int.cells)[j];
  const gx=sub(A,mul(b,s)),gy=mul(b,c);
  const dr=sub(add(mul(gx,cx),mul(gy,sx)),b),dt=sub(mul(gy,cx),mul(gx,sx));
  const [av,ka]=alpha(x,kind),[sn,cs]=sincos(sub(av,x));
  rows.push([[dr,dt],[neg(mul(b,sn)),mul(b,sub(cs,one))],
             [mul(b,sub(one,mul(ka,cs))),neg(mul(b,mul(ka,sn)))]]);
 }
 return rows
}
function radial(n,includeInlet=false,centerOnly=false){
 const R=dec(1.0482754171890625),b=dec(.45),H=dec(.96),dh=sub(dec(.7266922510173695),H),
 L=dec(1.4679531693636219),frac=dec(.44),st=div(one,pt(n));
 const v=integrate(one,n,x=>sincos(mul(pi,S(x))),98);
 const c=div(sub(R,b),mul(L,v.total[0]));
 const rows=[];
 for(let i=0;i<n;i++){
  if(!includeInlet&&(i+1)/n<frac[0])continue;
  const t=centerOnly?scale(i+.5,st):hull(scale(i,st),scale(i+1,st)),w=S(t),x=mul(t,sub(one,t)),
    w1=div(scale(30,sq(x)),L),w2=div(scale(60,mul(x,sub(one,scale(2,t)))),sq(L)),
    [ss,cc]=sincos(mul(pi,w)),ir=(centerOnly?v.centers:v.cells)[i][0],ic=(centerOnly?v.centers:v.cells)[i][1];
  rows.push({i,r:sub(R,mul(mul(c,L),ir)),z:add(H,add(mul(L,ic),mul(dh,sub(one,w)))),
   v:neg(mul(c,ss)),vz:sub(cc,mul(dh,w1)),a:neg(mul(c,mul(cc,mul(pi,w1)))),
   az:sub(neg(mul(ss,mul(pi,w1))),mul(dh,w2)),w,w1,w2});
 }
 return rows
}
function prove(nt=768,nu=512,kind='pairs',incoming=null){
 const pair=kind==='pairs'||(typeof kind==='object'&&'p' in kind);
 if(pair&&typeof kind==='object'&&(Math.abs(kind.p)>.140000000000001||Math.abs(kind.q)>.020000000000001))throw Error('invalid pair sleeve');
 if(!pair&&(!Number.isFinite(Number(kind))||Number(kind)<0||Number(kind)>1))throw Error('invalid turning sleeve');
 const core=dec(pair?.60:.64),reach=dec(.115),K=dec(8.65);
 const cp=!!incoming?.centerOnly,cache=incoming?.domainCache;
 function memo(key,make){if(!cache)return make();if(!cache.has(key))cache.set(key,make());return cache.get(key)}
 const meridians=memo("r"+nt+":"+Boolean(incoming)+":"+cp,()=>radial(nt,!!incoming,cp));
 const u=memo("u"+nu+":"+JSON.stringify(kind)+":"+cp,()=>angular(nu,kind,cp));
 const out={kind,nt,nu,boxes:0,area:9,minrho:9,z:9,W:9,norm:0,mixed:0,minSylvester:9,maxOffset:0,gram_upper:0};
 for(const {i,r,z,v,vz,a,az,w,w1,w2} of meridians){
  if(incoming?.onlyRows&&!incoming.onlyRows.has(i))continue;
  const change=incoming?incoming(i,nt,nu):null;
  if(!incoming&&z[0]<=.8)throw Error('high axial germ');
  const gram=[];
  for(let j=0;j<nu;j++){
   const [p,q,d]=u[j];
   const P=[add(r,mul(w,p[0])),mul(w,p[1]),z],V=[add(v,mul(w1,p[0])),mul(w1,p[1]),vz],
    U=[mul(w,q[0]),add(r,mul(w,q[1])),zero],A=[add(a,mul(w2,p[0])),mul(w2,p[1]),az],
    B=[mul(w1,q[0]),add(v,mul(w1,q[1])),zero],D=[sub(mul(w,d[0]),r),mul(w,d[1]),zero];
   if(change){const jets=[P,V,U,A,B,D];for(let k=0;k<6;k++)for(let ax=0;ax<3;ax++)jets[k][ax]=add(jets[k][ax],change[k][ax][j])}
   const height=P[2],pos=x=>[Math.max(0,x[0]),Math.max(0,x[1])],clip=(x,m)=>[Math.min(x[0],m[0]),Math.min(x[1],m[1])];
   const diff=pos(sub(height,dec(.78))),small=clip(diff,dec(.02)),axial=add(div(sq(small),dec(.04)),pos(sub(diff,dec(.02))));
   const E=dot(V,V),F=dot(V,U),G=dot(U,U);
   gram.push([E,F,G]);
   if(incoming?.jetCell)incoming.jetCell(i,j,[P,V,U,A,B,D],E,F,G);
   if(incoming?.metricOnly)continue;
   const N=cross(U,V),area2=dot(N,N);
   if(area2[0]<=0&&incoming?.inspect){incoming.inspect(i,j,null);continue}
   const ar=sqrt(area2),nn=N.map(x=>div(x,ar));
   const rho=sqrt(add(sq(P[0]),sq(P[1]))),wxy=sub(one,div(core,rho));
   const W=add(mul(wxy,add(mul(P[0],nn[0]),mul(P[1],nn[1]))),mul(axial,nn[2]));
   const l=dot(nn,A),m=dot(nn,B),h=dot(nn,D);
   let sy=9;
   for(const sign of [-1,1]){
    const XX=add(mul(K,E),scale(sign,l)),XY=add(mul(K,F),scale(sign,m)),YY=add(mul(K,G),scale(sign,h));
    sy=Math.min(sy,XX[0],sub(mul(XX,YY),sq(XY))[0]);
   }
   const size=sqrt(add(sq(rho),sq(height))),mixed=sqrt(add(sq(add(dec(2.194),rho)),sq(add(dec(.233),height))));
   const Jh=sub(mul(P[0],nn[1]),mul(P[1],nn[0])),Bh=add(sq(nn[0]),sq(nn[1]));
   // rho_v >= rho-r holds on the whole normal segment. Either this
   // sufficient ratio or the full differential condition may pay each box.
   const ratio=div(mul(core,sq(Jh)),mul(add(one,Bh),mul(sq(sub(rho,reach)),sub(rho,reach))));
   const offset=Math.min(div(add(scale(.5,core),reach),rho)[1],ratio[1]);
   out.boxes++;out.area=Math.min(out.area,ar[0]);out.minrho=Math.min(out.minrho,rho[0]);
   out.z=Math.min(out.z,height[0]);out.W=Math.min(out.W,W[0]);out.norm=Math.max(out.norm,size[1]);
   out.mixed=Math.max(out.mixed,mixed[1]);out.minSylvester=Math.min(out.minSylvester,sy);
   out.maxOffset=Math.max(out.maxOffset,offset);
   if(incoming?.inspect)incoming.inspect(i,j,[ar[0],rho[0],height[0],W[0],size[1],mixed[1],sy,offset]);
  }
  // The literal 181 samples are midpoints of equal subdivisions of [0,pi/3].
  // Their radial enclosures share the same exact meridian. Include either
  // adjoining angular cell if a binary evaluator rounds across a partition.
  let e=zero,g=zero;
  for(let k=0;k<181;k++){
   const idx=Math.min(nu-1,Math.floor((2*k+1)*nu/362)),js=[idx];
   if((2*k+1)*nu%362===0&&idx>0)js.push(idx-1);
   const at=axis=>js.map(j=>gram[j][axis]).reduce(hull);
   e=add(e,div(at(0),pt(181)));g=add(g,div(at(2),pt(181)));
  }
  // The right germ can be active only inside the last .0001 physical units.
  // A convex combination of both target intervals is enclosed by their hull.
  if(incoming&&i/nt<.0001/1.4679){e=hull(e,one);g=hull(g,[1.03,1.08])}
  if(i/nt>1-.0001/1.4679-1/nt){e=hull(e,one);g=hull(g,sq(dec(.45)))}
  if(incoming?.capture)incoming.capture(i,e,g);
  if(incoming?.metricOnly)continue;
  if(incoming?.frozen){[e,g]=incoming.frozen(i)}
  const den=sqrt(mul(e,g)),maxabs=x=>Math.max(-x[0],x[1]);
  for(const [E,F,G] of gram){
   const x=sub(div(E,e),one),y=sub(div(G,g),one),f=div(F,den);
   const v=add(pt(Math.max(maxabs(x),maxabs(y))),pt(maxabs(f)))[1];
   out.gram_upper=Math.max(out.gram_upper,v);
   if(incoming?.gramCell)incoming.gramCell(i,v)
  }
 }
 out.pass=out.z>.348&&out.area>.015&&out.W>.115&&out.norm<1.879&&out.mixed<3.759&&out.minSylvester>0&&out.maxOffset<1;
 return out
}
if(typeof module!=='undefined'&&require.main===module){
 const row=prove(Number(process.argv[2]||768),Number(process.argv[3]||512),process.argv[4]||'pairs');
 console.log(JSON.stringify(row));if(!row.pass)process.exitCode=1
}

if(typeof module!=="undefined")module.exports={prove,pt,dec,hull,ball,add,sub,neg,sq,mul,scale,div,sincos,angular,pi,U,one,zero};

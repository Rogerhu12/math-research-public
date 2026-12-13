'use strict';
const w=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {controls}=require('./r940_keep_a_straight_exterior_channel_through_a_real_compact_inner_rolling_body_over_every_revised_screw_pitch.js');
const {positions,extra,splitChannelControls}=require('./r940_certify_a_separately_bendable_return_sheet_inside_the_exterior_channel_of_the_revised_screw.js');


function localTongueFrame(b,cfg,H,w){
 const {I,Q,one,zero,sub,add,neg,mul,div,sq,scale,root,trig}=b.g,{evaluate,profile}=b.analytic,{h,h2,om,peak}=H,j=evaluate(w),gap=sub(sq(j.j),h2),gg=root(gap),rk=root(j.K),sg=trig(scale(sub(w,peak),.5),false),def=mul(j.K,sub(one,div(profile(j,h2),sq(om)))),z2=mul(div(sq(j.j),gap),def);
 if(z2[1]<0)throw Error('negative squared vertical derivative');
 let zp=root([Math.max(0,z2[0]),z2[1]]);if(sg[1]<0)zp=neg(zp);else if(sg[0]<=0)zp=[-zp[1],zp[1]];
 const up=neg(div(mul(h,zp),sq(j.j)));if(j.L===undefined)return {up,zp};
 const r=div(gg,om),rp=div(mul(j.j,j.jp),mul(om,gg)),den=mul(j.j,rk),n=[div(mul(gg,zp),den),div(mul(h,rp),den),neg(div(mul(gg,rp),den))],T0=[zero,div(gg,j.j),div(h,j.j)],T1=[div(rp,rk),div(mul(gg,up),rk),div(add(zp,mul(h,up)),rk)],sn=trig(w,false),cs=trig(w,true),sh=trig(scale(w,.5),false),ch=trig(scale(w,.5),true),c2=trig(scale(w,2),true),Lp=add(add(mul(Q(cfg.L1,2000),ch),mul(Q(7*cfg.L7,2000),mul(ch,mul(sq(sh),sq(sq(sh)))))),add(mul(Q(cfg.LC,1000),sub(mul(ch,cs),scale(mul(sh,sn),.5))),mul(Q(2*cfg.LS,1000),c2))),a=mul(j.j,Lp),K=neg(div(sub(j.jpp,div(mul(j.jp,j.Kp),scale(j.K,2))),mul(j.j,j.K))),q=neg(div(mul(mul(om,gg),n[0]),sq(j.j))),m=div(mul(om,h),sq(j.j)),lim=div(one,Q(92,100))[1],l=q[0]*q[1]>0?div(add(K,sq(m)),q):[-lim,lim];
 const linear=(x,y)=>T0.map((v,i)=>add(mul(x,v),mul(y,T1[i]))),speed=root(add(sq(a),j.K));
 return {up,zp,r,n,L:j.L,T:linear(a,rk),D:linear(div(rk,speed),neg(div(a,speed))),Np:linear(neg(add(mul(a,q),mul(rk,m))),neg(add(mul(a,m),mul(rk,l))))};
}
// Integrate from the attachment latitude in the two directions, retaining correlated relative poses.
function relativeTongueTable(b,cfg,hLower,hUpper,F=384,subdivision=32,anchorNumerator=73,anchorDenominator=96){
 const {Q,I,one,zero,pi,add,sub,neg,mul,div,sq,scale,root,trig}=b.g,{extrema}=b.analytic,N=F*subdivision,dt=div(scale(pi,4),I(N)),index=anchorNumerator*F/anchorDenominator;
 if(!Number.isSafeInteger(index)||F%2||!Number.isSafeInteger(subdivision)||subdivision<2||subdivision%2)throw Error('missing anchor, period half, or quadrature midpoint');
 const lo=Math.max(0,hLower,-hUpper),hi=Math.max(Math.abs(hLower),Math.abs(hUpper)),p=extrema(I(lo)),q=extrema(I(hi)),H={h:[hLower,hUpper],h2:sq([hLower,hUpper]),om:[p.omega[0],q.omega[1]],peak:[q.peak[0],p.peak[1]]},anchor=localTongueFrame(b,cfg,H,scale(dt,index*subdivision)),R=Q(87,100),cells=new Array(F),midpoints=new Array(F);let absPose=null;
 const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])];
 function full(x,phase,z){
  const cs=trig(phase,true),sn=trig(phase,false),rot=v=>[sub(mul(cs,v[0]),mul(sn,v[1])),add(mul(sn,v[0]),mul(cs,v[1])),v[2]],v=[zero,R,neg(R)].map(t=>rot([add(x.r,mul(t,x.n[0])),mul(t,x.n[1]),add(z,mul(t,x.n[2]))]));
  return {v,phase,T:rot(x.T),N:rot(x.n),Np:rot(x.Np),D:rot(x.D)};
 }
 const anch=full(anchor,zero,zero);
 for(const side of [-1,1]){
  let U=zero,Z=zero;
  for(let k=0;k<F/2;k++){
   const idx=(index+(side>0?k:-1-k)+F)%F,first=idx*subdivision;let ub=U,zb=Z,um,zm;
   for(let ii=0;ii<subdivision;ii++){
    const i=first+(side>0?ii:subdivision-1-ii),u=scale(dt,i),v=scale(dt,i+1),a=localTongueFrame(b,cfg,H,[u[0],v[1]]),step=side>0?dt:neg(dt);
    U=add(U,mul(step,a.up));Z=add(Z,mul(step,a.zp));ub=hull(ub,U);zb=hull(zb,Z);if(ii+1===subdivision/2){um=U;zm=Z;}
   }
   if((side>0&&idx===F-1)||(side<0&&idx===0)){const delta=sub(anchor.L,U);absPose={angle:mul(H.om,delta),z:sub(mul(H.h,delta),Z)};}
   const u=scale(dt,first),v=scale(dt,first+subdivision),x=localTongueFrame(b,cfg,H,[u[0],v[1]]),t=add(sub(x.L,anchor.L),ub);cells[idx]=full(x,mul(H.om,t),add(zb,mul(H.h,t)));const center=localTongueFrame(b,cfg,H,scale(dt,first+subdivision/2)),mt=add(sub(center.L,anchor.L),um);midpoints[idx]=full(center,mul(H.om,mt),add(zm,mul(H.h,mt)));
  }
 }
 if(!absPose)throw Error("missing initial phase crossing");return {world:cells,midpoints,anchor:anch,absPose,H,dt:scale(dt,subdivision)};
}

function priceTrueTongue(b,table){
 const {Q,I,add,sub,mul,div,sq,root,trig,scale}=b.g,zero=I(0),R=Q(87,100),len=Q(6,5),F=table.world.length;
 if(73*F%96)throw Error('anchor absent from latitude mesh');
 const j=73*F/96,rad2=()=>sq(scale(R,2))[1];
 const plus=(a,v)=>a.map((x,i)=>add(x,v[i])),minus=(a,v)=>a.map((x,i)=>sub(x,v[i])),mulv=(a,v)=>v.map(x=>mul(a,x)),dot=(a,b)=>a.reduce((s,v,i)=>add(s,mul(v,b[i])),zero),n2=a=>a.reduce((s,v)=>add(s,sq(v)),zero),unit=x=>mulv(div(I(1),root(n2(x))),x),
 hull=(a,b)=>a.map((x,i)=>[Math.min(x[0],b[i][0]),Math.max(x[1],b[i][1])]),size=x=>Math.max(-x[0],x[1]);
 // Coordinates in a single ambient frame. C, T and N' enclose their whole latitude cells.
 const world=table.world,T=unit(table.anchor.T),n=table.anchor.N,D=table.anchor.D,anchor=table.anchor.v;
 const local=new Set();let nearMargin=Infinity;
 // Remove the diagonal by the signed double integral for the symmetric normal chord.
 for(const side of [-1,1]){
  const cut=10,coeff=div(I(1),I(cut)),pieces=[];
  const zeroVec=[zero,zero,zero];
  for(let i=0;i<Math.min(F/6,Math.ceil(F*.065));i++){
   const q=(j+(side===1?i:-1-i)+F)%F;pieces.push(world[q]);
   const slice=Array.from({length:cut},(_,k)=>{
    const a=Math.floor(i*k/cut),z=Math.min(i,Math.floor((i+1)*(k+1)/cut));let T=pieces[a].T,M=pieces[a].Np;
    for(let l=a+1;l<=z;l++){T=hull(T,pieces[l].T);M=hull(M,pieces[l].Np);}return {T,M};
   });
   const av=mulv(coeff,slice.reduce((s,x)=>plus(s,x.T),zeroVec)),am=mulv(coeff,slice.reduce((s,x)=>plus(s,x.M),zeroVec));let es=zero;
   for(let k=0;k<cut;k++){const x=slice[k],s=dot(x.T,x.M);es=add(es,scale(sub(I(s[1]),I(s[0])),.5));
    for(let l=k+1;l<cut;l++){const y=slice[l];const diff=sub(dot(x.T,y.M),dot(y.T,x.M));es=add(es,I(size(diff)));}}
   const upper=mul(es,sq(coeff)),Ddot=dot(av,D),Mdot=dot(am,D),c1=sq(add(Ddot,mul(R,Mdot))),c2=sq(sub(Ddot,mul(R,Mdot))),cost=I(Math.max(c1[1],c2[1])),margin=sub(sub(sub(n2(av),mul(sq(R),n2(am))),scale(mul(R,upper),2)),cost)[0];
   if(margin>0){local.add(q);nearMargin=Math.min(nearMargin,margin);}
  }
 }
 const bothContactJets=local.has(j)&&local.has(j-1);
 let gap=Infinity,fail=0,first=[],stationary=0;
 // A remaining global minimum is stationary in latitude and minimizes a convex quadratic along the arm.
 for(let i=0;i<F;i++){if(local.has(i))continue;const q=world[i];
  let m=Infinity;
  for(let s=0;s<=1;s++){
    const v=minus(anchor[s+1],q.v[2-s]),along=dot(v,D),candidate=[Math.max(0,Math.min(len[0],-along[1])),Math.max(0,Math.min(len[1],-along[0]))],qT=plus(q.T,mulv(scale(R,s?1:-1),q.Np)),delta=plus(v,mulv(candidate,D)),deriv=dot(delta,qT);
    if(deriv[0]>0||deriv[1]<0){stationary++;continue;}
    const lower=Math.max(n2(delta)[0],add(add(sq(dot(v,T)),sq(dot(v,n))),sq(add(along,candidate)))[0]);m=Math.min(m,lower);
  }
  gap=Math.min(gap,m);if(m<=rad2()){fail++;if(first.length<2)first.push([i,m]);}
 }
 return{pass:fail===0&&bothContactJets,fail,first,stationary,near:local.size,nearMargin,gap};
}

function crossCanalAndTongue(base,tab,ctx,from,to,initial=false){
 const {I,Q,one,zero,add,sub,mul,div,sq,scale,root,trig,neg}=base.g,range=[from,to],R=Q(87,100),len=Q(6,5),beta=Q(65,100),L=Q(35,100),n=tab.anchor.N,D=tab.anchor.D,p=tab.anchor.v[0],{angle,z}=tab.absPose,cs=trig(angle,true),sn=trig(angle,false),rot=v=>[sub(mul(cs,v[0]),mul(sn,v[1])),add(mul(sn,v[0]),mul(cs,v[1])),v[2]],move=v=>{const a=rot(v);a[2]=add(a[2],z);return a;};
 const plus=(a,b)=>a.map((q,i)=>add(q,b[i])),minus=(a,b)=>a.map((q,i)=>sub(q,b[i])),mulv=(x,v)=>v.map(q=>mul(x,q)),dot=(a,b)=>a.reduce((s,q,i)=>add(s,mul(q,b[i])),zero),n2=a=>a.reduce((s,q)=>add(s,sq(q)),zero),unit=x=>mulv(div(one,root(n2(x))),x),cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))],blend=(a,b)=>add(a,mul(range,sub(b,a))),e=unit(ctx.a.e.map((q,i)=>blend(q,ctx.b.e[i]))),ref=ctx.a.p.map((q,i)=>blend(q,ctx.b.p[i])),i=unit([e[1],neg(e[0]),zero]),j=cross(e,i),yl=blend(Q(ctx.p0[1],1000),Q(ctx.p1[1],1000)),phi=blend(Q(ctx.p0[0],1000),Q(ctx.p1[0],1000)),height=add(yl,[-L[1],L[1]]),rad=Q(1747,1000),cells=[];
 for(let k=0;k<24;k++){const a=add(phi,mul(beta,[Q(-24+2*k,24)[0],Q(-22+2*k,24)[1]]));cells.push([mul(rad,trig(a,true)),mul(rad,trig(a,false)),height]);}
 let bore=Infinity,crossMin=Infinity,maxD=0;
 for(let k=0;k<24;k++){
  const u=mul(len,[k/24,(k+1)/24]),sh=mulv(u,D),ins=plus(tab.anchor.v[2],sh),outs=plus(tab.anchor.v[1],sh),frame=x=>{const d=minus(move(x),ref);return [dot(i,d),dot(j,d),dot(e,d)];},a=frame(ins),b=frame(outs);bore=Math.min(bore,n2(a.slice(0,2))[0]);
  for(const c of cells){crossMin=Math.min(crossMin,n2(minus(b,c))[0]);if(initial)maxD=Math.max(maxD,n2(minus(a,c))[1]);}
  if(initial)for(const x of tab.world)maxD=Math.max(maxD,n2(minus(ins,x.v[2]))[1]);
 }
 const bounds=x=>root([Math.max(0,x),Math.max(0,x)]);
 return{bore:bounds(bore)[0],crossMin:bounds(crossMin)[0],maxD:bounds(maxD)[1]};
}

function testSixFoldAxes() {
 const P=65521,F=x=>((x%P)+P)%P,inv=x=>{let z=1,a=F(x),n=P-2;while(n){if(n%2)z=F(z*a);a=F(a*a);n=Math.floor(n/2);}return z;},rat=(a,b)=>F(a*inv(b)),dot=(a,b)=>F(a.reduce((s,x,i)=>s+x*b[i],0)),cross=(a,b)=>[F(a[1]*b[2]-a[2]*b[1]),F(a[2]*b[0]-a[0]*b[2]),F(a[0]*b[1]-a[1]*b[0])],mat=(A,x)=>A.map(row=>dot(row,x)),mul=(A,B)=>A.map(row=>[0,1,2].map(j=>dot(row,B.map(r=>r[j])))),add=(a,b)=>a.map((v,i)=>F(v+b[i])),sub=(a,b)=>a.map((v,i)=>F(v-b[i])),I=[[1,0,0],[0,1,0],[0,0,1]];
 // Rational rotations at half-tangents c/32 evaluate the six rational spatial screw axes.
 const axes=[[0,1,1],[3,4,5],[-3,4,5],[4,3,5],[0,1,1],[-4,3,5]],coeff=[1,-1,2,1,-2,1];let A=I,t=[0,0,0],twists=[];
 for(let k=0;k<6;k++){
  const [u,v,d]=axes[k],axis=[rat(u,d),rat(v,d),0],p=[rat(60+k*9,100),0,0],w=mat(A,axis),world=add(mat(A,p),t),moment=cross(world,w);twists.push([...w,...moment]);
  const z=rat(coeff[k],32),z2=F(z*z),cos=rat(1-z2,1+z2),sin=rat(2*z,1+z2),skew=[[0,0,axis[1]],[0,0,-axis[0]],[-axis[1],axis[0],0]],R=I.map((row,i)=>row.map((a,j)=>F(F(cos*a+sin*skew[i][j])+F(1-cos)*F(axis[i]*axis[j])))),move=sub(p,mat(R,p));
  t=add(t,mat(A,move));A=mul(A,R);
 }
 let det=1;for(let j=0;j<6;j++){
  const k=twists.findIndex((row,i)=>i>=j&&row[j]!==0);if(k<0)return 0;
  if(k!==j){[twists[j],twists[k]]=[twists[k],twists[j]];det=F(-det);}const v=twists[j][j];det=F(det*v);
  for(let i=j+1;i<6;i++){let f=F(twists[i][j]*inv(v));for(let k=j;k<6;k++)twists[i][k]=F(twists[i][k]-f*twists[j][k]);}
 }
 return det;
}

function verifyTongue(first,last){
const {base,cfg}=w.certifiedBase(),rows=splitChannelControls(base,controls,positions,extra),cache=new Map(),out=[],get=(f,s)=>{const key=f+'x'+s;if(!cache.has(key))cache.set(key,w.makeSharedLatitudeTable(base,f,s));return cache.get(key);};
for(let i=first;i<=last;i++){
 const row=rows[i],a=row.ha,b=row.hb,den=row.den,leaves=[],fail=[],Q=base.g.Q;let visits=0;
 function node(k,d){
  const n=2**d,lo=Q(a*n+(b-a)*k,den*n)[0],hi=Q(a*n+(b-a)*(k+1),den*n)[1],dh=hi-lo;
  // Wide spans would obscure the sharp maximum in the signed meridian. Split the pitch first.
  if(dh>(hi<1.24?.045:hi<1.46?.02:.009)){node(k*2,d+1);node(k*2+1,d+1);return;}
  const fs=hi<1.32?1536:hi<1.49?1920:2304,s=d<9?16:24,B=get(fs,s),t=relativeTongueTable(B,cfg,lo,hi,fs,s);
  const other=crossCanalAndTongue(B,t,row,k/n,(k+1)/n,false),r=priceTrueTongue(B,t);visits++;
  if(r.pass&&other.bore>1.75&&other.crossMin>1.75){
   leaves.push([k,d,fs,s,r.near,r.stationary,r.gap,r.nearMargin,other.bore,other.crossMin]);return;
  }
  if(d>=11){fail.push([k,d,r.first,other]);return;}
  node(k*2,d+1);node(k*2+1,d+1);
 }
 node(0,0);const mass=leaves.reduce((z,x)=>z+2**(-x[1]),0)+fail.reduce((z,x)=>z+2**(-x[1]),0);if(mass!==1)throw Error('incomplete cover');
 let data={i,visits,leaves,fail};out.push(data);
}
return out;
}


function verify(){
 const {base,cfg}=w.certifiedBase(),f=1536,s=16,b=w.makeSharedLatitudeTable(base,f,s),spans=splitChannelControls(base,controls,positions,extra);
 const t=relativeTongueTable(b,cfg,...base.g.Q(-245,1000),f,s);
 const initial=crossCanalAndTongue(b,t,spans[0],0,0,true),determinant=testSixFoldAxes();
 if(initial.maxD>=6.24||determinant!==38760)throw Error('initial hull or the six endpoint rotations');
 const spansChecked=verifyTongue(0,spans.length-1);
 if(spansChecked.some(x=>x.fail.length))throw Error('incomplete rolling cover');
 return {initial,determinant,spans:spansChecked};
}
if(require.main===module)console.log(JSON.stringify(verify()));
module.exports={localTongueFrame,relativeTongueTable,priceTrueTongue,crossCanalAndTongue,testSixFoldAxes,verifyTongue,verify};

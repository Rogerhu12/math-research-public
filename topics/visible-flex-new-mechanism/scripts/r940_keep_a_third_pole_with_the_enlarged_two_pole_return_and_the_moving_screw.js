'use strict';
const w=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {relativeTongueTable,localTongueFrame}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {deflatedCenterJet}=require('./r940_certify_two_disjoint_complete_material_meridians_and_two_compression_disks_on_the_same_rolling_screw.js');
const physical={"J":2674,"B":1483,"width":0,"h0":-245,"h1":1557,"C":-50,"C3":3,"D":117,"D2":30,"tilt":0,"L1":655,"L7":874,"LC":123,"LS":353};
function checkMother(){const {cfg}=w.certifiedBase();for(const [key,value] of Object.entries(physical))if(cfg[key]!==value)throw Error('unexpected physical coefficient '+key);}


// New center curve based at Q0 with coordinates in A = (m, b1, c1).
// range encloses the maximum scalar projection on a closed arc of width < pi.
function pole3Tools(b){
 const {I,Q,one,zero,add,sub,mul,neg,div,sq,scale,root,trig,pi}=b.g;
 const plus=(x,y)=>x.map((v,i)=>add(v,y[i])),minus=(x,y)=>x.map((v,i)=>sub(v,y[i])),mulv=(c,x)=>x.map(v=>mul(c,v)),dot=(x,y)=>x.reduce((s,v,i)=>add(s,mul(v,y[i])),zero),n2=x=>x.reduce((s,v)=>add(s,sq(v)),zero),unit=x=>mulv(div(one,root(n2(x))),x),cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))],hull=(a,b)=>a.map((x,i)=>[Math.min(x[0],b[i][0]),Math.max(x[1],b[i][1])]);
 const ang=(a,g=a)=>mul(pi,[Q(a,180)[0],Q(g,180)[1]]),sin=(a,g=a)=>trig(ang(a,g),false),cos=(a,g=a)=>trig(ang(a,g),true),norm=(x,y)=>{const k=add(sq(x),sq(y));return root([Math.max(0,k[0]),k[1]]);};
 function range(x,y,c0,s0,c1,s1){
  const p=add(mul(c0,x),mul(s0,y)),q=add(mul(c1,x),mul(s1,y)),l=Math.max(p[0],q[0]),h=Math.max(p[1],q[1]);
  if(sub(mul(c0,y),mul(s0,x))[1]<0||sub(mul(c1,y),mul(s1,x))[0]>0)return [l,h];
  return [l,Math.max(h,norm(x,y)[1])];
 }
 const arc=(a,c)=>{if(c<a||c>a+180)throw Error('arc range');const p=[cos(a),sin(a),cos(c),sin(c)];return (x,y)=>range(x,y,...p);};
 const R=Q(87,100),r=Q(18,10),a=Q(88,100),l=Q(9,100),ca=cos(-80),sa=sin(-80),dx=cos(81),dy=neg(sin(81)),ct=cos(34),st=sin(34);
 const u=arc(0,34),v=arc(-50,30),hem=arc(0,90),tip=arc(89,90);
 function poses(t){
  const {anchor,H}=t,j=t.world.length/768;if(!Number.isSafeInteger(j))throw Error('anchor');
  const wa=scale(t.dt,j),d=b.analytic.evaluate(wa),T=[zero,div(root(sub(sq(d.j),H.h2)),d.j),div(H.h,d.j)],N=deflatedCenterJet(b,wa,H,zero,-1).normal,D=plus(mulv(dx,T),mulv(dy,cross(N,T))),E=cross(N,D),P=anchor.v[0],O=minus(P,mulv(a,N)),Q0=minus(O,mulv(l,D)),m=mulv(I(-1),E),b1=plus(mulv(ca,N),mulv(sa,D)),c1=minus(mulv(ca,D),mulv(sa,N)),A=[m,b1,c1];
  return {T,N,D,E,Q0,O,A,wa};
 }
 const centerbox=X=>{const mid=X.map(x=>I((x[0]+x[1])*.5)),s=n2(minus(X,mid));return [mid,root([Math.max(0,s[0]),s[1]])];};
 function lower(X,rad){
  const [[p,q,z],error]=centerbox(X),d=sub(r,q),H=u(d,p),M=v(sub(r,H),z),base=add(sq(p),add(sq(d),sq(z))),bend=sub(add(base,add(sq(r),sq(rad))),scale(add(mul(r,H),mul(rad,M)),2));
  const tangent=sub(mul(p,ct),mul(d,st)),nr=sub(r,add(mul(p,st),mul(d,ct))),wm=v(nr,z),m=hem(wm,tangent),k=tip(norm(nr,z),tangent),sph=sub(add(sq(rad),add(sq(nr),add(sq(z),sq(tangent)))),scale(mul(rad,I(Math.max(m[1],k[1]))),2)),dmin=Math.min(bend[0],sph[0]);
  return sub(root(I(Math.max(0,dmin))),error)[0];
 }
 return {...b.g,plus,minus,mulv,dot,n2,unit,cross,hull,ang,sin,cos,norm,arc,R,r,a,l,ca,sa,dx,dy,ct,st,poses,centerbox,lower};
}
// True screw centers vs both signs of the new bend, cap sector and whole tip.
// Near the double root integrate the normal jet and triangular second moment.
function checkScrew(b,t,subdiv=5){
 const {I,Q,one,zero,add,sub,mul,neg,div,sq,scale,root,trig,pi,plus,minus,mulv,dot,n2,unit,cross,hull,ang,sin,cos,norm,arc,R,r,a,l,ca,sa,dx,dy,ct,st,poses,centerbox,lower}=pole3Tools(b),{T,N,D,E,Q0,O,A}=poses(t),{world,dt,H}=t,F=world.length,j=F/768,proj=X=>A.map(q=>dot(q,X)),threshold=Q(174,100)[1];
 function tangent(l){
  const {j,K}=b.analytic.evaluate(l),sa=trig(l,false),ca=trig(l,true),sh=trig(scale(l,.5),false),ch=trig(scale(l,.5),true),c2=trig(scale(l,2),true),Lp=add(add(mul(Q(655,2000),ch),mul(Q(6118,2000),mul(ch,mul(sq(sh),sq(sq(sh)))))),add(mul(Q(123,1000),sub(mul(ch,ca),scale(mul(sh,sa),.5))),mul(Q(706,1000),c2)));
  return [mul(j,Lp),root(K)];
 }

 let maxD=0;const bad=[],near=[Infinity,Infinity],far=[Infinity,Infinity],nst=Math.ceil(.047*F),hh=div(dt,I(subdiv));
 for(const side of [-1,1]){
  const mem=[0,1].map(()=>({A:[zero,zero,zero],B:zero,C:[zero,zero,zero]}));
  let angle=zero;
  for(let k=0;k<nst*subdiv;k++){
   const idx0=j*subdiv+(side>0?k:-k-1),w1=[scale(hh,idx0)[0],scale(hh,idx0+1)[1]],v=deflatedCenterJet(b,w1,H,zero,1);
   if(!v)throw Error('jet '+w1);
   const p=b.analytic.evaluate(w1),g1=root(sub(sq(p.j),H.h2)),e1=tangent(w1),dPhi=mul(H.om,div(sub(e1[0],mul(div(H.h,g1),mul(v.normal[0],e1[1]))),p.j)),deltaPhi=mul(dPhi,scale(hh,side)),phi=add(angle,mul([0,1],deltaPhi)),tt=div(g1,p.j),T1=[neg(mul(tt,trig(phi,false))),mul(tt,trig(phi,true)),div(H.h,p.j)],rot=u=>[sub(mul(trig(phi,true),u[0]),mul(trig(phi,false),u[1])),add(mul(trig(phi,false),u[0]),mul(trig(phi,true),u[1])),u[2]],V1=cross(rot(v.normal),T1),Xv=plus(mulv(e1[0],T1),mulv(e1[1],V1));
   angle=add(angle,deltaPhi);v.firstNormal=rot(v.firstNormal);
   for(const sig of [-1,1]){
    const it=sig===-1?1:0,z=mem[it],Y=plus(Xv,mulv(scale(R,sig),v.firstNormal)),newA=plus(z.A,Y),U2=mulv(Q(1,k+1),newA),U=k===0?U2:hull(U2,mulv(Q(1,k),z.A));
    const nacc=neg(dot(v.firstNormal,Y)),mean=neg(dot(z.C,Y)),newB=add(z.B,add(scale(mean,2),nacc)),P2=mul(newB,Q(1,2*(k+1)*(k+1)));
    const P=k===0?P2:hull([P2],[mul(z.B,Q(1,2*k*k))]).map(v=>{const u=mul(add(z.B,mean),Q(1,2*k*(k+1)));return[Math.min(v[0],u[0]),Math.max(v[1],u[1])]})[0];
    z.B=newB;z.C=plus(z.C,v.firstNormal);z.A=newA;

    const signedU=mul(hh,scale([k,k+1],side)),u2=sq(signedU),x=mul(signedU,dot(U,A[0])),y=add(l,mul(signedU,dot(U,D))),zn=add(add(a,scale(R,sig)),mul(u2,P));
    const coords=[x,add(mul(ca,zn),mul(sa,y)),sub(mul(ca,y),mul(sa,zn))],rad=sub(a,scale(R,sig));let L=lower(coords,rad);
    if(sig===1){
     const d=sub(r,coords[1]),eta=x[1]<=0&&d[0]>=0?n2([x,y,zn]):add(sq(coords[2]),sq(sub(norm(x,d),r)));
     L=Math.max(L,sub(root([Math.max(eta[0],0),eta[1]]),rad)[0]);
    }
    if(sig<0&&H.h[0]<-.24499)maxD=Math.max(maxD,root(n2([x,y,zn]))[1]);
    if(L>threshold)near[it]=Math.min(near[it],L);else bad.push(['near',side,sig,k,L]);
   }
  }
  for(let k=nst;k<F/2;k++){
   const i=(j+(side>0?k:-k-1)+F)%F,x=world[i];
   for(const sig of [-1,1]){
    const it=sig===-1?1:0,rad=sub(a,scale(R,sig)),X=proj(minus(x.v[it+1],Q0)),L=lower(X,rad);
    if(sig<0&&H.h[0]<-.24499)maxD=Math.max(maxD,root(n2(minus(x.v[it+1],Q0)))[1]);
    if(L>threshold){far[it]=Math.min(far[it],L);continue}
    bad.push(['far',side,sig,i,L]);
   }
  }
 }
 return {maxD,bad:bad.length,nearBad:bad.filter(x=>x[0]==='near').length,cells:bad.slice(0,3).concat(bad.slice(-2)),near,far};
}
// Compare to all three old enlarged rigid regions. Transport the first
// station's phase and position from the midpoint of the forward cell.
function checkHandle(b,cfg,t,subdiv=2){
 const {I,Q,one,zero,add,sub,mul,neg,div,sq,scale,root,trig,pi,plus,minus,mulv,dot,n2,unit,cross,hull,ang,sin,cos,norm,arc,R,r,a,l,ca,sa,dx,dy,ct,st,poses,centerbox,lower}=pole3Tools(b),{T,N,D,E,Q0,O,A}=poses(t),{world,dt,H}=t,F=world.length,j=F*121/192,meet=(v,w)=>{const r=[Math.max(v[0],w[0]),Math.min(v[1],w[1])];if(r[0]>r[1])throw Error('inconsistent');return r;};
 const q=world[j],q0=world[j-1],frame=localTongueFrame(b,cfg,H,scale(dt,j)),mid=t.midpoints[j],half=scale(dt,.5),u0=scale(dt,j),u1=scale(dt,j+1),slope=localTongueFrame(b,cfg,H,[u0[0],u1[1]]).up,dL=sub(frame.L,b.analytic.evaluate(scale(dt,j+.5)).L),phase=meet(meet(q.phase,q0.phase),add(mid.phase,mul(H.om,sub(dL,mul(half,slope))))),cs=trig(phase,true),sn=trig(phase,false),rot=v=>[sub(mul(cs,v[0]),mul(sn,v[1])),add(mul(sn,v[0]),mul(cs,v[1])),v[2]],P1=q.v[0].map((v,i)=>meet(meet(v,q0.v[0][i]),sub(mid.v[0][i],mul(half,q.T[i])))),N1=rot(frame.n),e=rot(unit(frame.T)),J=cross(e,N1),O1=minus(P1,N1),shift=minus(Q0,O1),A1=[e,N1,J],quarter=arc(0,90),elbow=arc(80,230),cap=arc(84,254),disk=arc(84,90),rad=Q(187,100),two=I(2);
 function lower1(X){
  const [[x,y,z],error]=centerbox(X),d=sub(two,z),p=quarter(d,x),M=elbow(y,sub(two,p)),bend=sub(add(n2([x,y,d]),add(I(4),sq(rad))),scale(add(scale(p,2),mul(rad,M)),2));
  const u=sub(two,x),m=quarter(cap(y,u),neg(d)),k=disk(norm(y,u),neg(d)),sph=sub(add(sq(rad),n2([y,u,d])),scale(mul(rad,I(Math.max(m[1],k[1]))),2)),dmin=Math.min(bend[0],sph[0]);
  return sub(root(I(Math.max(0,dmin))),error)[0];
 }
 const cot=(i,cosine)=>trig(mul(pi,[Q(i,180*subdiv)[0],Q(i+1,180*subdiv)[1]]),cosine);
 let axis=Infinity,second=Infinity,first=Infinity,box=null;
 for(let i=0;i<34*subdiv;i++){
  const v=plus(shift,plus(mulv(mul(r,cot(i,false)),A[0]),mulv(mul(r,sub(one,cot(i,true))),A[1]))),x=A1.map(u=>dot(u,v));
  axis=Math.min(axis,norm(x[1],x[2])[0]);second=Math.min(second,lower1(x));box=box?hull(box,x):x;
 }
 for(let i=0;i<90*subdiv;i++){
  const v=minus(plus(mulv(scale(cot(i,false),2),e),mulv(scale(sub(one,cot(i,true)),2),J)),shift),x=A.map(u=>dot(u,v));
  first=Math.min(first,lower(x,sub(a,neg(R))));
 }
 return {axis,second,first,box};
}
// Run with Node once for each argument 0..14. No extra packages.
function solve(part){
 checkMother();
 const {cfg,base}=w.certifiedBase(),F=1536,n=12,subdiv=3,B=w.makeSharedLatitudeTable(base,F,n);
 const segments=[[-245,-100,11],[-100,300,28],[300,800,33],[800,1200,20],[1200,1400,11],[1400,1500,5],[1500,1540,3],[1540,1557,1]];
 let [a,b,step]=segments[part],visits=0,leaves=[],fail=[];
 function walk(x,y,d){
  const l=base.g.Q(x,1000*2**d)[0],u=base.g.Q(y,1000*2**d)[1],t=relativeTongueTable(B,cfg,l,u,F,n,1,768),z=checkScrew(B,t,subdiv);
  visits++;
  if(!z.bad&&z.maxD<5.82){leaves.push([x,y,d,z]);return}
  if(d>=5){fail.push([x,y,d,z]);return}
  walk(2*x,x+y,d+1);walk(x+y,2*y,d+1);
 }
 for(let x=a;x<b;x+=step)walk(x,Math.min(x+step,b),0);
 if(leaves.reduce((z,v)=>z+(v[1]-v[0])/(2**v[2]),0)!==b-a)throw Error('unresolved '+JSON.stringify(fail.slice(0,3)));
 const min=f=>Math.min(...leaves.map(x=>f(x[3]))),max=f=>Math.max(...leaves.map(x=>f(x[3])));
 return {part,a,b,visits,leaves:leaves.length,gap:[min(x=>x.near[0]),min(x=>x.near[1]),min(x=>x.far[0]),min(x=>x.far[1])],initial:max(x=>x.maxD)};
}
function compare(part){
 checkMother();
 const {cfg,base}=w.certifiedBase(),F=768,n=14,B=w.makeSharedLatitudeTable(base,F,n);
 const segments=[[-245,-180,5],[-180,0,17],[0,780,57],[780,1240,47],[1240,1460,22],[1460,1530,8],[1530,1557,4]];
 let [a,b,step]=segments[part],visits=0,leaves=[],fail=[];
 function walk(x,y,d){
  const l=base.g.Q(x,1000*2**d)[0],u=base.g.Q(y,1000*2**d)[1],t=relativeTongueTable(B,cfg,l,u,F,n,1,768),z=checkHandle(B,cfg,t);
  visits++;
  if(z.axis>3.86&&z.second>1.75&&z.first>1.87){leaves.push([x,y,d,z]);return}
  if(d>=6){fail.push([x,y,d,z]);return}
  walk(2*x,x+y,d+1);walk(x+y,2*y,d+1);
 }
 for(let x=a;x<b;x+=step)walk(x,Math.min(x+step,b),0);
 if(leaves.reduce((z,v)=>z+(v[1]-v[0])/(2**v[2]),0)!==b-a)throw Error('unresolved '+JSON.stringify(fail.slice(0,3)));
 const initial=!part?checkHandle(B,cfg,relativeTongueTable(B,cfg,...base.g.Q(-245,1000),F,n,1,768)).box:null;
 const min=f=>Math.min(...leaves.map(x=>f(x[3])));
 return {part,a,b,visits,leaves:leaves.length,gap:[min(x=>x.axis),min(x=>x.second),min(x=>x.first)],initial};
}
if(require.main===module){
 const i=Number(process.argv[2]);
 if(!Number.isInteger(i)||i<0||i>14)throw Error('part 0..14');
 console.log(JSON.stringify(i<8?solve(i):compare(i-8)));
}
module.exports={pole3Tools,checkScrew,checkHandle,solve,compare};


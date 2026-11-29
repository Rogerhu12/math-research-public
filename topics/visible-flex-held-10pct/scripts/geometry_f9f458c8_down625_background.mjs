function certifyMeridian(config,N=400){
 const S=10n**12n,floor=(x,y)=>x>=0n?x/y:-((-x+y-1n)/y),ceil=(x,y)=>-floor(-x,y);
 const I=(l,u=l)=>[l,u],q=(n,d=1)=>I(floor(BigInt(n)*S,BigInt(d)),ceil(BigInt(n)*S,BigInt(d)));
 const z=q(0),one=q(1),two=q(2),add=(a,b)=>I(a[0]+b[0],a[1]+b[1]),neg=a=>I(-a[1],-a[0]),sub=(a,b)=>add(a,neg(b));
 const min=(x,y)=>x<y?x:y,max=(x,y)=>x>y?x:y,hull=(a,b)=>I(min(a[0],b[0]),max(a[1],b[1]));
 const mul=(a,b)=>{let v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return I(floor(v.reduce(min),S),ceil(v.reduce(max),S));};
 const div=(a,b)=>{if(b[0]<=0n)throw Error('positive divisor required');return mul(a,I(floor(S*S,b[1]),ceil(S*S,b[0])));};
 const sq=a=>{const hi=max(a[0]*a[0],a[1]*a[1]),lo=a[0]<=0n&&a[1]>=0n?0n:min(a[0]*a[0],a[1]*a[1]);return I(floor(lo,S),ceil(hi,S));};
 const fsq=x=>{if(x===0n)return 0n;let v=1n<<BigInt(Math.ceil(x.toString(2).length/2)),w=(v+x/v)/2n;while(w<v){v=w;w=(v+x/v)/2n;}return v;};
 const root=a=>{if(a[0]<0n)throw Error('positive root required');const u=fsq(a[1]*S);return I(fsq(a[0]*S),u+(u*u<a[1]*S?1n:0n));};
 const parse=s=>{const x=s.split('/');return q(x[0],x[1]||1);},num=a=>a.map(String);
 function trig(x,cos=false){
   const x2=sq(x);let term=cos?one:x,sum=term;
   for(let i=1;i<=13;i++){let k=cos?2*i:2*i+1;term=neg(div(mul(term,x2),q(k*(k-1))));sum=add(sum,term);}
   // |x| <= 1.6; the Taylor remainder is below one unit of the fixed grid.
   if(x[0]<0n||x[1]>q(8,5)[1])throw Error('angle range');
   return I(sum[0]-1n,sum[1]+1n);
 }
 function atan(x){let term=x,sum=x;const x2=sq(x);for(let i=1;i<=7;i++){term=neg(mul(term,x2));sum=add(sum,div(term,q(2*i+1)));}return I(sum[0]-1n,sum[1]+1n);}
 const halfpi=I(1570796326794n,1570796326795n),w=I(79999999999n,80000000001n),wr=I(1866666666665n,1866666666668n),
   cut=I(299999999999n,300000000001n),eps=mul(q(1,5),atan(w)),pk=sub(halfpi,mul(q(4,5),atan(w))),
   l1=mul(q(3,8),pk),onew=add(one,sq(w)),l3=div(mul(mul(two,eps),mul(onew,root(onew))),wr);
 const dx=q(1,N),ts=Array.from({length:N+1},(_,j)=>q(j,N)),eta=q(1,20);
 const flat=ts.map((t,j)=>{let y=j*2<=N?t:sub(one,t),v;
   if(Math.min(j,N-j)*20<=N){v=div(sub(div(mul(sq(y),y),sq(eta)),div(sq(sq(y)),mul(two,mul(sq(eta),eta)))),sub(one,eta));}
   else{v=div(sub(y,mul(q(1,2),eta)),sub(one,eta));}
   return j*2<=N?v:sub(one,v);});
 const ang=(t,tail)=>tail?sub(pk,mul(eps,sq(t))):mul(pk,mul(sq(t),sub(q(3),mul(two,t))));
 const parts=[false,true].map(tail=>ts.map(t=>{const phi=ang(t,tail);return [trig(phi),trig(phi,true)];}));
 const int=vs=>vs.slice(1).reduce((ac,v,j)=>add(ac,mul(dx,hull(v,vs[j]))),z);
 const l2=div(sub(sub(sub(one,cut),mul(l1,int(parts[0].map(x=>x[0])))),mul(l3,int(parts[1].map(x=>x[0])))),trig(pk));
 const delta=I(74800000000n,75200000000n),ratio=div(delta,q(3,50)),h=q(201,1000);
 let a=one,Z=z,Dlo=0n,Dhi=0n,iMax=0,jMax=0,jj=0;
 function diameter(a,Z){return mul(two,root(add(sq(a),sq(add(Z,h)))));}
 function cell(len,v,b){const a1=add(a,mul(len,v)),z1=add(Z,mul(len,b)),inside=diameter(hull(a,a1),hull(Z,z1)),node=diameter(a1,z1);
   if(inside[1]>Dhi){Dhi=inside[1];iMax=jj;}if(node[0]>Dlo){Dlo=node[0];jMax=jj;}a=a1;Z=z1;jj++;}
 let dK=0n;
 for(const row of [...config.multistage_flat.up,...config.multistage_flat.down]){
   const [v0,v1,L]=row.map(parse),l=mul(ratio,L),vt=flat.map(t=>add(v0,mul(sub(v1,v0),t)));
   const vm=hull(v0,v1),bmin=root(sub(one,sq(vm))),A=sub(v1,v0);
   const bound=div(I(max(-A[0],A[1])),mul(mul(l,sub(one,eta)),bmin));dK=max(dK,bound[1]);
   for(let i=0;i<N;i++){const v=hull(vt[i],vt[i+1]);cell(mul(l,dx),v,root(sub(one,sq(v))));}
 }
 const prefixDiameter=I(Dlo,Dhi),cutZ0=Z;
 // The exact profile returns to radius one. The accumulated height enclosure is retained.
 a=one;for(const [part,l] of [[parts[0],l1],[null,l2],[parts[1],l3]]){
   if(part){for(let i=0;i<N;i++)cell(mul(l,dx),neg(hull(part[i][0],part[i+1][0])),hull(part[i][1],part[i+1][1]));}
   else cell(l,neg(trig(pk)),trig(pk,true));
 }
 return {per_stage_closed_subcells:N,scale:String(S),delta_window:num(delta),half_column:num(h),pitch_peak:num(pk),bridge_lengths:[l1,l2,l3].map(num),
   base_full_prefix_bridge_diameter:[String(Dlo),String(Dhi)],prefix_only_diameter:num(prefixDiameter),active_upper_cell:iMax,active_lower_node:jMax,
   radial_end:num(a),old_prefix_height:num(cutZ0),cut_height:num(Z),six_stage_meridian_abs_curvature_upper:String(dK)};
}
function turn(t,eta=.05){
  const z=Math.min(t,1-t);const p=z<=eta?(z**4/(4*eta**2)-z**5/(10*eta**3))/(1-eta):
      (z*z/2-eta*z/2+.15*eta*eta)/(1-eta);
  const f=z<=eta?(z**3/eta**2-z**4/(2*eta**3))/(1-eta):(z-eta/2)/(1-eta);
  return t<=.5?[f,p]:[1-f,t-.5+p];
}
function meridianStages(cfg,delta) {
  const ratio=s=>{const [n,d=1]=s.split('/').map(Number);return n/d;};
  let stages;if(cfg.ramp_law==='flat'){
    const ep=cfg.ramp,tu=delta/(cfg.vu*(1-ep)),td=delta/(cfg.vd*(1-ep));
    stages=[[0,cfg.vu,ep*tu],[cfg.vu,cfg.vu,(1-2*ep)*tu],[cfg.vu,0,ep*tu],
      [0,-cfg.vd,ep*td],[-cfg.vd,-cfg.vd,(1-2*ep)*td],[-cfg.vd,0,ep*td]];
  }else stages=[...cfg.multistage_flat.up,...cfg.multistage_flat.down].map(z=>[ratio(z[0]),ratio(z[1]),ratio(z[2])*delta/.06]);
  let s=0,a=1;const out=stages.map(([u,v,L])=>{const row={s,a,u,v,L};s+=L;a+=L*(u+v)/2;return row;});
  return {rows:out,end:s,finalRadius:a};
}
function profile(stage,t){const [W,P]=turn(Math.min(1,Math.max(0,t)));return [stage.a+stage.L*(stage.u*t+(stage.v-stage.u)*P),stage.u+(stage.v-stage.u)*W];}
function propagate(curve,end,f0,g0,steps=96,mode=3) {
  let F=f0,G=g0;const m2=mode*mode;
  function rhs(stage,t,f,g){
    const [a,v]=profile(stage,t),b=Math.sqrt(1-v*v),z=stage.L/a;
    return [z*(-(m2-1)*v*f-m2*b*g),z*((m2-1)*v*v*f/b+m2*v*g)];
  }
  for(const stage of curve.rows){
    if(end<=stage.s)break;
    const last=Math.max(0,Math.min(1,(end-stage.s)/stage.L));
    const cuts=Array.from(new Set([0,.05,.95,1].filter(z=>z<last).concat(last))).sort((a,b)=>a-b);
    for(let l=0;l+1<cuts.length;l++){
      const t0=cuts[l],t1=cuts[l+1],n=Math.max(1,Math.ceil(steps*(t1-t0))),h=(t1-t0)/n;
      for(let i=0;i<n;i++){
        const t=t0+i*h,[af,ag]=rhs(stage,t,F,G),[bf,bg]=rhs(stage,t+h/2,F+h*af/2,G+h*ag/2);
        const [cf,cg]=rhs(stage,t+h/2,F+h*bf/2,G+h*bg/2),[df,dg]=rhs(stage,t+h,F+h*cf,G+h*cg);
        F+=h*(af+2*bf+2*cf+df)/6;G+=h*(ag+2*bg+2*cg+dg)/6;
      }
    }
  }
  return [F,G];
}
function realBridge(cut,profiles=64){
  const w=cut.backgroundSlope,ps=cut.backgroundSecond/(1+w*w)**1.5,pt=Math.atan2(1,w),peak=pt+.2*(Math.PI/2-pt),eps=peak-pt,L1=1.5*peak/4,L3=2*eps/(-ps);
  const N=profiles,x=new Float64Array(N),weights=new Float64Array(N);
  for(let i=0;i<N/2;i++){let z=Math.cos(Math.PI*(i+.75)/(N+.5)),deriv=0;
    for(let k=0;k<10;k++){let p=1,p0=0;for(let n=1;n<=N;n++){const next=((2*n-1)*z*p-(n-1)*p0)/n;p0=p;p=next;}
      deriv=N*(z*p-p0)/(z*z-1);const dz=p/deriv;z-=dz;if(Math.abs(dz)<1e-16)break;}
    x[i]=(1-z)/2;x[N-1-i]=(1+z)/2;weights[i]=weights[N-1-i]=1/((1-z*z)*deriv*deriv);}
  function ang(t,j){return j===0?peak*(3*t*t-2*t**3):peak-eps*t*t;}
  function integral(t,j){let r=0;for(let i=0;i<N;i++)r+=weights[i]*Math.sin(ang(t*x[i],j));return t*r;}
  const d1=L1*integral(1,0),d3=L3*integral(1,2),L2=(1-cut.radius-d1-d3)/Math.sin(peak);
  const A=1-d1-L2*Math.sin(peak),L=L1+L2+L3;
  function at(s){if(s<=L1){const t=Math.max(0,s/L1);return [1-L1*integral(t,0),-Math.sin(ang(t,0))];}
    if(s<=L1+L2)return [1-d1-(s-L1)*Math.sin(peak),-Math.sin(peak)];
    const t=Math.max(0,Math.min(1,(s-L1-L2)/L3));return [A-L3*integral(t,2),-Math.sin(ang(t,2))];}
  return {at,L,L1,L2,L3,peak};
}
function directActualRoot(slow,cut,D,steps){
 const phi=realBridge(cut),c=-cut.backgroundSlope*(cut.radius*D-9)/8,initial=[c,1],F0=initial[0],G0=initial[1];
 const at=(s,f,g)=>{const [a,v]=phi.at(s),b=Math.sqrt(1-v*v);return [(-8*v*f-9*b*g)/a,(8*v*v*f/b+9*v*g)/a];};
 let F=F0,G=G0;
 for(const [s0,s1] of [[phi.L,phi.L1+phi.L2],[phi.L1+phi.L2,phi.L1],[phi.L1,0]]){
   const n=Math.max(1,Math.ceil(steps*(s0-s1)/phi.L)),h=(s1-s0)/n;
   for(let i=0;i<n;i++){const s=s0+i*h,[a,b]=at(s,F,G),[c,d]=at(s+h/2,F+h*a/2,G+h*b/2),[e,z]=at(s+h/2,F+h*c/2,G+h*d/2),[x,y]=at(s+h,F+h*e,G+h*z);
    F+=h*(a+2*c+2*e+x)/6;G+=h*(b+2*d+2*z+y)/6;
   }
 }
 const ray=[F,G],norm=Math.hypot(F,G);ray[0]/=norm;ray[1]/=norm;
 const residual=d=>{const v=meridianStages(slow,d),y=propagate(v,v.end,1,0,steps);return y[0]*ray[1]-y[1]*ray[0];};
 let lo=.074,hi=.076;for(let i=0;i<52;i++){const m=(lo+hi)/2;if(residual(m)>0)lo=m;else hi=m;}
 const root=(lo+hi)/2,h=1e-5;
 return {steps,ray,physical_D3:D,root,previous_seed_delta:.07491260457701587,
   previous_determinant:residual(.07491260457701587),new_determinant:residual(root),slope:(residual(root+h)-residual(root-h))/(2*h)};
}

function outwardFirstCycle(profile,ratio,fullColumn,cells=48) {
 const gcd=(a,b)=>{if(a<0n)a=-a;while(b){const z=a%b;a=b;b=z;}return a;};
 const Q=(n,d=1n)=>{if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];};
 const parse=s=>{const [a,b]=s.split('/');return Q(BigInt(a),BigInt(b||1));};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const sub=(a,b)=>add(a,[-b[0],b[1]]);
 const mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]);
 const div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]);
 const cmp=(a,b)=>a[0]*b[1]-b[0]*a[1];
 const pow=(a,k)=>[a[0]**BigInt(k),a[1]**BigInt(k)];
 const one=Q(1n),eta=Q(1n,20n),scale=1000000000n;
 const S=(a,j)=>mul(a,Q(BigInt(j)));
 function primitive(t){
   if(cmp(t,eta)<0n)return div(sub(div(pow(t,4),S(pow(eta,2),4)),div(pow(t,5),S(pow(eta,3),10))),sub(one,eta));
   if(cmp(t,sub(one,eta))<=0n)return div(add(sub(mul(Q(3n,20n),pow(eta,2)),div(mul(eta,t),Q(2n))),div(pow(t,2),Q(2n))),sub(one,eta));
   return add(sub(t,Q(1n,2n)),primitive(sub(one,t)));
 }
 const ceilQ=q=>(q[0]*scale+q[1]-1n)/q[1],floorQ=q=>q[0]*scale/q[1];
 const qUp=x=>(1000001n*x+999999n)/1000000n;
 const max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b;
 const sqrtCeil=x=>{let z=BigInt(Math.ceil(Math.sqrt(Number(x))));while(z>0n&&(z-1n)**2n>=x)z--;while(z*z<x)z++;return z;};
 const groups=profile.multistage_flat,rr=parse(ratio),W=Q(710n,339n),B=mul(W,Q(153n,265n));
 let s=Q(0n),a=one;const boxes=[];
 for(const row of [...groups.up,...groups.down]){const [v0,v1,len]=row.map(parse),l=mul(rr,len);
   for(let k=0;k<cells;k++){
     const x=Q(BigInt(k),BigInt(cells)),y=Q(BigInt(k+1),BigInt(cells));
     const at=t=>add(a,mul(l,add(mul(v0,t),mul(sub(v1,v0),primitive(t)))));
     const ax=at(x),ay=at(y),ar=cmp(ax,ay)>=0n?ax:ay;
     boxes.push([floorQ(add(s,mul(l,x))),ceilQ(add(s,mul(l,y))),ceilQ(mul(W,ar)),ceilQ(mul(B,ar))]);}
   a=add(a,div(mul(l,add(v0,v1)),Q(2n)));s=add(s,l);
 }
 if(cmp(a,one)!==0n)throw Error('Excursion failed to close');
 const col=ceilQ(parse(fullColumn));let worst=0n,at=null;
 for(let j=0;j<boxes.length;j++)for(let i=0;i<=j;i++){
   const [il,ih,iw,ib]=boxes[i],[jl,jh,jw,jb]=boxes[j];
   const ds=qUp(max(jh-il,ih-jl)),hh=min(qUp(ib+jb),qUp(min(iw,jw))+ds),dz=qUp(ih+jh)+col;
   let sq=hh*hh+dz*dz;for(const [z,w]of [[ih,iw],[jh,jw]]){
     const root=sqrtCeil(qUp(w)**2n+(2n*qUp(z)+col)**2n);sq=min(sq,(ds+root)**2n);}
   if(sq>worst){worst=sq;at=[i,j];}
 }
 return {excursion_ratio_upper:ratio,whole_column:fullColumn,radial_boxes:boxes.length,unordered_box_pairs:boxes.length*(boxes.length+1)/2,
   constant_tau:"1000001/1000000",s_end_upper:s[0]+'/'+s[1],diameter_upper_billionths:String(sqrtCeil(worst)),active_pair:at};
}

function compareMeridians(original,proposal){
  if(proposal.multistage_flat.down[1][0]!=='-5/8'||original.multistage_flat.down[1][0]!=='-1/2')throw Error('Two physical profiles required');
  const cut={radius:.3,backgroundSlope:.08000000000000027,backgroundSecond:-1.866666666666673};
  return {scope:'Rotational metric prototype including bridge, general first-cycle bound, and finite true-D3 linear resonance. No full nonlinear field or closing tail.',
    absolute_delta_window:[.0748,.0752],half_column:.201,port_sha256:'55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2',
    interval_rows:[400,800,1600].map(N=>({original_down_half:certifyMeridian(original,N),candidate_down_five_eighths:certifyMeridian(proposal,N)})),
    actual_linear_resonance:[128,256,512,1024].map(n=>directActualRoot(proposal,cut,21.398688018893054,n)),
    general_first_cycle:outwardFirstCycle(proposal,'94/75','201/500')};
}
import fs from 'node:fs';
import {createHash} from 'node:crypto';
const read=n=>fs.readFileSync(new URL(n,import.meta.url));
const [a,b]=['geometry_f9f458c8_cap_slow36_profile.json','geometry_f9f458c8_cap_slow36_down625_profile.json'].map(read);
for(const [data,sha] of [[a,'4a09fe12cb6dbfd080d65b6bc8ff21d48067d717'],[b,'b3d5e0f6158c61c910dc888ec3af3b1505fbf92d']]){
 if(createHash('sha1').update('blob '+data.length+'\0').update(data).digest('hex')!==sha)throw Error('Changed physical profile');}
console.log(JSON.stringify(compareMeridians(JSON.parse(a),JSON.parse(b)),null,2));

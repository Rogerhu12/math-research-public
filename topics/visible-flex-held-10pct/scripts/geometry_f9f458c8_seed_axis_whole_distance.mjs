const PI=3.141592653589793, P2=1.5707963267948966, trigError=2e-12;
const down=x=>x-1.5e-14*Math.max(1,Math.abs(x)),up=x=>x+1.5e-14*Math.max(1,Math.abs(x));
const iv=(lo,hi=lo)=>[down(lo),up(hi)], plus=(a,b)=>[down(a[0]+b[0]),up(a[1]+b[1])],minus=(a,b)=>[down(a[0]-b[1]),up(a[1]-b[0])];
const real=x=>[x,x], times=(a,b)=>{const t=a[0]*b[0],u=a[0]*b[1],v=a[1]*b[0],w=a[1]*b[1];return [down(Math.min(t,u,v,w)),up(Math.max(t,u,v,w))];};
const scale=(a,k)=>k>=0?[down(a[0]*k),up(a[1]*k)]:[down(a[1]*k),up(a[0]*k)];
const square=a=>[down(a[0]<=0&&a[1]>=0?0:Math.min(a[0]*a[0],a[1]*a[1])),up(Math.max(a[0]*a[0],a[1]*a[1]))];
const reciprocal=a=>{if(a[0]<=0)throw Error('Denominator crosses zero');return [down(1/a[1]),up(1/a[0])];};
const haus=a=>Math.max(Math.abs(a[0]),Math.abs(a[1])), neg=a=>[-a[1],-a[0]], mid=a=>(a[0]+a[1])/2;
function sineCosine(x){
  if(!(Math.abs(x)<=512))throw Error('Outside the proved trigonometric reduction range');
  const q=Math.round(x/P2),t=x-q*P2,z=-t*t;
  let si=t,co=1,sv=t,cv=1;
  for(let j=1;j<=8;j++){sv*=z/((2*j)*(2*j+1));cv*=z/((2*j-1)*(2*j));si+=sv;co+=cv;}
  const k=(q%4+4)%4;return k===0?[si,co]:k===1?[co,-si]:k===2?[-si,-co]:[-co,si];
}
function sc(a){
  const m=mid(a),w=up(Math.max(m-a[0],a[1]-m)+trigError),p=sineCosine(m);
  return p.map(v=>[Math.max(-1,down(v-w)),Math.min(1,up(v+w))]);
}
const widen=(x,d)=>[down(x-d),up(x+d)];
function rotate(c,s,x,y){return [minus(times(c,x),times(s,y)),plus(times(s,x),times(c,y))];}
function smooth(q) {
  if(q<=0)return real(1);if(q>=1)return real(0);
  const t=iv(q),z=plus(real(10),times(t,plus(real(-15),scale(t,6))));
  return minus(real(1),times(times(square(t),t),z));
}
function fall(S,lo,hi){const t=times(minus(S,lo),reciprocal(minus(hi,lo)));return [smooth(t[1])[0],smooth(t[0])[1]];}
function chartProvider(chart,end) {
  const n=chart.values.length,h=1/64,ys=chart.values;
  if(n!==65||chart.knots.some((x,i)=>x!==i/64))throw Error("A uniform 65-node original chart is required");
  const lhs=new Float64Array(n).fill(4),rhs=new Float64Array(n);lhs[0]=lhs[n-1]=2;
  const exact=[];
  for(let i=0;i<n;i++){
    const r=i===0?scale(minus(real(ys[1]),real(ys[0])),6/h**2):
      i===n-1?scale(minus(real(chart.final_derivative/h),scale(minus(real(ys[i]),real(ys[i-1])),1/h**2)),6):
      scale(plus(minus(real(ys[i-1]),real(2*ys[i])),real(ys[i+1])),6/h**2);
    exact.push(r);rhs[i]=mid(r);
  }
  for(let i=1;i<n;i++){const w=1/lhs[i-1];lhs[i]-=w;rhs[i]-=w*rhs[i-1];}
  rhs[n-1]/=lhs[n-1];for(let i=n-2;i>=0;i--)rhs[i]=(rhs[i]-rhs[i+1])/lhs[i];
  let error=0;
  for(let i=0;i<n;i++){const endRow=i===0||i===n-1;
    let v=real((endRow?2:4)*rhs[i]);if(i>0)v=plus(v,real(rhs[i-1]));if(i<n-1)v=plus(v,real(rhs[i+1]));
    error=Math.max(error,up(haus(minus(exact[i],v))/(endRow?1:2)));
  }
  function evalSpline(S){
    const xx=scale(times(S,reciprocal(iv(end))),64);
    let lo=Infinity,hi=-Infinity;
    for(let j=Math.max(0,Math.floor(xx[0]));j<=Math.min(63,Math.floor(xx[1]));j++){
      const z=[Math.max(0,down(xx[0]-j)),Math.min(1,up(xx[1]-j))],w=minus(real(1),z);
      const c1=times(w,minus(square(w),real(1))),c2=times(z,minus(square(z),real(1)));
      const correction=scale(plus(times(c1,widen(rhs[j],error)),times(c2,widen(rhs[j+1],error))),h*h/6);
      const value=plus(plus(real(ys[j]),times(z,minus(real(ys[j+1]),real(ys[j])))),correction);
      lo=Math.min(lo,value[0]);hi=Math.max(hi,value[1]);
    }return plus(times(iv(.096),[lo,hi]),[-1e-10,1e-10]);
  }
  return {evalSpline,error};
}

function certifyAxis(config,corefile,receipt,chart,N=1024){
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

 if(receipt.job!==141402470040||receipt.selected_initial_field!=='original-middle60_s18'||receipt.results.find(x=>x.label===receipt.selected_initial_field).raw_sha256!=='e62cf967d85d70106995ce3f20604ab1b380d4f3277ae0bf4ecba8c88eda981c')throw Error('Wrong native initial field');
 const mode=corefile.exact_inputs.find(x=>x.name==='near_G_M24');if(!mode||mode.common_denominator!=='1000000000000')throw Error('Expected R119 B');
 const nums=mode.integer_normal_support_numerators.map(BigInt),hi=I(S+nums.reduce((a,b)=>a+b,0n)),lo=I(S+nums.reduce((a,b,j)=>a+(j%2===0?-b:b),0n));
 if(hi[0]-lo[0]!==284400000000n)throw Error('Wrong physical support gap');
 // Every binary64 coefficient is intersected with a containing dyadic-aware
 // fixed-point interval; the finite values here have |p|<1.
 const p=receipt.physical_inlet_modes;
 if(p.length!==73||!p.every(Number.isFinite)||p.some(x=>Math.abs(x)>=1)||p.slice(49).some(x=>x!==0))throw Error('Wrong native inlet modes');
 const encl=x=>I(BigInt(Math.floor(x*1e12))-1n,BigInt(Math.ceil(x*1e12))+1n);
 let axis=z;
 for(let j=0;j<=24;j++)axis=add(axis,j%2===0?encl(p[j]):neg(encl(p[j])));
 const ratio=q(43,40),rows=[...config.multistage_flat.up,...config.multistage_flat.down].map(row=>row.map(parse)),
   pre=rows.reduce((s,r)=>add(s,mul(r[2],ratio)),z),et=q(1,20),tau=q(1,N);
 function W(S,low,high){
   function smooth(t){if(t<=0n)return one;if(t>=SCALE)return z;
     const x=I(t),xx=sq(x);return sub(one,mul(mul(xx,x),add(q(10),mul(x,add(q(-15),mul(q(6),x))))));}
   const SCALE=1000000000000n,T=div(sub(S,low),sub(high,low));return I(smooth(T[1])[0],smooth(T[0])[1]);
 }
 const flat=[];for(let j=0;j<=N;j++){
   const iy=Math.min(j,N-j),y=q(iy,N);let w;
   if(20*iy<=N)w=div(sub(div(mul(sq(y),y),sq(et)),div(sq(sq(y)),mul(two,mul(sq(et),et)))),sub(one,et));
   else w=div(sub(y,mul(q(1,2),et)),sub(one,et));flat.push(j*2<=N?w:sub(one,w));
 }
 const E=chartProvider(chart,1.5024539658400866).evalSpline([0,Number(pre[1])/1e12+1e-10]);
 if(E[0]<0||E[1]>.192)throw Error('Outside the asserted angular warp envelope');
 const pr=p.slice(0,25).reduce((s,x)=>add(s,encl(Math.abs(x))),z),pt=p.slice(25,49).reduce((s,x)=>add(s,encl(Math.abs(x))),z),pn=root(add(sq(pr),sq(pt)));
 const cases=[124,125,130,140,170].map(m=>({h:q(m,1000),min:null,prefixD:0n,lower_s:null,stage:0,subcell:0}));
 let s=z,a=one;
 for(let k=0;k<rows.length;k++){const [u,v,r]=rows[k],l=mul(r,ratio),dl=mul(l,tau),startA=a;
   for(let j=0;j<N;j++){
     const si=add(s,mul(l,q(j,N))),sj=add(s,mul(l,q(j+1,N))),sc=hull(si,sj),sp=add(u,mul(sub(v,u),hull(flat[j],flat[j+1]))),
       a1=add(a,mul(dl,sp)),ac=hull(a,a1),chi=W(sc,mul(q(1,2),pre),mul(q(9,10),pre)),w=W(sc,q(1,100),q(9,50)),
       factor=add(add(one,mul(chi,sub(lo,one))),neg(mul(mul(mul(q(2,5),chi),sub(one,w)),axis))),
       supp=add(mul(ac,factor),I(2000000n)),dx=max(0n,sub(sub(hi,I(2000000n)),supp)[0]),height=mul(si,q(1,2));
     const radius=add(mul(ac,add(add(one,mul(chi,add(sub(root(q(5,4)),one),q(32,1000)))),mul(mul(mul(q(2,5),chi),sub(one,w)),pn))),I(2000000n));
     for(const o of cases){const capped=mul(two,root(add(sq(radius),sq(add(sj,o.h)))));o.prefixD=max(o.prefixD,capped[1]);const d=root(add(sq(I(dx)),sq(add(o.h,height))))[0];if(o.min===null||d<o.min){o.min=d;o.lower_s=si[0];o.stage=k;o.subcell=j;}}
     a=a1;
   }
   a=add(startA,mul(l,mul(q(1,2),add(u,v))));s=add(s,l);
 }
 return {subcells_per_stage:N,scale:String(S),native_chart_e_full_prefix:E,low_mode_horizontal_norm_upper:String(pn[1]),actual_axis_physical_low_projection:num(axis),core_high_support:num(hi),core_low_support:num(lo),
   position_allowance_each:'2000000',complete_prefix_length:num(pre),full_old_prefix_height_lower:String(mul(pre,q(1,2))[0]),
   rows:cases.map(o=>({half_column:num(o.h),prefix_distance_lower:String(o.min),full_prefix_radius_times_two_upper:String(o.prefixD),active_stage:o.stage,active_subcell:o.subcell,active_station_lower:String(o.lower_s)}))};
}

function certifySeedBridge(config,N,half){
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
 const delta=q(645,10000),ratio=div(delta,q(3,50)),h=q(half,1000);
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
 a=one;Z=I(0n,571761695912n);Dlo=0n;Dhi=0n;for(const [part,l] of [[parts[0],l1],[null,l2],[parts[1],l3]]){
   if(part){for(let i=0;i<N;i++)cell(mul(l,dx),neg(hull(part[i][0],part[i+1][0])),hull(part[i][1],part[i+1][1]));}
   else cell(l,neg(trig(pk)),trig(pk,true));
 }
 return {per_stage_closed_subcells:N,scale:String(S),delta_window:num(delta),half_column:num(h),pitch_peak:num(pk),bridge_lengths:[l1,l2,l3].map(num),
   base_full_prefix_bridge_diameter:[String(Dlo),String(Dhi)],prefix_only_diameter:num(prefixDiameter),active_upper_cell:iMax,active_lower_node:jMax,
   radial_end:num(a),old_prefix_height:num(cutZ0),cut_height:num(Z),six_stage_meridian_abs_curvature_upper:String(dK)};
}
function runWholeSeed(chart,cores,cfg,receipt){
  if(cfg.delta!==.0645||JSON.stringify(cfg.multistage_flat)!==JSON.stringify({"reference_delta":"3/50","eta":"1/20","up":[["0","9/25","25/114"],["9/25","9/25","1/684"],["9/25","0","1/9"]],"down":[["0","-1/2","2/25"],["-1/2","-1/2","1/25"],["-1/2","0","2/25"]]}))throw Error('Wrong frozen metric profile');
  const rows=[512,1024,2048].map(n=>{
    const axis=certifyAxis(cfg,cores,receipt,chart,n);
    return {axis,whole_bridge:axis.rows.map(r=>{
      const h=Number(r.half_column[0])/1e9,b=certifySeedBridge(cfg,n,h);
      return {half_column:r.half_column,whole_bridge_twice_sphere_radius_upper:b.base_full_prefix_bridge_diameter[1],bridge_cut_upper_height:b.cut_height[1]};
    })};
  });
  return {scope:'Actual R122 analytic nodal generator, axially reflected with the specified new half-column. Prefix, original bridge and column only; nonlinear closing tail and original Hermite/Newton field excluded.',
    native_run:46280859629,original_raw_sha256:'e62cf967d85d70106995ce3f20604ab1b380d4f3277ae0bf4ecba8c88eda981c',
    actual_chart_sha256:'dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93',rows};
}
import fs from 'node:fs';
import {createHash} from 'node:crypto';
const [chartPath,r119Path,profilePath,receiptPath]=process.argv.slice(2);
if(!receiptPath)throw Error('Usage: node geometry_f9f458c8_seed_axis_whole_distance.mjs original-chart.json R119.json slow36-profile.json native-leaves.json');
const bytes=fs.readFileSync(chartPath);
if(createHash('sha256').update(bytes).digest('hex')!=='dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93')throw Error('Different native material angle chart');
const read=p=>JSON.parse(fs.readFileSync(p,'utf-8'));
console.log(JSON.stringify(runWholeSeed(JSON.parse(bytes),read(r119Path),read(profilePath),read(receiptPath)),null,2));

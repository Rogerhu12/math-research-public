'use strict';
// Cartesian physical displacements on one full meridian. The underlying
// field is already re-labelled by the independently recorded material map.
const fs=require('node:fs'),crypto=require('node:crypto');
const reference=require('./3f95_short_waist_d2_whole_meridian_mark_fit.cjs');
const mark=require('./3f95_short_waist_d2_whole_meridian_mark.cjs');
const exchange=require('./3f95_short_waist_d2_prefix_position_exchange.cjs');
const F=require('./3f95_short_waist_d2_prefix_finite.cjs');
const Gr=require('./3f95_short_waist_d2_cooriented_graph.cjs');
const rings=require('./3f95_short_waist_d2_full_complement.cjs');
const si=require('./3f95_short_waist_d2_prefix_six.cjs');
const metric=require('./3f95_short_waist_d2_periodic_cauchy_positions.cjs');
const target=reference.target;
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const mul=(v,t)=>v.map(x=>x*t);
const sub=(a,b)=>a.map((x,i)=>x-b[i]);
const cross=(u,v)=>u.map((_,i)=>u[(i+1)%3]*v[(i+2)%3]-u[(i+2)%3]*v[(i+1)%3]);
function run(field,controls,NX,NU,ANG,R,M,STEPS,existing,faceMargin,analyticDerivative,previous=null,rieszLength=0,angleRange=null,normalPasses=0,bendStrength=0,trialExchange=false,innerFree=false,extra=null) {
 const [begin,endAngle]=angleRange??[0,NU];
 const cut=.5564285714285715,openBand=extra?.openBand===true;
 if(openBand && field.body?.end!==cut)throw Error('the complete retained annulus is required');
 const cap=extra?.curvatureLimit??(faceMargin?2.6065:1/.3833),restore=extra?.restoreCurvature===true;
 const kGoal=extra?.curvatureGoal??(faceMargin?2.6055:1/.3833);
 if(!(cap>0&&kGoal>0&&kGoal<=cap))throw Error('invalid proposal curvature bounds');
 if(![begin,endAngle].every(Number.isInteger)||begin<0||begin>=endAngle||endAngle>NU||
    (angleRange&&STEPS!==0))throw Error('angular block must be a valid observation range');
 const rows=[],targ=[],angular=[],phase=extra?.phase,marks=phase===undefined?null:require('./3f95_short_waist_d2_physical_phase_marks.cjs');
const siteAngle=k=>extra?.angles?extra.angles[k]:2*Math.PI*(k+ANG)/NU;
 const ancestors=previous?(Array.isArray(previous)?previous:[previous]):[];
 for(let k=begin;k<endAngle;k++){const u=siteAngle(k),az=[];
   for(let ax=0;ax<3;ax++)for(let m=(ax===1?1:0);m<=M;m++){const c=Math.cos(m*u),s=Math.sin(m*u),v=ax===1?s:c,du=ax===1?m*c:-m*s;az.push([ax,v,du,-m*m*v]);}
   angular[k]=az;
 }
 
for(const [j,n,end] of [[3,NX,1],[4,Math.ceil(NX/4),1],[5,NX,openBand?1:cut]]){
 const grid=Array.from({length:n+1},(_,i)=>end*i/n);
 if(extra){
   const added=[...(extra.nativeKnots?field.charts[j-3].knots:[]),...(extra.radial?.[j]??[])];
   for(const t of added){if(!(t>=0&&t<=end))throw Error('extra radial site outside the native chart');grid.push(t);}
   if(openBand&&j===5)grid.push(cut);
   grid.sort((a,b)=>a-b);
 }
 const ts=extra?Array.from(new Set(grid)):grid;
 for(let i=0;i<ts.length;i++){
 const t=ts[i],dt=extra&&i?t-ts[i-1]:end/n,g=target(j,t),o={j,t,g,q:0,dt,N:[],X:[]},
   a=F.fieldAt(field,j,j===5&&!openBand&&i===ts.length-1?t-Number.EPSILON:t);
 if(i===0&&rows.length)o.q=rows.at(-1).q;else if(rows.length){const mid=target(j,extra?t-dt/2:t-end/(2*n));
   // The historical uniform entry retains its literal operation order.
   const weight=extra?dt/6:end/n/6;
   o.q=rows.at(-1).q+weight*(Math.sqrt(rows.at(-1).g[0])+4*Math.sqrt(mid[0])+Math.sqrt(g[0]));}
 for(let k=begin;k<endAngle;k++){const u=siteAngle(k),x=Gr.jets(si.six(a,j,t,u,0,false),j,t,.024,.54,.55,1.196),[P,Vt,U,At,Bt,C]=x;const v=mul(Vt,1/Math.sqrt(g[0])),b=mul(Bt,1/Math.sqrt(g[0])),E=dot(v,v),Fv=dot(v,U),G=dot(U,U),L=Math.sqrt(E),Lu=dot(v,b)/L;o.N.push([E,Fv,G,L,Lu]);
 const ww=Math.sqrt(g[0]);if(typeof o.wt==='undefined'){if(analyticDerivative){if(j===3)o.wt=-rings.ring(-1,1-t,-1,false).wv;else if(j===5){const vs=Math.max(t,1e-9);o.wt=metric.metric(vs,...metric.inletShooting(1400,vs)).wv;}else {const rr=1+.12*t,x=Math.max(0,(rr-1.02)/.1),pa=1.12**4,C=pa*1.12/3,D=3*pa,A=3*8*.8*pa/1.12,p3=10*C-.4*D+.005*A,p4=-15*C+.7*D-.01*A,p5=6*C-.3*D+.005*A,Cp=x*x*(3*p3+x*(4*p4+5*x*p5))/.1,Cpp=x*(6*p3+x*(12*p4+20*x*p5))/.01;o.wt=.12**2*Cp*Cpp/(320000*Math.sqrt(1+Cp*Cp/320000));}} else {let h=5e-6,t0=Math.max(0,t-h),t1=Math.min(end,t+h);o.wt=(Math.sqrt(target(j,t1)[0])-Math.sqrt(target(j,t0)[0]))/(t1-t0);}}
 o.X.push([P,v,U,sub(mul(At,1/(ww*ww)),mul(v,o.wt/(ww*ww))),b,C].flat());}
 rows.push(o);if(i!==0||!targ.length)targ.push(o);
 }}
const Q=rows.at(-1).q,oldQ=openBand?rows.find(r=>r.j===5&&r.t===cut).q:Q;
function fOf(q){if(q<=0)return targ[0].g[1];if(q>=Q)return targ.at(-1).g[1];let l=0,r=targ.length-1;while(r-l>1){let m=(l+r)>>1;if(targ[m].q>q)r=m;else l=m;}let a=targ[l],b=targ[r],h=b.q-a.q,v=(q-a.q)/h,w=1-v;return w*w*((1+2*v)*a.g[1]+v*h*a.g[2]/Math.sqrt(a.g[0]))+v*v*((3-2*v)*b.g[1]-w*h*b.g[2]/Math.sqrt(b.g[0]));}

 
const flatQ=rows.find(z=>z.j===4).q;
const mapper=mark.mark(controls.R??13,controls.M??6,controls.c,controls.Q);
const nr=innerFree?R-1:R-3,nc=3*M+2,ncoef=nr*nc,Kern=exchange,sites=[],base=[];
function spl(x) {const t=Math.abs(x);if(t<=1)return[2/3-t*t+t**3/2,-2*x+1.5*x*t,-2+3*t];if(t<2)return[(2-t)**3/6,-Math.sign(x)*(2-t)**2/2,2-t];return [0,0,0];}
const rim=innerFree?require('./3f95_short_waist_d2_inner_equator_controls.cjs'):null;
const byParity=rim?angular.map(az=>rim.angles(az,M)):null;
for(const r of rows){const br=rim?rim.radial(r.q,Q,R):[];for(let i=0;!rim&&i<nr;i++){const [b,bs,bss]=spl(R*r.q/Q-(i+2));if(b||bs||bss)br.push([i,b,bs*R/Q,bss*(R/Q)**2]);}
 for(let k=begin;k<endAngle;k++){const u=siteAngle(k),x=r.q/oldQ,phi=mapper.evaluate(x,u),d=phi[0],a=phi[1],XX=d[1],XY=d[2]*oldQ,YX=a[1]/oldQ,YY=a[2],den=XX*YY-YX*XY,f=fOf(d[0]*oldQ),iv=[YY/den,-XY/(den*f),-YX/den,XX/(den*f)];
 const az=angular[k];
 const active=rim?br.map(([i,b,d,dd,parity])=>[i,b,d,dd,parity===null?az:byParity[k][parity]]):br;
 const S={j:r.j,t:r.t,q:r.q,u,iv,br:active,az};let value=r.X[k-begin];for(const p of ancestors){if(openBand&&!p.complete_meridian&&r.q>oldQ)continue;const old=positionSix(r.q,u,p.complete_meridian?Q:oldQ,p.radial_spans,p.angular_order,p.coefficients,p.inner_equator_free).flat();value=value.map((x,i)=>x+old[i]);}if(marks){for(const q of marks.copies(S,value,phase,d[0]*oldQ,a[0],flatQ,f)){sites.push(q.site);base.push(q.x);}}else{sites.push(S);base.push(value);}}}
function delta(c){return sites.map(s=>{const x=new Float64Array(18);for(let [i,b,h,g,angular] of s.br)for(let z=0;z<nc;z++){const a=c[i*nc+z];if(a===0)continue;const [n,ca,cp,cpp]=(angular??s.az)[z];x[n]+=a*b*ca;x[3+n]+=a*h*ca;x[6+n]+=a*b*cp;x[9+n]+=a*g*ca;x[12+n]+=a*h*cp;x[15+n]+=a*b*cpp;}return x;});}
function ev(X,D,al,cuts,Kcap=1/.3833){let G=0,K=0,Dm=0,flat=-1e50,at=[],kAt=[],dAt=[],gcomp=[0,0,0],bandPeak=0,bins=new Map();
 for(let i=0;i<X.length;i++){const s=sites[i],xt=X[i],y=D?xt.map((v,j)=>v+al*D[i][j]):xt;
 const p=y.slice(0,3),v=y.slice(3,6),u=y.slice(6,9),a=y.slice(9,12),b=y.slice(12,15),cc=y.slice(15,18);
 const e=dot(v,v),f=dot(v,u),g=dot(u,u),[i0,i1,i2,i3]=s.iv,
 aa=i0*i0*e+2*i0*i2*f+i2*i2*g-1,bb=i0*i1*e+(i0*i3+i1*i2)*f+i2*i3*g,dd=i1*i1*e+2*i1*i3*f+i3*i3*g-1;
 const er=.5*(Math.abs(aa+dd)+Math.hypot(aa-dd,2*bb)),di=2*Math.hypot(...p),nn=cross(v,u),area=Math.hypot(...nn),n=mul(nn,1/area),l=dot(a,n),m=dot(b,n),o=dot(cc,n),z=g-f*f/e,
 ll=l/e,mm=(m-f*l/e)/Math.sqrt(e*z),oo=(o-2*f*m/e+f*f*l/(e*e))/z,
 st=Math.hypot(ll-oo,2*mm),klo=(ll+oo-st)/2,khi=(ll+oo+st)/2,kabs=Math.max(khi,-klo);
 if(openBand&&s.j===5&&s.t>=cut)bandPeak=Math.max(bandPeak,er);
 if(er>G){G=er;at=[s.j,s.t,s.u,aa,bb,dd];}gcomp[s.j-3]=Math.max(gcomp[s.j-3],er);if(kabs>K){K=kabs;kAt=[s.j,s.t,s.u,klo,khi];}if(di>Dm){Dm=di;dAt=[s.j,s.t,s.u];}
 if(s.j===4&&s.t>=1/6)flat=Math.max(flat,khi);
 if(cuts){function put(type,sg,val,x1,x2){const key=[type,sg,Math.min(31,Math.floor(32*s.q/Q)),Math.floor(18*Math.acos(Math.cos(s.u))/Math.PI)].join('/');let prev=bins.get(key);if(!prev||prev.val<val)bins.set(key,{type,sg,val,x1,x2,s,p,v,u,a,b,cc,area,n});}
 for(let sg of [-1,1]){let th=.5*Math.atan2(sg*2*bb,sg*(aa-dd)),x=Math.cos(th),z1=Math.sin(th);put('G',sg,sg*(x*x*aa+2*x*z1*bb+z1*z1*dd),i0*x+i1*z1,i2*x+i3*z1);
 th=.5*Math.atan2(sg*2*mm,sg*(ll-oo));x=Math.cos(th);z1=Math.sin(th);
 let x1=x/Math.sqrt(e)-z1*f/(e*Math.sqrt(z)),x2=z1/Math.sqrt(z);put('K',sg,sg*((sg<0)?klo:khi),x1,x2);
 if(sg>0&&s.j===4&&s.t>=1/6)put('B',sg,khi,x1,x2);}
 put('D',1,di,0,0);}}
 return {G,K,D:Dm,flat,at,kAt,dAt,gcomp,bandPeak,bins};}
function makeCuts(old,metricPeak=old.G){let rows=[];for(let type of ['G','K','D','B']){const candidates=[...old.bins.values()].filter(q=>q.type===type).sort((a,b)=>b.val-a.val).slice(0,type==='G'?120:extra?.fullMetric?(type==='B'?96:52):(type==='B'?24:32));
 for(const z of candidates){const {sg,val,x1,x2,s,p,v,u,a,b,cc,area,n}=z;let fac;
 const t=v.map((c,i)=>x1*c+x2*u[i]),empty=()=>[0,0,0];let rr=Array.from({length:6},empty);
 if(type==='G'){fac=1;rr[1]=mul(t,2*sg*x1);rr[2]=mul(t,2*sg*x2);}
 else if(type==='D'){fac=1;rr[0]=mul(p,2/Math.hypot(...p));}
 else{fac=type==='B'?2:extra?.curvatureWeight??.4;const k=sg*val,acc=a.map((v,i)=>x1*x1*v+2*x1*x2*b[i]+x2*x2*cc[i]),tg=sub(acc,mul(n,k)),v1=sub(mul(cross(u,tg),1/area),mul(t,2*k*x1)),u1=sub(mul(cross(tg,v),1/area),mul(t,2*k*x2));rr[1]=mul(v1,sg);rr[2]=mul(u1,sg);rr[3]=mul(n,sg*x1*x1);rr[4]=mul(n,sg*2*x1*x2);rr[5]=mul(n,sg*x2*x2);}
 let J=new Float64Array(ncoef);for(let [i,B,H,F,angular] of s.br)for(let k=0;k<nc;k++){const [axis,C,Cp,Cpp]=(angular??s.az)[k];J[i*nc+k]+=fac*(rr[0][axis]*B*C+rr[1][axis]*H*C+rr[2][axis]*B*Cp+rr[3][axis]*F*C+rr[4][axis]*H*Cp+rr[5][axis]*B*Cpp);}
 const offset=type==='G'?val:metricPeak+fac*(val-(type==='K'?kGoal:type==='D'?3.833:(faceMargin?-.008:-1e-6)));rows.push({kind:type==='B'?'K':type,type,val,fac,b:offset,J});}}
 return rows;}
const brief=({G,K,D,flat,at,kAt,dAt,gcomp,bandPeak})=>({G,K,D,flat,at,kAt,dAt,gcomp,...(openBand?{bandPeak}:{})});
let c=existing??Array(ncoef).fill(0),co=delta(c),X=base.map((v,i)=>v.map((z,k)=>z+co[i][k])),old=ev(X,null,0,STEPS>0),hist=[brief(old)];

 // Invert [(1+y)I + x(-D2)] squared with coefficients extended by zero outside
 // the clamped slots. The symbol is (1+y+4x sin²(omega/2))². The resulting
 // principal submatrix has five diagonals; both end penalties remain present.
 const factors=new Map();
 function smoothRow(row){
   const result=new Float64Array(row.length),x=(rieszLength*R/Q)**2;
   for(let k=0;k<nc;k++){const m=k<=M?k:k<=2*M?k-M:k-2*M-1;
     if(!factors.has(m)){const y=(rieszLength*m/1.25)**2,v=1+y,
       diag=v*v+4*x*v+6*x*x,off=-2*x*v-4*x*x,outer=x*x,
       L=Array.from({length:nr},()=>[0,0,0]);
       for(let i=0;i<nr;i++){const band=L[i];
         if(i>1)band[2]=outer/L[i-2][0];
         if(i)band[1]=(off-band[2]*L[i-1][1])/L[i-1][0];
         band[0]=Math.sqrt(diag-band[1]**2-band[2]**2);
         if(!(band[0]>0))throw Error('radial Sobolev factorization');
       }
       factors.set(m,L);
     }
     const L=factors.get(m);
     for(let i=0;i<nr;i++){const j=i*nc+k;
       result[j]=(row[j]-(i?L[i][1]*result[j-nc]:0)-(i>1?L[i][2]*result[j-2*nc]:0))/L[i][0];}
     for(let i=nr-1;i>=0;i--){const j=i*nc+k;
       result[j]=(result[j]-(i+1<nr?L[i+1][1]*result[j+nc]:0)-(i+2<nr?L[i+2][2]*result[j+2*nc]:0))/L[i][0];}
   }
   return result;
 }

if(extra?.fullMetric)return extra.fullMetric({sites,X,Q,old,makeCuts,delta,solveRow:smoothRow,contacts:d=>makeCuts(ev(X,d,1,true),old.G),observe:(d,a)=>brief(ev(X,d,a,false)),ncoef,nc,nr,R,M});
for(let it=0;it<STEPS;it++){let cuts=makeCuts(old),best=null;
 const inv=row=>row.map((v,k)=>{const j=k%nc,m=j<=M?j:j<2*M+1?j-M:j-(2*M+1);return v/(1+.015*m**4);});
 const solveRows=rieszLength>0?smoothRow:inv,normalTrials=[];
 function offer(st,trust,source){
   const d=delta(st),trace=source?{...source,trust,line:[]}:null;
   for(const a of (source?[1,.5,.25,.1,.04,.015,.005,.0015]:[1,.5,.25,.1,.04,.015])){
     const n=ev(X,d,a,false);
     if(trace)trace.line.push([a,n.G,n.K,n.D,n.flat]);
     const repair=restore&&old.K>=cap;
     const value=repair?n.G+1.5*Math.max(0,n.K-kGoal):n.G;
     const prior=repair?old.G+1.5*Math.max(0,old.K-kGoal):old.G;
     const improves=repair?(n.K<old.K&&n.G<=old.G+.0004):(n.K<cap);
     if(improves&&value<prior&&n.D<3.833&&n.flat<(faceMargin?-.003:0)&&(!best||value<best.value))
       best={n,a,st,d,trust,source,value};
   }
   if(trace)normalTrials.push(trace);
 }
 if(normalPasses){
   const normal=require('./3f95_short_waist_d2_meridian_normal_proposal.cjs').solve(
     sites,X,nc,ncoef,old.G,normalPasses,.015,bendStrength);
   offer(normal.step,0,{proposal:'normal',bendStrength,iterations:normal.iterations,residual:normal.residual});
   for(const gain of (trialExchange?[.02,.075,.20]:[.5,1])){
     const seed=normal.step.map(v=>gain*v);
     const priced=cuts.map(q=>{let b=q.b;for(let i=0;i<ncoef;i++)b+=seed[i]*q.J[i];return {...q,b};});
     const trust=.12,green=Kern.direction(priced,solveRows,trust);
     offer(seed.map((v,i)=>v+green[i]),trust,{proposal:'normal-and-signed-Rayleigh',bendStrength,gain,iterations:normal.iterations,residual:normal.residual});
   }
 }
 for(const trust of [.035,.12,.3])offer(Kern.direction(cuts,solveRows,trust),trust,null);
 if(trialExchange&&best){
   const seed=best.st.map(v=>v*best.a),trial=ev(X,best.d,best.a,true);
   // Price sees the current trial as its origin. Transport old cuts to this
   // origin and keep their linearizations. The new cuts are its actual jets.
   const moved=cuts.map(row=>{
     let b=row.b;
     for(let j=0;j<ncoef;j++)b+=row.J[j]*seed[j];
     return {...row,b};
   });
   const originalCount=moved.length;
   moved.push(...makeCuts(trial,old.G));
   const trust=.12,correction=Kern.direction(moved,solveRows,trust);
   offer(seed.map((v,i)=>v+correction[i]),trust,{
     proposal:'retained-parent-and-trial-cuts',parentCuts:originalCount,
     trialCuts:moved.length-originalCount,trialGram:trial.G,trialCurvature:trial.K
   });
 }
 if(!best){if(normalTrials.length)hist.at(-1).stopped_normal_trials=normalTrials;break;}
 const {n,a,st,d,trust,source}=best;c=c.map((v,i)=>v+a*st[i]);X=X.map((v,i)=>v.map((z,k)=>z+a*d[i][k]));old=ev(X,null,0,true);
 hist.push({...brief(old),a,trust,...(source?{source}:{}),...(normalTrials.length?{normal_trials:normalTrials}:{})});}
return {hist,c,Q};

}

// Independent body-frame evaluator in the parent unit meridian coordinate q.
// Descending charts use their signed q_t and q_tt before physical phase rotation.
function positionSix(q,u,length,R,M,c,innerFree=false) {
 if(c.length!==(innerFree?R-1:R-3)*(3*M+2))throw Error('incorrect physical coefficient count');
 const jets=Array.from({length:6},()=>[0,0,0]);
 const rows=innerFree?require('./3f95_short_waist_d2_inner_equator_controls.cjs').radial(q,length,R):
   Array.from({length:R-3},(_,i)=>{const [b,d,dd]=mark.cubic(R*q/length-(i+2));return [i,b,d*R/length,dd*(R/length)**2,null];});
 for(const [i,b,d,dd,parity] of rows){
   let k0=i*(3*M+2);
   for(let axis=0;axis<3;axis++)for(let k=axis===1?1:0;k<=M;k++){
     const a=c[k0++];if(a===0||(!b&&!d&&!dd)||(parity!==null&&k%2!==parity))continue;const co=Math.cos(k*u),si=Math.sin(k*u),v=axis===1?si:co;
     const vu=axis===1?k*co:-k*si;
     const w=[b*v,d*v,b*vu,dd*v,d*vu,-k*k*b*v];
     for(let j=0;j<6;j++)jets[j][axis]+=a*w[j];
   }
 }
 return jets;
}
function digestControls(c) {
 const bytes=Buffer.alloc(8*c.length);
 c.forEach((x,i)=>bytes.writeDoubleLE(x,8*i));
 return crypto.createHash('sha256').update(bytes).digest('hex');
}
module.exports={run,positionSix};
if(require.main===module){
 const [dir,parent,controlFile,out]=process.argv.slice(2);
 if(!dir||!out||!parent)throw Error('usage: node physical_step native-dir parent-sha material-chart.json output.json');
 const field=reference.readField(dir,parent),desc=JSON.parse(fs.readFileSync(controlFile,'utf8'));
 if(desc.parent!==parent||digestControls(desc.coefficients)!==desc.controls||desc.radial!==13||desc.angular!==6)
   throw Error('material chart does not belong to this input');
 const controls={c:desc.coefficients,Q:desc.chart_length},a=run(field,controls,30,46,.3,14,7,6,null,false,false);
 const b=run(field,controls,65,100,.49,14,7,4,a.c.map(z=>.62*z),true,false);
 const checks=[];
 for(const [nr,nu,offset] of [[93,146,.113],[129,211,.307]]) {
   checks.push({grid:[nr,nu,offset],
     parent:run(field,controls,nr,nu,offset,14,7,0,null,true,true).hist[0],
     child:run(field,controls,nr,nu,offset,14,7,0,b.c,true,true).hist[0]});
 }
 const report={parent,material:desc.controls,source:crypto.createHash('sha256').update(fs.readFileSync(__filename)).digest('hex'),
   controls:digestControls(b.c),radial_spans:14,angular_order:7,first:a.hist,refit:b.hist,checks};
 fs.writeFileSync(out,JSON.stringify({...report,coefficients:b.c})+'\n');console.log(JSON.stringify(report));
}

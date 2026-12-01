'use strict';

// Interval boxes surround every elementary binary64 operation.
// The final spatial interpolation uses actual second derivatives on each native span.
const bit=new DataView(new ArrayBuffer(8));
function up(x) {
 if(!Number.isFinite(x))throw Error('nonfinite diameter term');
 if(x===0)return Number.MIN_VALUE;
 bit.setFloat64(0,x);bit.setBigUint64(0,bit.getBigUint64(0)+(x>0?1n:-1n));return bit.getFloat64(0);
}
const down=x=>-up(-x),c=x=>[x,x],constant=x=>[down(x),up(x)];
const add=(a,b)=>[down(a[0]+b[0]),up(a[1]+b[1])];
const neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>{let v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [down(Math.min(...v)),up(Math.max(...v))];};
const div=(a,k)=>[down(a[0]/k),up(a[1]/k)];
const scale=(v,a)=>mul(c(v),a);
const abs=a=>Math.max(-a[0],a[1]);
const sum=(...a)=>a.reduce(add,c(0)),um=(a,b)=>up(a*b),ua=(a,b)=>up(a+b);
function sqrtUp(a){if(a===0)return 0;if(a<1e-290)return 1e-140;let x=up(Math.sqrt(a));for(let j=0;j<8;j++){if(down(x*x)>=a)return x;x=up(x);}throw Error('sqrt upper enclosure');}
function sqrtLo(a){if(a<=0)return 0;let x=down(Math.sqrt(a));for(let j=0;j<8;j++){if(up(x*x)<=a)return x;x=down(x);}throw Error('sqrt lower enclosure');}
const norm=(a)=>sqrtUp(a.reduce((t,x)=>ua(t,um(x,x)),0));
const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])];
const one=c(1),zero=c(0);
function trig(n) {
 if(n%4||n<32||n>32768)throw Error('angular grid divisible by four required');
 const quarter=n/4,table=[];
 for(let i=0;i<quarter;i++){
   const y=div(scale(2*i,constant(Math.PI)),n),yy=neg(mul(y,y));
   let s=y,a=y,b=one,v=one;
   for(let j=1;j<=20;j++){a=div(mul(a,yy),2*j*(2*j+1));s=add(s,a);b=div(mul(b,yy),(2*j-1)*(2*j));v=add(v,b);}
   // Both omitted alternating terms on [0,pi/2] have magnitude < 1e-40.
   table.push([add(v,[-1e-40,1e-40]),add(s,[-1e-40,1e-40])]);
 }
 const circle=[];
 for(let i=0;i<n;i++){const [a,b]=table[i%quarter];circle.push([[a,b],[neg(b),a],[neg(a),neg(b)],[b,neg(a)]][Math.floor(i/quarter)]);}
 return circle;
}
function Fvalue(v) {
 const d=constant(.045);
 const l=add(sub(mul(v,v),mul(d,v)),div(scale(2,mul(d,d)),7));
 if(v[0]>d[1])return l;
 const x=mul(v,[down(1/d[1]),up(1/d[0])]),xx=mul(x,x);
 const e=mul(mul(d,d),mul(mul(mul(xx,xx),x),add(sub(one,x),div(scale(2,xx),7))));
 return v[1]<d[0]?e:hull(e,l);
}
function weight(v,extent) {
 if(v[0]>=extent[1])return zero;
 const x=mul(v,[down(1/extent[1]),up(1/extent[0])]);
 const h=sub(one,mul(mul(mul(x,x),x),add(c(10),mul(x,add(c(-15),scale(6,x))))));
 return [Math.max(0,h[0]),Math.min(1,Math.max(0,h[1]))];
}
function projected(j,t,p) {
 const flat=j===4,v=j===3?sub(one,c(t)):c(t);
 const w=flat?one:weight(v,constant(j===3?.55:.54)),F=flat?zero:Fvalue(v);
 const xy=add(mul(p[0],p[0]),mul(p[1],p[1]));
 const g=neg(add(sub(constant(1.196),mul(constant(1.25),F)),
     mul(constant(.012),sub(xy,mul(constant(1.05),constant(1.05))))));
 return [p[0],p[1],add(mul(sub(one,w),p[2]),mul(w,g))];
}
function derivatives(A,B,span) {
 const stats=Array.from({length:3},()=>Array.from({length:5},()=>0));
 for(let axis=0;axis<3;axis++)for(let k=0;k<=40;k++){
   const a=A[axis].map(d=>d[k]),b=B[axis].map(d=>d[k]),
       v=div(span,5),w=div(mul(span,span),20);
   const bb=[a[0],add(a[0],mul(v,a[1])),sum(a[0],scale(2,mul(v,a[1])),mul(w,a[2])),
     sum(b[0],scale(-2,mul(v,b[1])),mul(w,b[2])),sub(b[0],mul(v,b[1])),b[0]];
   function difference(e,n) {
     const r=[down(n/span[1]),up(n/span[0])];return e.slice(1).map((x,i)=>mul(r,sub(x,e[i])));
   }
   const d=difference(bb,5),dd=difference(d,4),m=Math.max(...bb.map(abs));
   const ds=[m,Math.max(...d.map(abs)),Math.max(...dd.map(abs)),um(k,m),um(k*k,m)];
   for(let t=0;t<5;t++)stats[axis][t]=ua(stats[axis][t],ds[t]);
 }
 return stats;
}
function second(j,cap){
 const [x,y,z]=cap,flat=j===4,rr=up(.024),zz=up(1.25);
 const pos=ua(up(1.196+1.25),um(rr,ua(ua(um(x[0],x[0]),um(y[0],y[0])),up(1.05**2))));
 const vel=ua(flat?0:um(2,zz),um(rr,ua(um(x[0],x[1]),um(y[0],y[1]))));
 const acc=ua(flat?0:um(2,zz),um(rr,ua(ua(um(x[0],x[2]),um(y[0],y[2])),ua(um(x[1],x[1]),um(y[1],y[1])))));
 const au=um(rr,ua(ua(um(x[0],x[4]),um(y[0],y[4])),ua(um(x[3],x[3]),um(y[3],y[3]))));
 // The width is >= .54. For S5, |S5'|<=15/8 and |S5''|=max 10/sqrt(3).
 const ztt=flat?acc:ua(Math.max(z[2],acc),ua(um(8,ua(z[1],vel)),um(21,ua(z[0],pos))));
 return [norm([x[2],y[2],ztt]),norm([x[4],y[4],Math.max(z[4],au)])];
}
function normalized(field) {
 const charts=field.charts.map(z=>({...z,rows:z.rows.map(r=>r.map(v=>v.map(d=>d.map(c))))}));
 const F=[one,mul(c(6.25),[sqrtLo(2),sqrtUp(2)]),c(625/8)];
 for(const [j,idx,flat] of [[0,64,0],[2,0,48]])
   charts[j].rows[idx]=charts[1].rows[flat].map(ax=>ax.map((d,t)=>d.map(v=>mul(F[t],v))));
 const edge=charts[0].rows[0];
 for(const axis of edge)for(let k=0;k<=40;k++){
   if(k%2)axis[1][k]=zero;else{axis[0][k]=zero;axis[2][k]=div(scale(-400,axis[1][k]),391);}
 }
 if(charts[2].knots.at(-1)===1){
   const end=charts[2].rows.at(-1);
   end[2][1][0]=div(c(391),160);end[2][2][0]=c(2.5);
 }
 return charts;
}
function controlsRadius(c,R,M) {
 let answer=0;
 for(let i=0;i<R-3;i++){const t=[0,0,0];let j=i*(3*M+2);for(let a=0;a<3;a++)for(let k=a===1?1:0;k<=M;k++)t[a]=ua(t[a],Math.abs(c[j++]));answer=Math.max(answer,norm(t));}
 if(c.length!==(R-3)*(3*M+2))throw Error('incorrect physical correction dimensions');
 return answer;
}
function diameter(field,groups,n=192) {
 const circle=trig(n),arc=up(2*up(Math.PI)/n),mark=up(4e-7);
 let all=0;const charts=[];
 for(const ch of normalized(field)){
   const node=ch.rows.map((r,i)=>{
      let high=0;
      for(let angle=0;angle<n;angle++){
        const p=r.map((ax,a)=>ax[0].reduce((z,w,k)=>add(z,mul(w,circle[(k*angle)%n][a===1?1:0])),zero));
        high=Math.max(high,norm(projected(ch.j,ch.knots[i],p).map(abs)));
      }return high;
   });
   let bound=0;
   for(let i=1;i<ch.knots.length;i++){const h=sub(c(ch.knots[i]),c(ch.knots[i-1]));
     const d=second(ch.j,derivatives(ch.rows[i-1],ch.rows[i],h));
     const gap=up(ua(um(um(h[1],h[1]),d[0]),um(um(arc,arc),d[1]))/8);
     bound=Math.max(bound,ua(Math.max(node[i-1],node[i]),gap));
   }
   all=Math.max(all,bound);charts.push(bound);
 }
 const increments=groups.map(g=>controlsRadius(g.c,g.R,g.M));
 const radius=increments.reduce(ua,ua(all,mark));
 // R443 gives the centered retained band diameter <3.780. Its two halves are opposite.
 return {charts,radii:increments,marked_complement_diameter:um(2,radius),
   full_diameter:Math.max(up(3.780),um(2,radius)),angles:n};
}
function marker(field,groups) {
 const flat=normalized(field)[1],node=flat.rows[4],tt=div(c(1),12),t0=flat.knots[4],
       dt=abs(sub(tt,c(t0))),uTable=trig(120),stride=10;
 if(dt>1e-16||flat.knots[3]>=tt[0]||flat.knots[5]<=tt[1])throw Error('marker knot');
 const cap=[3,4].map(i=>derivatives(flat.rows[i],flat.rows[i+1],sub(c(flat.knots[i+1]),c(flat.knots[i]))));
 const nearby=cap[0].map((a,i)=>a.map((v,j)=>Math.max(v,cap[1][i][j])));
 const total=groups.map(g=>controlsRadius(g.c,g.R,g.M)).reduce(ua,0);
 const dv=[0,0],du=[0,0];
 for(let {c:co,R,M} of groups){
   const ch=3*M+2,rad=[0,0],ang=[0,0];
   for(let j=0;j<R;j++)for(let a=0;a<2;a++){
     let vr=0,ur=0;
     for(let i=Math.max(0,j-3);i<=Math.min(R-4,j);i++)
       for(let k=a===1?1:0;k<=M;k++){
         const z=Math.abs(co[i*ch+(a===1?M+k:k)]);
         vr=ua(vr,um(up(2*R/3),z));ur=ua(ur,um(up(2*k/3),z));
       }
     rad[a]=Math.max(rad[a],vr);ang[a]=Math.max(ang[a],ur);
   }
   // q_t is 3/25 throughout the original marker disks and Q>1 from the inner height.
   for(let a=0;a<2;a++){dv[a]=ua(dv[a],um(up(.12),rad[a]));du[a]=ua(du[a],ang[a]);}
 }
 function extra(box,r){return add(box,[-r,r]);}
 function point(mark,phase){
   const upper=mark<3,angle=((upper?4*mark+6:0)-phase+12)%12;
   const p=[],v=[],u=[];
   for(let a=0;a<3;a++){
     let pos=zero,vel=zero,az=zero;
     for(let k=0;k<=40;k++){
       const cs=uTable[(k*angle*stride)%120],w=cs[a===1?1:0],wu=a===1?cs[0]:neg(cs[1]);
       pos=add(pos,mul(node[a][0][k],w));vel=add(vel,mul(node[a][1][k],w));
       az=add(az,scale(k,mul(node[a][0][k],wu)));
     }
     p.push(extra(pos,um(dt,nearby[a][1])));
     v.push(extra(vel,ua(um(dt,nearby[a][2]),dv[a]||0)));
     // Bound the t derivative of the angular series by 40 times the per-axis coefficient bound for P_t.
     u.push(extra(az,ua(um(40*dt,nearby[a][1]),du[a]||0)));
   }
   const det=sub(mul(v[0],u[1]),mul(v[1],u[0]));
   const P=projected(4,t0,p);
   return {p:upper?P.map(neg):P,nz:Math.max(0,det[0],-det[1])};
 }
 const rounds=[0,3].map(ph=>[0,1,2,3].map(m=>point(m,ph)));
 const area=Math.min(...rounds.flat().map(z=>z.nz));if(area<=0)throw Error('marker lost transverse direction');
 function length(a,b){
   const d=a.map((v,i)=>sub(v,b[i])),hi=norm(d.map(abs));
   const lo=d.reduce((sum,v)=>{const x=Math.max(0,v[0],-v[1]);return down(sum+down(x*x));},0);
   return [sqrtLo(Math.max(0,lo)),hi];
 }
 let delta=0,pair;
 for(let a=0;a<4;a++)for(let b=0;b<a;b++){
   const len=rounds.map(z=>length(z[a].p,z[b].p)),d=sub(len[0],len[1]);
   const val=down(Math.max(0,d[0],-d[1])-um(4,total));
   if(val>delta){delta=val;pair=[b+1,a+1];}
 }
 return {minimum_abs_vertical_cross_component:area,material_marker_pair:pair,chord_length_difference_lower:delta};
}
module.exports={diameter,marker,controlsRadius,trig};

function material(outer) {
 const nodes=trig(120),p=outer[0].map(axis=>axis[0]);
 function point(k){return p.map((a,i)=>a.reduce((v,b,m)=>add(v,mul(c(b),nodes[(120+k*m%120)%120][i===1?1:0])),zero));}
 function distance(a,b){const d=a.map((v,i)=>sub(v,b[i])),lo=d.reduce((n,z)=>{let x=Math.max(0,z[0],-z[1]);return down(n+down(x*x));},0);
 return [sqrtLo(Math.max(0,lo)),norm(d.map(abs))];}
 const a=distance(point(0),point(60)),b=distance(point(-30),point(30)),v=div(sub(a,b),2);
 return {initial_opposite_chord:a,final_opposite_chord:b,material_lower:Math.max(0,v[0],-v[1])};
}
module.exports.material=material;
if(require.main===module){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 const native=require('./3f95_short_waist_d2_whole_meridian_mark_fit.cjs');
 const [dir,bandDir,markFile,firstFile,lastFile,expected]=process.argv.slice(2);
 if(!expected)throw Error('usage: node evidence native-dir retained-band-dir chart.json first.json last.json expected-bare-sha');
 const rd=p=>JSON.parse(fs.readFileSync(p,'utf8'));
 const dg=b=>crypto.createHash('sha256').update(b).digest('hex');
 const ctrl=c=>{const b=Buffer.alloc(8*c.length);c.forEach((x,i)=>b.writeDoubleLE(x,8*i));return dg(b);};
 const registered='9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e';
 const f=native.readField(dir,expected),raw=fs.readFileSync(path.join(bandDir,'pva.f64le')),
   head=rd(path.join(bandDir,'identity.json')),fh=rd(path.join(dir,'identity.json')),
   mesh=rd(markFile),first=rd(firstFile),last=rd(lastFile);
 if(dg(raw)!==registered||head.sha256!==registered||fh.root_prefix!==registered||
   head.panels!==216||head.knots.length!==217||head.knots[216]!==f.charts[2].knots[64]||
   raw.length!==217*9*41*8||f.charts.some((z,i)=>z.knots.length!==(i===1?49:65))||
   ['25 sqrt(2)/4','625/8','-400/391'].some((w,i)=>fh.seam_factors[i]!==w))throw Error('incorrect retained field or seam convention');
 const c=Buffer.alloc(9*41*8);f.charts[2].rows.at(-1).flat(2).forEach((x,i)=>c.writeDoubleLE(x,8*i));
 if(!c.equals(raw.subarray(-c.length)))throw Error('registered cut two-jet differs');
 if(mesh.parent!==expected||mesh.controls!==ctrl(mesh.coefficients)||first.parent!==expected||last.parent!==expected||
  first.material!==mesh.controls||last.material!==mesh.controls||last.previous!==first.controls||
  first.controls!==ctrl(first.coefficients)||last.controls!==ctrl(last.coefficients))throw Error('wrong chart or Cartesian groups');
 const mm=require('./3f95_short_waist_d2_whole_meridian_mark.cjs').mark(mesh.radial,mesh.angular,mesh.coefficients,mesh.chart_length);
 const groups=[first,last].map(t=>({c:t.coefficients,R:t.radial_spans,M:t.angular_order}));
 let k=0;const equator=Array.from({length:3},()=>Array.from({length:3},()=>Array.from({length:41},()=>{const v=raw.readDoubleLE(k);k+=8;return v;})));
 const d=process.argv[8]==='--correlated'?correlatedDiameter(f,groups,require('./3f95_short_waist_d2_complete_meridian_reference.cjs'),256,1024):diameter(f,groups,256),m=material([equator]),ch=marker(f,groups);
 console.log(JSON.stringify({native:expected,retained:registered,marked:mesh.controls,
   physical_groups:[first.controls,last.controls],source:dg(fs.readFileSync(__filename)),
   inverse_bound:[mm.numerators,mm.denominator],...d,...m,...ch,
   material_over_diameter_lower:down(m.material_lower/d.full_diameter)}));
}

// Use the actual signed Cartesian increments at each interpolation vertex.
// For a cubic cardinal spline at z, |B'|<=2/3 and |B''|<=2 everywhere.
function basisBox(v) {
 const lo=Math.max(0,v[0],-v[1]),hi=abs(v);
 function val(t){
    if(t>=2)return zero;
    const a=c(t),b=mul(a,a);
    if(t<1)return add(div(c(2),3),mul(b,sub(div(a,2),one)));
    const x=sub(c(2),a);return div(mul(mul(x,x),x),6);
 }
 return [Math.max(0,val(hi)[0]),Math.min(up(2/3),val(lo)[1])];
}
function normalizedQ(ref){
 return mul(ref.q,[down(1/ref.Q[1]),up(1/ref.Q[0])]);
}
function radialTerms(group,x) {
 const {R,M,c:coeff}=group,free=group.inner_equator_free===true,cols=3*M+2,terms=[];
 if(coeff.length!==(free?R-1:R-3)*cols)throw Error('unidentified cubic coefficient layout');
 const rx=scale(R,x);
 function insert(center,i,mode){
   const arg=sub(rx,c(center));if(arg[0]>2||arg[1]<-2)return;
   const b=basisBox(arg);if(b[1]<=0)return;
   let start=i*cols;const co=[];
   for(let axis=0;axis<3;axis++)for(let k=axis===1?1:0;k<=M;k++){
     let a=coeff[start++];if(mode==='reflection'&&k%2===0)a=-a;
     if(mode==='center'&&k%2===0)a=0;
     co.push(a);
   }
   terms.push({b,co});
 }
 for(let i=0;i<(free?R-1:R-3);i++){
   insert(free?i:i+2,i,free&&i===0?'center':'ordinary');
   if(free&&i>0)insert(-i,i,'reflection');
 }
 return terms;
}
function nodeControls(groups,ref){
 return groups.map(g=>({M:g.M,rows:radialTerms(g,normalizedQ({...ref,Q:g.normalizationRange??ref.Q}))}));
}
function positionControls(groups,angle,trigs) {
 const p=[zero,zero,zero],n=trigs.length;
 for(const {M,rows} of groups)for(const {b,co} of rows){
   let j=0;
   for(let a=0;a<3;a++){let s=zero;for(let k=a===1?1:0;k<=M;k++)
     s=add(s,scale(co[j++],trigs[(k*angle)%n][a===1?1:0]));
     p[a]=add(p[a],mul(b,s));}
 }
 return p;
}
function extraSecond(groups,ref) {
 const tt=[0,0,0],uu=[0,0,0];
 for(const group of groups){const {R,M}=group,Q=group.normalizationRange??ref.Q;
   const x=normalizedQ({...ref,Q}),s1=up(ref.w[1]/Q[0]),s2=up(abs(ref.wt)/Q[0]);
   const btt=ua(um(2,um(um(R,R),um(s1,s1))),um(up(2/3),um(R,s2)));
   for(const {b,co} of radialTerms(group,x)){
     let pos=0;
     for(let a=0;a<3;a++)for(let k=a===1?1:0;k<=M;k++){
       const z=Math.abs(co[pos++]);tt[a]=ua(tt[a],um(btt,z));uu[a]=ua(uu[a],um(um(b[1],k*k),z));
     }
   }
 }
 return [norm(tt),norm(uu)];
}
function correlatedDiameter(field,groups,ref,n=512,steps=2048) {
 const table=ref.table(field.charts[2].knots.at(-1),steps),circle=trig(n),arc=up(2*up(Math.PI)/n);
 const charts=[];
 for(const ch of normalized(field)){
    const node=ch.rows.map((r,i)=>{
       const t=ch.knots[i],x=ref.lookup(table,ch.j,t,t),g=nodeControls(groups,x);let high=0;
       for(let angle=0;angle<n;angle++){
         const p=r.map((ax,a)=>ax[0].reduce((z,v,k)=>add(z,mul(v,circle[(k*angle)%n][a===1?1:0])),zero));
         const y=projected(ch.j,t,p),d=positionControls(g,angle,circle);
         high=Math.max(high,norm(y.map((z,k)=>abs(add(z,d[k])))));
       }
       return high;
    });let high=0;
    for(let i=1;i<ch.rows.length;i++){
       const t0=ch.knots[i-1],t1=ch.knots[i],h=sub(c(t1),c(t0)),
          base=second(ch.j,derivatives(ch.rows[i-1],ch.rows[i],h)),
          delta=extraSecond(groups,ref.lookup(table,ch.j,t0,t1)),
          mt=ua(base[0],delta[0]),mu=ua(base[1],delta[1]);
       const gap=up(ua(um(um(h[1],h[1]),mt),um(um(arc,arc),mu))/8);
       high=Math.max(high,ua(Math.max(node[i-1],node[i]),gap));
    }
    charts.push(high);
 }
 return {full_diameter:Math.max(up(3.780),um(2,ua(Math.max(...charts),up(4e-7)))),
   charts,angles:n,panels_per_reference_regime:steps,reference_length:ref.asNumber(table.Q)};
}
module.exports.correlatedDiameter=correlatedDiameter;

module.exports.interval={bit,up,down,c,constant,add,neg,sub,mul,div,scale,abs,sum,um,ua,sqrtUp,sqrtLo,norm,hull,one,zero,trig,normalized,normalizedQ,basisBox};

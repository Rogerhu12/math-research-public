'use strict';

// The material radial functions are quintic Hermite polynomials on exactly
// the parent's three fitted charts. Their nodal traces are sampled from the
// old arclength basis, then the same finite functions are used in all solves.
const finite=require('./3f95_short_waist_d2_prefix_finite.cjs');
const six=require('./3f95_short_waist_d2_prefix_six.cjs');
const surface=require('./3f95_short_waist_d2_full_complement.cjs');
const D=require('./3f95_short_waist_d2_fixed_prefix_positions.cjs');
const F=require('./3f95_short_waist_d2_closed_position_steps.cjs');
const W=require('./3f95_r262_d2_planar_band_field.cjs');

function vt(j){return [-1,-.12,1,-1,.12,1][j];}
function native(site){
 const j=5-site.chart;
 const t=[1-site.v,(1.12-site.v)/.12,site.v,1-site.v,(site.v-1)/.12,site.v][j];
 return [j,Math.max(0,Math.min(1,t))];
}
function factors(s){
 const [j]=native(s),g=surface.ring([2,3].includes(j)?-1:1,s.v,j<3?1:-1,[1,4].includes(j));
 const sv=s.sgn/g.w;
 return {ts:sv/vt(j),tss:-g.wv/(g.w**3*vt(j))};
}
function radialField(field){
 const req=Array.from({length:6},()=>[]);
 for(const ch of field.charts)req[5-ch.j]=ch.knots.map(t=>six.coordinate(ch.j,t).v);
 const grid=F.prepare(surface.full({...D.section(field.body),chartRadii:req,angles:8,offset:0,junctions:2,flatSamples:2}),6,17,8,0);
 const ids=Array.from({length:18},(_,j)=>grid.cols.findIndex(x=>x.j===j));
 return field.charts.map(ch=>{
   const raw=new Map(grid.data.filter(x=>x.chart===5-ch.j&&x.n===0).map(x=>[x.v,x]));
   const rows=ch.knots.map(t=>{
     const s=raw.get(six.coordinate(ch.j,t).v),{ts,tss}=factors(s);
     return ids.map(idx=>{
       const [b,bs,bss]=s.B[idx],bt=bs/ts;
       return [b,bt,(bss-bt*tss)/(ts*ts)];
     });
   });
   return {knots:ch.knots,rows};
 });
}
function seal(radials) {
 const [inner,flat,outer]=radials,R=25*Math.SQRT2/4;
 for(const [piece,i,flatrow] of [[inner,inner.rows.length-1,flat.rows[0]],[outer,0,flat.rows.at(-1)]]){
    piece.rows[i]=flatrow.map(([b,bt,btt])=>[b,R*bt,625/8*btt]);
 }
 // On the inner equator the upper extension reverses both charts.
 // Parity is also shared with the Cartesian angular column from F.prepare.
 for(let j=0;j<18;j++){
   const a=inner.rows[0][j];
   if(j%2===0)a[1]=0;
   else {a[0]=0;a[2]=-400/391*a[1];}
 }
 outer.rows[outer.rows.length-1]=outer.rows.at(-1).map(()=>[0,0,0]);
 return radials;
}
function polynomials(radials,j,t) {
 const reflected=j<3, id=reflected?5-j:j, nativeT=reflected?1-t:t;
 const ch=radials[id-3],end=ch.knots.at(-1);
 if(id===5&&nativeT>=end)return Array.from({length:18},()=>[0,0,0]);
 let lo=0,hi=ch.knots.length-1;
 while(hi-lo>1){const mid=(hi+lo)>>1;if(ch.knots[mid]<=nativeT)lo=mid;else hi=mid;}
 const h=ch.knots[hi]-ch.knots[lo],z=(nativeT-ch.knots[lo])/h;
 const ww=[0,1,2].map(d=>W.radialWeights(z,d,h));
 return ch.rows[lo].map(([P,V,A],k)=>{
   const [p,v,a]=ch.rows[hi][k];
   return ww.map((w,d)=>((d===0?P:0)+w[3]*(p-P)+w[1]*V+w[2]*A+w[4]*v+w[5]*a)*
      (reflected&&(k+d)%2?-1:1));
 });
}
function chartGrid(field,radials,D){
 const cache=new Map();
 for(const s of D.data) {
   const [j,t]=native(s),key=j+','+t;
   let item=cache.get(key);
   if(!item){
     const g=factors(s),b=polynomials(radials,j,t).map(([x,bt,btt])=>[x,bt*g.ts,btt*g.ts*g.ts+bt*g.tss]);
     item={row:finite.fieldAt(field,j,t),g,B:D.cols.map(c=>b[c.j])};
     cache.set(key,item);
   }
   const [p,vt0,u,att,btu,cu]=six.six(item.row,j,t,s.theta,0,false);
   const {ts,tss}=item.g;
   Object.assign(s,{B:item.B,P:p,V:vt0.map(x=>x*ts),U:u,
      Pss:att.map((x,k)=>x*ts*ts+vt0[k]*tss),Psu:btu.map(x=>x*ts),Puu:cu});
 }
 return D;
}
// Exact trigonometric identities in the axis-major [Xcos,Ysin,Zcos] storage.
function angular(cols){
 return cols.map(({k,axis})=>{
   if(axis===2)return [[2,k,1]];
   const out=axis===0?[[0,k+1,.5],[0,Math.abs(k-1),.5],[1,k+1,.5],[1,Math.abs(1-k),.5*Math.sign(1-k)]]:
      [[0,Math.abs(k-1),-.5],[0,k+1,.5],[1,k+1,.5],[1,Math.abs(k-1),.5*Math.sign(k-1)]];
   return out.filter(([axis,mode,weight])=>weight!==0&&(axis!==1||mode!==0));
 });
}
function addFinite(field,radials,cols,c){
 const aa=angular(cols);
 return {...field,charts:field.charts.map((ch,q)=>({...ch,rows:ch.rows.map((old,i)=>{
    const row=old.map(a=>a.map(v=>v.slice()));
    for(let k=0;k<c.length;k++)if(c[k]!==0)for(const [axis,m,w] of aa[k])
       for(let d=0;d<3;d++)row[axis][d][m]+=c[k]*w*radials[q].rows[i][cols[k].j][d];
    return row;
 })}))};
}
module.exports={native,factors,radialField,seal,polynomials,chartGrid,angular,addFinite};

'use strict';

const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const F=require('./3f95_short_waist_d2_frozen_first_temporal_vertex.cjs');
const C=require('./3f95_short_waist_d2_scaled_independent_time_family.cjs');
const S=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs');
const T=require('./3f95_short_waist_d2_marked_meridian_normal_tube.cjs');
const P=require('./3f95_short_waist_d2_sparse_normal_rows.cjs');
const G=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs').geometry;
const R=require('./3f95_short_waist_d2_complete_meridian_reference.cjs');
const tiles=require('./3f95_short_waist_d2_tiled_meridian_tube.cjs');
const I=S.interval,alpha=3/2048;
const hash=x=>crypto.createHash('sha256').update(x).digest('hex');

function ingredients(dir,manifest,mode) {
  if(!['frozen','scaled'].includes(mode))throw Error('unknown exact family');
  const body=F.input(dir,manifest),g=JSON.parse(fs.readFileSync(manifest));
  if(body.field.charts[2].knots.at(-1)!==1)throw Error('missing full outer meridian');
  return {body,g,mode};
}

function jets(data) {
  let last;
  return function six(o,j,i,l,r,grid,at='all') {
    if(!last||last.o!==o||last.j!==j||last.i!==i||last.l!==l||last.r!==r||last.at!==at) {
      const span=o.spans[j-3][i],z=R.lookup(o.ref,j,l,r),groups=o.physical;
      const common=G.groupPolynomials(groups.slice(0,-1),z,false);
      const rows=data.g.controls.map(c=>G.groupPolynomials([
        {R:40,M:11,c,inner_equator_free:true}],z,false));
      const full=common.map((axis,a)=>axis.map((deriv,d)=>{
        const count=Math.max(deriv.length,rows[0][a][d].length);
        return Array.from({length:count},(_,k)=>{
          const get=i=>rows[i][a][d][k]??I.zero,c0=get(0);
          let p=c0;
          if(data.mode==='scaled'&&at!=='first'){
            const atRow=i=>I.scale(alpha,I.sub(get(i),c0));
            const change=at==='last'?atRow(2):I.hull(I.zero,I.hull(atRow(1),atRow(2)));
            p=I.add(c0,change);
          }
          return I.add(deriv[k]??I.zero,p);
        });
      }));
      last={o,j,i,l,r,at,z,full,base:G.nativePolynomial(span.p,span.h,span.a,l,r),graph:G.graph(j,[l,r])};
    }
    return T.assemble(last.z,last.graph,G.evaluateNative(last.base,grid),G.evaluateGroups(last.full,grid),grid,j,l,r);
  };
}

function diameter(data) {
  const b=data.body,d=S.correlatedDiameter(b.field,b.physical,R,512,2048);
  const frozen=I.um(2,I.ua(Math.max(...d.charts),I.up(4e-7)));
  // Every material point can be joined to the unchanged outer equator by
  // a true reference meridian of length <3.141, including the marker disks.
  // .000156 > (3/2048)*.0337*3.141. Both ends of a diameter can move.
  const amplitude=data.mode==='scaled'?I.up(.000156):0;
  const allTimeUpper=I.ua(frozen,I.um(2,amplitude));
  const upper=frozen; // The problem's D is measured at time zero, where the two families coincide.
  const m=S.material([b.ring.rows[0]]);
  return {frozen,upper,allTimeUpper,amplitude,charts:d.charts,material:m,materialRatio:I.down(m.material_lower/upper)};
}

function marks(data) {
  const b=data.body,o=T.setup(b.field,b.physical,2048,true),six=jets(data),circle=I.trig(120);
  function locate(k,phase) {
    const top=k<3,id=((top?4*k+6:0)-phase+12)%12,cs=[],sn=[];let err=0;
    for(let j=0;j<=40;j++){
      const [u,v]=circle[10*id*j%120];cs.push([(u[0]+u[1])/2]);sn.push([(v[0]+v[1])/2]);
      err=Math.max(err,I.up(u[1]-u[0]),I.up(v[1]-v[0]));
    }
    const grid={n:120,m:1,cs,sn,err},x=I.constant(1/12);let pos=null,det=null;
    for(let i=0;i<o.spans[1].length;i++){
      const s=o.spans[1][i],l=Math.max(x[0],s.a),r=Math.min(x[1],s.b);if(l>r)continue;
      const [p,v,u]=six(o,4,i,l,r,grid,phase===0?'first':'last')[0];
      const t=I.sub(I.mul(v[0],u[1]),I.mul(v[1],u[0]));
      pos=pos?p.map((z,j)=>I.hull(z,pos[j])):p;det=det?I.hull(det,t):t;
    }
    if(!pos||!det)throw Error('mark center unavailable');
    return {p:top?pos.map(I.neg):pos,transverse:Math.max(0,det[0],-det[1])};
  }
  const sets=[0,3].map(t=>[0,1,2,3].map(k=>locate(k,t)));
  const dist=(a,b)=>{const d=I.sum(...a.map((v,k)=>G.sq(I.sub(v,b[k]))));return[I.sqrtLo(d[0]),I.sqrtUp(d[1])];};
  let gap=0,pair=[];
  for(let i=0;i<4;i++)for(let j=0;j<i;j++){
    const [a,b]=sets.map(q=>dist(q[i].p,q[j].p)),z=I.sub(a,b),v=Math.max(0,z[0],-z[1]);
    if(v>gap){gap=v;pair=[j+1,i+1];}
  }
  return {pair,gap,transverse:Math.min(...sets.flat().map(p=>p.transverse))};
}

function tube(data,out,radius,axis,levels,budget) {
  if(!(radius>0&&axis>radius&&Number.isSafeInteger(levels)&&levels>0&&
       Number.isSafeInteger(budget)&&budget>=1))throw Error('invalid radius, axis or row budget');
  const b=data.body,shell=T.shell(radius,axis),six=jets(data);
  const sources=Object.fromEntries(Object.keys(require.cache).sort()
    .filter(f=>path.basename(f).startsWith('3f95_')).map(f=>[path.basename(f),hash(fs.readFileSync(f))]));
  const id={mode:data.mode,fields:b.tags,carrier:data.g.sha,phases:data.g.ids,chart:F.chart,
    radius,axis,panels:2048,sources};
  const key=hash(JSON.stringify(id));
  const rows=b.field.charts.flatMap((ch,j)=>ch.knots.slice(1).map((r,i)=>[j+3,i,ch.knots[i],r,[[0,64]]]));
  let state=fs.existsSync(out)?JSON.parse(fs.readFileSync(out)):
    {key,id,alwaysDouble:true,progress:null,rows,history:[{level:-1,angles:64,paid_numerator:'0',
      paid_bounds:{k:Infinity,normal:Infinity,rad:Infinity,ray:Infinity}}]};
  if(state.key!==key)throw Error('different field, geometry, or receipt source');
  let belt=false;
  const science={sampledGrid:P.sampledGrid,
    six(o,j,i,l,r,g){belt=j===5&&l>=b.cut;return six(o,j,i,l,r,g);},
    shapeGate(x){
      const z=P.shapeGate(x,'tube',shell,radius);
      if(belt){
        const lo=x[0].slice(0,2).map(u=>Math.max(0,u[0],-u[1]));
        const rr=I.sqrtLo(I.down(I.down(lo[0]*lo[0])+I.down(lo[1]*lo[1])));
        z.ray=Math.min(x[1][2][0],I.down(rr-axis));
      }
      return z;
    }};
  for(let i=0;i<levels&&state.rows.length;i++){
    const o=P.setup(b.field,b.physical,2048,state.rows,true);
    state=tiles.step(o,state,()=>{},24,budget,science);
    const tmp=out+'.'+process.pid+'.tmp';fs.writeFileSync(tmp,JSON.stringify(state)+'\n');fs.renameSync(tmp,out);
  }
  return {key,mode:data.mode,remaining:state.rows.length,cursor:state.progress?.cursor??0,last:state.history.at(-1)};
}

module.exports={ingredients,jets,diameter,marks,tube};
if(require.main===module) {
  const [op,mode,dir,manifest,out,r='.375',axis='.85',levels='1',budget='32']=process.argv.slice(2);
  if(!out||!['size','tube'].includes(op))throw Error('usage: size|tube frozen|scaled DIR MANIFEST OUT [R AXIS PASSES ROWS]');
  const data=ingredients(dir,manifest,mode);
  if(op==='tube')console.log(JSON.stringify(tube(data,out,+r,+axis,+levels,+budget)));
  else{
    const p={mode,carrier:data.g.sha,body:data.body.tags,chart:F.chart,D:diameter(data),marker:marks(data)};
    const tmp=out+'.'+process.pid+'.tmp';fs.writeFileSync(tmp,JSON.stringify(p)+'\n');fs.renameSync(tmp,out);console.log(JSON.stringify(p));
  }
}

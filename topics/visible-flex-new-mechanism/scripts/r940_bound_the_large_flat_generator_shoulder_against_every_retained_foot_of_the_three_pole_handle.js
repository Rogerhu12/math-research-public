'use strict';
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {localTongueFrame,relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {projectedStrip}=require('./r940_certify_the_two_rolling_sides_and_initial_diameter_of_the_material_strip_crossing_the_missing_disk.js');
const {tree,test}=require('./r940_turn_the_actual_circular_throat_outward_through_negative_curvature_to_two_flat_material_wings.js');
const {prepare:makeRibbon}=require('./r940_join_the_positive_elbow_to_a_relocated_pole_by_a_normal_ribbon_on_a_half_ellipse.js');
const {prepare:makeHemisphere}=require('./r940_close_every_meridian_angle_of_the_stationary_return_into_a_complete_unit_geodesic_circle_and_hemisphere.js');
const {spec}=require('./r940_certify_the_original_north_pole_its_meridian_and_the_relocated_pole_on_the_connected_return_ribbon.js');

function makeChecker(angular=1,bank=-1) {
 if(bank!==-1&&bank!==1)throw Error("unknown bank");
 const startOfSupport=bank<0?486:480, generatorDepth=bank<0?16:12;
 const {base,cfg}=certifiedBase(),g=base.g;
 const {Q,I,add,sub,mul,div,scale,sq,root,trig,zero,pi}=g;
 const R=Q(87,100),dot=(a,b)=>a.map((x,i)=>mul(x,b[i])).reduce(add);
 const norm=a=>root(a.map(sq).reduce(add)), minus=(a,b)=>a.map((x,i)=>sub(x,b[i]));
 const ebox=(v,tag)=>{
   const row=[...v.map(q=>Math.floor(q[0]*1e6)-1),...v.map(q=>Math.ceil(q[1]*1e6)+1),tag];
   if(row.slice(0,6).some(x=>!Number.isSafeInteger(x)||Math.abs(x)>25000000))throw Error('unpriced integer box');
   return row;
 };
 const fixed=makeRibbon(g,spec),old=fixed.rigid(angular,true);
 // Include the whole positive spherical sector, the two lower meridian strips and their junction.
 for(let i=84;i<226;i+=angular)for(let j=0;j<90;j+=angular){
   const xx=mul(pi,[Q(i,180)[0],Q(i+angular,180)[1]]),bb=mul(pi,[Q(j,180)[0],Q(j+angular,180)[1]]);
   const n=[scale(mul(trig(xx,false),trig(bb,true)),-1),mul(trig(xx,true),trig(bb,true)),trig(bb,false)];
   for(const d of [0,1]) {
     const rr=add(I(1),scale(R,d?1:-1));
     old[d].push(ebox(n.map((v,k)=>add(I(k===1?0:2),mul(v,rr))),['north sphere',i,j]));
   }
 }
 const fixedTrees=old.map((rows,d)=>tree(rows.concat(fixed.ribbonCenters[d])));
 const hemi=makeHemisphere(g),cache=new Map();
 function run(lo,hi,den,F=768,subdivision=16,nb=16,first=502,last=516,depth=20,blocks=4,initial=false) {
   const key=F+','+subdivision;
   if(!cache.has(key))cache.set(key,makeSharedLatitudeTable(base,F,subdivision));
   const t=relativeTongueTable(cache.get(key),cfg,Q(lo,den)[0],Q(hi,den)[1],F,subdivision,121,192);
   const E=t.anchor.T.map(x=>div(x,norm(t.anchor.T))),N=t.anchor.N;
   const J=E.map((_,i)=>sub(mul(E[(i+1)%3],N[(i+2)%3]),mul(E[(i+2)%3],N[(i+1)%3])));
   const axes=[E,N,J],origin=minus(t.anchor.v[0],N);
   const wing=[[],[]],others=[[],[]],minimum=[Infinity,Infinity];
   let maxHemisphere=0;
   const jetCap=div(I(1),Q(92,100));
   function center(tab,i,sign) {
      const p=minus(tab.midpoints[i].v[sign<0?2:1],origin),cell=tab.world[i];
      const speed=norm(cell.T),nr=mul(speed,jetCap)[1];
      return axes.map(axis=>{
        const nd=dot(axis,cell.Np),clip=[Math.max(-nr,nd[0]),Math.min(nr,nd[1])];
        if(clip[0]>clip[1])throw Error('curvature intervals disjoint');
        const der=add(dot(axis,cell.T),mul(scale(R,sign),clip));
        return add(dot(axis,p),mul(der,scale([-tab.dt[1],tab.dt[1]],.5)));
      });
   }
   // The unmodified central latitude interval is covered by the supporting-plane test at v=0.
   for(const tab of [t,projectedStrip(t,g,F,nb,[311,348,805])]){
      for(let i=0;i<tab.world.length;i++)for(const d of initial?[0]:[0,1]){
         if(tab===t&&!initial&&i>=startOfSupport*F/768&&i<526*F/768) continue;
         others[d].push(ebox(center(tab,i,d?1:-1),[tab===t?'bank':'swept tongue',i]));
      }
   }
   for(let i=first*F/768;i<last*F/768;i++) {
      const w=[scale(t.dt,i)[0],scale(t.dt,i+1)[1]],b=localTongueFrame(base,cfg,t.H,w);
      const lp=norm(b.T),to=dot(b.Np,b.T);
      if(to[0]*to[1]<=0)throw Error('normal curvature crossed zero in true wing');
      const q=div(mul(dot(b.Np,b.D),lp),to);
      const loc=b.D.map((x,j)=>sub(x,mul(q,div(b.T[j],lp))));
      const ph=t.world[i].phase,c=trig(ph,true),s=trig(ph,false);
      const D=[sub(mul(c,loc[0]),mul(s,loc[1])),add(mul(s,loc[0]),mul(c,loc[1])),loc[2]];
      const projected=axes.map(axis=>dot(axis,D));
      for(const d of initial?[0]:[0,1]){
        const seed=center(t,i,d?1:-1);
        for(let k=0;k<blocks;k++) {
          const segment=[Q(depth*k,100*blocks)[0],Q(depth*(k+1),100*blocks)[1]];
          const vv=bank<0?[-segment[1],-segment[0]]:segment;
          const p=seed.map((x,j)=>add(x,mul(vv,projected[j])));
          wing[d].push(ebox(p,[i,k]));
          const hh=hemi.compare(p,d?1:-1,initial);
          if(initial)maxHemisphere=Math.max(maxHemisphere,hh);else minimum[d]=Math.min(minimum[d],hh);
        }
      }
   }
   const pairs=[],wt=wing.filter(x=>x.length).map(treeRow=>tree(treeRow)),ot=others.filter(x=>x.length).map(treeRow=>tree(treeRow));
   for(const d of initial?[0]:[0,1]){
      const other=initial?0:1-d,cut=initial?6917700:1740100;
      for(const [name,b] of [['moving',ot[other]],['fixed',fixedTrees[other]]])
        pairs.push({type:name,d,...test(wt[d],b,initial,cut,false)});
   }
   if(initial)pairs.push({type:'self',d:0,...test(wt[0],wt[0],true,6917700,false)});
   return {lo,hi,den,F,first,last,depth,initial,minimum,maxHemisphere,pairs};
 }
 return {run,generatorDepth};
}

const pitchCuts=[-245,-160,-75,10,95,180,265,350,435,520,605,690,775,860,945,1030,1115,1200,1285,1370,1455,1510,1557];

function pricePitchBand(checker,index) {
 if(!Number.isInteger(index)||index<0||index>=pitchCuts.length-1)throw Error('invalid pitch band');
 const low=pitchCuts[index],high=pitchCuts[index+1];
 let visited=0;
 const leaves=[];
 function price(lo,hi,den,depth) {
   visited++;
   const record=checker.run(lo,hi,den,1536,16,36,504,514,checker.generatorDepth,10,false);
   if(record.pairs.every(pair=>pair.pending===0&&pair.bound>1.7401)
       &&record.minimum.every(bound=>bound>1.7401)){
     leaves.push({lo,hi,den,pairMinima:record.pairs.map(x=>x.bound),hemisphereMinima:record.minimum});
     return;
   }
   if(depth>=5)throw Error('unresolved mixed normal centers at '+[lo,hi,den].join('/'));
   price(2*lo,lo+hi,2*den,depth+1);
   price(lo+hi,2*hi,2*den,depth+1);
 }
 for(let i=0;i<4;i++)price(4*low+i*(high-low),4*low+(i+1)*(high-low),4000,0);
 return {index,visited,accepted:leaves.length,
         distances:Array.from({length:4},(_,k)=>Math.min(...leaves.map(x=>x.pairMinima[k]))),
         hemisphere:Array.from({length:2},(_,k)=>Math.min(...leaves.map(x=>x.hemisphereMinima[k])))};
}
function initial(checker) {
 const v=checker.run(-245,-245,1000,3072,24,48,504,514,checker.generatorDepth,12,true);
 if(v.pairs.some(p=>p.pending||p.bound>=6.91771)||v.maxHemisphere>=6.91771)throw Error('initial inward center diameter');
 return {upper:v.pairs.map(p=>p.bound),hemisphere:v.maxHemisphere};
}
if(require.main===module) {
 const bank=process.argv.includes("--positive")?1:-1;
 const checker=makeChecker(1,bank);
 const args=process.argv.slice(2).filter(arg=>arg!=="--positive");
 if(args[0]==='initial')console.log(JSON.stringify(initial(checker)));
 else if(args.length)console.log(JSON.stringify(pricePitchBand(checker,Number(args[0]))));
 else {
   console.log(JSON.stringify(initial(checker)));
   for(let k=0;k<pitchCuts.length-1;k++)console.log(JSON.stringify(pricePitchBand(checker,k)));
 }
}
module.exports={makeChecker,pricePitchBand,initial};

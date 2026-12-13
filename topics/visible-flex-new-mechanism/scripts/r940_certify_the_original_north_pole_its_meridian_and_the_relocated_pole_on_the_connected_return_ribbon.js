'use strict';
const {prepare,fixed}=require('./r940_join_the_positive_elbow_to_a_relocated_pole_by_a_normal_ribbon_on_a_half_ellipse.js');
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const spec={aspect:100,tilt:14,polarBins:720,angles:[286,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,280,284,290,296,302,308,312,318,324]};
const cuts=[-245,-100,0,150,300,450,600,750,900,1050,1150,1250,1350,1420,1480,1520,1557];
function children(ids,F,nb){
 const nw=37*F/384,out=[];for(let id of ids){const d=id%2,i=Math.floor(id/2);
  if(i<F){out.push(4*i+d,4*i+2+d);continue;}
  const k=Math.floor((i-F)/nw),j=(i-F)%nw;
  for(let e=0;e<2;e++)for(let f=0;f<2;f++)out.push(2*(2*F+(2*k+e)*(2*nw)+2*j+f)+d);
 }return out;
}
function run(first=0,last=16,profile=spec){
 const {base,cfg}=certifiedBase(),{Q}=base.g,p=prepare(base.g,profile),cache=new Map(),out=[];
 for(let g=first;g<last;g++){
  const a=cuts[g],b=cuts[g+1],n=Math.ceil((b-a)/20);
  const stats={band:g,passed:0,visits:0,boxes:0,deepest:0,minimum:Infinity,unresolved:0,example:null};
  function cert(lo,hi,den,level,labels){
   const stage=Math.min(level,2),F=768*2**stage,nb=48*2**stage,sub=16;
   if(!cache.has(F))cache.set(F,makeSharedLatitudeTable(base,F,sub));
   const t=relativeTongueTable(cache.get(F),cfg,Q(lo,den)[0],Q(hi,den)[1],F,sub,121,192);
   const w=p.classify(t,F,nb,labels);stats.boxes++;stats.visits+=w.visits;stats.passed+=w.passed;stats.deepest=Math.max(stats.deepest,level);stats.minimum=Math.min(stats.minimum,w.minimum);
   if(!w.unresolved.length)return;
   if(level>=5){stats.unresolved+=w.unresolved.length;if(!stats.example)stats.example=[lo,hi,den,w.unresolved[0],F,nb];return;}
   const ids=level<2?children(w.unresolved,F,nb):w.unresolved,m=level===0?4:2;
   for(let j=0;j<m;j++)cert(m*lo+(hi-lo)*j,m*lo+(hi-lo)*(j+1),den*m,level+1,ids);
  }
  for(let i=0;i<n;i++)cert(n*a+(b-a)*i,n*a+(b-a)*(i+1),1000*n,0,null);
  out.push(stats);
 }return out;
}
if(require.main===module){const v=fixed(spec),w=run();console.log(JSON.stringify({v,w},null,2));if(v.rigid.check.some(t=>t.pending)||v.rigid.initial.pending||v.rigid.inwardSelf.pending||v.rigid.probe<=.5||v.initial.some(t=>t.check.pending)||w.some(t=>t.unresolved))throw Error('three-pole ribbon unresolved');}
module.exports={run,spec,children};
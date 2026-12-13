'use strict';
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {controls}=require('./r940_keep_a_straight_exterior_channel_through_a_real_compact_inner_rolling_body_over_every_revised_screw_pitch.js');
function testTable(base,t,endpoint){
 const {I,Q,one,zero,add,sub,mul,div,sq,root,scale}=base.g;
 const vadd=(a,b)=>a.map((x,i)=>add(x,b[i])),dm=(a,b)=>a.map((x,i)=>sub(x,b[i])),vm=(a,v)=>a.map(x=>mul(x,v)),dot=(a,b)=>a.reduce((s,x,i)=>add(s,mul(x,b[i])),zero),cross=(a,b)=>a.map((_,i)=>{const j=(i+1)%3,k=(i+2)%3;return sub(mul(a[j],b[k]),mul(a[k],b[j]));}),norm=a=>root(a.map(sq).reduce(add,zero)),E=vm(t.anchor.T,div(one,norm(t.anchor.T))),N=t.anchor.N,J=cross(E,N),O=dm(t.anchor.v[0],N),probe=[277,4017,2780].map(x=>Q(x,1000));
 const project=p=>[E,N,J].map(v=>dot(v,dm(p,O)));
 let near=Infinity,ix=-1;for(let i=0;i<t.world.length;i++){
   const m=project(t.midpoints[i].v[0]),d=t.world[i].T,rad=scale([-t.dt[1],t.dt[1]],.5),xyz=m.map((x,j)=>add(x,mul(rad,dot([E,N,J][j],d)))),v=norm(dm(xyz,probe))[0];if(v<near){near=v;ix=i;}
 }
 const ans={near,ix};
 if(endpoint){
   if(t.world.length%384!==0||(t.world.length/384)%2!==1)throw Error('endpoint grid parity');
   function get(i,sign){
     const a=t.midpoints[(i+.5)*t.world.length/384-.5],dir=a.N;
     return project(vadd(a.v[0],vm(dir,Q(83*sign,100))));
   }
   if(endpoint===1){ans.initDistances=[[262,31,-1],[266,30,1]].map(([i,j,sg])=>norm(dm(get(i,sg),get(j,sg))));}
   const id=endpoint===1?320:321,sg=endpoint===1?1:-1,c=get(id,sg);ans.signedClearance=sub(Q(83,100),norm(dm(c,probe)));
 }
 return ans;
}
function verify(options={}){
 const {cfg,base}=certifiedBase(),{Q}=base.g,cache=new Map();
 function one(l,u,F=1152,S=16,ep=0){const key=F+'x'+S;if(!cache.has(key))cache.set(key,makeSharedLatitudeTable(base,F,S));return testTable(base,relativeTongueTable(cache.get(key),cfg,l,u,F,S,121,192),ep);}
 const start=one(...Q(-245,1000),1152,32,1),end=one(...Q(1557,1000),1152,32,2);
 const rows=[];for(let i=options.first??0;i<(options.last??controls.length-1);i++){
   const a=controls[i].h,b=controls[i+1].h,w=b<1250?35:b<1460?18:10;let n=1;while((b-a)>n*w)n*=2;
   let visits=0,leaves=0,fail=0,least=99;
   function go(j,k,depth){
    const z=one(Q(a*k+(b-a)*j,1000*k)[0],Q(a*k+(b-a)*(j+1),1000*k)[1]);visits++;
    if(z.near<.555&&depth<5){go(2*j,2*k,depth+1);go(2*j+1,2*k,depth+1);return;}
    leaves++;least=Math.min(least,z.near);if(z.near<.555)fail++;
   }
   for(let j=0;j<n;j++)go(j,n,0);rows.push({a,b,leaves,visits,fail,least});
 }
 return {start,end,rows};
}
if(require.main===module){const z=verify();console.log(JSON.stringify(z,null,2));if(z.rows.some(q=>q.fail)||Math.min(...z.start.initDistances.map(v=>v[0]))<=6.64||Math.min(z.start.signedClearance[0],z.end.signedClearance[0])<=.50)throw Error('Uncertified swept ball.');}
module.exports={verify,testTable};
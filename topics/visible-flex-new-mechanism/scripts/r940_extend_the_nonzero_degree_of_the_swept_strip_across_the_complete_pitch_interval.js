'use strict';
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {vectorOperations}=require('./r940_enclose_the_physical_volume_swept_by_an_isometric_extension_of_the_two_pole_screw.js');

function checkOuterFaces(base,t,F,minH,maxH,isHEnd,options={}){
 const {Q,add,sub,mul,scale,trig}=base.g,{minus,dot,norm,cross,unit}=vectorOperations(base),
    E=unit(t.anchor.T),N=t.anchor.N,J=cross(E,N),O=minus(t.anchor.v[0],N),probe=[277,4017,2780].map(x=>Q(x,1000)),
    w0=(options.w0??322)*F/384,w1=(options.w1??334)*F/384,maxS=options.maxS??605,ds=options.ds??64;
 const knots=[[312,645],[314,660],[316,697],[318,730],[320,768],[322,800],[345,800],[347,790]];
 function upper(i){
   if(!options.profile)return Q(maxS,1000);
   const n=knots.findIndex(([w])=>i<=w*F/384);if(n===0)return Q(knots[0][1],1000);
   if(n<0)throw Error('strip interpolation');
   const [a,x]=knots[n-1],[c,y]=knots[n],d=F*(c-a);
   return Q(x*d+(384*i-a*F)*(y-x),1000*d);
 }
 const inner=[Q(820,1000)[1],Q(1250,1000)[0]],half=scale([-t.dt[1],t.dt[1]],.5);
 let boundary=99,excision=99,cells=0,near=[];
 for(let i=w0;i<w1;i++){
   const dx=scale(t.dt,.5),sides=[0];if(i===w0)sides.push(-1);if(i===w1-1)sides.push(1);
   for(const wSide of sides){
     const wx=wSide>0?upper(i+1):upper(i),ex=wSide<0?upper(i):upper(i+1),top=[Math.min(wx[0],ex[0]),Math.max(wx[1],ex[1])];
     const dw=wSide?scale(dx,wSide):half,old=t.midpoints[i].v[0].map((z,j)=>add(z,mul(dw,t.world[i].T[j])));
     for(let l=-2;l<ds;l++){
       const interval=l===-2?[0,0]:l===-1?top:[mul(top,Q(l,ds))[0],mul(top,Q(l+1,ds))[1]];
       const onFace=isHEnd||l<0||Boolean(wSide);
       const inSmall=(minH>=inner[0]&&maxH<=inner[1]&&interval[0]>=Q(205,1000)[1]&&interval[1]<=Q(605,1000)[0]
          &&i>=322*F/384&&i<334*F/384);
       if(!onFace&&inSmall)continue;
       const a=mul(t.H.om,interval),c=trig(a,true),n=trig(a,false),z=[sub(mul(c,old[0]),mul(n,old[1])),add(mul(n,old[0]),mul(c,old[1])),add(old[2],mul(t.H.h,interval))],d=norm(minus([E,N,J].map(v=>dot(v,minus(z,O))),probe))[0];
       cells++;
       if(onFace&&d<boundary){boundary=d;near=[i,wSide,l,isHEnd];}
       if(!inSmall)excision=Math.min(excision,d);
     }
   }
 }
 return {boundary,excision,cells,near};
}
function verifyOuter(options={}){
 const {base,cfg}=certifiedBase(),F=options.F??768,subdivision=16,B=makeSharedLatitudeTable(base,F,subdivision),{Q}=base.g;
 const phases=[-245,0,300,600,820,900,1100,1250,1350,1420,1470,1510,1540,1557],rows=[];
 const endpoint=[];
 function step(l,u,flag){return checkOuterFaces(base,relativeTongueTable(B,cfg,l,u,F,subdivision,121,192),F,l,u,flag,options);}
 for(let i of [0,phases.length-1]){const h=Q(phases[i],1000);endpoint.push(step(h[0],h[1],true));}
 for(let j=options.first??0;j<(options.last??phases.length-1);j++){
   const a=phases[j],b=phases[j+1],n=Math.ceil((b-a)/(b<1250?20:8)),row={a,b,boundary:99,excision:99,cells:0,n:0};
   function visit(k,m,depth){
     const lo=Q(a*m+(b-a)*k,1000*m)[0],hi=Q(a*m+(b-a)*(k+1),1000*m)[1],v=step(lo,hi,false);
     if((v.boundary<options.goal||v.excision<.001)&&depth<4){visit(k*2,m*2,depth+1);visit(k*2+1,m*2,depth+1);return;}
     row.n++;row.boundary=Math.min(row.boundary,v.boundary);row.excision=Math.min(row.excision,v.excision);row.cells+=v.cells;
   }
   for(let k=0;k<n;k++)visit(k,n,0);rows.push(row);
 }
 return {endpoint,rows};
}

if(require.main===module){
 const profile=process.argv[2]==='profile';
 const options=profile?{profile:true,w0:312,w1:347,F:1536,ds:80,goal:.505}:{F:768,ds:64,goal:.171};
 const result=verifyOuter(options);
 console.log(JSON.stringify(result));
 const all=[...result.endpoint,...result.rows];
 if(all.some(v=>v.excision<=0||v.boundary<=(profile ? .5 : .17)))throw Error('The stated degree cover did not close');
}
module.exports={verifyOuter,checkOuterFaces};

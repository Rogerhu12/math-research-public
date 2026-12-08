'use strict';
const {make,fit}=require('./squared_radius_gauss_band'),{initial}=require('./strong_squared_radius_cold');
const tau=2*Math.PI;
function returnPorts(raw,defs){
  const E=make(raw,defs,1),evalB=b=>{const s=E(b,{sub:4}).summary;return {r:[s.dr,s.dS/tau],s};};
  let b=defs.map(()=>0),res=evalB(b),history=[];
  for(let it=0;it<10;it++){
    history.push(res.s);if(Math.hypot(...res.r)<3e-12)break;
    const J=defs.map(([kind],i)=>{
      const x=b.slice(),h=kind==='A'?5e-5:2e-6;x[i]+=h;return evalB(x).r.map((v,k)=>(v-res.r[k])/h);
    });
    const scale=defs.map(([kind,i,j])=>(kind==='A'?.04:.0025)/(1+.12*i*i+.22*j*j));
    const H=[0,0,0];
    for(let i=0;i<J.length;i++){const [u,v]=J[i],w=scale[i]**2;H[0]+=w*u*u;H[1]+=w*u*v;H[2]+=w*v*v;}
    const det=H[0]*H[2]-H[1]**2,[u,v]=res.r,L=[(-H[2]*u+H[1]*v)/det,(H[1]*u-H[0]*v)/det];
    const step=J.map(([u,v],i)=>scale[i]**2*(u*L[0]+v*L[1]));let accepted=false;
    for(const f of [1,.5,.25,.125,.0625,.03125]){
      const x=b.map((v,j)=>v+f*step[j]);let z;try{z=evalB(x);}catch{continue;}
      if(Math.hypot(...z.r)<Math.hypot(...res.r)&&z.s.minD>.03&&z.s.Cformal<3.60){
        accepted=true;b=x;res=z;break;
      }
    }
    if(!accepted)break;
  }
  return {b,history};
}
function run(raw,steps=16){
  const defs=[...Array.from({length:4},(_,i)=>['A',i,0]),...Array.from({length:4},(_,i)=>Array.from({length:5},(_,j)=>['w',i,j])).flat()];
  const port=returnPorts(raw,defs),small=raw.filter((_,i)=>i%2===0||i===raw.length-1);
  const cfg={sub:2,endWeight:65,curvWeight:2.5,Ccap:3.39,Cmax:3.58,dmin:.025,mu:.02,weightPower:.35};
  const joint=fit(make(small,defs,2),port.b,steps,cfg),fine=make(raw,defs,1)(joint.coeff,{...cfg,sub:4}).summary;
  return {rows:raw.length,Q:raw[0].xy.length,defs,port:port.history,interior:joint.history,fine};
}
module.exports={returnPorts,run};
if(require.main===module)console.log(JSON.stringify(run(initial().raw,process.argv[2]===undefined?16:+process.argv[2])));

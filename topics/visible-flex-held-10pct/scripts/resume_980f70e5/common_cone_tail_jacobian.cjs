'use strict';
// Physical (unwarped) high modes at the final end of the K32 inner shoulder.
const fs=require('node:fs'),crypto=require('node:crypto');
const {ports,hex}=require('./shared_raw_shoulder.cjs');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
function tailJacobian(eq,raw,r,jac,angles=1024) {
 const {columns,steps}=jac,order=96,low=32;
 if(jac.order!==low||steps.length!==columns.length||angles<4*order+2||angles&(angles-1))throw Error('Unsupported original spectral orders');
 function value(words){
   const v=ports(eq,words,order,r,angles).right([]);
   return [...v.M.slice(low),...v.N.slice(low+1)];
 }
 const base=value(raw),J=base.map(()=>[]);
 for(let j=0;j<columns.length;j++){
   const component=columns[j][0],mode=Number(columns[j].slice(1)),h=steps[j];
   if(!['z','p'].includes(component)||!Number.isInteger(mode)||!raw.even.includes(mode)||!(h>0))throw Error('Invalid previously measured direction');
   const pair=[];
   for(const sign of [-1,1]){
     const w=structuredClone(raw);
     if(component==='z'){
       const i=w.even.indexOf(mode);w.z_even_cos_hex[i]=hex(w.z_even_cos_hex[i])+sign*h;
     }else{
       for(const [odd,sgn] of [[mode-1,-1],[mode+1,1]]){
         const i=w.odd.indexOf(odd);if(i<0)throw Error('Missing planar mode');
         w.x_odd_cos_hex[i]=hex(w.x_odd_cos_hex[i])+sign*h/2;
         w.y_odd_sin_hex[i]=hex(w.y_odd_sin_hex[i])+sign*h*sgn/2;
       }
     }
     pair.push(value(w));
   }
   for(let i=0;i<base.length;i++) J[i].push((pair[1][i]-pair[0][i])/(2*h));
 }
 return {angles,minimum_mode:66,maximum_mode:192,order:'M_sine_then_N_cosine',columns,steps,base,J};
}
if(require.main===module){
 const [ep,rp,jp,sp,ap,out]=process.argv.slice(2);
 if(!out)throw Error('Usage: node common_cone_tail_jacobian.cjs edge.json raw.json joint.json support.json measured-jac.json output.json');
 const input=[ep,rp,jp,sp,ap].map(path=>fs.readFileSync(path));
 const [edge,raw,joint,eq,jac]=input.map(b=>JSON.parse(b));
 if(edge.binding.raw!==joint.canonical_sha256||jac.binding.raw!==joint.canonical_sha256
    ||joint.inputs.raw!==sha(input[1])||joint.inputs.support!==sha(input[3])||jac.order!==edge.K
    ||edge.s_m!==1.5949426040405668||!(edge.r>.6156&&edge.r<.6157))throw Error('Original physical inputs do not match');
 for(const [key,changed] of Object.entries(joint.words)){
   const modes=key==='z_even_cos_hex'?raw.even:raw.odd;
   for(const [m,w] of Object.entries(changed)){const i=modes.indexOf(Number(m));if(i<0)throw Error('Missing original word');raw[key][i]=w}
 }
 const whole=[raw.R_hex,raw.W_hex,raw.z_mean_hex,raw.odd,raw.even,raw.x_odd_cos_hex,raw.y_odd_sin_hex,raw.z_even_cos_hex];
 if(sha(JSON.stringify(whole)+'\n')!==joint.canonical_sha256)throw Error('Rebuilt curve differs');
 const result=tailJacobian(eq,raw,edge.r,jac);
 fs.writeFileSync(out,JSON.stringify({source:sha(fs.readFileSync(__filename)),inputs:input.map(sha),...result})+'\n');
}
module.exports={tailJacobian};

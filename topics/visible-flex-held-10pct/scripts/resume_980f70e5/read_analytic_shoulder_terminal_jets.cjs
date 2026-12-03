'use strict';
// Read the same bound original field, with unchanged signed-body validation.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const core=require('./shared_raw_shoulder.cjs');
const signed=require('./read_signed_shoulder_body.cjs');
const {fixedChartBody}=require('./fixed_chart_signed_body.cjs');
const {fixedChartCartesian}=require('./fixed_chart_cartesian_trial.cjs');
const terminal=require('./analytic_shoulder_terminal_jets.cjs');
const digest=x=>crypto.createHash('sha256').update(x).digest('hex');
function run(args){
 const forwarded=[],opt={};
 for(let i=0;i<args.length;i+=2){
  if(!args[i].startsWith('--')||args[i+1]===undefined)throw Error('Unpaired argument');
  const key=args[i].slice(2);if(key in opt)throw Error('Repeated argument');opt[key]=args[i+1];
  if(key!=='jets-out')forwarded.push(args[i],args[i+1]);
 }
 if(!opt['jets-out']||!opt.out||opt['terminal-state'])throw Error('Separate --out and --jets-out are required; combined terminal-state is not defined');
 if(path.resolve(opt.out)===path.resolve(opt['jets-out']))throw Error('Report and full jets require different files');
 let valid,edge;
 const factory=(eq,options)=>{
  const reader=context=>{
   let bodyState,frameState,bodyN,frameN;
   const body=fixedChartBody(eq,{...options,onFinish:z=>{bodyState=z.state.slice();bodyN=z.n;}})(context);
   const frame=fixedChartCartesian(eq,{...options,onFinish:z=>{frameState=z.state.slice();frameN=z.n;}})(context);
   if(!bodyState||!frameState||bodyN!==frameN||bodyN!==valid.rays||body.meanShift!==frame.meanShift||body.meanShift!==context.meanShift)throw Error('Original terminal state identities differ');
   const physicalEnd=options.physicalEnd,[r]=context.pr.at(physicalEnd);
   const right=core.ports(eq,valid.inputs.raw,context.K,r,valid.rays).right(valid.saved.field.z);
   const u=right.values.map(x=>x[0]),target=right.values.map(x=>x.slice(4));
   const computed=terminal.reconstruct({context,physicalEnd,angles:u,bodyState,frameState,rays:bodyN}),final=computed.final;
   const dz=final.reduce((sum,row,j)=>sum+row[0][2]-target[j][0][2],0)/final.length;
   const peaks=Array(6).fill(0),squares=Array(6).fill(0),normal=[],tangent=[],radial=[],fullTangent=[];
   const dot=(a,b)=>a.reduce((s,x,k)=>s+x*b[k],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
   for(let j=0;j<final.length;j++){
    for(let a=0;a<6;a++){
     const delta=final[j][a].map((v,k)=>v-target[j][a][k]-(a===0&&k===2?dz:0)),norm=Math.hypot(...delta);
     peaks[a]=Math.max(peaks[a],norm);squares[a]+=norm*norm;
     if(a===0){
      const n=cross(target[j][2],target[j][1]),length=Math.hypot(...n),t=target[j][2],tl=Math.hypot(...t);
      if(!(length>0&&tl>0))throw Error('Actual cone reference degenerates');
      const nh=n.map(x=>x/length),th=t.map(x=>x/tl),an=dot(target[j][1],th),ar=target[j][1].map((x,k)=>x-an*th[k]),al=Math.hypot(...ar);
      if(!(al>0))throw Error('Radial reference tangent degenerates');
      const dn=dot(delta,nh);normal.push(dn);tangent.push(dot(delta,th));radial.push(dot(delta,ar)/al);
      fullTangent.push(Math.hypot(...delta.map((x,k)=>x-dn*nh[k])));
     }
    }
   }
   const stats=a=>({rms:Math.hypot(...a)/Math.sqrt(a.length),peak:Math.max(...a.map(Math.abs))});
   edge={kind:'finite physical six jets from complete signed body and Cartesian frame',K:context.K,s_m:physicalEnd,stored_grid_end:context.g.at(-1),
    r:computed.r,r_s:computed.r_s,r_ss:computed.r_ss,u,final,target,dz,
    field_sha256:valid.fieldSHA,curve:valid.curve,inputs:valid.hashes,
    jets:['X','X_s','X_u','X_ss','X_su','X_uu'],physical_angle_chart_inactive:true,
    reference:'the original whole raw cone at the exact bound physical endpoint',
    angular_modes_retained:computed.angular_modes_retained,position_fourier_derivative_order:0,body_fourier_derivative_order:1,
    translated_six:peaks,translated_six_rms:squares.map(x=>Math.sqrt(x/final.length)),
    signed_position:{normal:stats(normal),angular_tangent:stats(tangent),radial_tangent:stats(radial),full_tangent:stats(fullTangent)},
    continuous_certificate:false,closed_surface_complete:false};
   return {body,frame,analytic_terminal:{physicalEnd,translated_six:edge.translated_six,translated_six_rms:edge.translated_six_rms,
    signed_position:edge.signed_position,vertical_alignment:dz,all_resolved_modes_retained:true,world_position_differentiated:false,continuous_certificate:false}};
  };
  reader.supportsDense=true;return reader;
 };
 const report=signed.run(forwarded,{onValidated:z=>{valid=z;},readerFactory:factory});
 if(!edge)throw Error('The complete terminal read did not return');
 const names=['analytic_shoulder_terminal_jets.cjs','read_analytic_shoulder_terminal_jets.cjs','fixed_chart_cartesian_trial.cjs'];
 report.extra_source_sha256=Object.fromEntries(names.map(name=>[name,digest(fs.readFileSync(path.join(__dirname,name)))]));
 edge.source_sha256={...report.source_sha256,...report.extra_source_sha256};
 fs.writeFileSync(opt['jets-out'],JSON.stringify(edge)+'\n');
 report.analytic_terminal_sha256=digest(fs.readFileSync(opt['jets-out']));
 report.legacy_audit_outputs_replaced=false;
 report.scope='Same original field and physical six-jet definition, using a separate finite reconstruction; legacy audit outputs remain separate.';
 fs.writeFileSync(opt.out,JSON.stringify(report,null,2)+'\n');
 process.stdout.write(JSON.stringify({stage:'analytic_physical_terminal',field_sha256:valid.fieldSHA,curve:valid.curve,jets_sha256:report.analytic_terminal_sha256,...report.numerical.analytic_terminal})+'\n');
 return report;
}
if(require.main===module)run(process.argv.slice(2));
module.exports={run};

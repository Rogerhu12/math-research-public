import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,dirname,join} from 'node:path';
import {createHash} from 'node:crypto';
function readResult(reg,rr,files){
    const summary=files['penalty_summary.json'],terminal=files['field/terminal.json'],spectrum=files['field/spectrum.json'],index=files['captured_pad_weights/index.json'];
    const require=(test,label)=>{if(!test)throw Error(label)};
    require(rr.solver_step==='success'&&summary.stage==='complete'&&terminal.stage==='complete','Incomplete field');
    const a=summary.final;
    require(terminal.origin.index===13&&terminal.origin.theta_deg===65&&terminal.origin.direction==='increasing'&&terminal.full_allowed===634,'Wrong held field');
    require(terminal.final.x_sha256===a.x_sha256&&terminal.final.d_sha256===a.d_sha256&&terminal.final.operator_identity===a.operator_identity&&JSON.stringify(spectrum.owner)===JSON.stringify([a.x_sha256,a.d_sha256,a.operator_identity]),'Changed endpoint');
    require(terminal.spectrum_sha256===rr.outputs['field/spectrum.json'].sha256&&summary.terminal_sha256===rr.outputs['field/terminal.json'].sha256&&spectrum.spectrum.sorted_eigenvalues.length===634&&spectrum.spectrum.sorted_eigenvalues[0]===summary.spectrum_head.active_side_lowest,'Wrong measured spectrum');
    const nodes=Object.fromEntries([48,96].map(n=>[n,index.rows.filter(row=>row.radial===n).sort((x,y)=>x.index-y.index)]));
    require(index.complete&&nodes[48].length===13&&nodes[96].length===25,'Incomplete quadrature bank');
    for(const [radial,rows] of Object.entries(nodes))rows.forEach((row,i)=>require(row.index===i&&row.angular===Number(radial)*32&&row.npz_sha256===rr.outputs[row.path].sha256&&row.weight_sha256===row.locally_constructed_weight,'Different actual quadrature'));
    return {source:reg,parent:summary.parent,fixture:terminal.origin.fixture,index:13,angle_deg:65,direction:'increasing',shell_rule:summary.rule,contact_grid:summary.finger_grid,face_grid:summary.face_grid,allowed:634,penalty_N_per_mm3:[128,256],held:summary.final,independent_sources:Object.fromEntries(Object.entries(summary.source_axes).map(([k,v])=>[k,{stationary:v.stationary,projected_inf:v.actual.projected_inf,x_sha256:v.actual.x_sha256,d_sha256:v.actual.d_sha256}])),lower_spectrum:summary.spectrum_head,lowest_four:spectrum.spectrum.sorted_eigenvalues.slice(0,4),actual_fingers:summary.vectors,position_and_force:terminal.hand,face:summary.face,adjacent_same_face_grid:summary.adjacent_faces,adjacent_potential_and_shape:summary.adjacent,adjacent_finger:summary.finger_comparison,adjacent_torque:summary.end_torque_comparison,registered_quadrature_samples:{"48x1536":nodes[48].length,"96x3072":nodes[96].length},scope:'The penalty comparison uses the same held field branch, contact grid, six upper control rows, one lower yaw row, and two independent finger springs. Opening force, resultant magnitude and the scalar normal-pressure integral are separate quantities. Active area and maximum penetration have their own reported changes.'};
}
const [root,registration,output]=process.argv.slice(2);
if(!root||!registration||!output)throw Error('Usage: node script.mjs TASK_ROOT REGISTRATION OUTPUT');
const reg=JSON.parse(readFileSync(registration));
function read(path,hash,bytes){const b=readFileSync(path);if(createHash('sha256').update(b).digest('hex')!==hash||(bytes!==undefined&&b.length!==bytes))throw Error(path);return JSON.parse(b);}
const path=resolve(root,reg.receipt_path),run=read(path,reg.receipt_sha256);
const members=Object.fromEntries(Object.entries(reg.registered_outputs).map(([k,v])=>{if(run.outputs[k].sha256!==v.sha256)throw Error(k);return [k,read(join(dirname(path),'output',k),v.sha256,v.bytes)];}));
writeFileSync(output,JSON.stringify(readResult(reg,run,members),null,2)+'\n');

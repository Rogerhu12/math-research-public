import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {resolve} from 'node:path';

const require=(test,msg)=>{if(!test)throw Error(msg);};
const hash=body=>createHash('sha256').update(body).digest('hex');
const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const validHash=s=>/^[0-9a-f]{64}$/.test(s);
function original(ref) {
    try {
        const bytes=readFileSync(ref.path);
        if(bytes.length===ref.bytes && hash(bytes)===ref.sha256)return bytes;
    } catch(e) {if(e.code!=='ENOENT')throw e;}
    return execFileSync('git',['show',ref.commit+':./'+ref.path],{maxBuffer:100000});
}
function checked(ref,read) {
    const bytes=Buffer.from(read(ref));
    require(bytes.length===ref.bytes && hash(bytes)===ref.sha256,'Different numerical document '+ref.path);
    return JSON.parse(bytes.toString('utf8'));
}
function record(p,data){
    const {comparison:m,material:s,copy,plan,parent}=data;
    const anchor=parent.current_endpoint;
    const file=p.sources.comparison.path.split('/').at(-1);
    require(copy.solver_step==='success'&&Number(copy.run_id)===47698475120
        &&copy.source_sha==='ff2adc052cbe8e37d9001812a128ad24a852f17c'&&
        [p.sources.comparison,p.sources.material].every(v=>same(copy.outputs['H080_sync310/'+v.path.split('/').at(-1)],{bytes:v.bytes,sha256:v.sha256})),
        'Different original readback publication');
    require(same(s.archive,p.physical_archive)&&s.archive.source_commit===p.sources.plan.commit&&
        s.job.args[3]===p.sources.plan.sha256&&s.source.plan===p.sources.plan.sha256&&plan.accepted[1]===p.sources.parent.sha256&&
        s.signed_members[file].sha256===p.sources.comparison.sha256&&s.signed_members[file].bytes===p.sources.comparison.bytes,
        'Different returned physics archive or registered local-space input');
    require(same(m.source,s.source)&&same(parent.fixture,[.8,'fixed','synchronous'])&&parent.index===82&&parent.theta_deg===310&&parent.direction==='decreasing'&&
        same(m.allowed_dimensions,[3596,3599])&&same(m.physical_dimensions,[3603,3606])&&m.source.accepted_field===anchor.sha256&&m.source.x===anchor.x&&
        m.source.d===anchor.d&&m.source.previous_operator===anchor.operator&&same(m.original_source,parent.current)&&same(m.old_face,parent.current_face),
        'Different measured parent and held control');
    require(m.stage==='adjacent displacement space measured'&&s.stage===m.stage&&m.material_field_moved===true&&
        m.source.material_rule.order===5&&m.source.material_rule.nt===2048&&m.current.source_rule==='g5t2048'&&
        same(m.current_face.grid,[96,512])&&same(m.old_face.grid,m.current_face.grid)&&m.current.projected_inf<=2e-5&&
        m.endpoint===s.actual_field.sha256&&m.current.x_sha256===s.actual_field.x&&m.current.d_sha256===s.actual_field.d&&
        m.current.operator_identity===s.actual_field.operator&&m.current.projected_inf===s.actual_field.projected_inf&&
        s.signed_members[s.actual_field.member].sha256===s.actual_field.sha256&&s.new_equilibria===0&&s.new_source_integrations===0,
        'Different final 3599-dimensional source or measured face grid');
    const dims={shell_gradient:3606,contact_gradient:3606,contact_travel_gradient:2,fixed_gap_travel:2,projected_total:3599};
    for(const [k,n] of Object.entries(dims)){
        const v=s.gradient_arrays[k];
        require(same(v.shape,[n])&&validHash(v.raw_sha256)&&s.signed_members['peak_field/'+v.path].sha256===v.npz_sha256,
            'Different final residual component '+k);
    }
    const layers={},oldValues={...m.original_source,...Object.fromEntries(['middle','exterior','interior'].map(k=>[k+'_max_abs_strain',m.old_face.envelope[k+'_max_abs_strain']]))};
    const currentValues={...m.current,...Object.fromEntries(['middle','exterior','interior'].map(k=>[k+'_max_abs_strain',m.current_face.envelope[k+'_max_abs_strain']]))};
    function difference(sample,left,right){
        const delta=Math.abs(right-left);
        require(sample.parent===left&&sample.current===right&&sample.absolute_difference===delta&&Number.isFinite(delta)
            &&(right===0?sample.relative_to_current===null:sample.relative_to_current===delta/Math.abs(right)),
            'Different adjacent field comparison');
    }
    for(const [k,v] of Object.entries(m.comparison)){
        if(Array.isArray(v)) v.forEach((z,i)=>difference(z,oldValues[k][i],currentValues[k][i]));
        else difference(v,oldValues[k],currentValues[k]);
    }
    for(const k of ['middle','exterior','interior']){
        const key=k+'_max_abs_strain';
        const low=m.current_face.coordinates[k+'_min'],high=m.current_face.coordinates[k+'_max'];
        const q=m.current.quadrature_strain_extrema;
        const v=Math.max(Math.abs(q[k+'_min']),Math.abs(q[k+'_max']));
        const peak=Math.max(Math.abs(low.strain),Math.abs(high.strain));
        require(peak===currentValues[key]&&m.comparison[key].within_two_percent===(m.comparison[key].relative_to_current<=.02),
            'Different controlling material face peak');
        layers[k]={controlling_site:Math.abs(low.strain)>Math.abs(high.strain)?low:high,adjacent_space:m.comparison[key],
            material_quadrature_max_abs:v,independent_face_grid_max_abs:peak,relative_between_readouts:Math.abs(v-peak)/peak};
    }
    return {fixture:parent.fixture,index:parent.index,theta_deg:parent.theta_deg,direction:parent.direction,
        original_physical_archive:s.archive,original_numerical_documents:{comparison:p.sources.comparison,field:p.sources.material},
        physical_dimensions:m.physical_dimensions,allowed_dimensions:m.allowed_dimensions,parent_endpoint:anchor,
        current_endpoint:s.actual_field,original_gradient_arrays:s.gradient_arrays,source:m.current,face_grid:m.current_face.grid,
        absolute_surface_von_mises_MPa:{exterior:m.current_face.envelope.exterior_von_mises_MPa,interior:m.current_face.envelope.interior_von_mises_MPa},
        measured_layers:layers,adjacent_space:m.comparison,radius_mm:m.peak_coverage.narrow_radius_mm,
        previous_field_independent_sources:{allowed_coordinates:3584,rows:parent.previous_field_source_replays},
        current_field_independent_material_sources:[],
        source_and_face_scope:m.source_and_face_scope,new_main_cycle_controls:0,new_source_integrations:0,new_equilibria:0};
}
export function receive(p,read=original){return record(p,Object.fromEntries(Object.entries(p.sources).map(([k,v])=>[k,checked(v,read)])));}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(JSON.stringify(receive(p))+'\n');
}

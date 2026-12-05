import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

function collect(reg,read){
    function require(ok,message){if(!ok)throw Error(message)}
    const degrees=[0,30,45,60,90]
    const observables=['C_mm','torque_Nm','total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs']
    const [table4,table2]=reg.zero_force_tables.map(read)
    const [history6,origin6]=reg.H060_geometry_evidence.map(read)
    const out=[]
    for(const r of reg.cells){
        const {lp,lz,cp,cz}=Object.fromEntries(Object.entries(r.forms).map(([key,s])=>[key,read(s)]))
        const old=read(r.legacy_rule_contract),fine=read(r.canonical_rule_contract)
        const C0=cp.C0_mm
        require(cp.size===r.body&&cp.h_mm===r.h_mm&&cp.n_coeff===3009&&cz.contract===cp.contract&&cp.control.degree===30&&cp.control.target_mm===null&&cp.actual_previous_parent.degree===25,'Different canonical wall or control')
        require((lp.n_coeff??lp.L2_dimension)===2985&&(lp.control?.degree??lp.degree)===30&&(lp.control?lp.control.target_mm:lp.target_mm)===null&&lp.h_mm===r.h_mm&&cp.material_ring_q.every((x,i)=>x===lp.material_ring_q[i]),'Different legacy wall, rings, or positive control')
        require(cz.field.x_sha256&&lz.field.x_sha256&&cz.degree===45,'Different zero face')
        if(r.key==='h060'){
            require(history6.native.join(',')==='48,128,57,5'&&history6.sources.find(x=>x.tag==='Z').sha256===r.forms.lz[1]&&origin6.source.archived_L2_anchors.zero90.x_sha256===lz.field.x_sha256,'Different H060 L2 zero field')
        }else{
            require(lz.contract===lp.contract&&lp.contract===old.contract&&Math.abs(lp.C0_mm-C0)<1e-12&&lz.control.target_mm===0&&lz.control.degree===90,'Different legacy producer or zero face')
        }
        require(fine.contract===cp.contract&&fine.h_mm===r.h_mm,'Different canonical mesh owner')
        const mesh=fine.physical_rules.map((q,i)=>{
            const o=old.physical_rule_structure[i]
            require(o.order===q.order&&o.nt===q.nt&&o.nt===128&&o.cap_panels===q.cap_panels&&o.original_knots===q.original_shoulder_knots_sha256&&['shoulder','cap'].every(k=>o.edges[k]===q.axes[k].edges_sha256),'Source integration grids differ')
            return{order:q.order,nt:q.nt,cap_panels:q.cap_panels,shoulder_panels:q.axes.shoulder.panels,edges:o.edges,u_sha256:q.u_sha256}
        })
        require(mesh.map(x=>x.order).join(',')==='3,5','Missing source order')
        const by_rule={}
        const z4=table4.cells.find(x=>x.body===r.body&&x.h_mm===r.h_mm)
        const z2=table2.cases[r.key.toUpperCase()]
        require((z4?.canonical_x_sha256??z2?.field.x_sha256)===cz.field.x_sha256,'Rotated work does not belong to this zero field')
        for(const tag of ['G3','G5']){
            for(const src of [lp,lz,cp,cz]){
                const o=src[tag]
                require(o.constraint_pose_pass&&o.stationarity_pass&&o.projected_inf<=o.stationarity_gate&&o.stationarity_gate===2e-5&&Math.abs(o.S_mm)<1e-8,'Unqualified source or changed material controls')
            }
            require([lz,cz].every(z=>Math.abs(z[tag].C_mm)<1e-8)&&[lp,cp].every(z=>z[tag].C_mm>0),'Wrong endpoint amplitude')
            const delta_L=lz[tag].total_J-lp[tag].total_J,delta_F=cz[tag].total_J-cp[tag].total_J
            const compare=(a,b)=>{require(Number.isFinite(a)&&Number.isFinite(b)&&b!==0,'Undefined adjacent comparison');return{F15:a,F5:b,relative_to_abs_F5:Math.abs(a-b)/Math.abs(b),within_2pct:Math.abs(a-b)<=.02*Math.abs(b)}}
            const observed=(o,k)=>k==='maximum_surface_abs'?Math.max(o.quadrature_exterior_abs,o.quadrature_interior_abs):o[k]
            const reading=Object.fromEntries(observables.map(k=>[k,compare(observed(lp[tag],k),observed(cp[tag],k))]))
            const z=z4?z4.canonical_same_field_release.sources[tag]:z2.sources[tag]
            const forces=degrees.map((deg,i)=>z4?z.angles[i].delta_U_per_increasing_C_N:z.angles[deg].radial_derivative_N)
            const angles=Object.fromEntries(degrees.map((d,i)=>[d,forces[i]]))
            require(forces[0]<0&&forces[1]<0&&forces[3]>0&&forces[4]>0,'Check actual radial signs')
            by_rule[tag]={low_field:reading,zero_U_J:{F15:lz[tag].total_J,F5:cz[tag].total_J},
                low_C_over_C0:{F15:lp[tag].C_mm/(lp.C0_mm??history6.C0_mm),F5:cp[tag].C_mm/C0},
                zero_minus_low_J:compare(delta_L,delta_F),
                fixed_zero_face_positive_C_derivative_N:angles,
                transverse_derivative_at_45_N:z4?z.angles[2].transverse_reaction_N:z.angles[45].transverse_derivative_N,
                fixed_S_tangent_dimension_at_45:z4?z.measured_fixed_S_dimension:z.positive_fixed_S_free_C_dimension,
                fixed_S_lambda_min_at_45:z4?z.measured_45deg_positive_fixed_S_section_lambda_min:z.lambda_min}
        }
        out.push({body:r.body,h_mm:r.h_mm,C0_mm:C0,fields:Object.fromEntries(Object.entries({lp,lz,cp,cz}).map(([k,v])=>[k,v.field.x_sha256])),same_material_rings_q:cp.material_ring_q,source_quadratures:mesh,by_rule})
    }
    return {rows:out,low30_G5_passed:out.reduce((a,c)=>a+Object.values(c.by_rule.G5.low_field).filter(x=>x.within_2pct).length,0),low30_G5_compared:out.length*observables.length,
        wall_energy_differences_passing:out.filter(r=>r.by_rule.G5.zero_minus_low_J.within_2pct).length,
        low30_control:'Positive measured amplitude at fixed physical phase 30 degrees. C is free and S is fixed at zero. Each space retains its own measured amplitude.',
        zero_control:'Both measured harmonics vanish. Rotation of the two rows by twice the material angle preserves the fixed-C/S tangent and the field. The reported works use the complete stored gradient of each wall and its original canonical coordinates.',
        zero_classification:'At fixed phase 0 or 30 degrees, increasing C lowers energy. At 60 or 90 degrees the one-sided derivative is positive and the fixed-C/S tangent has positive curvature. At 45 degrees the positive fixed-S spectrum supports a local minimum neighbourhood; the available residual leaves the location at zero or small positive C unresolved. Releasing both harmonics admits descent in every wall/size.',
        quadrature_scope:'For the nine responses both spaces use G3/128 or G5/128 on the source shoulder and cap, with the three physical faces and maximum surface strain taken on that rule. The H060 legacy path uses its own registered 48-ring K57/M5 anchor hierarchy and G5/128 table.',
        energy_scope:'The potential increase from the measured 30-degree low field to the common double-harmonic zero endpoint is positive. These two endpoint readings set a lower bound on the maximum increase along a connecting path. They do not locate an interior saddle or determine a whole-path barrier.',
        displacement_scope:'2985 legacy L2/F15 versus 3009 canonical F5 coefficients. The response comparison applies to these measured states; separate refinement axes, intermediate amplitudes and unrestricted stability require their own observations.'}
}

const base = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const parameter = process.argv[2] || 'parameters/six_actual_30deg_low_fields_to_zero_4f20805d.json';
const reg = JSON.parse(readFileSync(resolve(base, parameter), 'utf8'));
const read = ([path, sha]) => {
    const bytes = readFileSync(resolve(base, path));
    if (createHash('sha256').update(bytes).digest('hex') !== sha) throw Error('Changed registered input ' + path);
    return JSON.parse(bytes.toString('utf8'));
};
writeFileSync(resolve(base, reg.output), JSON.stringify(collect(reg, read), null, 2) + '\n');

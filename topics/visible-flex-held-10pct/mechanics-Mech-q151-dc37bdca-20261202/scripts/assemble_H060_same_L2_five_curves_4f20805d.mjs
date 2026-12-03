import {readFileSync,mkdirSync,writeFileSync} from 'node:fs';
import {join,resolve} from 'node:path';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';

export function assemble(plan,read,hash) {
  const verify=(name,digest)=>{const s=read(name);if(hash(s)!==digest)throw Error('Source text changed '+name);return s;};
  const degrees=[0,30,45,60,90], C0=8.977422205948898, points=new Map(), sources=[];
  const key=(a,i)=>a+'/'+i;
  const phys=['total_J','membrane_J','bending_J','C_reaction_N','S_constraint_reaction_N','torque_Nm',
    'quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
  const split=text=>{const lines=text.trimEnd().split(/\r?\n/),head=lines.shift().split(',');
    return lines.map(line=>Object.fromEntries(line.split(',').map((value,i)=>[head[i],value])));};
  for (const a of plan.segments) {
    const doc=JSON.parse(verify(a.receipt,a.sha256)), rows=split(verify(a.csv,doc.csv_sha256)), table=new Map();
    const tag='S'+(sources.length+1);
    sources.push({tag,path:a.receipt,sha256:a.sha256,csv:a.csv,csv_sha256:doc.csv_sha256,run:doc.run,job:doc.job});
    for (const r of rows) {
      const m=r.label.match(/^fixed_a(0|30|45|60|90)_down_i(\d+)$/);
      if (!m) continue;
      const data=doc.points[r.label], deg=Number(m[1]),i=Number(m[2]);
      if (!data || r.node_x_sha256!==data.x_sha256 || r.checkpoint_sha256!==data.checkpoint_sha256 ||
          deg!==Number(r.degree) || Math.abs(Number(r.target_mm)-C0*(1-i/24))>1e-8)
        throw Error('Invalid signed fixed-amplitude point '+r.label);
      const k=key(deg,i),pt=table.get(k)??{deg,i,C:C0*(1-i/24),tag,parent:data.actual_previous_x_sha256,
        x:data.x_sha256,qualified:data.source_dual_residual_and_constraints,
        energy_force_2pct:data.G3_G5_energy_force_amplitude_2pct,strain_2pct:data.G3_G5_mid_and_across_faces_2pct,
        faces_2pct:Object.values(data.separate_physical_faces_2pct).every(Boolean),kind:'solved_from_full_history'};
      if(pt[r.rule]||!['G3','G5'].includes(r.rule))throw Error('Duplicate or wrong physical rule');
      const vals={};
      for(const name of [...phys,'C_mm','S_mm','projected_inf','old_L1_reference_projected_inf']) {
        if (r[name]===''||!Number.isFinite(Number(r[name])))throw Error('Missing signed number '+name);
        vals[name]=Number(r[name]);
      }
      pt[r.rule]=vals;table.set(k,pt);
    }
    for(const [k,pt] of table) {
      if(points.has(k)||!pt.G3||!pt.G5)throw Error('Duplicated or incomplete source branches at '+k);
      points.set(k,pt);
    }
  }
  const anchors=JSON.parse(verify(plan.anchors.receipt,plan.anchors.sha256));
  const anchored={};
  for(const name of ['full90','zero90']) {
    const spec=plan.anchors[name],z=JSON.parse(verify(spec.path,spec.sha256));
    if(z.field.x_sha256!==anchors.states[name].corrected.x_sha256 || !z.two_complete_space_gradient_gates ||
       anchors.states[name].output_sha256!==spec.sha256)throw Error('Invalid stationary L2 anchor '+name);
    anchored[name]=z;
    sources.push({tag:name==='full90'?'F':'Z',path:spec.path,sha256:spec.sha256,run:anchors.run,job:anchors.job});
  }
  const base=(deg,i,x,tag,kind)=>({deg,i,C:C0*(1-i/24),x,parent:null,tag,kind,
    qualified:true,energy_force_2pct:true,strain_2pct:true,faces_2pct:true});
  const natural=base(0,0,hash('\0'.repeat(2985*8)),'A','analytic_natural_field');
  natural.energy_force_2pct=natural.strain_2pct=natural.faces_2pct=null;
  for(const rule of ['G3','G5'])natural[rule]={...Object.fromEntries(phys.map(k=>[k,0])),C_mm:C0,S_mm:0,
    projected_inf:0,old_L1_reference_projected_inf:0};
  points.set(key(0,0),natural);
  for(const deg of degrees) {
    for(const name of (deg===90?['full90','zero90']:['zero90'])) {
      const common=name==='zero90',i=common?24:0,z=anchored[name];
      const pt=base(deg,i,z.field.x_sha256,common?'Z':'F',common?'same_two_constraints_zero_field':'signed_full90_L2');
      if(points.has(key(deg,i)))throw Error('An actual anchor was duplicated');
      for(const rule of ['G3','G5']) {
        const r={...z[rule]};
        r.maximum_surface_abs=Math.max(r.quadrature_exterior_abs,r.quadrature_interior_abs);
        if(common && deg!==90) {
          const t=2*deg*Math.PI/180,c=Math.cos(t),s=Math.sin(t),[fc,fs]=r.canonical_two_reactions_N;
          // At the physical C=S=0 boundary use the actual registered residual in the rotated coordinates.
          const c90=Math.cos(Math.PI),s90=Math.sin(Math.PI);
          const a=c90*r.C_mm-s90*r.S_mm,b=s90*r.C_mm+c90*r.S_mm;
          r.C_mm=c*a+s*b;r.S_mm=-s*a+c*b;
          r.C_reaction_N=c*fc+s*fs;r.S_constraint_reaction_N=-s*fc+c*fs;
          r.torque_Nm=2*(r.C_mm*r.S_constraint_reaction_N-r.S_mm*r.C_reaction_N)/1000;
          // A rotated pair of equality rows has the same fixed-amplitude tangent.
          // Record an orientation-independent bound; do not copy a differently based infinity norm.
          r.projected_inf=null;r.old_L1_reference_projected_inf=null;
          r.common_tangent_l2_bound=r.projected_l2*1.0001;
          if(r.common_tangent_l2_bound>2e-5)throw Error('No orientation-independent dual bound at zero');
        }
        pt[rule]=r;
      }
      const rel=(a,b)=>b===0?null:Math.abs(a-b)/Math.abs(b);
      const close=names=>names.every(k=>{const a=pt.G3[k],b=pt.G5[k],d=rel(a,b);return d===null?a===b:d<=.02;});
      pt.energy_force_2pct=close(['total_J','membrane_J','bending_J','C_reaction_N']);
      pt.strain_2pct=close(['quadrature_mid_abs','maximum_surface_abs']);
      pt.faces_2pct=close(['quadrature_exterior_abs','quadrature_interior_abs']);
      points.set(key(deg,i),pt);
    }
  }
  if(points.size!==125)throw Error('Expected all five 25-point fixed-amplitude records, found '+points.size);
  const header=['angle_deg','i_from_full','C_over_C0','target_C_mm','G5_C_mm','G5_S_mm',...phys,
    'G3_full_inf','G5_full_inf','G3_retained_inf','G5_retained_inf','G3_common_tangent_l2_bound','G5_common_tangent_l2_bound',
    'dual_rule_stationary','G3_G5_energy_force_2pct','G3_G5_mid_and_crossface_2pct','G3_G5_each_face_2pct',
    'parent_is_previous_i','origin','kind','x_sha256'];
  const lines=[header.join(',')],summary={};
  for(const angle of degrees) {
    let previous=null,breaks=[],positive=[],negative=[],force=[];
    for(let i=0;i<=24;i++) {
      const n=points.get(key(angle,i)), g=n.G5,c=n.G3, joins=!!previous&&n.parent===previous.x&&n.qualified&&previous.qualified;
      if(i>0&&!joins)breaks.push({i_before:i-1,i_after:i,reason:i===24?'separate common two-constraint zero field':'independent incoming source'});
      if(n.qualified && g.C_reaction_N>1e-7)positive.push(i);
      if(n.qualified && g.C_reaction_N< -1e-7)negative.push(i);
      force.push(g.C_reaction_N);
      lines.push([angle,i,1-i/24,n.C,g.C_mm,g.S_mm,...phys.map(k=>g[k]),c.projected_inf,g.projected_inf,
        c.old_L1_reference_projected_inf,g.old_L1_reference_projected_inf,c.common_tangent_l2_bound,g.common_tangent_l2_bound,
        Number(n.qualified),...([n.energy_force_2pct,n.strain_2pct,n.faces_2pct].map(v=>v==null?'':Number(v))),
        Number(joins),n.tag,n.kind,n.x].map(v=>v??'').join(','));
      previous=n;
    }
    const vals=Array.from({length:25},(_,i)=>points.get(key(angle,i)));
    const crossings=[];
    for(let i=1;i<25;i++)if(force[i-1]*force[i]<0&&Math.min(Math.abs(force[i-1]),Math.abs(force[i]))>1e-7)
      crossings.push({adjacent_i:[i-1,i],C_mm:[vals[i-1].C,vals[i].C],reactions_N:[force[i-1],force[i]]});
    const min=vals.reduce((best,r)=>r.G5.total_J<best.G5.total_J?r:best);
    summary[angle]={records:25,exact_analytic_states:vals.filter(r=>r.tag==='A').length,dual_source_stationary:vals.filter(r=>r.qualified).length,adjacent_G3_G5_energy_force:vals.filter(r=>r.energy_force_2pct).length,
      sampled_energy_minimum_i:min.i,sampled_energy_minimum_C_mm:min.C,sampled_energy_minimum_J:min.G5.total_J,
      sampled_minmax_r_N:[Math.min(...force),Math.max(...force)],force_sign_crossings_away_from_roundoff:crossings,
      outward_force_above_1e_7_N_indices:positive,outward_force_below_minus1e_7_N_indices:negative,unjoined_segments:breaks};
  }
  const csv=lines.join('\n')+'\n';
  return {csv,summary:JSON.stringify({schema:'q151-H060-L2-125-fixed-amplitude-controls-v1',C0_mm:C0,native:[48,128,57,5],
    meridian_space:'L2 2985 physical coefficients; original F15 carrier set and freely moving measurement rings',
    primary_source_rule:'G5 on 855 shoulder spans with 32 cap panels and 128 azimuths',csv_sha256:hash(csv),sources,by_angle:summary,
    source_zero_rotation:'The two harmonic controls are equalities at C=0; rows rotate together. G3/G5 reactions rotate from the two actual signed canonical forces. A same-subspace whitened L2 residual bounds rotated infinity norms; the two whitening errors were each gated below 1e-5.',
    analytic_natural_state:'At undeformed A the Koiter membrane and curvature strains, energy and reactions vanish. Its coefficient payload is analytically the 2985-component zero vector.',
    branch_connections_from_actual_parent_sha:true,midpoint_join_evidence_included:false,
    independently_traced_reverse_history:false,all_displacement_spaces_converged:false,all_fixed_sections_spectrally_classified:false},null,2)+'\n'};
}

if(process.argv[1]&&import.meta.url===pathToFileURL(resolve(process.argv[1])).href) {
  const [root,planPath,expected,out]=process.argv.slice(2);
  const hash=s=>createHash('sha256').update(s).digest('hex'),read=p=>readFileSync(join(root,p),'utf8');
  const plan=read(planPath);if(hash(plan)!==expected)throw Error('Different signed fixed-amplitude table plan');
  const ans=assemble(JSON.parse(plan),read,hash);
  mkdirSync(out,{recursive:true});writeFileSync(join(out,'H060_L2_fixed_125.csv'),ans.csv);
  writeFileSync(join(out,'H060_L2_fixed_125_summary.json'),ans.summary);
}

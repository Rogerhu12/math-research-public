import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';

function receive(plan, read) {
    const output = {sampling: "G5 on 256 azimuths, including the original equatorial and control-ring traces",
                    source_archives: plan.sources, fields: {}};
    for (const source of plan.sources) {
        const manifest = read(source.directory+"/run.json",source.manifest_sha256);
        const [run,attempt,caseName] = source.producer.split("/");
        if (String(manifest.run_id)!==run || String(manifest.attempt)!==attempt || manifest.case!==caseName ||
            manifest.solver_step!=="success" || manifest.source_sha!==source.source_sha ||
            manifest.script_sha256!==source.solver_sha256) throw Error("Different signed material-field producer");
        for (const [file,digest] of Object.entries(source.result_files)) {
            if (manifest.outputs[file].sha256!==digest) throw Error("Changed measured result "+file);
            const d = read(source.directory+"/output/"+file,digest);
            if (d.new_equilibria!==0) throw Error("Expected measured material locations");
            if (d.cases) {
                if (d.actual_source_blocks!==1110 || d.new_matrices!==0 || d.new_energy_or_force_integrals!==0)
                    throw Error("Incomplete inner-face material profile");
                for (const [label,caseRow] of Object.entries(d.cases)) {
                    if (String(caseRow.order)!=="3975,4239,pointwise_absolute_change" || caseRow.fields.length!==2)
                        throw Error("Incorrect adjacent physical fields");
                    const [oldPeak,newPeak,pointwise] = caseRow.with_physical_traces;
                    const relative = Math.abs(oldPeak.value-newPeak.value)/newPeak.value;
                    output.fields[label] = {physical_fields_sha256:caseRow.fields.map(f=>f.x_sha256),
                        point_receipts_sha256:caseRow.source_documents,
                        inner: {adjacent_spaces:[3975,4239], peaks_with_material_traces:[oldPeak,newPeak],
                            adjacent_relative_to_fine:relative, passes_2pct:relative<=.02,
                            maximum_pointwise_absolute_strain_change:pointwise,
                            three_largest_source_span_changes:caseRow.largest_changed_source_spans.slice(0,3)},
                        source_archive:source.producer, result_document:digest, profile_sha256:d.profile_sha256};
                }
            } else {
                if (d.new_sampling_blocks!==1110 || d.new_energy_or_gradient_integrals!==0 ||
                    !d.comparison.startsWith("Change of each material panel maximum"))
                    throw Error("Incomplete paired material-panel comparison");
                for (const [label,faces] of Object.entries(d.results)) {
                    const row = {source_archive:source.producer, result_document:digest,
                        old_panel_sha256:d.archived_L3_panel_sha256,new_panel_sha256:d.new_wide_profile_sha256,
                        difference_scope:d.comparison};
                    for (const [key,v] of Object.entries(faces)) {
                        const [a,b] = v.including_material_traces;
                        const relative = Math.abs(a.value-b.value)/b.value;
                        if (v.source_x.length!==2 || Math.abs(relative-v.adjacent_space.fine_relative)>1e-10 ||
                            v.adjacent_space.pass_2pct!==(relative<=.02)) throw Error("Different archived peak pair");
                        if (row.physical_fields_sha256 && String(row.physical_fields_sha256)!==String(v.source_x))
                            throw Error("Face data from different fields");
                        row.physical_fields_sha256=v.source_x;
                        row[key]={adjacent_spaces:[3447,3711],peaks_with_material_traces:[a,b],
                            adjacent_relative_to_fine:relative,passes_2pct:v.adjacent_space.pass_2pct,
                            three_largest_signed_panel_peak_changes:v.largest_panel_maximum_changes.slice(0,3)};
                    }
                    output.fields[label]=row;
                }
            }
        }
    }
    if (Object.keys(output.fields).length!==6 || !output.fields["H150_h020-a90-i00"].middle)
        throw Error("Incomplete set of measured fields");
    return output;
}

const [project, registration, out] = process.argv.slice(2);
const check = (path, expected) => {
    const bytes = readFileSync(join(project,path));
    if (createHash('sha256').update(bytes).digest('hex')!==expected) throw Error("Changed signed source "+path);
    return JSON.parse(bytes.toString("utf8"));
};
const plan = JSON.parse(readFileSync(registration,"utf8"));
writeFileSync(out,JSON.stringify(receive(plan,check),null,2)+"\n");

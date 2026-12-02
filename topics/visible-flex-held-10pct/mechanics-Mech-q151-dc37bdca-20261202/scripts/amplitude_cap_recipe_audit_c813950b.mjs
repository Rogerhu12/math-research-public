// Recover the second archived native cap rule from its actual cap-axis bytes.
import fs from "node:fs";
import crypto from "node:crypto";

function prove(first, second, hashBytes, decode, textBytes) {
    const raw = second.local_packed_cap_axes.axes;
    const target = second.local_metadata;
    const keys = ["q", "w", "peak_q"];
    const names = [["positive_axis_sha256","cap_q"], ["positive_axis_sha256","cap_wq"], ["peak_axis_sha256","cap_q"]];
    for (const [i,key] of keys.entries()) {
        const bytes = decode(raw[key].data);
        if (bytes.length !== 8*raw[key].count || hashBytes(bytes) !== raw[key].sha256 ||
            raw[key].sha256 !== target[names[i][0]][names[i][1]]) throw Error("Unverified source array "+key);
    }
    const digests = (grid) => names.map(([group,key])=>grid[group][key]);
    const checkCombined = (group) => hashBytes(textBytes(Object.entries(group).sort(([a],[b])=>
        a<b?-1:a>b?1:0).map(([key,v])=>key+":"+v).join("\n")));
    for (const grid of [first.archived_metadata, target]) {
        if (checkCombined(grid.positive_axis_sha256)!==grid.integration_sha256 ||
            checkCombined(grid.peak_axis_sha256)!==grid.peak_rule_sha256) throw Error("Invalid grid certificate");
    }
    for (const group of ["positive_axis_sha256","peak_axis_sha256"]) {
        for (const [key, value] of Object.entries(target[group])) {
            if (!key.startsWith("cap_") && first.archived_metadata[group][key]!==value)
                throw Error("Original non-cap coordinate or weight differs: "+key);
        }
    }
    if (first.schema!==1 || first.scope!=="native_cap_rule_parameters" ||
        !first.full_axis_hashes_pass || !first.decimal_roundtrip_pass) throw Error("Unverified original rule");
    const lin = (start,end,count) => Array.from({length:count},(_,i)=>
        i===count-1 ? end : start+i*((end-start)/(count-1)));
    const union = (v) => [...new Set(v)].sort((a,b)=>a-b);
    const numbers = (a) => {
        const buf = new ArrayBuffer(8*a.length), view = new DataView(buf);
        a.forEach((value,i)=>view.setFloat64(8*i,value,true));
        return new Uint8Array(buf);
    };
    const nodes = [-.8611363115940526,-.3399810435848563,.3399810435848563,.8611363115940526];
    const weights = [.3478548451374538,.6521451548625462,.6521451548625462,.3478548451374538];
    function reconstruct(pole) {
        const edges = union([...pole,...first.common_cap_roots,...lin(1e-5,.295,65)]);
        const q=[], w=[];
        for(let i=1;i<edges.length;i++) {
            const lo=edges[i-1], hi=edges[i], mid=.5*(hi+lo), half=.5*(hi-lo);
            for(let j=0;j<4;j++) {
                q.push(mid+half*nodes[j]);
                w.push(half*weights[j]);
            }
        }
        const peak = union([...q,...edges,...pole,...lin(1e-5,.295,97)]);
        return [q,w,peak].map(v=>hashBytes(numbers(v)));
    }
    const same = (a,b) => a.length===b.length && a.every((v,i)=>v===b[i]);
    if (!same(reconstruct(first.near_pole_edges),digests(first.archived_metadata)))
        throw Error("Reference G4 and peak axes did not replay");
    const trials=[], expected=digests(target);
    for (let i=0;i<first.near_pole_edges.length;i++) {
        for (const offset of [-1n,1n]) {
            const pole=[...first.near_pole_edges], view=new DataView(new ArrayBuffer(8));
            view.setFloat64(0,pole[i],true);
            view.setBigUint64(0,view.getBigUint64(0,true)+offset,true);
            pole[i]=view.getFloat64(0,true);
            if (same(reconstruct(pole),expected))
                trials.push({pole,index:i,offset:Number(offset)});
        }
    }
    if (trials.length!==1) throw Error("Single-ULP rule parameter difference is non-unique or absent");
    const solution=trials[0];
    return {
        schema:1,scope:"native_cap_rule_parameters",near_pole_edges:solution.pole,
        common_cap_roots:first.common_cap_roots,archived_metadata:target,
        provenance:"Reconstruction verified against the other worker's actual three stored cap arrays and all nine axis hashes. The complete signed grids remain checksummed independently.",
        reference_integration_sha256:first.archived_metadata.integration_sha256,
        reference_peak_sha256:first.archived_metadata.peak_rule_sha256,
        changed_pole_index_zero_based:solution.index,changed_pole_ulps:solution.offset,
        original_value:first.near_pole_edges[solution.index],target_value:solution.pole[solution.index],
        source_cap_axis_count:keys.map(k=>raw[k].count),source_cap_axis_sha256:expected,
        reference_cap_axis_sha256:digests(first.archived_metadata),full_axis_hashes_pass:true,
        decimal_roundtrip_pass:same(reconstruct(JSON.parse(JSON.stringify(solution.pole))),expected),
        new_equilibrium_solves:0,source_fields_read:0
    };
}

const [referenceFile,workerFile,outputFile]=process.argv.slice(2);
if (!outputFile) throw Error("usage: node amplitude_cap_recipe_audit_c813950b.mjs original_parameters.json worker_cap_axes.json out.json");
const bytes=(s)=>Buffer.from(s,"utf8");
const digest=(s)=>crypto.createHash("sha256").update(s).digest("hex");
const reference=fs.readFileSync(referenceFile),worker=fs.readFileSync(workerFile);
const result=prove(JSON.parse(reference),JSON.parse(worker),digest,s=>Buffer.from(s,"base64"),bytes);
result.reference_parameter_sha256=digest(reference);
result.worker_receipt_sha256=digest(worker);
fs.writeFileSync(outputFile,JSON.stringify(result,null,2)+"\n");

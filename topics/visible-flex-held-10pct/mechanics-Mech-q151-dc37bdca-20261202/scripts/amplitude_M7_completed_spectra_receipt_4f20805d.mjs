import {readFileSync,writeFileSync} from 'node:fs';
import {join,resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {createHash} from 'node:crypto';

export function receive(planPath,read,sha,bytes) {
    const raw=read(planPath),p=JSON.parse(raw);
    const [run,attempt,name]=p.completed_source.producer.split('/');
    const root='results/runs/'+run+'/extension-'+attempt+'-'+name+'/output/';
    const get=(path,expected)=>{
        const content=read(path);
        if(sha(content)!==expected)throw Error('Different signed small source '+path);
        return {path,content,bytes:bytes(content),sha256:expected,value:JSON.parse(content)};
    };
    const source=get(root+'source.json',p.completed_source.source_json_sha256);
    const summary=get(root+'summary.json',p.completed_source.summary_json_sha256);
    if(source.value.contract!==p.physical_source_contract)throw Error('Different physical source contract');
    const result={
        schema:'q151-M7-completed-spectra-before-coordinate-recovery-v1',
        source:p.completed_source,physical_source_contract:p.physical_source_contract,
        received_source_json:{path:source.path,bytes:source.bytes,sha256:source.sha256},
        received_summary_json:{path:summary.path,bytes:summary.bytes,sha256:summary.sha256},
        status:'Six complete source tangents and full all-mode spectra are saved; original coordinate reconstruction failed in all six, so stability classification is not accepted yet.',
        classification_accepted:false,new_shell_results_from_recovery:false,sections:[],
        recovery_plan:{path:planPath,sha256:sha(raw)},numerical_recovery_only:true
    };
    for(const section of p.sections){
        const prefix=root+'tangents/'+section.case+'/'+section.rule+'/';
        const docs=Object.fromEntries(Object.entries(section.signed_documents)
            .map(([name,h])=>[name,get(prefix+name,h).value]));
        const complete=docs['complete_spectrum.json'];
        if(JSON.stringify(complete.binding)!==JSON.stringify(section.binding)||!complete.all_modes)
            throw Error('Different completed all-mode section');
        result.sections.push({case:section.case,rule:section.rule,
            complete_spectrum:complete,source_blocks:docs['source_block_receipts.json'],
            source_phase_times:docs['source_phase_times.json'],signed_documents:section.signed_documents});
    }
    return JSON.stringify(result,null,2)+'\n';
}

if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
    const [base,plan,out]=process.argv.slice(2);
    const result=receive(plan,p=>readFileSync(join(base,p),'utf8'),
        s=>createHash('sha256').update(s).digest('hex'),s=>Buffer.byteLength(s,'utf8'));
    writeFileSync(out,result);
}

import {mkdir,writeFile} from 'node:fs/promises';
import {join} from 'node:path';
import {pathToFileURL} from 'node:url';
import {readScalarNodes,decodeScalarNodes} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';
import {scalarNodeCollector,encodeIntegerScalarColumns} from './2026-12-06-e68bc6c3-R487-46-scalar-regenerate.mjs';
import {readPositiveMicrophase,buildPositiveMicrophaseScalar} from './2026-12-06-e68bc6c3-amplitude-R487-positive-microphase-scalar-provider.mjs';
export async function regeneratePositive(output){
 const [base,input]=await Promise.all([readScalarNodes(),readPositiveMicrophase()]),c=scalarNodeCollector();
 const result=buildPositiveMicrophaseScalar(input.data,input.c,input.z,{onRing:c.cb,retain:false});
 delete result.jets;delete result.perRing;
 const scales=[1e14,1e13,1e12],{values}=c;
 for(let q=0;q<3;q++)for(let i=0;i<848;i++)for(let j=0;j<129;j++)values[q][i][j]-=Math.round(base[i][j][q]*scales[q]);
 const files=encodeIntegerScalarColumns(values),verify=decodeScalarNodes(Object.values(files).map(s=>JSON.parse(s)),848);
 for(let q=0;q<3;q++)for(let i=0;i<848;i++)for(let j=0;j<129;j++)if(verify[i][j][q]!==values[q][i][j]/scales[q])throw Error('lossless delta round trip failed');
 await mkdir(output,{recursive:true});await Promise.all(Object.entries(files).map(([n,s])=>writeFile(join(output,n.replace('R487-46-scalar','R487-46-positive-scalar-delta')),s)));
 return {eta:input.z.eta,lambda:input.z.lambda,eps:input.z.eps,witness:result,maximumNodalJetEncodingDifference:c.differences};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 if(!process.argv[2])throw Error('Supply an output directory.');console.log(JSON.stringify(await regeneratePositive(process.argv[2]),null,2));
}

/**
 * Decode the three physical cos(3j theta) scalar jets at every one of the 539
 * nodal material rings. The array node[i][j] is [v_j,(v_tau)_j,(v_tautau)_j].
 */
export function decodeScalarNodes(parts,count=539){
 const modes=129,nodes=Array.from({length:count},()=>Array.from({length:modes},()=>[0,0,0]));
 const seen=Array.from({length:3},()=>new Uint8Array(count));
 for(const p of parts){
   const column=['v','vt','vtt'].indexOf(p.quantity);
   if(column<0||p.harmonics!==modes-1||p.first<0||p.first+p.rows>count)throw Error('Invalid scalar part dimensions');
   const bytes=typeof Uint8Array.fromBase64==='function'?Uint8Array.fromBase64(p.payload):Uint8Array.from(Buffer.from(p.payload,'base64'));
   let off=0;
   function word(){let value=0,place=1,x;do{if(off===bytes.length)throw Error('Truncated scalar part');x=bytes[off++];value+=(x%128)*place;place*=128;}while(x>=128);return value;}
   for(let m=0;m<modes;m++){let val=0,step=0,j=0;
     while(j<p.rows){const z=word();let run=1;
       if(z===0)run=word()+1;else step+=z%2?-(z+1)/2:z/2;
       if(j+run>p.rows)throw Error('Scalar run exceeds the radial rows');
       for(let a=0;a<run;a++){val+=step;nodes[p.first+j++][m][column]=val/p.scale;}
     }
   }
   if(off!==bytes.length)throw Error('Trailing scalar data');
   for(let i=p.first;i<p.first+p.rows;i++){if(seen[column][i]++)throw Error('Duplicate scalar row');}
 }
 if(seen.some(s=>s.some(x=>x!==1)))throw Error('Incomplete scalar columns');
 return nodes;
}
export const scalarParts=["2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-v-000.json","2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-vt-000.json","2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-vt-402.json","2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-vtt-000.json","2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-vtt-332.json"];
export async function readScalarNodes(){
 const {readFile}=await import('node:fs/promises');
 const parts=await Promise.all(scalarParts.map(async name=>JSON.parse(await readFile(new URL('./'+name,import.meta.url),'utf8'))));
 return decodeScalarNodes(parts);
}

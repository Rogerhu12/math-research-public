import {decodeScalarNodes} from './2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-nodes.mjs';
export const highOrderScalarParts=["2026-12-06-e68bc6c3-high-order-threefold-34-scalar-v-000.json","2026-12-06-e68bc6c3-high-order-threefold-34-scalar-v-397.json","2026-12-06-e68bc6c3-high-order-threefold-34-scalar-vt-000.json","2026-12-06-e68bc6c3-high-order-threefold-34-scalar-vt-379.json","2026-12-06-e68bc6c3-high-order-threefold-34-scalar-vt-627.json","2026-12-06-e68bc6c3-high-order-threefold-34-scalar-vtt-000.json","2026-12-06-e68bc6c3-high-order-threefold-34-scalar-vtt-345.json","2026-12-06-e68bc6c3-high-order-threefold-34-scalar-vtt-557.json"];
export function decodeHighOrderScalar(parts){return decodeScalarNodes(parts,831);}
export async function readHighOrderScalarNodes(){
 const {readFile}=await import('node:fs/promises');
 const parts=await Promise.all(highOrderScalarParts.map(async name=>JSON.parse(await readFile(new URL('./'+name,import.meta.url),'utf8'))));
 return decodeHighOrderScalar(parts);
}

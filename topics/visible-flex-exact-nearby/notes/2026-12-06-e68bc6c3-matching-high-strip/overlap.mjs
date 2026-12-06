import {original,run} from "./reference.mjs";
const d="../2026-12-06-e68bc6c3-matching-inner/";
let s=original(d+"overlap.mjs","d5f9b88e8e78d6be882cd373da0b31ddd0dfaff3d37dc66d0d51f8f91488e6cf").replace(new URL(d+"metric-library.mjs",import.meta.url).href,new URL("./metric-library.mjs",import.meta.url).href);
s=s.replace("i<=436","i<=596").replaceAll("j===46","j===206").replaceAll("[6,46]","[6,206]").replaceAll("zero[46]","zero[206]");
s=s.replace('R(2*cell+1,1024)','R(2*cell+1-64,1024)').replace('b=lag(sm(local,8)),bm=lag(sum(sm(local,32),[I(-1)]))','b=lag(sum(sm(local,32),[I(1)])),bm=b');
s=s.replace('const z=R(1,2),p=jets','const z=I(1),p=jets').replace('mul(8,add(b','mul(32,add(b').replace('mul(128,c)','mul(2048,c)').replace('I(".00024"),G[0]','I(".00031"),G[0]').replace('I(".0008"),G[1]','I(".00106"),G[1]');
s=s.replace('s=k/512,shift=scale*BigInt(k)/(200n*512n),b=lag(s*8),bg=lag(32*s-1)','s=(k-32)/512,shift=scale*BigInt(k-32)/(200n*512n),b=lag(32*s+1),bg=b').replace('sample=[0n,S/4n,S/2n]','sample=[-S,0n,S]');
s=s.replace('j=D.W.findIndex(y=>y>=r.zero[206].y),w=weightMap(D,456,j,L,fixed)','j=D.W.findIndex(y=>y>=r.zero[206].y+.000313),i=D.W.findLastIndex(y=>y<=r.zero[6].y),w=weightMap(D,i,j,L,fixed)');
await run(s);

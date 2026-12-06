import {original,run} from "./reference.mjs";
const d="../2026-12-06-e68bc6c3-matching-inner/";
const s=original(d+"scalar-relative.mjs","e3d3c4da717368b2290f40cf2f198cedd5dcee4868d6c1ef61a019e7748b5280").replace(new URL(d+"metric-library.mjs",import.meta.url).href,new URL("./metric-library.mjs",import.meta.url).href)
 .replace('limitArg="436"','limitArg="596"').replace('end>436','end>596').replace('"0,0.03125,0.0625"','"-0.0625,-0.03125,0"')
 .replaceAll('eps=.000066,slope=.0006','eps=.0000746,slope=.00070').replaceAll('.000066-.0006*','.0000746-.00070*').replace('b=lag(i*.25)','b=lag(i-1)').replace('bt=lag((1+pt[k])/4)','bt=b').replace('Math.abs(v)>=.00007','Math.abs(v)>=.0003');
await run(s);

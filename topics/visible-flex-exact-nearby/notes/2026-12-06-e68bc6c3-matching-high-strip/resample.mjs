import {original,run,low} from "./reference.mjs";
let src=original(low+"resample.mjs","436689af993990a73bb462b5e156cb5ea1108d70479e16390ab42f5c1e8cc68d").replace('path.join(inputs,"surface-zero/root.json.gz")','path.join(inputs,"surface-p/root.json.gz")').replaceAll("437","597").replaceAll("436","596");
await run(src);

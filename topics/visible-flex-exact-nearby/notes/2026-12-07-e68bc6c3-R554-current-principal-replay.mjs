import fs from 'node:fs';
import {priceCurrentPrincipalGraph} from './2026-12-07-e68bc6c3-R554-current-principal-graph.mjs';
const conformal=JSON.parse(fs.readFileSync(new URL('./2026-12-07-e68bc6c3-R551-current-conformal-prices-receipt.json',import.meta.url),'utf8'));
process.stdout.write(JSON.stringify(priceCurrentPrincipalGraph(conformal),null,2)+'\n');

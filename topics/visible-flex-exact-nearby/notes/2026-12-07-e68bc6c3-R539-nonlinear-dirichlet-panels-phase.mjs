import {pricePanels} from './2026-12-07-e68bc6c3-R539-nonlinear-dirichlet-panels.mjs';
const rows=[3,7].map(m=>pricePanels(m,{northSubdivision:32,uniformShell:true}));
console.log(JSON.stringify({original:19601,refinedNegative:4057*32,totalCells:19601+4057*31,rows},null,2));

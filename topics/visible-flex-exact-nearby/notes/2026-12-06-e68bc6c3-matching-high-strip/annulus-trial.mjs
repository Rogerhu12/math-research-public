import {original,run} from "./reference.mjs";
const code=original("../2026-12-06-e68bc6c3-matching-inner/trial.mjs","b142d4f6d3201818ae5344a1dccdba915b5e3b7d15be85eb4c2a3e64b1adaf71")
 .replace('["raw-m/inner.json.gz","inner.json.gz","raw-p/inner.json.gz"]','["surface-m/inner.json.gz","surface-zero/inner.json.gz","surface-p/inner.json.gz"]')
 .replace('[-.000625,0,.000625]','[-.0003125,-.00015625,0]')
 .replace('Y=trials[1]','Y=trials[2]').replace('Math.min(last,.607)','Math.min(last,1.488)');
await run(code);

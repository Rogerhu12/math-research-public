import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {selectPhysicalDirections} from './2026-12-06-e68bc6c3-R487-low-schur-select-directions.mjs';
const [path,sha,out]=process.argv.slice(2);
selectPhysicalDirections(readVerifiedPhysicalCache(path,sha),out,{collectMaterialLoad:true});

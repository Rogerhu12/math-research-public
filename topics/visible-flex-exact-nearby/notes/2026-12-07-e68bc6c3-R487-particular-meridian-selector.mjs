import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {selectPhysicalDirections} from './2026-12-06-e68bc6c3-R487-low-schur-select-directions.mjs';
import {mkdirSync} from 'node:fs';
const [path,digest,dir]=process.argv.slice(2);
mkdirSync(dir,{recursive:true});
selectPhysicalDirections(readVerifiedPhysicalCache(path,digest),dir,{collectMaterialLoad:true});
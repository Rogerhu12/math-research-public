import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {selectPhysicalDirections} from './2026-12-06-e68bc6c3-R487-low-schur-select-directions.mjs';
const [path,destination]=process.argv.slice(2);
const packet=readVerifiedPhysicalCache(path,'089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb');
selectPhysicalDirections(packet,destination,{angles:192,capModes:24,m:15,collectMaterialLoad:true});

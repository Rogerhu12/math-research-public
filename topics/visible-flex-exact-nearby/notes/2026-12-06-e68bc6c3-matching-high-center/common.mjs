import vm from "node:vm";
import {fixed,profileFour} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {read,requireSHA256} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
export {readTrial,input,mixed,width,slope} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
export const crossings=[73,268];
const src=read("./common.mjs");
requireSHA256(src,"282f1340bb42555cdd9797dffcc4273f6d8fa885e761d4b92dc308b6b37cb31d");
const a=src.indexOf("export function makeLibrary("),b=src.indexOf("export function localWeights(");
const body=src.slice(a,b).replace("export ","")
  .replace('interval("2.9944369909")','interval("3.513769631")')
  .replace('interval("2.9944369913")','interval("3.513769640")')
  .replace('profileFour(y,interval(0),interval(0))','profileFour(y,interval(1),interval(0))');
export const makeLibrary=Function("read","requireSHA256","fixed","profileFour","vm",body+";return makeLibrary;")(read,requireSHA256,fixed,profileFour,vm);


import {original,run,low} from "./reference.mjs";
const sub=(s)=>s.replaceAll("2.9944369910720","3.5137696354885").replaceAll("-.0073291402461","-.0081948516837").replaceAll(".0000394341575",".0000397489789").replaceAll("-.0000001378014","-.0000001853009").replaceAll('.00000013','.0000000015').replaceAll("profileFour(y,interval(0),S)","profileFour(y,interval(1),S)");
let src=original(low+"geometry.mjs","3a23d46842429856c02ba113fa39a3d63931ac09630786bae25955a8074eda4b");
src=src.replace('["face","0","0",".125",".00000013","10000"]','["face","1","-.03125",".03125",".0000000015","10000"]').replace('const knots=[-.125,0,.125]','const knots=[-.0625,-.03125,0]');
await run(sub(src));

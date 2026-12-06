import {amended} from "./donor.mjs";

await amended("side-scalar-sum.mjs","0c8d2d63d070e037668de178b48aa8dfe814ac9a650679f41d10a28f682e7a5a",[
 [
  "const [file,sgArg]=process.argv.slice(2),sig=Number(sgArg),rows=",
  "const [file,sgArg,cornerFile]=process.argv.slice(2),sig=Number(sgArg),corner=JSON.parse(fs.readFileSync(cornerFile)),rows="
 ],
 [
  "rows.length!==365",
  "rows.length!==corner.k2||rows[corner.k1][1]!==corner.y1||rows.at(-1)[2]!==corner.y2"
 ],
 [
  "if(i<242)",
  "if(i<corner.k1)"
 ],
 [
  "first:rows[242][1]",
  "first:rows[corner.k1][1]"
 ]
]);

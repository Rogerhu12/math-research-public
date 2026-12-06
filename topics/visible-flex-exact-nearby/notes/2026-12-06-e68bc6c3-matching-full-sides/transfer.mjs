import {amended} from "./donor.mjs";

await amended("side-ann-transfer.mjs","5b668daffc254cc732e67ec21f79822300980069034f18a924cc4e4c98ec8500",[
 [
  "const [path,sa,ea]=process.argv.slice(2),first=Number(sa),end=Number(ea);",
  "const [path,sa,ea,cf]=process.argv.slice(2),first=Number(sa),end=Number(ea),ring=JSON.parse(fs.readFileSync(cf));"
 ],
 [
  "\".0001\",\".0003\"]",
  "\".0001\",\".0003\",\".0004\",\".0006\",\".001\",\".002\",\".004\",\".008\",\".015\"]"
 ],
 [
  "j+=96",
  "j+=32"
 ],
 [
  "bounds.slice(j,j+96)",
  "bounds.slice(j,j+32)"
 ],
 [
  "v.z.y0<.081&&v.z.y1>.0395",
  "v.z.y0<ring.y2&&v.z.y1>ring.y1"
 ]
]);

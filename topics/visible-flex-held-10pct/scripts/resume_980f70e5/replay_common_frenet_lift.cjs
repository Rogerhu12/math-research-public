"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const {canonical}=require("./joint_cap_extended_dirichlet.cjs"),{Q}=require("./keep_macro_variable_anisotropy.cjs");
const {exactLift,combine}=require("./common_finite_collar_frenet.cjs");
const sha=p=>crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex"),read=p=>JSON.parse(fs.readFileSync(p)),sig=o=>crypto.createHash("sha256").update(JSON.stringify(o)+"\n").digest("hex");
function run(dir,out){const file=n=>path.join(dir,n),a=read(file("receipt.json")),raw=read(file("raw.json")),field=read(file("collar.json")),cells=read(file("cells.json"));
 if(sig(canonical(raw))!==a.canonical_curve||a.canonical_curve!=="988d24cabff99e833bb21c13587717870cfa550e5e0aa07bce9caf83c18ba278"||a.raw!==sha(file("raw.json"))||a.field!==sha(file("collar.json"))||a.cells!==sha(file("cells.json"))||a.gram!==cells.gram[a.worst]||cells.shape.length!==90)throw Error("Wrong completed collar or control");
 const measured=exactLift(raw,field),lifted=combine(measured,cells.shape,a.gram);
 if(new Q(...lifted.integer.spectral.split("/")).cmp(new Q(1,100000000000n))>=0)throw Error("Corrected collar did not pass");
 const doc={source:sha(require.resolve("./common_finite_collar_frenet.cjs")),replay:sha(__filename),base:sha(file("receipt.json")),canonical_curve:a.canonical_curve,field:a.field,terminal:measured,corrected:lifted,scope:"Original full analytic Frenet Cauchy two-jet at the outside; identical finite position and both radial jets at the inside."};fs.writeFileSync(out,JSON.stringify(doc)+"\n");console.log(JSON.stringify(lifted.display));}
if(require.main===module){if(process.argv.length!==4)throw Error("Expected R260 replay directory and output file");run(...process.argv.slice(2));}
module.exports={run};

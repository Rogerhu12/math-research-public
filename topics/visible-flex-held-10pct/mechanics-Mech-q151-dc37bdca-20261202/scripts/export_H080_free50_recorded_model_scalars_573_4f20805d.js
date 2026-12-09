/* Export recorded optimizer scalars; no shell calculation or new acceptance. */
"use strict";
const {readFileSync, writeFileSync, mkdirSync} = require("node:fs");
const {resolve, dirname, sep} = require("node:path");
const {createHash} = require("node:crypto");
function csvFrom(actual) {
  const header = ["i","selected_pairs","scale","radius_allowed_coordinate_norm","unscaled_norm","delta_norm_over_radius","accepted_alpha","ordinary_difference_Nmm","ordinary_difference_in_parent_ULPs","inverse_BFGS_model_prediction_Nmm","ordinary_difference_model_ratio","actual_next_radius","accepted_residual"];
  if (actual.model_count !== 19 || actual.models.length !== 19 || actual.accepted_steps !== 53) throw new Error("Different original observed field");
  return [header.join(","), ...actual.models.map(m => {
    const d = m.decisions[0];
    return [m.i,m.selected_pairs,m.scale,m.radius,m.unscaled_norm,m.delta_norm_over_radius,d?.alpha??"",d?.ordinary_difference_Nmm??"",d?.ordinary_difference_in_parent_ulps??"",d?.inverse_BFGS_model_prediction_Nmm??"",d?.ordinary_difference_model_ratio??"",m.actual_next_radius??"",d?.balance??""].join(",");
  })].join("\n") + "\n";
}

const base = resolve(__dirname, "..");
const args = process.argv.slice(2);
if (args.length !== 2) throw new Error("Usage: node script.js <actual JSON relative to engineering directory> <CSV relative to engineering directory>");
const input = resolve(base, args[0]), output = resolve(base, args[1]);
if (![input, output].every(p => p.startsWith(base + sep))) throw new Error("Paths must remain in the engineering directory");
const body = readFileSync(input);
if (createHash("sha256").update(body).digest("hex") !== "5fc21814f8f43d35adb01883a6b10a905ca0c40079dd9d4b7e8c6a3fbb9e5650") throw new Error("Different original model JSON");
const csv = csvFrom(JSON.parse(body.toString("utf8")));
mkdirSync(dirname(output), {recursive: true});
writeFileSync(output, csv, "utf8");
process.stdout.write(JSON.stringify({rows: 19, csv_sha256: createHash("sha256").update(csv).digest("hex"), new_integrations: 0}) + "\n");

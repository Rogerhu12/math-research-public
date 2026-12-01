#!/usr/bin/env node
// Reconstruct one ended launch receipt from the same child's original wait4 report.
// This reads UTF-8 JSON and hashes bytes. It never starts a child or a science job.
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";

const path = process.argv[2];
if (process.argv.length !== 3 || !path?.endsWith("-ownership.json")) {
  throw new Error("usage: node restore_ended_wait4_ownership.mjs <path>-ownership.json");
}
const item = JSON.parse(readFileSync(path, "utf8"));
const sourceName = item.ended_owner_source_file;
if (sourceName !== undefined && !/^[A-Za-z0-9_.-]+-resource\.json$/.test(sourceName)) throw new Error("invalid sibling resource name");
const source = readFileSync(sourceName === undefined ? path.replace(/-ownership\.json$/, "-resource.json") : path.replace(/[^/]+$/, sourceName));
const sha = bytes => createHash("sha256").update(bytes).digest("hex");
if (sha(source) !== item.$ended_owner_source_sha256) {
  throw new Error("independent final resource bytes differ");
}
const report = JSON.parse(source);
if (!report.wait4_observed || !Number.isInteger(report.exitcode) || !report.finished_utc) {
  throw new Error("missing actual wait4 terminal observation");
}
const omitted = item.original_omitted_keys ?? [];
if (!Array.isArray(omitted) || omitted.some(key => !["start_new_session","inherited_process_group"].includes(key))) throw new Error("invalid omitted original keys");
if (item.original_indent !== undefined && item.original_indent !== 2) throw new Error("invalid original indentation");
const order = [
  "scope", "created_utc", "task_prefix", "supervisor_pid", "supervisor_pid_namespace",
  "cwd", "command", "resource_wrapper_sha256", "resource_file", "heartbeat_file",
  "owned_child_pid", "status", "resource_limits_modified", "automatic_restarts",
  "owned_child_process_group", "start_new_session", "inherited_process_group", "spawned_utc",
].filter(key => !omitted.includes(key));
function originalMember(key) {
  if (Object.hasOwn(item.unique_start_fields, key)) return item.unique_start_fields[key];
  if (key === "resource_file") return report.task_prefix + "-resource.json";
  if (key === "heartbeat_file") return report.task_prefix + "-heartbeat.json";
  if (key === "spawned_utc") return report.started_utc;
  if (!Object.hasOwn(report, key)) throw new Error("source has no " + key);
  return report[key];
}
const old = Object.fromEntries(order.map(key => [key, originalMember(key)]));
const original = Buffer.from(JSON.stringify(old, null, item.original_indent ?? 0) + "\n");
if (sha(original) !== item.original_sha256) throw new Error("restored launch bytes differ");
if (item.whole_original) {
  const [bytes, git] = item.whole_original;
  const actualGit = createHash("sha1").update(Buffer.from("blob " + original.length + "\0")).update(original).digest("hex");
  if (bytes !== original.length || git !== actualGit) throw new Error("whole original identity differs");
}
process.stdout.write(original);

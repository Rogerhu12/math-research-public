"use strict";

const fs = require("node:fs/promises");
const path = require("node:path");

function numbers(row, keys) {
  return Object.fromEntries(keys.filter(key => Number.isFinite(row?.[key])).map(key => [key, row[key]]));
}

async function smallJson(file, limit) {
  let handle;
  try {
    handle = await fs.open(file, "r");
    const stat = await handle.stat();
    if (!stat.isFile() || stat.size === 0 || stat.size > limit) return null;
    const data = Buffer.alloc(stat.size);
    const {bytesRead} = await handle.read(data, 0, stat.size, 0);
    if (bytesRead !== stat.size) return null;
    return {row: JSON.parse(data.toString("utf8")), mtime: stat.mtime.toISOString()};
  } catch (error) {
    if (error.code === "ENOENT" || error instanceof SyntaxError) return null;
    throw error;
  } finally {
    if (handle) await handle.close();
  }
}

async function lastCompleteLine(file) {
  let handle;
  try {
    handle = await fs.open(file, "r");
    const stat = await handle.stat();
    if (!stat.isFile() || !stat.size) return null;
    const size = Math.min(stat.size, 16384);
    const start = stat.size - size;
    const buffer = Buffer.alloc(size);
    const {bytesRead} = await handle.read(buffer, 0, size, start);
    const lines = buffer.subarray(0, bytesRead).toString("utf8").split("\n");
    lines.pop(); // An unterminated line may still be in flight.
    if (start > 0) lines.shift();
    const line = lines.at(-1);
    return line ? {row: JSON.parse(line), mtime: stat.mtime.toISOString()} : null;
  } catch (error) {
    if (error.code === "ENOENT" || error instanceof SyntaxError) return null;
    throw error;
  } finally {
    if (handle) await handle.close();
  }
}

async function latestCompleteSolve(dir) {
  const aggregate = await lastCompleteLine(path.join(dir, "linear-solves.jsonl"));
  if (aggregate) return aggregate;
  let entries;
  try {
    entries = await fs.readdir(dir, {withFileTypes:true});
  } catch (error) {
    if (error.code === "ENOENT") return null;
    throw error;
  }
  const factors = entries.filter(e => e.isDirectory() && /^linear-\d+$/.test(e.name))
    .map(e => ({name:e.name, ordinal:Number(e.name.slice(7))})).sort((a,b) => b.ordinal-a.ordinal);
  for (const factor of factors) {
    const log = await lastCompleteLine(path.join(dir, factor.name, "linear-solves.jsonl"));
    if (Number.isInteger(log?.row?.solve_call)) {
      log.row.jacobian_ordinal=factor.ordinal;
      return log;
    }
  }
  return null;
}

async function snapshot(work, fields) {
  const rec = await smallJson(path.join(fields, "receipt.json"), 2 * 1024 * 1024);
  if (!rec || typeof rec.row.phase !== "string" || rec.row.phase.length > 200) return null;
  const phase = rec.row.phase;
  const report = {
    observed_utc: new Date().toISOString(),
    repository_head: process.env.GITHUB_SHA,
    workflow_run: process.env.GITHUB_RUN_ID,
    workflow_attempt: process.env.GITHUB_RUN_ATTEMPT,
    phase,
    receipt_modified_utc: rec.mtime
  };
  const stage = /^full original BVP (gauge-\d+-M\d+-G[0-9.]+)$/.exec(phase)?.[1];
  const current = rec.row.attempts?.at(-1);
  if (!stage || current?.stage !== stage) return report;
  Object.assign(report, {stage}, numbers(current, ["modes", "gauge"]));
  const dir = path.join(work, stage, "solve");
  const [event, solve, pointer] = await Promise.all([
    lastCompleteLine(path.join(dir, "linear-events.jsonl")),
    latestCompleteSolve(dir),
    smallJson(path.join(dir, "original-prefix/latest-unaccepted-nodal-checkpoint.json"), 131072)
  ]);
  if (event && ["assembling", "assembled", "factor_return"].includes(event.row.event)) {
    const row = event.row;
    report.last_linear_event = {event: row.event, source_modified_utc: event.mtime,
      ...numbers(row, ["elapsed", "number", "nodes", "matrix_infinity", "complete_pairs", "rss_kib"])};
    if (row.event === "assembled") {
      Object.assign(report.last_linear_event, numbers(row.statistics, ["post_original_zero_compaction_nnz"]),
        numbers(row.statistics?.dimensions, ["n", "nodes", "parameters"]));
    }
  }
  if (solve && Number.isInteger(solve.row.solve_call)) {
    report.last_returned_linear_solve = {source_modified_utc: solve.mtime,
      ...numbers(solve.row, ["jacobian_ordinal", "solve_call", "seconds", "collocation_inf", "weighted_bc_inf",
        "squared_direction_norm", "full_direction_inf", "componentwise_backward_error_running_max",
        "normwise_backward_error_running_max"])};
  }
  if (pointer?.row.kind === "unaccepted_complete_nodal_restart" &&
      pointer.row.accepted_bvp === false && pointer.row.before_full_J_assembly === true) {
    report.last_preassembly_nodal_checkpoint = {source_modified_utc: pointer.mtime,
      ...numbers(pointer.row, ["nodes", "state_components", "parameters", "checkpoint_ordinal"])};
  }
  return report;
}

function start(core, client, work, fields, family="mixed15") {
  if (!["mixed15","plain64"].includes(family)) throw Error("Unexpected progress family");
  if (!client) return () => {};
  const suffix = process.env.GITHUB_RUN_ID + "-" + process.env.GITHUB_RUN_ATTEMPT;
  const dir = path.join(process.env.RUNNER_TEMP, "held10-"+family+"-progress-" + suffix);
  let inFlight = false;
  let number = 0;
  async function publish() {
    if (inFlight) return;
    inFlight = true;
    try {
      const report = await snapshot(work, fields);
      if (!report) return;
      const json = JSON.stringify(report) + "\n";
      if (Buffer.byteLength(json) >= 10000) throw Error("Oversized scalar snapshot");
      await fs.mkdir(dir, {recursive:true});
      const file = path.join(dir, "progress.json");
      await fs.writeFile(file, json, "utf8");
      const ordinal = String(++number).padStart(3, "0");
      const uploaded = await client.uploadArtifact("held10-"+family+"-progress-" + ordinal + "-" + suffix,
        [file], dir, {retentionDays:3, compressionLevel:1});
      core.info(family+" original scalar progress artifact " + uploaded.id);
    } catch {
      core.warning(family+" progress snapshot could not be recorded. The original solve continues.");
    } finally {
      inFlight = false;
    }
  }
  const timer = setInterval(publish, 12 * 60 * 1000);
  timer.unref();
  return () => clearInterval(timer);
}

module.exports = {start, snapshot};

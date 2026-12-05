import { readFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { resolve } from 'node:path';

export function summarize(input) {
  const runs = input.runs.map(run => {
    const cases = run.jobs.map(job => {
      if (job.number !== input.step.number || job.step_name !== input.step.name ||
          job.status !== 'completed' || job.conclusion !== 'success') {
        throw new Error('Expected successful restore step for job ' + job.id);
      }
      const seconds = (Date.parse(job.completed_at) - Date.parse(job.started_at)) / 1000;
      if (!Number.isInteger(seconds) || seconds < 0) throw new Error('Invalid step timestamps for ' + job.id);
      return { job_id: job.id, case: job.name, started_utc: job.started_at, completed_utc: job.completed_at, seconds };
    });
    const durations = cases.map(row => row.seconds).sort((a, b) => a - b);
    if (!durations.length || new Set(cases.map(row => row.job_id)).size !== cases.length) {
      throw new Error('Missing or duplicate job IDs in run ' + run.run_id);
    }
    const middle = Math.floor(durations.length / 2);
    const median = durations.length % 2 ? durations[middle] : (durations[middle - 1] + durations[middle]) / 2;
    return {
      run_number: run.run_number, run_id: run.run_id, run_attempt: run.attempt, head_sha: run.head_sha,
      source: run.source_jobs, cases, duration_seconds: { min: durations[0], median, max: durations.at(-1) }
    };
  });
  return {
    schema: 'q151.actions.restore_step.elapsed_seconds.v1', repository: input.repository, step: input.step, runs,
    scope: 'Elapsed wall time between Actions step timestamps. Run 200 includes its three numerical or readback jobs. Run 202 includes the four jobs in its first parallel group. The step executes both restoration scripts. The runner and Git cache can differ between jobs.'
  };
}

async function checkLive(input) {
  const read = async url => {
    const response = await fetch(url, { headers: { Accept: 'application/vnd.github+json' } });
    if (!response.ok) throw new Error('GitHub API returned ' + response.status + ' for ' + url);
    return response.json();
  };
  for (const run of input.runs) {
    const [header, jobs] = await Promise.all([read(run.source_run), read(run.source_jobs)]);
    if (header.head_sha !== run.head_sha || header.run_number !== run.run_number) {
      throw new Error('Run identity mismatch for ' + run.run_id);
    }
    for (const wanted of run.jobs) {
      const job = jobs.jobs.find(row => row.id === wanted.id);
      const step = job?.steps.find(row => row.number === wanted.number);
      if (job?.name !== wanted.name || step?.name !== wanted.step_name ||
          step?.status !== wanted.status || step?.conclusion !== wanted.conclusion ||
          step?.started_at !== wanted.started_at || step?.completed_at !== wanted.completed_at) {
        throw new Error('Original restore timing mismatch for job ' + wanted.id);
      }
    }
  }
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const args = process.argv.slice(2);
  if (args.length && !(args.length === 1 && args[0] === '--verify-api')) {
    throw new Error('Expected no arguments or --verify-api');
  }
  const plan = new URL('../parameters/restore_step_wall_times_runs_200_202_4f20805d.json', import.meta.url);
  const input = JSON.parse(await readFile(plan, 'utf8'));
  if (args.length) await checkLive(input);
  process.stdout.write(JSON.stringify(summarize(input), null, 2) + '\n');
}

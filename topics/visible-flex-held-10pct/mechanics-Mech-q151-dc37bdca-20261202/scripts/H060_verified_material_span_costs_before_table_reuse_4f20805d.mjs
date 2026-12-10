import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
function accounting(t,summary,fresh){
 const check=a=>{if(!a)throw Error("Inconsistent measured material timing")};
 const sum=xs=>xs.reduce((n,x)=>n+x,0), mean=x=>sum(x)/x.length;
 const q=t.commits, p=summary.paired_material_timing;
 check(p.all_original_commits_observed && p.observed_commits===128 && t.producer.run_id===48492795085 &&
       t.last_group_exit.group_elapsed_seconds===p.last_group_exit.group_elapsed_seconds &&
       q.length===128&&fresh.measured_range[0]===151&&fresh.measured_range[1]===159);
 const dt=q.map((r,i)=>{
   check(r.done===i+24&&r.new_tile_ordinal===i+1&&r.group_rep_hits===9597*(i+1)&&r.group_rep_misses===3*(i+1));
   const elapsed=r.since_group_entry-(i?q[i-1].since_group_entry:0);
   check(elapsed>0&&(!i||Math.abs(elapsed-r.since_previous_commit)<1e-8));return elapsed});
 function stats(x){const s=x.slice().sort((a,b)=>a-b),avg=mean(x);
 return {count:x.length,min:s[0],mean:avg,median:(s[(s.length-1)>>1]+s[s.length>>1])/2,max:s.at(-1),
         SSE:sum(x.map(x=>(x-avg)**2))}}
 const by16=Array.from({length:8},(_,i)=>mean(dt.slice(16*i,16*i+16)));
 const score=(i)=>{let a=stats(dt.slice(0,i)),b=stats(dt.slice(i));
 return {first_new_index:23+i,before:a,after:b,sse:a.SSE+b.SSE}};
 const best=Array.from({length:q.length-1},(_,i)=>score(i+1)).sort((a,b)=>a.sse-b.sse)[0];
 const packed=sum(q.map(x=>x.original_packed_seconds)),after=sum(q.map(x=>x.after_packed_through_original_stage_save_seconds));
 const recent=fresh.true_timing.map((a,i,r)=>{
   check(a.index===151+i);return a.elapsed_from_first_block_start-(i?r[i-1].elapsed_from_first_block_start:0)});
 const duration=t.last_group_exit.group_elapsed_seconds;
 return {old_ordinal_range:[23,151],group_seconds:duration,packed_seconds:packed,
          to_save_after_packing_seconds:after,write_share:(packed+after)/duration,rep_per_tile:[9597,3],
          actual_means_per_16:by16,least_squares_single_split:best,
          later_eight_different_run:stats(recent),
          caution:"Different runs / locations. Not a speed-up estimate. No shell integration."};
}
const files=[
  [
    "results/runs/48506522938/extension-1-read-H060-F51-615-committed-paired-work-and-spline-observations/output/H060_F51_original_paired_material_timing.json",
    54787,
    "10700240dcc2f44ad399ad0b6ac8f2816dc5844b3b29d9ad86bce3297191ba4e"
  ],
  [
    "results/runs/48506522938/extension-1-read-H060-F51-615-committed-paired-work-and-spline-observations/output/actual_H060_mobile_F51_accepted_fields_and_compensated_material_work.json",
    35157,
    "5162be1947c4e136f9b5fc3b5f352d9431eaa285a8d0e96da162b0e28c52e2cf"
  ],
  [
    "results/runs/48517873136/extension-1-read-H060-original-paired-measurements-after-628/output/actual_H060_original_paired_tile_contributions_and_pending_work.json",
    8571,
    "7e4b3984368245ca956c21904792a41117786ab206b9f73a20078ee84765d138"
  ]
];
const data=files.map(([key,n,s])=>{
    const v=readFileSync(key);
    if(v.length!==n || createHash("sha256").update(v).digest("hex")!==s)throw Error(key);
    return JSON.parse(v);
});
console.log(JSON.stringify({files,...accounting(...data)},null,2));

'use strict';
// Similarity for free, geometrically scaled Koiter shells only.
const fs=require('node:fs');
function scaleTable(report) {
  const c=Number(report.match(/D150\/H150 的长度比 \$c=([.0-9]+)/)[1]);
  const body=report.split('### 11.3 ')[1].split('### 11.4 ')[0];
  const released=Number(body.match(/60°放弦后为([.0-9]+) mm/)[1]);
  const lines=[...body.matchAll(/^\| (30|45|60|90)°[^|]*\| ([.\d]+)→([.\d]+) \| ([.\d]+)% \| ([.\d]+)→([.\d]+) \| ([.\d]+)% \|/gm)];
  if(lines.length!==4 || !(c>0&&c<1&&released>0))throw new Error('No registered fold table');
  return lines.map(m=>{
    const [alpha,lo,hi,dp,cl,ch,dc]=m.slice(1).map(Number);
    const h=alpha===60?released:hi;
    return {alpha_deg:alpha,scale:c,H150_hc_mm:h,D150_hc_mm:c*h,
      D150_0p6_over_critical:0.6/(c*h),H150_sample_h_over_critical:[.1,.2,.4,.6,.8].map(t=>t/h),
      adjacent_fixed_family_mm:[c*lo,c*hi],reported_hc_difference_percent:dp,
      corresponding_amplitude_mm:[c*cl,c*ch],reported_amplitude_difference_percent:dc,
      released_60:alpha===60,independent_D150_fold_solve:false};
  });
}
process.stdout.write(JSON.stringify(scaleTable(fs.readFileSync('REPORT.md','utf8')),null,2)+'\n');

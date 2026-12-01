// Exact receiving arithmetic for R315; all inputs are proved outward rational bounds.
function receive() {
  const hn=147588n, hd=125000n, cn=267n, cd=200n, cutoff=388n;
  const en=hn*cn, ed=hd*cd*cutoff;
  const forwardN=cn, forwardD=cd*cutoff;
  const epsN=4062474n, epsD=1000000000n;
  const forwardCeilN=3440722n, forwardCeilD=1000000000n;
  if (!(en*epsD < epsN*ed)) throw new Error("inverse crossing ceiling");
  if (!(forwardN*forwardCeilD < forwardCeilN*forwardD)) throw new Error("forward tail ceiling");
  const floorN=995937526n, floorD=1000000000n;
  if (!((ed-en)*floorD > floorN*ed)) throw new Error("high compression floor");
  return {
    cutoff_index:96,
    next_wave_number:cutoff.toString(),
    h:[hn.toString(),hd.toString()],
    w_norm:[cn.toString(),cd.toString()],
    inverse_tail_change:[en.toString(),ed.toString()],
    inverse_tail_ceiling:"0.004062474",
    inverse_tail_ceiling_cross_gap:(epsN*ed-en*epsD).toString(),
    forward_tail_ceiling:"0.003440722",
    forward_tail_ceiling_cross_gap:(forwardCeilN*forwardD-forwardN*forwardCeilD).toString(),
    high_compression_lower:"0.995937526",
    high_compression_lower_cross_gap:((ed-en)*floorD-floorN*ed).toString()
  };
}
console.log(JSON.stringify(receive()));

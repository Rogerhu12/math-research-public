# 新增结论

- [R1：完整 long-window corrected zeta finite part](results/R1-exact-long-window-zeta-finite-part.md)，commit a0a028b5264d7b676555399184348665b690f59f，blob 5b9bd69a8f044e3245243e3a8b0f0e4ce4ee6603。固定原两 CM 行、全 L≤p−2，h_(n0+mp) 的 mod p² 精确块因子为 1+mp(q_p(D)−4)，校正ζ有限部仅含显式 divided Frobenius/普适项；同一 E1 尺度保完整原权，直接 residue 无需 reversion，低三位完整 log carry。已证明局部中间结果；不是原跨 p 非零。
- [精确复算脚本](results/check-R1-zeta-finite-part.py)，commit 12c033ae68dd72eabc1a644ce4e0d99d50ca0e8d。Python 3，直接运行；D=1,137²,219²，p=7,11,19,23,31,43,47,59,67，全 L=p−2 窗口；本地输出 exact arithmetic assertions: 30303。仅验证普适ζ公式，不是Sha计算。

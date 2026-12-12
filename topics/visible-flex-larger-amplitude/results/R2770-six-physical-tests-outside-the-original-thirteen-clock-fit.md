# R2770. Six physical tests outside the original thirteen-clock fit

Compare two actual reference surfaces on six additional R2606 clocks. The first uses R2698 row 1 of R2646. The second uses R2722 row 13, the 21-clock penalized minimax fit with $\mu=10^{-6}$. In either column each positive position is solved against **that same column's** initial metric. Each solve starts at the R2606 higher physical position and adds an independent $(1229,768,92)$ field by the eight nonlinear steps of R2634, on seven probes per span. The following are measured relative spectral peaks in ppb on nine probes, with shifts .317 and .863 respectively. Entries are rounded up.

Part|Clock|13-clock reference|21-clock reference
---:|---:|---:|---:
0|31/48|.165909 / .166398|.028974 / .029082
1|1/3|.046153 / .046310|.025432 / .025304
2|29/48|.005239 / .005080|.005036 / .004938
3|1/16|.038842 / .038617|.031478 / .031528
4|1/48|.028891 / .028930|.037113 / .037087
5|17/48|.025040 / .024990|.020725 / .020651

The first four rows are included in the second fit, while both of the last two are external to both fits. The new worst sampled clock is $1/48$ instead of $31/48$. At the latter the Frobenius RMS on the .317 mesh falls from $.0785393$ to $.0150807$ ppb to the shown precision, still above $\sqrt2(.01)$ ppb. For a symmetric two-by-two matrix the Frobenius norm is at most $\sqrt2$ times its spectral norm. Thus on these grids even the RMS already detects the failure at $31/48$, without locating the peak. Only $29/48$ passes on both probes for either input. These comparisons cover six clocks and two finite meshes. They do not enclose the intervening physical positions.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/8d76ab47b9f12a07941c1d1b69ccaabed9fc94df/.github/workflows/larger-6b811939-hold-out-six-independent-higher-clocks-from-the-common-initial-solve.yml) · [Public run 48967810641](https://github.com/Rogerhu12/math-research-public/actions/runs/48967810641) for the first surface and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/1e435a6df6bed50e737b24f1f445677d21a4e7c3/.github/workflows/larger-6b811939-six-actual-spheres-after-a-single-reference-fit-to-twenty-one-higher-clocks.yml) · [Public run 48968045260](https://github.com/Rogerhu12/math-research-public/actions/runs/48968045260) for the second. Each program checks the common initial vector archive and exact higher-position archives against the embedded hashes. SHA-256 of coupled-state.npz in the same part and column order is

```
0 7cfa8af22df850660b5f2bf671aba1fb79d725b9be69ccfb5ba738580d4d8a05 0ddf3f8250fe570643cf456c664d23963bb7a8024b8207d7379e6f55be938cd1
1 3020b008d7aec4798c83f65a40e216302432b16b22f9cfa8016ca0accef40a8d 49a967dd10d054d3e22a5f45accc0479d31bc9294bf839a2e755900f11925664
2 c2f16e07950a925cc88b9f80f249ee08eb51137940e859ff8d83233cc3ebcb0b 9fc7bc5b0eed12efa41c5a3ca8e8dc324b9f82bcf1493d82a93618ea31a20c7d
3 5499c8ac89718f39f3e2e0cd1e8784a4220b78111405c87307044d38caf29608 474010e8d27743a16044f5ecbb13e394f0e4c248635b4fee2b36f64af12ec723
4 ce4125af3da2821e0f1ea6e084757013f2636968f836cef604fe9032e840f6fc 6f9957435c37968ece3449a8881bd919f6da0d5243c1debf1c365d3ebc62b068
5 eb2daab6d13045175beec621c146c67cb6f6f05c8d202f22fe684873d2a681ca c68eab34cba3c28ea5720a435fdfec5398469599597f3ff2fb07196fb35214f3
```

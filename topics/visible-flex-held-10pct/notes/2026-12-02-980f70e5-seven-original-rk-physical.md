# Seven genuine original RK grids and the actual adjacent physical differences

The original fixed field `f51939c9c9f83bab8a58f7c5a8d73b9f006daf5ffb86827d19f1b0105cb42975`, fixed metric `7dbece97bee21ef7c3c7ea5c340752e391896712bd0edc115d6dd1c910ca077c`, physical cut and all other design parameters are unchanged. The RK16,32,64,128,256,512,1024 calculations use genuinely refined integration points inside each of the same 1152 original stages. The new two levels pay their own original nonlinear equations, complete F/J and tangent systems; interpolation of an old root is only an initialization.

## Actual complete physical-matrix differences

The first four comparisons are those already recorded in [the five-grid result](2026-12-02-980f70e5-five-original-rk-physical.md). The last two extend that same sequence.

| Adjacent original RK grids | Maximum normalized slope-response difference |
|---|---:|
| 16 → 32 | 2.338295956673537e−3 |
| 32 → 64 | 1.466749122425348e−4 |
| 64 → 128 | 9.174988010961504e−6 |
| 128 → 256 | 5.733030894883307e−7 |
| 256 → 512 | 3.631643633039694e−8 |
| 512 → 1024 | 2.1234386171631315e−9 |

The last reduction factor is 17.102654174630636. For the actual 512→1024 pair the nonconstant second-response difference is 8.96581026864573e−12, the mean second-response difference is 2.2595612021844992e−17 and the identity block difference is exactly zero. The maximum over all native-row entries is 7.198097007332649e−9. The last normalized slope maximum is the physical frequency64 output for frequency64 input.

The reference comparison embedded in a cloud receipt may refer to a different older baseline. In particular, its `prior_minus_new` value is not substituted for the adjacent 512→1024 difference above. The new verifier explicitly opens the actual matrices from the two named grids and asserts that the new step count is twice the old one.

## Original source and physical reconstruction

RK512 comes from run46858565945, original job143381453494. Its completed physical artifact is 15622250119, a 20,560,647-byte ZIP with 46 members and SHA256 `0e214d98f29707e4a94f20ecf189a4cdcef42b6f5f2d83e37d48fc3a6bd76d49`. Its complete receipt is `ffb2217e3c8cff54109db3f9e2505aacedbb50d6352a05dae1aa90b8cd126dad`; its actual 98×32 physical matrix is `2efd15384d77a3e5e5a2db1ac8e993ee42f0db6d250d49a6335c7e8eeeed9fb7`. The original shooting, cut and far maxima are respectively7.941631636958906e−11,0,4.1998150856845236e−15. Its binary128 scaled tangent-row residual is 1.89654930560263834336008538255933799e−23.

RK1024 comes from run46882221033, physical job143574473845, source 0ef1aced68df2ff2ab110613dd16c35393c591e0. Its artifact 15632830389 is a 576,499,548-byte ZIP with 66 members and SHA256 `a3362c41806d59b142d2ba9c62679615f5c5c4c787658ea3af7bd7aab43b1737`. Its complete receipt is `d799a7c983782b798eb4c0c92430b10a0fff7e38aa731248437b6c7e38e64111`, chart receipt `dc3e38caee9768f0980fb65f73b9c0ef7e3e1dc6b9ca0d87122da5552370f73b`, and actual physical matrix `8a0034ab897f3b0e8347d5c4c66450ff86ada98a64b60467d9252c7fd1eea0bf`. Its original shooting, cut and far maxima are 7.941631636958906e−11,0,3.3130699302539545e−45. Its binary128 scaled tangent-row residual is 1.48657089221762315247157261561621538e−23.

The cloud tangent computations use 113 mantissa bits. The local independent physical reconstruction uses Linux x86 extended precision with 63 explicitly stored fraction bits, not binary128. It reads the actual decimal graph and original material definitions, recomputes the entire physical matrix by `native_graph_physical.analytic`, and obtains identical numerical arrays and identical original diagnostics on both grids. Canonical byte comparison omits only the six ABI padding bytes of each 16-byte extended-precision object; all ten value bytes are retained. The original diagnostic `direct_slope_chain_verification: 1.0` remains present and is not relabeled as a residual that passed another threshold.

For the new 1024 grid the verifier checks the complete named physical/chart/material/graph/tangent/jet/trajectory/cut hash bindings and the original input/output/root chain in the source receipt. The prior 512 nonlinear solve and full return were already checked and are reused; its actual physical formula is nevertheless reconstructed again for this pair. The original material definition for 1024 is `b69485ab18755f36672446dab08181a0cbcfebf9ca89ddd563eed253328e628e`; its graph decimal file is `a85549996d05985d8c900e116c62888cb7d65175335e9a329e95de9049b4fc09`.

## Reproduction and scope

After restoring the original physical artifacts into their `steps-512` and `steps-1024` directories, run from the topic directory:

```sh
PYTHONPATH=scripts/resume_a1252693/tail:scripts/resume_a1252693/geometry \
  python scripts/resume_980f70e5/verify_radial_physical_return.py \
  --old /path/to/steps-512 --new /path/to/steps-1024 \
  --out /path/to/rk512-1024-verified.json
```

The generated output SHA256 is `8362399aabc7ab998c6e834e1d2d8d7015ba2860dede41ed6622e3fc78ba68b1`. The source SHA256 is `e16c4ddb88d7bdf40b353757cedfe51fdb3a7ba13b7fc6f3aa27c4b857a9e133`. Arrays and generated verification receipts remain in Actions, not in the repository.

These are actual seven-grid physical comparisons on one original input. They do not by themselves certify an infinite-grid remainder or supply the distinct keep family's full spatial convergence. RK2048 run46905368935 has paid its original root. Four original 144-stage groups have completed, three are still active, and the missing group is being genuinely evaluated in recovery run46932603740. The recovery then joins the seven original successful groups with the single new group before the original full physical calculation; no completed nonlinear root is repeated.

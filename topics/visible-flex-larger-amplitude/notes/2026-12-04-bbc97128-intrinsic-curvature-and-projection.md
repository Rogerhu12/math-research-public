# An intrinsic curvature check on the closed 0.64 comparison

The fixed Cartesian comparison with material waist gap 0.64 has an angularly varying intrinsic curvature invariant on a regular curvature level. The variation persists when the second derivatives are computed directly from the actual position derivatives. It gives numerical evidence that restoring exact rotational symmetry requires changing the shape. It does not bound a uniform relative Gram error from below, since that error uses the metric itself and the test differentiates it.

Write K for Gaussian curvature, g for the induced metric of the unmarked carrier, and q for its original material angle. If an effective circle action on a connected sphere preserves g, then it preserves K, |∇K|² and ΔK. A fixed point of this action is a critical point of K. On a connected regular level circle, the action therefore traverses the whole circle and both derivative invariants must be constant. The test works inside the open shoulder, away from the external marker disks.

The two s walls of the band [1.18,1.34] bracket K=1 at every tested angle. At 241 radial points and 256 equispaced angles, K was at least 1.476064 on the first wall and at most 0.442461 on the last. The maximum sampled K_s in the band was −0.892407. At each q the zero of K−1 was found by a radial cubic spline. The resulting full-period branch had s between 1.25258748 and 1.26994159. Its half-turn return error was below 3.1×10⁻¹¹ in s.

| Radial × angular sampling | Range of squared gradient norm | Range of ΔK |
|---|---:|---:|
| 121 × 128 | 49.0069 to 159.4807 | −38.8241 to 23.9692 |
| 241 × 256 | 48.2851 to 159.4807 | −38.8141 to 23.9700 |

For each sampling, the computation obtains X_s, X_q and X_qq from the frozen Cartesian field. It obtains X_ss by differentiating X_s in s and X_sq by Fourier differentiation of X_s around the full circle. It forms K by the Gauss equation, differentiates in the induced metric and evaluates both invariants around the level. On the finer grid the recomputed K differed from the separate stored meridian-frame derivative calculation by at most 1.35×10⁻⁸ away from the first and last two grid rows. These are sampled physical values, not interval enclosures. They apply only to the frozen comparison. They provide no obstruction to a different normal graph, a new cap, or the larger-amplitude problem.

Reproduction uses artifact 15697753376 and the published 0.64 comparison coefficients. The wider derivative grid is [1.17,1.35]; the bracketed level lies in [1.18,1.34]. From the repository root, run:

```sh
PYTHONDONTWRITEBYTECODE=1 python topics/visible-flex-larger-amplitude/computations/bbc97128_intrinsic_curvature.py "$TRIAL" --radial 121 --angles 128
PYTHONDONTWRITEBYTECODE=1 python topics/visible-flex-larger-amplitude/computations/bbc97128_intrinsic_curvature.py "$TRIAL" --radial 241 --angles 256
```

The original input identities are in [the fixed comparison](2026-12-04-bbc97128-constructive-path.md).

## Discrete local/global projection

The separate program `computations/bbc97128_alternating_metric.py` alternates nearest orthonormal tangent frames with a complete position solve, Fourier mode by Fourier mode. It keeps the first and last two radial rows and penalizes the change of both second differences with weight 1e-5. The target radial and angular lengths remain free angular means during this design experiment. Its finite mesh metric is not a continuous C² certificate; its changing target is not refinement of a fixed g.

From the same 0.64 comparison on 65 radial rows and 128 angles, 160 steps reduced the discrete RMS relative Gram measure from .0029662878310 to .0023277201396, but the maximum increased from .0134032547524 to .0142263185263. The largest position change was .0027433039781. Reducing the least-squares norm did not solve the specified uniform metric requirement. No further iterations were assigned to this input and regularizer.

```sh
PYTHONDONTWRITEBYTECODE=1 python topics/visible-flex-larger-amplitude/computations/bbc97128_alternating_metric.py "$TRIAL" --radial 65 --angles 128 --steps 160 --bending .00001 --output /tmp/metric-projection.npz
```

The local stdout is 3089B with SHA256 `cabe592d80255f765a473cfe6aaa2ff4fe761abc82fdd8f091878eba896a7a0e`. The public fixed-input workflow runs both diagnostics; its actual receipt will be recorded when returned. These failures do not exclude a different normal graph, another cap, or the topic's amplitude goal.


## 实际公开运行回执（2026-12-04）

[Actions 47178122435](https://github.com/Rogerhu12/math-research-public/actions/runs/47178122435)，源提交 `ed05101f146f777e73571e1608d656f24923db55`，attempt1、job144509537101，运行完成；程序成功不表示科学标准通过。工件15762370805实际取回2370325字节，ZIP SHA-256 `7ea9e951f8caaa34d7194c2ff16f756c7bbfc94f279de88a708a28921af7ebea`。Python3.12.16、NumPy2.5.5、SciPy1.18.1。

两曲率输出121×128与241×256分别705/706字节，SHA为 `2556da73f3c60214741a241d1c8a75bb4a365fcff41233c98a9ea6f6e337e772`、`71c9bf006a91fac31ad22f7fdfa599510076bc9b9e9a43d134f5d63ce8082db3`。细网|∇K|²=48.285079385098285..159.48071063168496、ΔK=−38.814083293299255..23.969954483927328，结论不变。160步离散修正实际最大Gram0.014226318526474102、RMS0.002327720139564697、最大位置改变量0.0027433039779299066；stdout3096字节SHA `ace8f8f5a49b69942bd0f39b0714d3ebde430c4dcf69f3ed28547757887506d5`，派生npz204442字节SHA `941198cb074598f23dd27346249cbbee4bf1d159d18cfbea8c10112ee05d0206`。五份旧比较网格与首次运行逐字节相同。可重算输出留在Actions，不加入git。

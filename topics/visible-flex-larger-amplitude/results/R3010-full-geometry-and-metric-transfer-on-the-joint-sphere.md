# R3010. A complete thick motion on the joint R2958 input

The initial position $X$ of R2958 and **both** fourth levels at $1/3,31/48$ of R2974 belong to one closed motion continuous in spatial $C^2$. With $g_X=X^*e$ the whole-sphere all-time relative spectral error is below $.417$ ppm, and at those two positive times below $.01$ ppb. Reach is everywhere $>.3307>.1D_X$. The R2958 displacement bounds persist. This does not prove convergence to tolerance between the poses.

Start with $Y=Y_R$ of R3006, $g=Y(0)^*e$. Use the R2958 and R2974 additions $D_i$ at the three indicated times $t_i$, including zero. Multiply each triangular weight by the R2830 jet cutoff for $Y$ at that time. The geometry estimates for positions and first derivatives in R2958 and R2974 still give embeddings, the diameter and endpoint claims, and the reduction to curvature.

**Relative derivative bounds.** For each change on its actual common partition apply R2958's signed Gram test to $g-m\,dD_i^T dD_i$. Expand the signed difference of the spline fields before convolution, including the rational cardinals of piece 13 at $31/48$. On the initial row test also $g\pm m(g_X-g)$. The following are lower bounds on the successful multipliers across all cells. In particular $|g_X/g-1|\le4\cdot10^{-7}$ directionwise.

Time|Shoulder cells|Disk cells|Shoulder $m$|Disk $m$|Initial plus, minus on both
---|---:|---:|---:|---:|---:
0|892|592|$15\cdot10^{10}$|$15\cdot10^{10}$|2500000, 3000000
$31/48$|1234|812|5000000|$10^{10}$|
$1/3$|848|560|$10^9$|$15\cdot10^{10}$|

At the center time, $Y(t_i)+D_i$ has error below $.011$ ppb in units of $g$ against $g_X$. On the positive support, the tangent of $Y$ changes by less than $5\cdot10^{-11}$ on a $g$-unit direction by R2159 and R2506. Hence $Y(t)+D_i$ costs below $.12$ ppb. For fraction $s$ the R2742 identity bounds the cost in these units by
$$
 (1-s)416.2+.12s+200s(1-s)\le416.2
$$
using R2874. Division by $1-4\cdot10^{-7}$ proves the claim.

**Curvature without paying the worst coordinate condition number twice.** The R2710 tests at $k=3.02378$ on the changed positions, with $892+602$ cells at zero and $1234+815$ at each positive time, give the following bounds. Work in the unscaled regular frames. The table gives a strict lower bound $m_1$ for each signed margin there, upper bounds $p,q$ on the derivative and Hessian of $D_i$ in those frames, and an upper bound $r$ on $\|dD_i\|$ in the metric of **any** segment member.

Time|$m_1$|$p$|$q$|$r$
---|---:|---:|---:|---:
0|.000032|.0000011|.0056|.0000026
$31/48$|.00044|.00104|.039|.00045
$1/3$|.00091|.000093|.008|.000032

Indeed the disk margins before undoing the scaling exceed $.00272,.398,.478$, so division by $(17/16)^2$ suffices. Take $p$ by quadrature and $q$ by addition of the last two power bounds of the R2958 and R2974 jet reports. For $r$ use the first table and the segment Gram lower bound $.999999g$ by the same mixing identity. The changed positions have tangent and Hessian below 25 and 150 before undoing disk scaling. Thus along each segment the bounds 30 and 180 suffice.

At the center time follow the unit normal $n$ of the straight segment of tangent maps $A_s$. Differentiating $A_s^Tn=0$ on a domain vector of unit length for $A_s$ gives $|n'|\le r$. Differentiating twice gives tangential component of $n''$ at most $2r^2$ and normal component at most $r^2$. Hence for either signed curvature form on a unit **coordinate** direction, half its absolute second derivative is bounded by
$$
 k p^2+r q+270r^2<m_1.
$$
By R3006 the old endpoint has nonnegative margin. Linear interpolation minus $s(1-s)m_1$ therefore gives nonnegative margin everywhere. The segment singular value exceeds $.20$ by the changed endpoint lower bounds $.208,.816$ before disk conversion and the listed $p$. The jet cutoff perturbation costs less than $3\cdot10^{-8}$ as in R2830, absorbed by raising $k$ by $.00010$. This gives the required tube.

[Run 49009654093](https://github.com/Rogerhu12/math-research-public/commit/f6745571b494db411501ce2c9f39b7f06e33f087) and [run 49008896668](https://github.com/Rogerhu12/math-research-public/commit/f11971698ae49476e14f28edf8a0988d75cf89a3), parts 0–5 each. Report SHA-256 in order

```
1f1f4da4d58cbc1db4c7880ced1c879c3d0d18034d78917bc6a091e50740687f
b1ae0cb53cae7f87f10dfcb2957625f5e5fcb6d4e37ba6b5bb886bde230273ff
009f2a62b95e0c36aadc7d55da3c81f0aa81948e73ed967e2c193ea49f53a662
aeac52a5f700066e8403f37ab4447adbb818851f1a243d6633185e49c74e1e94
b837f0c2a9f9b9f959ab0607184aa2a35a1443340071e509d624838a60d45f6e
6bc3e6eddfa8e6164ce7217c9e08510960e1a16c16c975d06040b5292c704092
bcd34854f22b25e74376e6b5beb9a377f5fd3fb39dd2db25e6496f1b2d8b78bf
1d973a97ccaa718018789278288940c149ab729e9ae265781e6ccac4034d158b
7d0d359bc05eefe1ea60374516192338fcf65ae0d74ad1722e42ca4970e4537a
b3b17f215d68e7735782fa92c1ddb9a9c4a6d7f544c4a472b318ec27388cb190
a9f34048f04986182b2e845948a9923fe8156ba134d2c6a64410d1a62f4054ff
a8395198f9f4c376924ca5b965d646f96146ed8c581a9d2e093e6cfc9bd8c91d
```

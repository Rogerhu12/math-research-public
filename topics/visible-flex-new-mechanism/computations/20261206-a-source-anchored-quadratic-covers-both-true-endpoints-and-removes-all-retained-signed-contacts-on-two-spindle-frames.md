# A quadratic correction across an entire contact chord

At each of two middle times, all previously positive signed rolling-ball intrusions have been removed on the six registered clouds and their two unions. Across both ball signs the final maxima are $-5.88594\times10^{-6}$ at frame 2 and $-6.99157\times10^{-6}$ at frame 3. A fresh two-point search after the last change gives radius quotients 0.3564577609 and 0.3565134716, respectively, above the test radius 0.356055. The point search omits chords shorter than 0.055. The largest measured absolute principal curvatures are still 2.8585463 and 2.8344547, so global thickness remains open.

## Finite change at both points

Let $P,Q$ be source and target in the same half of the sphere, $D=Q-P$, $N$ the source unit normal, and $D_T=D-(N\cdot D)N$. Write $L=|D_T|$, $v=D_T/L$, and $C=(P+Q)/2$. Take a smooth cutoff $\chi$ equal to one on the ball of radius $5R/8$ about $C$ and zero outside the radius $R$. The actual implementation uses a quintic smoothstep in squared radius, and checks that both points are strictly inside the flat part. The ambient map is

$$
Y(X)=X+\tfrac12 a\,N\,\chi(X)\,[v\cdot(X-P)]^2 .
$$

It fixes $P$ and its complete first derivative at $P$. The source unit normal therefore stays fixed. It moves $Q$ by $aL^2N/2$. For $0<L<r$ and source ball sign $s\in\{-1,1\}$, the coefficient

$$
a=\frac{2}{L^2}\left(s\,\frac{L^2}{r+\sqrt{r^2-L^2}}-N\cdot D\right)
$$

puts the target exactly on the sphere on the branch facing the source point. The expression uses the rationalized difference $r-\sqrt{r^2-L^2}$. This exact single-column coefficient supplies the scale and sign of the physical change. In the actual solves, 25 such fields were jointly varied across the clouds and the complete nonlinear shape was remeasured. Overlapping fields can change a source normal in the joint map.

For a stored field direction $e$, tangent $v$ and coefficient $a$, put $s_0=R+|C-P|$. A global upper bound on the norm of its displacement derivative is

$$
|a|\,|e|\,|v|^2\left(s_0+\frac{15s_0^2}{8R(1-25/64)}\right).
$$

This follows directly from the maximum derivative $15/8$ of the quintic smoothstep, including the derivative of squared radius. The sum over all fields is an upper bound for their combined derivative everywhere in space. It stays below one in every accepted step. Scaling each coefficient by any factor in $[0,1]$ preserves this upper bound throughout the time interpolation and the whole hard-cap gate.

## Measured changes

| Frame | Accepted amplitudes | Old maximum signed intrusion | New maximum signed intrusion | Fourth-registration fine Gram error |
| --- | --- | ---: | ---: | ---: |
| 2 | 0.56, 0.56 | +0.00000978163 | −0.00000588594 | 0.189793 |
| 3 | 1 | +0.00000107740 | −0.00000699157 | 0.261833 |

At the working radius 0.3571 the individual two-point roots have residual at most $5.6\times10^{-17}$ on the leading retained pair in each solve. The full shape was subsequently tested at the original radius 0.356055, including the complete signed curvature, Gram, area and closed spectral checks used in the preceding stage. The three global derivative upper bounds are 0.006068, 0.084092 and 0.051511. The last fine quadrature in frame 3 still gives a relative area difference of approximately $-0.000323$.

Run 47594821342, job 145909228338, used 169.049523410 scientific seconds. The full fields and models are in artifact 15964576258, 373715295 bytes, SHA-256 `d101e0d55c06c6448e09939303970389e1e8e6a36dd3fbf2a46f0033e6561c9f`. The final world files are `chord-quadratic-physical-world-2-1-{k}.npz` and `chord-quadratic-physical-world-3-0-{k}.npz` for the six layouts. Matching mesh and coefficient files are included.

The whole-time adapter source is `ea8fb2c0c3948b04eeb1f3a76683db08a113cf34`, and its complete physical configuration is `67f0ba4e2a18acb4064b597508eb774232735544`. Run 47595436392, job 145911199715, recovered the three new changes using actual original material coordinates at 434 retained points on twelve layouts. All six spatial jet entries, unit normals and both principal curvatures matched exactly in floating point. The final two-point quotient witnesses, including actual endpoint coordinates and normals, are in artifact 15964542508, 109437 bytes, SHA-256 `d10edf4f70ed583d4f3ea4d5395439d1b6e13f9a879e634228ef38f55635b7f6`.

[Preceding six ordered-contact changes](20261206-six-actual-middle-spindle-contact-corrections-and-their-two-terminal-rolling-radius-witnesses.md)

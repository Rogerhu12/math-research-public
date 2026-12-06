# R1359. A nonplanar shoulder with a four-point material displacement at its open end

The fixed design `b2cac1b6eab84998443cb886f48b0a5674529d5168c588e2bd570539ca07312e` gives a numerical double shoulder on \(-.54\le s\le .54\). On the finest five-level local return the material quarter shift changes one northern antipodal chord by \(1.61217297\). Its endpoints alone give a lower bound above .80608 for maximum material displacement modulo \(E(3)\). This includes orientation-reversing rigid motions. A comparison using both ends gives a stronger eight-label lower bound above 1.01748. The body still has two open ends.

**Fixed equations.** The twelve binary64 design words, the root bracket, and the fixed endpoint are in `computations/199e704e_north_shoulder.py`. The script hashes their hexadecimal encodings together with the equation identifier. In the initial unit-speed Frenet construction write
\[
 h=h_1\cos2u+h_3\cos6u+h_5\cos10u,\qquad
 \kappa=k\exp(z_4\cos4u+z_8\cos8u)
 \frac{1-b\sqrt{\epsilon^2+(h')^2}}{1+h^2},\qquad \tau=\kappa h .
\]
The closure condition and initial frame are those of R1357. The new parameters give the numerical zero \(k=2.3681410938327923\) and a full frame/position return within \(7\,10^{-15}\). This is a new belt of half-width \(w=.025038096238052122\). For \(q=u+s h(u)\) the physical map is \(\gamma(u)-O+s(B+hT)\). Its two end traces are \(M=\kappa h/(1+s h')\), \(N=-\kappa/(1+s h')\) with \(F_s=B,\ F_q=T,\ \nu=T\times B\).

On the north shoulder put \(x=s-w,\ t=(x-t_0)_+\), \(e=.54-w\), and
\[
 r=1+A[x^2/2-dx+d^2(1-e^{-x/d})]+B_0t^4/(12e^2).
\]
The script specifies \(A,d,B_0,t_0\) from the last four design words. Together with the constant waist and southern reflection this fixes \(ds^2+r(s)^2dq^2\) for all the refinements. In the north chart
\[
 L=(M^2-r r'')/N,\qquad M_s=L_q-r'M/r,\qquad
 N_s=M_q+rr'L+r'N/r .
\]
The Cartesian equations advance \(F_s=S,\ S_s=L\nu,\ T_s=M\nu/r,\ \nu_s=-LS-MT/r\). Only the two fundamental-form fields undergo the two-thirds spectral filter. Each mesh uses the same Frenet initial values, design and phase interval.

The finite Cartesian surface uses the trigonometric interpolants in \(q\) of \(F,F_s,F_{ss}=L\nu\) at each radial knot and their quintic Hermite interpolant in \(s\). At the middle knot the code projects the three rows onto the corresponding even, odd and even reflection subspaces. Consequently the southern copy \(A_0F(-s,-q)\), \(A_0=\mathrm{diag}(1,-1,-1)\), has the same physical two-jet there, including both mixed and angular derivatives. This gives one periodic \(C^2\) annular map at each resolution. The material movie is angular translation of this map. The sampled positive metric and signed support do not alone establish global embedding.

**Actual Cartesian return.** The node audit differentiates the finite Cartesian surface in \(q\). The second grid evaluates the quintic and its first two radial derivatives at every cell midpoint, with its angular grid shifted by half a mesh interval. Both use the principal curvatures of the actual Cartesian first and second forms. The reported metric error is the spectral norm after whitening by \(\mathrm{diag}(1,r^{-1})\).

| Angular nodes | Shoulder cells | Node Gram maximum | Shifted midpoint Gram maximum |
|---:|---:|---:|---:|
| 256 | 512 | \(5.037\,10^{-4}\) | \(1.759\,10^{-4}\) |
| 512 | 1024 | \(2.786\,10^{-5}\) | \(2.907\,10^{-5}\) |
| 1024 | 2048 | \(1.500\,10^{-6}\) | \(1.664\,10^{-6}\) |
| 2048 | 4096 | \(3.240\,10^{-8}\) | \(3.206\,10^{-8}\) |
| 4096 | 8192 | \(2.016\,10^{-9}\) | \(2.012\,10^{-9}\) |

At 4096 the combined grids found \(\max |\kappa_i|<3.25204\), \(\min F\cdot\nu>.32278\) and \(\max |F|<1.39267\). These are sampled quantities. The observed width of the containing ball is below 2.78534. A future closed body preserving this curvature scale needs \(D\lesssim 10/3.25204\approx3.075\) for the local thickness budget.

**The rigid-motion comparison.** At \(s=.54,\ q=\pi/4+j\pi/2\) the first two physical points are approximately \((.979957,.979957,-.137414)\) and \((-.409968,.409968,.758301)\). Their partners at angles shifted by \(\pi\) are the opposite horizontal points at the same respective heights, to the recorded numerical precision. For the four actual sampled vectors \(v_j\), fitting the phase shift to maximum error \(d_*\) gives the unconditional inequality
\[
  2d_*\ge\big||v_0-v_2|-|v_1-v_3|\big|.
\]
The script evaluates the full three-dimensional distances. For an independent eight-label comparison take these four vectors in each of the two reflected circles and cyclically shift the labels within each circle. Center both point arrays \(X,Y\). Then \(d_*^2\ge (\|X\|_F^2+\|Y\|_F^2)/8-2\|X^\top Y/8\|_*\) by orthogonal Procrustes minimization. At 4096 the computed bounds exceed .80608648 and 1.01748509. The first already suffices for the material threshold whenever the completed initial diameter is at most 4.0304. The curvature and global normal tube impose their own tighter requirements.

Run `python computations/199e704e_north_shoulder.py 2048 4096 OUT` from the topic. The script saves its measured receipt and the original end fields. The 4096 local receipt has SHA-256 `2257f83b9f93f6ce84f5915bd1c86462dd2cadce768b9495c49706b937aeb7d5` and its rim archive `5a13e83111122d68b9992126f04345a22437b3d91b0269fb6c03edb4c692843b`. The fixed design uses neither the physical waist of R1357 nor any polar cap from R1355. Full-domain continuous metric and thickness bounds, regular closed polar continuations, shape-changing images and convergence of the complete fixed movie remain open.

## Actual public return

The push of `2db6d99559b546e7b7c1467bff613ef4767f67b0` started [run 47596297645](https://github.com/Rogerhu12/math-research-public/actions/runs/47596297645). All five scientific jobs and their artifact uploads completed successfully. The final scientific JSON in each actual job log was read; the same fixed design above was retained throughout.

| Angular nodes | Actual job | Artifact | Node Gram maximum | Shifted midpoint maximum |
|---:|---:|---:|---:|---:|
| 256 | 145913952831 | 15965018686 | 5.03630198e-4 | 1.75880548e-4 |
| 512 | 145913953165 | 15965615473 | 2.78518726e-5 | 2.90604122e-5 |
| 1024 | 145913953071 | 15965345959 | 1.49996944e-6 | 1.66391678e-6 |
| 2048 | 145913952988 | 15965201713 | 3.23900537e-8 | 3.20559379e-8 |
| 4096 | 145913953171 | 15964854676 | 2.01590570e-9 | 2.01156807e-9 |

The final public rim has SHA-256 `c4b0184d7f02f8e6fc2750cd9a5363715af107175575593a319a9c2db60a1047`. Its numerical closure root is `2.3681410938327927`, and its frame closure diagnostic is `7.925084200000043e-15`. This is the actual public recomputation, distinct from the local rim archive quoted above. Its two-grid principal curvature, support and radius extrema retain the displayed final bounds. The public four-label and eight-label values are 0.8060864878823668 and 1.0174850955163546, respectively. The [last artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/47596297645/artifacts/15964854676) is 279,970 bytes with ZIP SHA-256 `17ed94d26b02b24d44f56b676a78d0e6805f10187c4e1b6689e0d298f0d7f472`. These receipts concern the same two-ended annulus; they do not supply missing caps or a continuous-domain certificate.

# R2127. Two mirror arc lengths obstruct refinement of the unchanged R2118 images

**Computer-assisted obstruction.** Keep the physical images of R2118 up to time-dependent similarities and permit any registration carrying each of the two selected initial mirror arcs onto its corresponding arc. Against the initial metric, even an arbitrary scale at $t=1$ requires relative spectral error $>3.3906338\cdot10^{-8}$. A scale fixing waist length instead requires $>8.4006164\cdot10^{-8}$. Allowing an arbitrary common reference metric for both phases still forces error $>1.6953169\cdot10^{-8}$ with a free scale. These bounds exceed $10^{-11}$ and are consistent with the original one-ppm R2118 certificate. Over the whole time interval even unrestricted markings and similarities have a strictly positive error floor, of presently unquantified size.

## Registered arcs and metric comparison

Let $X_t,Y_t$ be the lengths of the upper-sphere meridians from the north pole to the positive $x$ and $y$ waist marks. Write $L_t$ for the whole waist length. All lengths use the original unscaled images. Reparametrizations along the two arcs are arbitrary. The normalized conformal-disk registration preserves them: fixing the pole, positive $x$ mark and disk orientation makes the two vertical reflections $z\mapsto\bar z$ and $z\mapsto-\bar z$, respectively. Their fixed radii are the corresponding physical mirror arcs. The explicit four numerical bounds below use this registration assumption.

If $s>0$ is the scale at $t$ relative to its initial value, a spectral error at most $\varepsilon$ against the initial metric requires
$$
 1-\varepsilon\le(sX_t/X_0)^2,\ (sY_t/Y_0)^2\le1+\varepsilon.
$$
Restrict the quadratic form inequality to each initial arc, take square roots, integrate and square. Fixing the waist gives $s=L_0/L_t$. For a free scale divide the two inequalities. With
$$
 Q_t=\left(\frac{X_tY_0}{X_0Y_t}\right)^2,\qquad b_t=\frac{|Q_t-1|}{Q_t+1},
$$
one obtains $\varepsilon\ge b_t$. If the initial and later metrics both have error $\varepsilon<1$ against an arbitrary common $h$, their relative metric lies between $a^{-1}$ and $a$, where $a=(1+\varepsilon)/(1-\varepsilon)$. Now $a^{-2}\le Q_t\le a^2$, so $b_t\le2\varepsilon/(1+\varepsilon^2)\le2\varepsilon$. Hence $\varepsilon\ge b_t/2$ even with this choice of reference. Translations and orthogonal transformations preserve the arc lengths.

## Certified results

The signed defect columns are $(L_0X_t/(L_tX_0))^2-1$ and $(L_0Y_t/(L_tY_0))^2-1$. Values shown are rounded centers; the computed radii for these defects and $b_t$ were below $10^{-27}$. All entries are dimensionless.

| $t$ | Fixed-waist $x$ defect | Fixed-waist $y$ defect | Scale-independent $b_t$ |
|---:|---:|---:|---:|
| $1/4$ | $+1.709611070\cdot10^{-8}$ | $+1.395849882\cdot10^{-8}$ | $1.568805914\cdot10^{-9}$ |
| $3/4$ | $-6.055385822\cdot10^{-9}$ | $+1.039376755\cdot10^{-8}$ | $8.224576671\cdot10^{-9}$ |
| $1$ | $+1.619348442\cdot10^{-8}$ | $+8.400616451\cdot10^{-8}$ | $3.390633834\cdot10^{-8}$ |
| $13/32$ | $+1.373100653\cdot10^{-8}$ | $-6.601463146\cdot10^{-9}$ | $1.016623480\cdot10^{-8}$ |

Each tested time suffices separately to exclude the target in this class. Physical shape corrections remain admissible. For unrestricted markings a separate qualitative argument is given below. The area drift in [R2115](R2115-global-area-and-mean-curvature-on-the-certified-sphere.md) is a distinct, numerical test.

## Qualitative obstruction even when the marking is entirely free

In fact there is a strictly positive lower bound for the *uniform-in-time* relative spectral error of the unchanged R2118 physical images up to arbitrary similarities and arbitrary material diffeomorphisms. The comparison metric can also vary from one proposed approximation to the next. This argument supplies no numerical value for that unrestricted lower bound. The explicit terminal bounds above concern the two registered arcs.

Write $g_t=P_t^*e$ in the original R2118 material coordinates and $A_t=\operatorname{area}(g_t)$. Suppose the unrestricted infimum were zero. Then for some $\varepsilon_n\downarrow0$, metrics $h_n$, scales $s_{n,t}>0$ and markings $\phi_{n,t}$, all forms $\phi_{n,t}^*(s_{n,t}^2g_t)$ would lie between $(1-\varepsilon_n)h_n$ and $(1+\varepsilon_n)h_n$. Compare each with the initial form, pull back by $\phi_{n,0}^{-1}$ and divide by $s_{n,0}^2$. Put $\psi_{n,t}=\phi_{n,t}\circ\phi_{n,0}^{-1}$, $u_{n,t}=s_{n,t}/s_{n,0}$ and $a_n=(1+\varepsilon_n)/(1-\varepsilon_n)$. The result is
$$
 a_n^{-1}g_0\ \le\ \psi_{n,t}^*(u_{n,t}^2g_t)\ \le\ a_ng_0.
$$
In dimension two the area comparison gives $a_n^{-1}A_0\le u_{n,t}^2A_t\le a_n A_0$. For each fixed $t$ the scales therefore converge to $u_t=\sqrt{A_0/A_t}$. The length inequalities give uniform Lipschitz bounds on $\psi_{n,t}$ and its inverses between the two fixed compact metric spaces. By Arzelà–Ascoli a subsequence of both maps converges uniformly to inverse maps, and the distance inequalities converge to equalities. Thus for **each** $t$ there is a distance isometry between $g_0$ and $u_t^2g_t$. The subsequence and isometry can depend on $t$.

Let $\Gamma=(\mathbb Z/2)^3$ be the labeled group generated by the two vertical reflections and waist reflection. In the original material atlas its three fixed curves have the same finite arrangement at every phase: the two vertical meridians meet at the poles, and the horizontal waist cuts them at the four axis marks. The two measured arcs are edges of this graph. These actions are isometries of $u_t^2g_t$. Transport them by any one of the preceding distance isometries to a homomorphism $\rho_t:\Gamma\to H$, where $H=\operatorname{Isom}(M,g_0)$.

The group $H$ is compact by Arzelà–Ascoli and is a Lie group. The latter follows for this $C^1$ Riemannian metric, in particular locally Hölder, from V. S. Matveev and M. Troyanov, *The Myers–Steenrod theorem for Finsler manifolds of low regularity* (2016 preprint), Theorem 6.3. Since $\Gamma$ is finite, $\operatorname{Hom}(\Gamma,H)$ is a closed subspace of the compact finite product $H^\Gamma$. Each labeled $H$-conjugacy orbit is open by C. Rezk, *Classifying spaces for 1-truncated compact Lie groups* (2017 revision), Proposition 7.1 and its proof. Compactness gives finitely many such orbits. [Matveev–Troyanov, Theorem 6.3](https://arxiv.org/pdf/1605.03850) · [Rezk, Proposition 7.1](https://arxiv.org/pdf/1608.02999)

For each realized conjugacy orbit, take one representative. Its three mirror fixed sets and their intersections form a finite length-marked graph on $(M,g_0)$, since it was transported from an actual phase. Conjugation by an element of $H$ transports that graph by an isometry. The ratio of the lengths of any two designated edges belonging to that orbit can therefore take only finitely many values, even if edge identifications are left free. The transported arc lengths at phase $t$ are $u_t X_t,u_t Y_t$. Their ratio $X_t/Y_t$ would thus take values in one finite set for all $t$. It depends continuously on $t$ by the original $C^2$ movie and the fixed material arcs. It must be constant on the interval. The strict terminal certificate $b_1>0$ proves $X_1/Y_1\ne X_0/Y_0$, a contradiction.

In particular no choice of registrations and similarities on the given physical images can furnish an exact motion or a uniform sequence with error tending to zero. The proof does not require the proposed registrations to be equivariant, to be continuous in time, or to have common second-derivative bounds. It leaves the possibility of an unrestricted finite-tolerance fit below a particular prescribed positive number undecided.

## Enclosure and reproduction

Use the [workflow at the generating commit](https://github.com/Rogerhu12/math-research-public/blob/242a9287b1e2e0e99073bcd3efd4616253ec71a2/.github/workflows/larger-6b811939-registered-mirror-lengths.yml) with NumPy 2.2.6 and python-flint 0.8.0. It uses the [R2083 checked state reader](../scripts/r2083/mesh.py) and its positive homogeneous time weights. The R2118 state SHA-256 is `99623fed03fa4cb0b78a59c644280d4961e297b03cecf613bbe167d6c8cd65e6`.

Use the original endpoint Cartesian position jets through second order on every radial cell. At the two mirror angles all Fourier factors are exact signs or zeros. Obtain the final shoulder jet from the disk rim with the R2118 chain rule. Differentiate each quintic Hermite curve in its unit cell coordinate and integrate the square root of the sum of squares of the three derivative components. This unit coordinate incorporates the cell width. Sum all disk and shoulder cells. On the waist, differentiate the actual 25-mode Fourier curve at the first shoulder knot and integrate its speed on 32 subarcs of the first quadrant. Multiply by four using the two reflections. FLINT performs complex ball integration at 184-bit precision with the analyticity flag passed through the square root. The real part encloses each real integral. The program checks strict interval separation.

[Run 48859836454](https://github.com/Rogerhu12/math-research-public/actions/runs/48859836454), job 150247431361, artifact 16562057743. ZIP SHA-256 `5e0300b497801bda0d51f6e32d47cbc2d80936de680585bf7de086f277d4eef8`, mirror-lengths.json SHA-256 `6e81e8cdb7e93fe9b046a3ef6017b97987fc49296d0fe7b0c4882e62a8c41390`.

# R1221 — Sixfold symmetry and fixed torsion readers of the original elliptic trace

**Status: proved intermediate result.** For the pointed modular parametrization, the actual differential of [R1214](R1214-a-single-coleman-residue-on-e289-for-the-original-whole-derivative.md) is $G_p(x^3)\omega$ on $E:y^2=x^3+B$, $B=289$, $\omega=dx/(2y)$. With [R1220](R1220-integral-classical-logarithm-lifts-and-controlled-tails-of-the-original-trace.md) this gives fixed torsion evaluations of its residue through five, eleven and seventeen $p$-adic digits for the indicated split primes. Nonvanishing of these actual samples at infinitely many primes remains open.

## 1. Reduced norm of the original old test

Use the specific definite quaternionic vector of [R1201](R1201-the-actual-e289-jacquet-langlands-tree-and-antisymmetric-slopes.md) and the scalar projection and finite selector $f$ of [R1205](R1205-the-full-original-mellin-derivative-on-the-fixed-e289-line.md). Write $K=\mathbf Q(\sqrt{-3})$, $w=u+Jv$, $n(w)=Nu+Nv$. Let $\epsilon_K$ denote the quadratic idèle class character of $K/\mathbf Q$. On the support of the original $F_B$,
$$
                     \epsilon_K(\operatorname{nrd}(g))=1.           \tag{1}
$$
Indeed R1201 §1 constructs the original function by extending from the rational translates of the adelic image of the unitary group and taking zero on its other cosets. In that image each local reduced norm is a local norm from $K$, up to rational squares which are themselves local norms. The quadratic idèle class character is trivial on these elements and on rational reduced norms, the latter positive since the algebra is definite. Its value is unaffected by a projective scalar. Applying R1205's $K$-linear projection to the class values preserves their zeros.

In the selector $f(w)$ the old adelic entry is a lift of $w^{-1}$ at the level primes and the identity elsewhere. The function is zero on nonunits. For a retained $w$ one may take $w^{-1}$ itself locally. At every level prime its reduced norm $n(w)^{-1}$ is a unit. Away from 3 the local character $\epsilon_K$ is unramified and hence trivial on units. At 3, the rational unit norm subgroup for $\mathbf Q_3(\sqrt{-3})/\mathbf Q_3$ consists of the units that are squares modulo 3. A unit norm reduces to a square, and all rational units $1\bmod3$ are already squares. Thus (1) gives
$$
                  f(w)\ne0\ \Longrightarrow\ n(w)\equiv1\pmod3 .   \tag{2}
$$
The fixed old modulus and depletion include 2 and 3 as in the original construction (R1202 §1 and R1205 §1). At 2 the $E_{289}$ packet is ramified because its displayed integral model has discriminant valuation four, which cannot become zero by an integral change to a minimal model. The prime 3 is the discriminant prime of the quaternion algebra. In particular retained indices after $\mathcal D_M$ are odd and prime to 3.

For the actual study primes $p\equiv1\bmod3$, the selector $Rf(w)=f(w\bar\pi)$ has the same implication (2), since $n(w\bar\pi)=pn(w)$. In R1205 the coefficients of $k_h$ are at shells $n(w)=pn$, and the remaining operators $U$, $U-\beta$, $U^b-1$ only multiply the inspected indices by powers of $p$. Consequently the exact differential $\theta=(\mathcal D_M\dot P)dq/q$ has Fourier indices only in
$$
                              n\equiv1\pmod6.                       \tag{3}
$$
This follows from the support before taking any $p$-adic approximation. The classical $F=\mathcal D_M f_E$ also has (3) because its CM good ideal coefficients occur only at norms from $K$, which are $1\bmod3$ when prime to 3, and the fixed depletion removes the even indices and the bad primes.

## 2. Translation at the cusp and the pointed parametrization

Choose the modular parametrization of R1214 with $\phi(\infty)=O$. This is possible in (1) there by starting with the pointed parametrization and its pointed isogeny and summing the pointed tame degeneracy maps. Put $\Gamma=\Gamma_1(L)$, $g:\tau\mapsto \tau+1/6$ and
$$
                  \Gamma'=\bigcap_{j=0}^5 g^{-j}\Gamma g^j .
$$
Since $g^6=T_1\in\Gamma$, $g$ normalizes $\Gamma'$ and induces an automorphism of this finite cover, with $g^6=1$ on the cover. Its level is tame because a principal level divisible by $36L$ lies in the intersection. All maps may first be taken over a fixed cyclotomic field of definition. The rational matrix and its inverse have denominators supported at 2 and 3, so their associated modular maps respect ordinary loci at the study prime. Equivalently they are given on a common fine cover by prime-to-$p$ isogenies and prime-to-$p$ markings. Write $\pi':X(\Gamma')\to X_1(L)$ for the covering map and fix $\zeta=\exp(2\pi i/6)$ with the corresponding choice of Tate marking.

By (3), translation multiplies each of the two pulled-back differentials $\pi'^*(F\,dq/q)$ and $\pi'^*\theta$ by $\zeta$, since at the cusp $q\mapsto\zeta q$ while $dq/q$ is fixed. Equality of the expansions gives equality on the marked component, also for the overconvergent forms on its ordinary locus. On $E$ let $[\zeta](x,y)=(\zeta^{-2}x,\zeta^{-3}y)$, so $[\zeta]^*\omega=\zeta\omega$. The maps $\phi\pi'g$ and $[\zeta]\phi\pi'$ have the same pulled-back invariant differential. Their difference as maps to $E$ is therefore constant in characteristic zero on the connected curve, and both take the cusp $\infty$ to $O$. It follows that
$$
             \phi\pi'g=[\zeta]\phi\pi',\qquad a\pi'g=[\zeta]a\pi'.   \tag{4}
$$
The second equality uses commutativity of CM. Translating the initial parametrization can introduce a target translation into (4).

Trace (4) over the formal one-puncture target. The upstairs ordinary inverse image is stable under $g$. For $d'=\deg\pi'$ one has $(a\pi')_*\pi'^*\theta=d'\Omega$. Also $g_*\pi'^*\theta=\zeta^{-1}\pi'^*\theta$. By functoriality of trace,
$$
 [\zeta]_*(d'\Omega)=(a\pi'g)_*\pi'^*\theta=\zeta^{-1}d'\Omega .
$$
Hence $[\zeta]^*\Omega=\zeta\Omega$ and $\Omega/\omega$ is an invariant function. In the unique affine dagger basis $x^n,yx^n$, the multipliers of $[\zeta]^*$ are $\zeta^{-2n}$ and $\zeta^{-3-2n}$. Only $x^{3j}$ have multiplier one. This proves the exact statement
$$
                  \Omega/\omega=G_p(x^3)=\sum_{j\ge0}a_{3j,p}x^{3j}. \tag{5}
$$

## 3. Torsion samples at fixed precision

Let $\mathscr R=-\operatorname{res}_O(F_\eta\Omega)$. By [R1216](R1216-an-integral-coordinate-formula-for-the-original-single-puncture-residue.md) and R1220, for $1\le r\le p-2$ this functional is computed modulo $p^r$ on a polynomial of degree $\lfloor r/6\rfloor$ in $x^3$. Its value on $(x^3)^j$ is
$$
                w_j=(-B)^j(1/3)_j/(5/6)_j\in\mathbf Z_p.
$$
Use the following values of (5) on geometric torsion. There is only one value per indicated orbit by (5), so averages over the orbit give the same number.

| Value | Points | $x^3$ |
| --- | --- | --- |
| $M_0$ | the two points $(0,\pm17)$ | $0$ |
| $M_1$ | the three nonzero points of $E[2]$ | $-B$ |
| $M_4$ | the other six nonzero points of $E[3]$ | $-4B$ |

The first and last rows follow from the 3-division polynomial $3x(x^3+4B)$, and the middle from $y=0$. These orbits are stable under Galois, and the bare values may be taken over an unramified extension at the remaining good primes. Explicitly,
$$
\begin{array}{ll}
 \mathscr R\equiv M_0\pmod{p^5} & (p\ge7),\\[2mm]
 \mathscr R\equiv(3M_0+2M_1)/5\pmod{p^{11}} & (p\ge13),\\[2mm]
 \mathscr R\equiv(63M_0+48M_1-M_4)/110\pmod{p^{17}}
       & (p\ge19).
\end{array}                                                     \tag{6}
$$
Each range also requires the original good split conditions. To prove the formulas set $z=-x^3/B$. The residue moments of $1,z,z^2$ are $1,2/5,16/55$ respectively. The second formula matches the first two moments on the nodes $0,1$. The third formula matches all three on $0,1,4$ since the weights sum to one, and their linear and quadratic sums are $44/110$ and $32/110$. The degree bounds $0,1,2$ for $r=5,11,17$ prove (6), including their entire tails. More generally any fixed sufficiently large list of distinct torsion $x^3$ values gives Lagrange interpolation for each fixed precision, after excluding the finitely many primes dividing the denominators and node differences.

For a source-side formula for each sample, choose $m$ as in R1219 §3 and let it also contain the degree of a splitting field for $E[6]$. The map $a$ is finite étale over formal $E^\circ$, and every indicated sample is the sum of the actual values of $\theta/a^*\omega$ over its Hensel-lifted inverse images. On the special fiber $\mathrm{Frob}^m Q=Q+T$ for $Q=\phi(P)$ and any indicated target point $T$. Since $6T=0$ and $\mathrm{Frob}^m T=T$, all inverse images lift in the unramified extension of degree $6m(\deg\phi)!$. The two-digit replacement by Serre–Tate canonical lifts in R1219 is not used for the higher precisions here. Those formulas use the actual finite trace.

The exact residue is a nonzero explicit scalar times $G_H(0)G'_S(0)$. Equations (5)–(6) reduce finite-precision detection to specified small torsion orbits. They do not establish the required detection for infinitely many different primes.

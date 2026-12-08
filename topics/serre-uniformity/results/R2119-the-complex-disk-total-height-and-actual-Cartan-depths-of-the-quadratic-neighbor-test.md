# R2119 — The complex disk, total height, and attained Cartan depths in the quadratic neighbor test

Fix $p>37$. Use the actual neighbor sum $Y$ and the rational quadratic twist $C^{(D)}$ in the [marked-neighbor theorem](R2119-a-rational-quadratic-mordell-twist-from-all-original-isogeny-neighbors.md). Here $E/\mathbf Q$ is any non-CM curve attaining an original nonsplit Cartan normalizer at $p$. **Its invariant $J$ is now allowed to be an integer.** The construction of $Y$ by rational sections on $Y_0(p)$ uses no pole: equations (2)–(4) of the marked-neighbor theorem define it at every smooth original curve. Denote by $\mathcal T_p$ the distinct rational $J$ represented by such an $E$ for which $Y$ is torsion; in particular this holds when $\operatorname{rank} C^{(D)}(\mathbf Q)=0$. The quadratic quotient fields and coefficients of the original curves may vary arbitrarily. Put $H_J=\operatorname{den}(J)$, $h(J)=\log H_J+\log^+|J|$ and keep $N_p$ as in the preceding note. There are absolute constants such that every $J\in\mathcal T_p$ satisfies
$$
        h(J)\ \le\ \frac{p(p-3)}4\log\left(\frac{p^2-1}{p-3}\right)
                          +O(p\log p).                                      \tag{1}
$$
For a sufficiently large absolute $A$ let $\mathcal A_p=\{J\in\mathcal T_p:\log^+|J|>A p\log p\}$. Then, simultaneously,
$$
 \sum_{J\in\mathcal A_p}h(J)+
 \sum_{\substack{J\in\mathcal T_p\setminus\mathcal A_p\\H_J>1}}\log H_J
                       \ll p^2\log p.                                      \tag{2}
$$
In particular, for sufficiently large $p$, an attained original depth at least three forces the specified quadratic Mordell twist to have positive rational rank, also at integral inputs. So do three attained prime factors counted with multiplicity at primes $\ge p$ on the same curve, under the original containment at $p$. The three corresponding layers may have different quadratic quotient fields. For fixed $p$ at most $O(\log p)$ distinct integral invariants with attained depth at least two can have torsion $Y$. These assertions do not exclude an integral curve of depth one or two with a nonzero point on this quadratic twist.

## 1. The complex expansions use the same phase as the finite expansions

Write $F=\mathbf Q(\zeta_p)^+$, $S_n=\sum_x\eta(x^2-b)\zeta_p^{nx}$ for fixed nonsquare $b\bmod p$, and $S=S_1$. The exact universal series in the [finite-disk calculation, formulas (2)–(4)](R2119-one-cyclotomic-norm-for-all-rational-invariants-in-the-quadratic-neighbor-test.md) has coefficients in $F$:
$$
 G_\sigma(Z)=\sum_{k\ge0}\frac{c_{1+6k}\sigma S_{1+6k}}{1+6k}Z^k
      + Z^{(p^2-1)/6}\sum_{j\ge0}\frac{c_{1+6j}}{1+6j}Z^{p^2j},
                     \qquad \sigma:F\hookrightarrow\mathbf R.               \tag{3}
$$
The series $L(z)=\sum c_{1+6k}z^{1+6k}/(1+6k)$ is the analytic logarithm at the origin of the good complex curve $B_{-1728}$ evaluated on the marked Tate point with parameter $z^6$. Its leading coefficient is one. It is the logarithm in a fixed complex uniformization, with lattice $\Lambda$ independent of the original inputs. A consistent scaling of the invariant differential scales both $\Lambda$ and $L$. A positive radius of convergence independent of $p$ follows from the convergent products for the normalized modular forms and the uniformizing local parameter on $B_{-1728}$.

For $|J|$ above an absolute constant, choose the small cusp parameter $Q$ for $J$. Existence and uniqueness there follow by analytic inversion of $1/j(Q)=Q+O(Q^2)$. In particular
$$
                         \log^+|J|=\log|Q|^{-1}+O(1).                       \tag{4}
$$
Uniformize a representative of $E$ by the corresponding lattice and choose $w^{6p}=Q$. Formula (2) in the finite-disk calculation is also an equality of complex modular functions in these coordinates. At the étale line with label zero its exact slash by $\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ has no sixth-root constant, because $(-i)^{2(1-\epsilon)}=1$. The other étale coordinates are $\zeta_p^{j/6}w$ and the multiplicative coordinate is $w^{p^2}$. Scaling the original differential contributes $\alpha^{-k-2\epsilon}=\alpha^{-2}$ to each selected quotient sixth root and cancels in the marked pair. Dividing the signs by that at infinity and translating $j_0$, as in the preceding exact calculation, replaces $w$ by $w_*=\zeta_p^{j_0/6}w$ without altering $w^{p^2}$. The change of the nonsquare norm-form coefficient is absorbed by one embedding $\sigma$. Thus the signed sum of the small analytic logarithms is $w_*G_\sigma(Z)$ up to one common sign or unit in $\mu_6$, where $Z=w_*^6$ and $Z^p=Q$.

There exist absolute constants $R>0$ and $B>1$, with $R<1$, such that throughout $|Z|\le R$,
$$
                |G_\sigma(Z)|\le Bp,\qquad
                |G_\sigma(Z)-\sigma S|\le Bp |Z|.                            \tag{5}
$$
Indeed choose $R$ inside the disk of absolute convergence of $L(z)/z$ as a power series in $Z=z^6$. Then $|\sigma S_n|\le p$ at every frequency, including multiples of $p$, and the second sum in (3) starts at a positive index. The sum of the logarithms is also bounded by $Bp|w|$ whenever $|w|^6\le R$. If $J\in\mathcal A_p$, choosing $A$ large makes this bound less than one twelfth the shortest length of a nonzero vector of $\Lambda$. The original $Y$ descends to a rational point on $C^{(D)}$. By [Mazur's rational torsion theorem, Introduction Theorem 7′ and Chapter III, Corollary 5.2](https://www.numdam.org/article/PMIHES_1977__47__33_0.pdf), the order of this single point, when finite, is at most twelve. Thus a representing logarithm in the stipulated disk must vanish: multiplying by its actual order gives a lattice vector strictly shorter than a nonzero period. Consequently **each** $J\in\mathcal A_p$ supplies an actual zero of one series (3) with
$$
      |Z|=|Q|^{1/p},\qquad \log(R/|Z|)\ge c\log p.                            \tag{6}
$$
The argument uses the order of this point on a rational twist. It does not bound arbitrary torsion over the varying neighbor fields.

## 2. One point and the sum over all large complex points

Put $d=[F:\mathbf Q]=(p-1)/2$. At a zero in (6), (5) gives $|\sigma S|\le Bp|Z|$. The sum over the $d$ real embeddings of $|\tau S|^2$ equals $(p^2-1)/2$, by additive Plancherel. Arithmetic–geometric mean applied to the other $d-1$ terms therefore gives
$$
 \frac{1}{|\sigma S|}
       \le \frac1{N_p}
               \left(\frac{p^2-1}{p-3}\right)^{(p-3)/4}.
$$
Together with (4) this bounds $\log^+|J|$ by the right side of (1) minus $p\log N_p$ for a suitable choice of the absolute implied constant. The bound also holds on the complementary set: there $\log^+|J|\le A p\log p$, and $N_p\le(p+1)^{(p-1)/4}$ means the leading term in (1) minus $p\log N_p$ is bounded below by $-O(p\log p)$. By the finite-disk result $\log H_J\le p\log N_p$, with the same inequality immediate for $H_J=1$. This proves (1).

For (2) choose one embedding and one of the zeros (6) for each distinct $J\in\mathcal A_p$. In a fixed embedding two distinct rational $J$ cannot use the same $Z$, since $J=j(Z^p)$. Jensen's formula on the disk of radius $R$, together with (5), gives
$$
 \sum_{\substack{J\in\mathcal A_p\\\text{assigned to }\sigma}}
              \log(R/|Z_J|)\le \log(Bp)-\log|\sigma S| .
$$
One may approach $R$ through radii avoiding boundary zeros. The nonzero constant coefficient is $\sigma S$. Each assigned zero is counted only once and with weight no larger than its zero multiplicity. Summing over $\sigma$ bounds the left by $d\log(Bp)-\log N_p$. As $N_p\ge1$, (6) first yields $|\mathcal A_p|\ll p$. Formula (4) then gives
$$
       \sum_{J\in\mathcal A_p} \log^+|J|
                    \le pd\log(Bp)-p\log N_p+O(p^2).
$$
The [finite-disk product](R2119-one-cyclotomic-norm-for-all-rational-invariants-in-the-quadratic-neighbor-test.md) uses all distinct nonintegral $J$ at once and gives $\sum_{J\in\mathcal T_p}\log H_J\le p\log N_p$. It holds by summing the zeros assigned to one local embedding at each pole, again using $J=j(Z^p)$ to distinguish different rational inputs. Adding the two estimates cancels the norm and proves (2). These two assignments take place at their own completions; no assertion identifies a complex embedding with a particular finite prime. The remaining small integral $J$ do not enter either sum.

## 3. Actual higher depths, including integral invariants

Use [R1838, Section 1, equation (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md). It applies to the same original non-CM $E$, with $P_T=\prod_{\ell\in T}\ell^{b_\ell}$ a product of actual attained layers and $d_T$ the degree of the compositum of their actual Cartan quotient fields. It gives
$$
 P_T\le\sqrt{10^7}\,d_T
       \bigl(\max\{h_F(E),985\}+4\log d_T\bigr),
          \qquad h_F(E)\le h(J)/12+2.38 .
$$
For three factors, counted with multiplicity, one can take $|T|\le3$ and $d_T\le8$. If every factor is at least $p$, then $P_T\ge p^3$. This is incompatible with (1) for sufficiently large $p$. For $T=\{p\}$ and depth at least two we have $d_T=2$, so $h(J)\ge c_1p^2$ for all sufficiently large $p$ with an absolute $c_1>0$. For a nonintegral $J$ this depth already implies non-torsion by the single finite-place test. For an integral $J$ one has $h(J)=\log^+|J|$, so such $J$ with torsion $Y$ lie in $\mathcal A_p$ and each spends at least $c_1p^2$ in (2). This gives $O(\log p)$ possibilities for fixed $p$. A non-torsion neighbor sum gives positive rational rank on the specified twist, with the same sign and base exponent for all four residue classes of $p\bmod12$. These conclusions concern that rational Mordell curve; they do not give an absolute upper bound for all original exceptional primes.


## Verification of the two global uses of the local series

The [full immutable source](https://github.com/Rogerhu12/math-research-public/blob/fc3c0b13f48d5621992d2181d1a004d7eaa5c1a8/topics/serre-uniformity/notes/2026-12-08-the-complex-disk-and-total-height-in-the-quadratic-marked-neighbor-test.md) and the complete formal finite-disk input have been independently read by the root and second reviewers. The root also read the quoted rational single-point torsion statement in Mazur's original paper and the complete registered R1838 proof at its immutable revision.

For the torsion step, let \(\lambda_0>0\) be the least length of a nonzero vector of the one fixed lattice \(\Lambda\). If \(v\) is the sum of the small analytic logarithms and the rational descended point has order \(n\le12\), then \(nv\in\Lambda\). The strict bound \(|v|<\lambda_0/12\) forces \(nv=0\) and then \(v=0\). It is the order of the descended point that is bounded, regardless of the degrees of the individual neighbor fields.

For the cancellation step, Jensen counts zeros separately in each real embedding; the finite theorem counts them separately at primes of \(F\). Each assignment is made only once for each distinct rational \(J\) at the relevant place, and in either setting a common zero determines the common value \(j(Z^p)\). Their inequalities are added after summation. They neither require nor presume a matching between infinite and finite embeddings.

The height estimate is conditional on the actual sum being torsion. When the depth criterion forces a non-torsion sum, it gives a nonzero rational point on the explicitly stated quadratic twist. The argument retains the original residue-level, shallow-height and positive-rank cases; it does not replace these remaining cases by a universal torsion or rank-zero assumption.

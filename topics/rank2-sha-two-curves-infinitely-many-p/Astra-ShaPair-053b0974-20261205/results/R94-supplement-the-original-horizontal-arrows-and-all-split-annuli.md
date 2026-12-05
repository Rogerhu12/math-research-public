# R94 supplement — The two horizontal neighbours on the original marked disk at a Gaussian-split prime

Use the original negative map and local class of R86/R90, [R94's full ordinary regulator comparison](R94-the-original-mellin-comparison-at-all-gaussian-split-primes.md), and the fixed differential equation of R91/R92. Fix a sufficiently large split prime $p=\pi\bar\pi$, the chosen Gaussian place, and an unramified embedding of the old field; $\pi$ denotes a generator nonunit at the connected place. Work on one common fine level for the complete old toric projection. Let $a=a_p(A_0)$ for the actual old Hecke target $A_0=E_{0,d}$, and put $a_1=1,\ a_p=a,\ a_{p^{j+2}}=aa_{p^{j+1}}-p a_{p^j}$. The ring of coefficients is the completed unramified ring. With the physical Serre–Tate frame $w$, $H=\Omega^-_d/d\log w=\int w^y\,d\mu(y)$ at the original $x_0$.

There is a quartic phase $\epsilon$ for the outgoing connected horizontal arrow and a unit $\lambda\in\mathbf Z_p^\times$ such that
$$
\begin{split}
 aH(w)&=\epsilon p\lambda H(w^{p\lambda})
       +{\epsilon^{-1}\over p\lambda}\sum_{(w')^{p\lambda}=w}H(w'),\\
 \nu_j&=a_{p^j}\epsilon^j\lambda^j[\lambda^j]_*\nu_0,\qquad
 M_j(T)=a_{p^j}\epsilon^j(1+T)^{j\ell(\lambda)}M_0(T).
                                                        \tag{1}
\end{split}
$$
Here $C\mu=[1/p]_*(\mu|_{p\mathbf Z_p})$, $\nu_j=(C^j\mu)|_{\mathbf Z_p^\times}$, and $M_j$ is the Mellin transform of $y^{-1}\nu_j$ on the trivial tame branch. Writing $\epsilon$ as the eigenvalue of the actual outgoing arrow fixes the conjugation convention. In particular it is $1$ in the old-completely-split situation of R92. The unit $\lambda$ is the exponent of the marked connected isogeny divided by $p$.

## Old markings and the whole local chart

In the original negative projection the fixed part of the map is $h_-\sum_t[\bar\tau(t)]f^c(\cdot\,t)$, with its entire old representative set and repetitions, as in R90. Right translation of the argument by an old Gaussian torus unit $b$ permutes the labels $t\mapsto bt$ and multiplies the whole map by $[\bar\tau(b)^{-1}]$. This holds for the differential as well. One can work at infinite old level and descend this equality of maps, or pass to a common normal core in the finitely many compact old groups to make all the translations morphisms. At the other unmarked non-$p$ primes the integral Gaussian torus units preserve the unramified level. Modding out the finite stabilizer merely gives the same multiplicity on both sides. Central old units act trivially on this projector because the restriction of $\tau$ to rational ideles and the central character of the old elliptic line are trivial. In particular no triviality of $p$ modulo the full old fine level is being imposed.

The original canonical mother has full Gaussian CM and class number one. The canonical connected quotient of its height-two Morita group at $p$ is identified back with that mother by the Gaussian endomorphism $\pi$, retaining the induced old torus marking $b_\pi$ from multiplication by $\pi$ away from $p$. The opposite canonical arrow gives $b_{\bar\pi}$. This is the two-horizontal-arrow description in R86 (6) with no new tame level. Their product is the central marking of $[p]$, so the two old phases are $\epsilon$ and $\epsilon^{-1}$ on the complete old projection. The old relabelings carry the same $p$-bases, since they have no $p$-component. At the canonical mother the exponents on the connected and étale factors of the genuine $\pi$-isogeny have ratio $p\lambda$. The two rank-one factors and the transported framing account for any unit in this ratio. For deformations over the entire disk the multiplicative Serre–Tate extension pairing gives $w_{\rm target}^{e}=w_{\rm source}^{b}$ when the two factor maps have scalars $b,e$. This proves the connected branch $w^{p\lambda}$ on the transported target disk. The étale branches have precisely the $p$ coordinates $(w')^{p\lambda}=w$ on the opposite transported disk, by dualizing the canonical connected arrow; the central composition $[p]$ acts by identical scalars on both graded factors, hence by ratio one. Raising by a $p$-adic unit is an automorphism of the formal multiplicative group. These statements compare whole analytic charts and not just the two horizontal CM values. A different Gaussian generator rotates both the old representative and the marked factors by a Gaussian unit; one must use the two phases and the exponent from the same identifications.

The Hecke correspondence is the unnormalized sum over the $p+1$ cyclic Morita quotients and acts on the original old elliptic differential by $a$. Pullbacks of $d\log w$ contribute $p\lambda$ and $1/(p\lambda)$ respectively. Applying the old relabeling to their target coefficients gives the first line of (1). Finite root orthogonality and the ordinary Amice transform then give
$$
 C\mu=\epsilon a\lambda[\lambda]_*\mu-
                      p\epsilon^2\lambda^2[p\lambda^2]_*\mu.
$$
Restriction to the units gives the first annulus step. Iteration using $C[p]_*=1$ and commutation of $C$ with unit dilations gives (1). Multiplication by $y^{-1}$ removes $\lambda^j$ but leaves $\epsilon^j$. Thus for every split $p$ in this statement every original annulus has the same order as $M_0$.

## Full poles and the usual primary criterion

In [R92's](R92-all-ordinary-annuli-and-the-full-pole-divisor-of-the-fixed-inverse.md) jointly tame-generating setting with nontrivial quintic Frobenius and $t_p=0$, the bounded integral gluing proof there now works on the whole disk, without complete splitting in the old field. More precisely, the single difference of $K\,du$ is integral unconditionally. For $K$ itself boundedness is equivalent to infinitude of the original usual primary, in which case it is integral in the physical frame. The implication from boundedness to infinitude needs neither joint generation nor $t_p=0$. In the jointly generating, $t_p=0$ case the residue of $K\,du$ at any primitive $p^k$-th node is (3) of R92 with $a_{p^j}$ replaced throughout by $\epsilon^j a_{p^j}$. The multiplicative frame of the Néron or source differential is kept fixed. When $M'_0(0)\ne0$ its valuation is still $v_pM'_0(0)-(k-1)$.

For $k\ge2$ the only new test is $1-\epsilon a\ne0\bmod p$. For $\epsilon=\pm1$ this follows from the even trace and Hasse's bound, for sufficiently large $p$. For $\epsilon=\pm i$ a failure implies $p\mid a^2+1$. Since $a$ is even and $p\equiv1\bmod4$, Hasse's bound and $a^2+1\le4p+1$ force $a^2+1=p$: the positive integer quotient is at most four and is congruent to one modulo four. CM Frobenius is a Gaussian integer of norm $p$ with trace $a$; this follows from good ordinary reduction of the full Gaussian endomorphism ring, or the original CM Hecke character. Thus $p=(a/2)^2+b^2$ with $b\in\mathbf Z$. Uniqueness of a representation of the prime $p$ as a sum of two squares up to signs and order, compared with $p=a^2+1$, forces $|a|=2$ and $p=5$. This is outside the fixed range. The $k=1$ formula is unchanged.

No condition on an individual unknown prime has been removed from R92's inverse-symbol arithmetic other than the old complete splitting. This does not prove infinitely many nonzero principal derivatives.

## Review and dependencies

Root and independent global review read the complete original manuscript 073ac29f850de79f55259757d5dd2109a96a3a05. The actual whole-chart transport, not only the canonical lifts, is necessary. The old negative profile and corrected determinant component are those of R63/R66/R86/R90; the ordinary original-line comparison is R94, commit 6c1f989635c73fbb33ad77e1bec186aed100bb9b. No new curve or local condition replaces either original usual positive primary.

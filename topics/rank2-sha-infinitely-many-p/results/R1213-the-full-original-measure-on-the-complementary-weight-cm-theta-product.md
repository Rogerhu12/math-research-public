# R1213 — The full original measure on the complementary-weight CM theta product

Let $S,H$, $f$, $R h(w)=h(w\bar\pi)$, $\alpha,\beta$, and $\mathcal D_M$ be the actual sources, selector, unit and nonunit roots, and fixed tame depletion of R1205 and R1207. Choose the integral $K$-valued selector in R1205. We exclude its finite denominator primes. Write $\Gamma=1+p\mathbf Z_p$, $\gamma=1+p$, $\Lambda=\mathbf Z_p[[\Gamma]]$, and $[x]=[\langle x\rangle]\in\Lambda$ for $x\in\mathbf Z_p^\times$. All identifications at $p$ use the same CM embedding. Let $\mu_S,\mu_H$ be the original restricted measures pushed to $\Gamma$. Set $\mathcal M=\mu_H^\iota*\mu_S$, where $\iota$ is inversion. Its mass is zero. Its derivative in the character coordinate $[x]\mapsto(1+T)^{\log\langle x\rangle/\log\gamma}$ is $D=G_H(0)G'_S(0)$ at $T=0$.

For $w=u+Jv$ of norm $n(w)=Nu+Nv$ define
$$
 C_\Lambda(h)=\sum_{\pi\nmid uv}h(w)[u/v]q^{n(w)},\qquad
 B_\Lambda(h)=\sum_{p\nmid NuNv}h(w)[u/v]q^{n(w)}.
$$
Thus the first object tests one prime in each coordinate and the second tests both. Let $b$ be a fixed positive multiple of the orders of the old $R$ and set
$$
 P_\Lambda=(U-\beta)U^2(U+R)\Big(\sum_{i=0}^{b-1}U^{b-1-i}R^i\Big)B_\Lambda(f).
$$
Here $U$ divides Fourier indices by $p$ and $R$ acts on the label. At every finite group level $\Lambda_k=\mathbf Z_p[\Gamma/\Gamma^{p^k}]$ the following identity holds for every $j\ge k$:
$$
 \alpha^{-j}U^j\mathcal D_M P_\Lambda
 =12\alpha^3(\alpha^b-1)\,\mathcal M\,\mathcal D_M f_{289,\alpha}
 \quad\text{in }\Lambda_k[[q]]. \tag{1}
$$
On the right the measure is read in its true finite quotient. Thus the inverse-limit ordinary projection recovers the complete integral convolution. No division by $\log\gamma$ or by a finite group order occurs in (1).

## 1. The exact finite quotients

The identity $(U-R)C_\Lambda(h)=U B_\Lambda(h)$ of all coefficients follows by writing $w=w'\bar\pi$ on the omitted part of a shell with $p\mid n(w)$. The ratio $u/v$ is unchanged. Put $L_\Lambda=U(U+R)C_\Lambda(f)$ and $Q_\Lambda=(U-\beta)L_\Lambda$. Then $P_\Lambda=(U^b-1)Q_\Lambda$. For $r\ge k+1$ use the actual selector at primitive unit slope $t\bmod p^r$, denoted $F_r(t)$ in R1205, and put
$$ B_{r,k}=\sum_t[t]\,F_r(t)\in\Lambda_k.$$
Each weight is well-defined because $\langle t\rangle\bmod\Gamma^{p^k}$ depends only on $t\bmod p^{k+1}$. For $r\ge k+2$, all $p$ lifts of a fixed unit slope from level $r-1$ have the same weight. Summing the exact measure mass formula R1205(4) therefore gives
$$ B_{r,k}-\beta B_{r-1,k}=\alpha^r\mathcal M\quad\text{in }\Lambda_k. \tag{2}$$
For $(n,Mp)=1$ and $r\ge\max(2,k+1)$, the two-column ideal count of R1205 §3 gives exactly
$$
 a_{np^{r-2}}(L_\Lambda)=12a_n(f_{289})B_{r,k}
 \quad\text{in }\Lambda_k. \tag{3}
$$
Indeed the primitive unit first column gives $[-u/v]=[t]$, since principal projection kills $-1$. Where that column vanishes, use $w=w'\pi$ and $w'J$ as in the original second-column rule. Its weight is the same group element of its actual unit slope, and its residue selector is $Rf$. The two coordinates of a primitive column of excluded slope do not both qualify. Multiplicity is twelve on integral generators, with the original $T_n$ on the other prime ideals, exactly as in R1205. No lift beyond the conductor of $\Lambda_k$ changes these weights. At $r=t+3$, subtract $\beta$ times (3) at $r-1$. Together with (2), this gives $a_{np^t}(Q_\Lambda)=12a_n\alpha^{t+3}\mathcal M$ for $t\ge k$. Applying the same formula at $t+b$ proves (1) at every retained Fourier index, including $p$-multiples. The $\Lambda_k$ are the defining finite group rings for bounded $\mathbf Z_p$-valued measures. Equality in every one implies equality in $\Lambda$ of the projected measure.

For any continuous scalar functional $\lambda_\alpha$ on the ordinary weight-two space with $\lambda_\alpha U=\alpha\lambda_\alpha$ and $\lambda_\alpha(\mathcal D_M f_{289,\alpha})=1$, write $\lambda_\alpha$ on an arbitrary overconvergent form for its ordinary projection followed by this functional. Such a functional exists on the direct sum of classical ordinary oldforms: choose the projection in the $f_{289}$-isotypic part away from the level and an oldspace functional with the displayed normalization. Equivalently the geometric trace of R1214 furnishes one. Since $\alpha$ has complex absolute value $\sqrt p$, $\alpha^b-1$ and $\alpha-\beta$ are nonzero. Equation (1) on each quotient gives in $\Lambda\otimes\mathbf Q_p$ the scalar identity
$$
 \lambda_\alpha\,\mathcal D_M B_\Lambda\big((\alpha+R)(\alpha-R)^{-1}f\big)
  =\frac{12\alpha}{\alpha-\beta}\mathcal M. \tag{4}
$$
Indeed $\sum_{i<b}\alpha^{b-1-i}R^i=(\alpha^b-1)(\alpha-R)^{-1}$. This shift is a finite combination of the actual old translates and the normalization has no undetermined period. On the fixed ray $Rf=f$, the unshifted factor is $12\alpha(\alpha-1)/((\alpha-\beta)(\alpha+1))$.

## 2. The two genuine ordinary CM factors

The maximal order in R1202 and R1205 is literally $\mathcal O_K\oplus J\mathcal O_K$, so both norms below are integral Fourier indices. The tame denominator $M$ cuts out residue classes and does not rescale either lattice.

At a weight character write $s$ for the exponent in $\langle x\rangle^s$. Decomposing the fixed two-coordinate selector into finitely many products of residue indicators shows $B_\Lambda(h)$ specializes to finite sums of
$$
 \Big(\sum_{p\nmid Nu}\phi(u)\langle u\rangle^s q^{Nu}\Big)
 \Big(\sum_{p\nmid Nv}\xi(v)\langle v\rangle^{-s}q^{Nv}\Big). \tag{5}
$$
The order of the $+$ and $-$ is for $\mathcal M$, i.e. $[u/v]$; the negative sign in R1207(4) was for the reversed product. Each factor is the full norm-$p$ depletion of a genuine ordinary CM family, of weights $1+s$ and $1-s$, respectively. One may take a common strict neighborhood of the ordinary modular curve over a sufficiently small closed weight disk about $s=0$, with $p$ fixed.

Here are the details of the tame labels. Since $p>3$, principal projection kills all six roots of unity. In a unary sum group the nonzero elements by the gcd ideal $(u,M)$. This is a divisor $\mathfrak d$ of $(M)$ and is principal, say $(d)$, since $K=\mathbf Q(\sqrt{-3})$ has class number one. Write $u=dx$. Its allowed residue is a function of units modulo $(M)/\mathfrak d$, supported on units, with $V_{Nd}$ and the analytic scalar $\langle d\rangle^{\pm s}$ outside the sum. Averaging that function over $\mu_6$ and Fourier expanding on the finite unit quotient reduces it to ray characters trivial on the global units. The convention also includes the modulus-one component. The normalized unary sum is then six times the sum on ideals prime to the indicated modulus and to $p$ of the ray character times $\langle x\rangle^{\pm s}$. A possible reduction of the ray conductor removes finitely many tame Euler factors by the usual old $V_\ell$ operators with analytic coefficients, using $V_{N\mathfrak l}$ for inert prime ideals. At the chosen prime first remove $(\pi)$ to obtain the ordinary CM theta branch. Its specialization at $s$ divisible by $p-1$, $s>0$, has infinity type $(s,0)$ and unit root $\chi(\bar\pi)\langle\bar\pi\rangle^s$. Full norm depletion is $1-V_p U$ on that family. The same family evaluated at the inverse universal weight gives $-s$ in the other slot. Its classical dense positive weights establish the normalization of the entire branch, including the specialization at weight one.

For the CM family see F. Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, §3.1 (3.2). Pilloni, *Overconvergent modular forms*, Proposition 6.2, p. 238, proves that every ordinary $p$-adic family is a family of overconvergent forms; the preceding comparison is over a fixed affinoid $W(t)$. Apply it separately to the two actual CM branches on a small closed disk about weight one, using its inverse pullback for the second slot. No étaleness or uniqueness of the ordinary component at weight one is required. The weight-one trivial ray specialization is the $p$-stabilized Eisenstein specialization of this same CM family, as also described explicitly in Bertolini–Darmon–Venerucci, *Heegner points and Beilinson–Kato elements*, §4.2. $V_p$ uses the canonical subgroup on a possibly smaller single strict neighborhood. Multiplication identifies the complementary weight sheaves with the fixed weight-two sheaf, so the derivative of (5) is a genuine overconvergent weight-two cusp differential. Both CM families are cusp families at dense weights bigger than one; hence their cusp constants vanish identically on the chosen disk, including its weight-one point. Tame shifts and further finite Fourier operators preserve this assertion. In the $\gamma$ coordinate the derivative of $B_\Lambda(h)$ is exactly $B(h)$ in R1207.

[Castella, §3](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf) · [Bertolini–Darmon–Venerucci, §4.2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/77.BDV/bdv-advances.pdf) · [V. Pilloni, *Overconvergent modular forms*, Ann. Inst. Fourier 63 (2013), 219–239](https://www.numdam.org/item/10.5802/aif.2759.pdf)

The finite group ring equalities (1) are formal tree identities, valid without any strict neighborhood uniform in the conductors of their characters. The weight-disk assertion concerns only a neighborhood of $s=0$ for the fixed study prime. At finite order characters, (1) is an exact product identity for the two original transforms. At $T=0$ it gives their original first jet after taking the derivative. An individual nontrivial finite-character value need not determine that jet. The argument proves the complementary-weight product identity without assuming any triple-product interpolation formula at the bad tame primes.

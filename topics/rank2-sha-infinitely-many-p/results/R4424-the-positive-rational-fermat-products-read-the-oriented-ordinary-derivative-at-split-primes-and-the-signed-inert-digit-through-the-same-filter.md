# R4424 — The positive rational Fermat products read the oriented ordinary derivative at split primes and the signed inert digit through the same filter

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-positive-rational-fermat-products-read-the-oriented-ordinary-derivative-at-split-primes-and-the-signed-inert-digit-through-the-same-filter.md)。以下保留全部证明正文。

# The positive rational Fermat products read the oriented ordinary derivative at split primes and the signed inert digit through the same filter

Let $q=19,37$, $F_q:x^3+y^3=q$, $K=\mathbf Q(\sqrt{-3})$, and $\delta=\sqrt{-3}$. Use the fixed positive rationals $B_q(m)$ of the [real norm sequence](../notes/2026-12-14-a-fixed-rational-norm-sequence-with-all-index-frobenius-congruences-for-the-original-fermat-digits-and-six-independent-shell-checks.md). In the fixed quaternion order write $\beta=a+bJ_0$, $N\beta=Na+Nb=qm$. At $q$ let $u=\nu(t_q)$ on a nonaxial projective kernel, using the marking and the perpendicular lower chart of the [oriented comparison](../notes/2026-12-14-an-oriented-congruence-between-the-original-rubin-derivative-and-the-quadratic-midpoint-from-the-exact-primitive-cm-projection.md). Put both $u,u^{-1}$ equal to zero on the discarded lines and at zero reduction. At $3$ put $\phi=\phi(\beta_3^{-1})$. Then $B_q(m)$ is the product of $(Na)^{2\phi(u+u^{-1})}$ on the active arrows for $m\equiv1\bmod3$, and is $1$ otherwise.

With $Z$ acting by backward shift in $j$, define one fixed polynomial and one positive rational reading for every prime $p$ and every $j\ge8$:
$$
 Q(Z)=(1-Z)^4(1+Z)(1-Z^3),\qquad
 C_q(p,j)=\prod_{i=0}^8 B_q(p^{j-i})^{[Z^i]Q(Z)}.
$$
Every $B_q(p^j)$ and hence $C_q(p,j)$ is a $p$-unit for all sufficiently large $p$. At split primes write $\pi=D(\mathfrak p)$ for the marked prime element given by the level-$27$ CM character, $\alpha=\bar\pi=p/\pi$ for the ordinary unit root. Let $m_{q,p}$ be the ordinary first derivative in the marked $\gamma$ coordinate of the [split-or-inert comparison](../notes/2026-12-14-the-same-six-global-fermat-products-detect-the-original-derivative-at-every-large-split-or-inert-prime.md). Put $\kappa=\nu((\pi/\alpha)_1)$ at the marked old prime over $q$, and $L_\kappa(Z)=1+Z+Z^2$ if $\kappa=1$, $(1-Z)^2$ otherwise. Then
$$
 \lim_{j\to\infty}\alpha^{-j}\log_p C_q(p,j)
  =-144 L_\kappa(\alpha^{-1})(1-\alpha^{-2})(1-\alpha^{-1})^2
       \frac{\log_p\gamma}{1-\pi/\alpha}\,m_{q,p}.                         \tag{1}
$$
At inert primes put $Q_p(c)=(c^{p-1}-1)/p\bmod p$. For the signed series and the true midpoint of the oriented comparison one has
$$
 Q_p(C_q(p,8))=-144\,U_{q,p}/p
       =144\,(\log_p\gamma/p)B'_{q,\mathrm{signed}}(0)\pmod p.             \tag{2}
$$
At split primes the scalar multiplying the original derivative in (1) is nonzero since $|\alpha|_\mathbf C=\sqrt p$. Thus bounded valuation along a subsequence of these rational logarithms implies finiteness of the entire usual $\Sha(F_q/\mathbf Q)[p^\infty]$, by the ordinary comparison. At inert primes a nonzero digit in (2) implies the same conclusion by the signed comparison. In both cases the rationals satisfy $|\log C_q(p,j)|\ll_q (j+1)p^{j/2}\log(2p^j)$ in the real embedding, by the cited real norm bound. A real log bound controls the ratio, and leaves the separate denominator height open.

## Removing powers from both coordinate norms at a split prime

For $p>q$ and $p$ split, let $E_j^+$ be the same positive product with $p\nmid NaNb$, and $E_j^-$ the correspondingly restricted norm-one product with weight $2\phi(u-u^{-1})/\delta$ and argument $b\bar a/(\bar b a)$. Put $e_j^\pm=\log_p E_j^\pm$. The former logarithm uses the rational embedding, the latter the marked completion. Write $M_j=[B_q(p^j)]$ in additive notation for the multiplicative group of positive rationals.

All active solutions of $Na+Nb=qp^j$ have $v_pNa=v_pNb=t\le j$. If the smaller valuation is below $j$ this follows by addition. If both are at least $j$, the two positive remaining norms after division by $p^j$ sum to $q<p$, so both are units. For each $t$ there is a bijection with pairs of indices $0\le r,s\le t$ and active unit-norm-at-$p$ arrows of norm $qp^{j-t}$ given by
$$
 a=\pi^r\alpha^{t-r}a_0,\qquad b=\pi^s\alpha^{t-s}b_0.
$$
The $3$-weight is fixed since both coordinate norms have been multiplied by $p^t$, a unit at $3$. The zero and axial conditions at $q$ are preserved and the upper kernel coordinate changes by $(\pi/\alpha)_1^{s-r}$. The lower formula has the same multiplier since the two scalings have equal norm. The sum of the rotated real color is $h_t(u_0+u_0^{-1})$, where $h_t=|\sum_{r=0}^t\kappa^r|^2$. If $Y_j$ is the signed mass with weight $2\phi(u+u^{-1})$ on the unit-norm-at-$p$ arrows, exact vanishing of the full mass in the real norm formula gives $\sum_{t=0}^j h_tY_{j-t}=0$ for every $j\ge0$. Since $h_0=1$, every $Y_j=0$. Thus the extra $p^t$ in $Na=p^tNa_0$ cancels within each separate shell. This proves that every $B_q(p^j)$ is a $p$-unit and, as global multiplicative identities,
$$
 M_j=\sum_{t=0}^j h_t[E_{j-t}^+],\qquad
 \sum_{t\ge0}h_t Z^t=\frac{1+Z}{D_\kappa(Z)},\qquad
 D_\kappa(Z)=
 \begin{cases}(1-Z)^3&\kappa=1,\\1-Z^3&\kappa\ne1.\end{cases}
$$
In particular for $j\ge8$ the ordinary logarithm of $C_q(p,j)$ is $(1-Z^2)^2L_\kappa(Z)e_j^+$. No logarithm of a uniformizer enters this identity.

## Comparison of the two oriented logarithms after ordinary projection

For every Fourier index $n$ use the preceding definitions of the $p$-restricted products at norm $qn$ and set their logarithms equal to zero for $n\not\equiv1\bmod3$. Denote the resulting two expansions by $G^+,G^-$. Let $\mathcal U$ mean the coefficient extraction at $p$ and $e=\lim_{h\to\infty}\mathcal U^{h!}$ the ordinary projector. We prove the exact characteristic-zero relation
$$
              (\mathcal U^2-1)^2 e\,(G^++\delta G^-/2)=0.                 \tag{3}
$$
Define four weight families $F_{v,\epsilon}(z)$ with $v=u,u^{-1}$ and $\epsilon=+,-$. Their $n$th coefficients on the indicated indices are sums of $2\phi\,v\langle a_\epsilon\rangle^z$ over the arrows with $p\nmid NaNb$, where $a_+=a$, $a_-=\bar a$ at the marked embedding and $\langle\,\rangle$ is the principal-unit part. In particular all coefficients and their first-order Taylor expansions are uniformly bounded in the $p$-adic Fourier sup norm. Exchanging $a,b$ inverts the kernel color (in either chart), preserves $\phi$ and preserves the double restriction. Termwise differentiation therefore gives
$$
 G^++\delta G^-/2=2\bigl(F'_{u,-}(0)+F'_{u^{-1},+}(0)\bigr).            \tag{4}
$$
Specifically the logarithm attached to $G^+$ is $\log a+\log\bar a$, while the signed sum for $G^-$ is $-2/\delta$ times the sum with weight $2\phi(u-u^{-1})$ and logarithm $\log a-\log\bar a$.

We describe the tame level before applying an ordinary projector. For positive integers $z$ divisible by $6(p-1)$ the powers in these sums are algebraic. Start with the marked degree-$z$ unary theta series and the weight-one unary theta series with reciprocal old character at $q$, as in the [full level-$27$ angular trace](../notes/2026-12-14-one-integral-angular-cm-difference-at-level-twenty-seven-reads-the-signed-original-rubin-derivative-on-a-single-classical-cm-line.md). On **each unary factor** impose $p\nmid N$ by its usual $p$-depletion. On a normalized good eigenform of weight $k$ this is $f-a_p(f)V_pf+\varepsilon(p)p^{k-1}V_p^2f$, with $V_pf(Q)=f(Q^p)$. Hence the two restrictions introduce only local translates at $p$. At $3$ take the original two $9\mid N$ extractions and the full-product term. At $q$ use the unnormalized trace of the product from level $27p^Cq$ to $27p^C$, for fixed $C$ large enough for these translates. In the factorized finite Weil model this trace acts on the $q$-Schwartz function and as the identity on the $p$-function. Equivalently the $q+1$ cosets may be represented with local components in the level subgroups at $3,p$ by integral lifting modulo $27p^Cq$. The upper kernel chart and the perpendicular lower chart give exactly $v$ after separately clearing the coordinate denominators by $\bar\lambda^z$ or $\lambda^z$, with $\lambda\bar\lambda=q$. These scalings are $p$-units preserving both coordinate-norm conditions. The zero matrix contributes zero even if $q\mid n$. The last $n\equiv1\bmod3$ filter uses translations by $j/3$ normalizing level $27$ at $3$ and integral at $p$. Thus the output is cuspidal at tame level $27$, trivial character, with the displayed Fourier coefficients at all indices. The trace and the clearing of denominators are performed separately at each weight before differentiation.

At all these weights the two orientations on the right of (4) have **zero projection on the whole representation** of $f_z=\theta(D^{z+1})$. In the upper chart the character on $a$ when $v=u$ is $C_+^{-1}$, where $C_\pm$ are the two conjugate old reductions; put $\eta=C_+/C_-$. With the negative harmonic, reindexing conjugate ideals changes this to $C_-^{-1}$ with positive harmonic. The low Hecke factors in the trilinear period are then $D$ and $D\eta^{-1}$ up to conjugation, with the central argument $1$ after the norm shift. The second is the character of $F_q$ and $L(D\eta^{-1},1)=0$. Simultaneous conjugation gives the other vanishing orientation. This is the old orientation computation cited above. Its application to all local vectors follows from the trilinear period formula: the central triple product is zero, hence the period with any local translates of the unary factors or the test in the $f_z$ representation is zero. Taking a trace, a finite linear combination of translates, or a differing denominator-clearing scalar preserves this assertion. See [Ichino, Theorem 1.1](https://doi.org/10.1215/00127094-2008-052).

For clarity we give the ordinary weight argument, including the possible collision of eigenvalues modulo $p$. Use [Hida, §1, (C1) and (C2)](https://www.math.ucla.edu/~hida/jamsOffP.pdf) at tame level $27$, with $\psi=\omega_p^2$, weight $2+z$ and trivial wild character. The ordinary algebra is finite free over the weight ring, and its weight-two specialization includes the actual operator $\mathcal U$. Raising the level at $p$ further with trivial character gives the same ordinary part: newforms of conductor exponent at least two have $U_p=0$, and extra old translates at these levels contribute only nilpotent quotients after retaining their ordinary line. At weight two the prime-to-$p$ old form is the unique level-$27$ form $f_0=\theta(D)$. It gives one ordinary eigenline of eigenvalue $\alpha$. Every remaining ordinary contribution is $p$-new at Iwahori level with $U_p^2=1$, also on its old tame translates. These are identities of operators in characteristic zero. In particular $\alpha$ is a simple root of the characteristic polynomial of multiplication by $\mathcal U$ on the full ordinary algebra. The full Hecke algebra and the cusp space are dual by the first Fourier coefficient, including bad Hecke operators.

Over a sufficiently small characteristic-zero weight disc at weight two, the simple-root factor splits by Hensel's lemma, since $\alpha\ne1,-1$. Its algebra summand has rank one. The explicit ordinary CM family fills it: at $z$ as above its eigenvalue is $\alpha^{z+1}=\alpha\langle\alpha\rangle^z$. On the complement, $\mathcal U^2-1$ specializes to zero as an operator. Hence it belongs to the parameter ideal on that summand. Its square belongs to the square of that ideal. After shrinking the disc, the quotient of this square by $z^2$ is bounded there. More explicitly, a finite set of Hecke monomials spans the algebra locally, so the quotient can be expressed using those monomials with bounded analytic coefficients. Good Hecke operators in this finite list and the bad coefficient extractions are bounded in the integral Fourier norm at the indicated positive classical weights. This provides bounds uniform as $z\to0$ with $p$ fixed. If one wants an integral separation by $\mathcal U$ already at the residual point, it suffices to omit $a_p(f_0)=\pm1$ at large split $p$. There are only $O(\sqrt X)$ such primes up to $X$, since $\pi+\bar\pi=\pm1$ and $\pi\bar\pi=p$. The small characteristic-zero disc proves (3) even at those primes.

For either orientation on the right of (4), its ordinary part at these positive weights has zero component in the rank-one summand. The preceding bound gives $\|(\mathcal U^2-1)^2 e F(z)\|=O(|z|_p^2)$. To justify taking the derivative in a common space, take the closure of the linear span of the bounded classical expansions for the integral Fourier sup norm. On its classical subspaces coefficient extraction is power bounded, its factorial powers converge to $e$, and its powers on the nonordinary summands tend to zero. By uniform approximation the same limits hold strongly on the closure, including the difference quotients converging to $F'(0)$. Letting $z=6(p-1)p^h\to0$, first at order zero, then after dividing by $z$, proves (3) via (4). Squaring the annihilator of the two $p$-new signs retains the contribution of weight differentiation in these summands.

## Reading the two limits

For a bounded expansion $H$ write $h_j=a_{p^j}(H)$. The operator $(1-Z^2)^2 h_j$ equals the first coefficient of $\mathcal U^{j-4}(\mathcal U^2-1)^2H$. Hence (3) and convergence on the nonordinary part imply
$$
          \lim_{j\to\infty}\alpha^{-j}(1-Z^2)^2
                  (e_j^++\delta e_j^-/2)=0.
$$
The two-endpoint calculation of the split-or-inert comparison gives $(1-Z^2)e_j^-=(1-Z)^2F_j+O(p^{j-2})$ and
$\lim\alpha^{-j}F_j=(288/\delta)(\log_p\gamma)m_{q,p}/(1-\pi/\alpha)$. Every fixed backward shift multiplies this normalized limit by the corresponding power of $\alpha^{-1}$. Applying $L_\kappa(Z)$ and the exact positive convolution proves (1).

For inert $p>q$, the even-index ratios $B_q(p^{2i})/B_q(p^{2i-2})$ are $p$-units by the real norm formula, the initial value $B_q(1)$ is a unit, and odd-index values equal $1$. The even part of $Q$ is $1+2Z^2-2Z^6-Z^8$. In (2) the Fermat quotient of each ratio above equals $-144(U_{q,p}/p)a_{p^{2i-2}}(f_0)$ modulo $p$, using the [passive normalization](../notes/2026-12-14-the-passive-zonal-theta-series-calibrates-the-ramified-hecke-generator-and-both-signed-fermat-digits.md). Only $i=1$ survives since $a_p(f_0)=0$ and $a_{p^2}(f_0)=-p$. The four even coefficients have sum zero, with coefficient $-1$ on the initial value at $j=8$. This proves (2), with its sign fixed by the stated oriented comparison. The nonvanishing needed for infinitely many different primes remains open.

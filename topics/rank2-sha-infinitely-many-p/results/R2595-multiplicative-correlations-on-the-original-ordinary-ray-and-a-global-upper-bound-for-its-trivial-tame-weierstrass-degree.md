# R2595 — Multiplicative correlations on the original ordinary ray and a global upper bound for its trivial-tame Weierstrass degree

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-multiplicative-correlations-on-the-original-ordinary-ray-and-a-global-upper-bound-for-its-trivial-tame-weierstrass-degree.md)。以下保留全部证明正文。

# Multiplicative correlations on the original ordinary ray and a global upper bound for its trivial-tame Weierstrass degree

Take the original degree-ninety physical section $C=s_{225}$ on $E_1:y^2=x^3+1$, normalized by $C(z)=35z^6+O(z^{12})$. Let $p$ be a sufficiently large split ordinary prime of $K=\mathbf Q(\sqrt{-3})$. Use the [original opposite-ray algebraic masses](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) at the native place $\pi$ and put $a=\bar\pi$. A primitive $Q_h\in E_1[a^h]$ gives
$$
 c_h(x)=C_a([x]Q_h),\qquad
 \mu_{\pi,C}(x+p^h\mathbf Z_p)=e_\pi^h c_h(x),\qquad e_\pi=\eta_\pi/a .
$$
Write $\Delta=\mu_{p-1}$, $g=1+p$, $N=p^h$, $D=p^{h-1}$. The actual tame sums without the common Euler scalar are
$$
 b_h(j)=\sum_{t\in\Delta} c_h(tg^j),\qquad j\bmod D.
$$
Let $\lambda$ be the first unit coefficient index of the actual trivial-tame target Mellin series $U_\pi(X)$ in generator $g$. The two conjugate places have the same $\lambda$ by the rational normalization and Igusa dilation. It is finite by the [unit theorem](../notes/2026-12-10-every-sufficiently-deep-ordinary-tame-cylinder-of-the-original-section-is-a-unit.md).

**Theorem.** At every $h\ge2$ at which some genuine character of exact wild order $D$ has nonzero target evaluation,
$$
 \lambda\le
 \begin{cases}
   (5/8+o(1))\varphi(p),& h=2,\\
   (1/2+o(1))\varphi(p^{h-1}),& h\ge3 .
 \end{cases}                                                        \tag{1}
$$
The error tends to zero with $p$ uniformly in the displayed ranges. A degree exceeding the first threshold forces every order-$p$ wild period on the original trivial tame branch to vanish in characteristic zero. Unconditionally, for all sufficiently large ordinary $p$,
$$
                  \lambda\le (1/2+o(1))p^2(p-1).                      \tag{2}
$$
These estimates bound the full residual degree, including all noncentral roots in the open disk.

## A multiplicative correlation on the finite CM ray

Work at any complex embedding. The finitely many old conjugates and both orientations have uniform constants. A change of primitive labeling permutes the unit indices in the correlation below. Write $U_x=c_h(x)$ in a labeling by $x/\rho$ on the normalized lattice $\mathcal O_K$, where $\rho$ is the appropriate CM prime power of norm $N$. Put $d_0=90$. For a scalar $t$ prime to $p$ define
$$
 {\cal L}_t=\{(A,B)\in\mathcal O_K^2:
     B\equiv tA\bmod\rho,\quad A\equiv tB\bmod\bar\rho\},
 \qquad H_t=\min_{(A,B)\in{\cal L}_t\setminus\{0\}}\max(|A|,|B|).
$$
Then
$$
 \left|\frac1N\sum_{x\bmod N} U_x\overline{U_{tx}}\right|
                \ll N^{-1/2}+H_t^{-1}.                               \tag{3}
$$

The [two conjugate translation lattices](../notes/2026-12-10-the-two-dimensional-ordinary-ray-bound-from-the-two-conjugate-translation-lattices.md), equations (3) and (4), give the exact Fourier expansion of $U_{x+s}\overline{U_x}$. Choose the small representative $R_s$ of $s\bmod\rho$ in a parallelogram of diameter $O(\sqrt N)$. The terms have frequencies $k_{s,m}\bmod N$, $m\in\mathcal O_K$, and absolute coefficients at most $b_m$ for a fixed summable family. They satisfy
$$
 \sqrt{-3}\,k_{s,m}\equiv\bar m\bar\rho-d_0\bar R_s\bmod\rho .
$$
This formula retains the quadratic torsion phase by Fourier expanding the smooth translated product in its periodic frame. Both $|U_x|$ and $\sum b_m$ are uniformly bounded. Express the squared mean of $U_x\overline{U_{tx}}$ by averaging its correlations over all additive shifts $s$. Orthogonality in $x$ forces $k_{s,m}=t k_{ts,n}\bmod N$. Hence $A=R_s,B=R_{ts}$ obey $B=tA\bmod\rho$ and
$$
                  d_0(A-tB)=(m-tn)\rho\bmod\bar\rho .
$$
For fixed $m,n$ these give one affine coset of the lattice since $p\nmid d_0$. Each $s$ determines a distinct pair in a box of radius $O(\sqrt N)$.

The homogeneous conditions give $B=\gamma A\bmod N\mathcal O_K$ with $\gamma=t\bmod\rho$, $t^{-1}\bmod\bar\rho$. The determinant ideal is $N\mathcal O_K$ and $H_t\ll\sqrt N$ by Minkowski in real dimension four. Choose a shortest vector $v$. It is primitive in this module over the Euclidean ring $\mathcal O_K$. For differences $w$ of points in the box, $\det(v,w)$ is a multiple of $N$ of size $O(H_t\sqrt N)=O(N)$, giving $O(1)$ possibilities. For each value the differences lie in a translate of $\mathcal O_K v$ and number $O(1+N/H_t^2)$. After division by $N$ and summation of the two Fourier majorants this proves (3). Removing nonunit $x$ from (3) costs $O(1/p)$.

## Counting short rotations in the full tame group

For $t\in\Delta\bmod N$ and $H_t\le H<p/3$, the shortest vector in (3) yields
$$
          r=\epsilon\bar V/V\equiv t\bmod\rho,\qquad
          (V,\bar V)=1,\quad |V|\le H,\quad \epsilon\in\mu_6.        \tag{4}
$$
Indeed the two entries have congruent quadratic norms modulo $N$ since $\gamma\bar\gamma=1\bmod N$. Their norms, both $<p^2/9\le N/9$, are equal and neither entry is zero. Remove their common generator $\kappa$. Two coprime Eisenstein integers of equal norm are $V$ and $\epsilon\bar V$ by unique factorization. Both $\kappa$ and $\bar\kappa$ times $\epsilon\bar V-tV$ vanish modulo $\rho$, the latter identity by conjugating the second original congruence. Since $|\kappa|<p$, at least one multiplier is a unit there. This proves (4) at the full modulus and forces $V$ to be a unit there.

Let $M(H)$ count those $t$. For every fixed positive integer $k$,
$$
 M(H)\ll_k p^{o(1)}
          \big(p^{1/k}+H^2p^{-(h-1)/k}\big),\qquad M(H)\ll H^2.     \tag{5}
$$
Select one rotation for each residue. Orient each pair of conjugate split primes independently with equal probability. Every selected denominator $V$ involves at most $O(\log p/\log\log p)$ distinct rational primes, in one orientation each. Some choice retains at least $M(H)p^{-o(1)}$ of the rotations. Their $k$-fold products have no cancellation of numerator and denominator ideals. Up to a bounded number of units per factor, the ordered factorization of a resulting denominator is bounded by the divisor bound $p^{o(1)}$ since its norm is at most $H^{2k}$. This uses the multiplicative counting argument of [squarefree angular inversion](../notes/2026-12-11-minimal-analytic-rank-beyond-bounded-index-by-an-exact-squarefree-angular-inverse.md).

Every product has height at most $H^k$ in (4) and one of the same $p-1$ tame residues. For a fixed unit and residue, two distinct primitive directions $V_1,V_2$ have $\bar V_1 V_2-V_1\bar V_2$ divisible by $\rho$. Being purely imaginary, it is divisible by $\bar\rho$ as well. Its absolute value is at least a fixed positive constant times $N$. Directions modulo sign in the box $|V_i|\le H^k$ therefore have angular separation $\gg N/H^{2k}$ when distinct. This gives $O(1+H^{2k}/N)$ directions per residue and old unit. Comparing with the lower product count proves (5). The last bound there follows by counting $V$ directly.

Set $\eta_2=1/4$, $\eta_h=0$ for $h\ge3$. Then
$$
 \sum_{t\in\Delta}\left|\frac1N\sum_{p\nmid x}U_x\overline{U_{tx}}\right|
                         \ll_\varepsilon p^{\eta_h+\varepsilon}.      \tag{6}
$$
The $N^{-1/2}$ and $1/p$ terms of (3) cost $O(1)$ after summing. The $t$ with $H_t\ge p/3$ also cost $O(1)$. For a dyadic shell with upper endpoint $H=p^x$ below this cutoff use (5) and $M(H)\le p$. For $x$ below fixed small $\varepsilon$ the $H^2$ bound suffices. When $h=2$, the bound for $M(H)/H$ with fixed $k$ is $p^{|x-1/k|+o(1)}$. Every $x\in[\varepsilon,1]$ is within $1/4$ of some $1/k$ with $k$ bounded in terms of $\varepsilon$. When $h\ge3$ choose $k=\lceil 1/x\rceil$, so $1/x\le k\le(h-1)/x$. Both exponents $1/k-x$ and $x-(h-1)/k$ are nonpositive. Summing the shells and adjusting $\varepsilon$ proves (6) uniformly in $h$.

Expanding the actual squares of the tame sums gives
$$
  \sum_{j\bmod D}|b_h(j)|^2\le N p^{\eta_h+o(1)}.                   \tag{7}
$$
The notation $p^{o(1)}$ means a bound by $C_\varepsilon p^\varepsilon$ for every fixed $\varepsilon>0$.

## Isolating only the top wild digit at both study places

Write $d=p^{h-2}$, so $D=pd$. Pick a primitive $\zeta_p$ and form the algebraic numbers
$$
 W(j,c)=\sum_{k=0}^{p-1}\zeta_p^{ck} b_h(j+dk),\qquad
                 0\le j<d,\quad 1\le c<p.                           \tag{8}
$$
At every complex embedding (7) and Parseval on the top subgroup give
$$
 \frac1{d(p-1)}\sum_{j,c}|W(j,c)|^2
                   \ll p^{2+\eta_h+o(1)}.                            \tag{9}
$$
A nonzero primitive character evaluation implies some nonzero (8), since an exact-order-$D$ character acts nontrivially on the top subgroup. Then all of (8) are nonzero. The division Galois group over $K$ realizes all scalars modulo $p^h$. Its order is at most $\varphi(p^h)$ by CM and its local degree at $(a)$ is at least this large from the valuation $1/\varphi(p^h)$ of the primitive Néron parameter. This remains valid over the fixed old field after excluding its ramified primes. The tame sums are defined over the fixed field of the tame part, a $p$-extension, disjoint over the old base from the extension adding $\zeta_p$ of degree $p-1$. Thus Galois shifts $j$ transitively and independently permutes $c\ne0$. A carry on reducing $j$ modulo $d$ multiplies (8) by a root of unity.

At the native place the mass polynomial $\sum_{r<D}e_\pi^h b_h(r)Z^r$ is the image of $U_\pi(Z-1)$ modulo $Z^D-1$. Reduce in characteristic $p$. The group algebra is free on $1,Z,\ldots,Z^{d-1}$ over the subalgebra in $Z^d$. As $(Z-1)^d=Z^d-1$, each polynomial for the top digit is divisible modulo $p$ by $(Z^d-1)^{\lfloor\min(\lambda,D)/d\rfloor}$ in that subalgebra. Evaluating an integral lift at $Z^d=\zeta_p^c$ and using the native unit $e_\pi$ gives
$$
 v_\pi W(j,c)\ge s-\frac1{p-1},\qquad
                    s=\min\{1,\lambda/\varphi(D)\}.                  \tag{10}
$$
In the zero-polynomial case one can use the lower bound one directly. The estimate holds at every conjugate prime over $(\pi)$.

At $(a)$ take the primitive $\xi$ of order $p^h$ corresponding to $Q_h$ in the connected Igusa coordinate. Mark $\zeta_p$ as a power of $\xi^{p^{h-1}}$. Expand (8) by
$$
 c_h(tg^r)=\int_{\mathbf Z_p}\xi^{tg^r x}\,d\mu_{a,C}(x).
$$
Here $g^d=1+u p^{h-1}\bmod p^h$ with $u$ a unit. Summing in $k$ gives zero unless $tg^jx\bmod p$ is a specified nonzero residue determined by $c,\zeta_p,u,\xi$. For each unit $x$ there is exactly one such $t\in\Delta$, and no nonunit contributes. Consequently, for its fixed Teichmüller residue lift $t_c$,
$$
                  W(j,c)=p\int_{\mathbf Z_p}
                     \xi^{\,t_c g^j g^v}\,d\nu_a(v),                 \tag{11}
$$
where $v=\log\langle x\rangle/\log g$ and $\nu_a$ is the full trivial-tame Mellin measure of the original unit restriction.

For any $t\in\mathbf Z_p^\times$ the integral series $\int (1+T)^{tg^v}d\nu_a(v)$ has first reduced degree exactly $p\lambda$. Indeed at index $pk+r$, $0\le r<p$, its integrand modulo $p$ has Mahler degree at most $k$ by the triangular Lucas digit calculation of [the opposite ramification formula](../notes/2026-12-12-the-exact-opposite-ramification-of-the-genuine-tame-masses-and-the-depth-two-test-for-the-original-ordinary-derivative.md). At $r=0$ its top coefficient is $(t\bmod p)^{s_p(k)}\ne0$, with $s_p(k)$ the sum of the base-$p$ digits. Since $v_a(\xi-1)=1/\varphi(p^h)$ and the coefficient ring is unramified, (11) gives
$$
                          v_a W(j,c)\ge 1+s.                           \tag{12}
$$

A fixed integer clears the denominators of all $c_h(x)$ away from the two study places, by the integral model bound of the opposite-ray theorem. The same holds for (8). Apply the product formula in a common field to the nonzero (8) and average. In (10) and (12) the weights of the two native primes over $\mathbf Q$ are each $1/2$. At infinity (9) and the arithmetic-geometric mean bound the averaged logarithm by $(1+\eta_h/2+o(1))\log p$. The fixed denominator costs $O(1)$. We obtain
$$
        \left(\frac12+s-\frac1{2(p-1)}\right)\log p
                     \le (1+\eta_h/2+o(1))\log p .
$$
In particular $s<1$ for large $p$. Substitution of $s=\lambda/\varphi(D)$ proves (1).

## An unconditional layer and the remaining principal zero

At $h=4$ the primitive pure wild characters have kernel of order $p-1$ on $(\mathcal O_K/p^4)^\times/(\mathbf Z/p^4)^\times$. Their pullbacks retain this kernel since the ratio of the two split coordinates identifies that angular group with $(\mathbf Z/p^4)^\times$, and a pure wild character kills the old sextic mark. The arithmetic Hecke character of $E_{225}$ times such a twist has the original old conductor and full new conductor at both primes above $p$. Its sign is $+1$. Indeed the original sign is $+1$. The unramified twist factors at paired split old primes cancel since the old conductor is $(90)$, while a conjugation-fixed old ideal acts trivially under the odd-order anticyclotomic character. At the two new split places the original unitary unramified parameters are inverse, their equal conductor powers cancel, and the product of the Gauss root numbers for the twist and its inverse is its value at $-1$, equal to one. The infinite component is unchanged.

The [minimal analytic rank theorem](../notes/2026-12-11-minimal-analytic-rank-beyond-bounded-index-by-an-exact-squarefree-angular-inverse.md) applies with $P=p^4$ and any fixed $1/4<\delta<1/3$, giving a nonzero central value. The [actual ordinary angular convolution square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) and the nonzero ramified interpolation factors then give a nonzero primitive evaluation of the unary measure itself. Substitution in (1) proves (2).

The bounds leave room for a multiple unshifted central zero. Proving nonvanishing of the original first derivative for infinitely many different ordinary primes remains open.

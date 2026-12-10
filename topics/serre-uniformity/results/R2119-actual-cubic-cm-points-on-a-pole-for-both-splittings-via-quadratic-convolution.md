# Actual cubic CM points on a pole for both splittings via quadratic convolution

**Proved.** Let $E/\mathbf Q$ be non-CM with $J=j(E)\notin\mathbf Z$ and a genuine exceptional prime $p>37$. Use the following sufficient restrictions on the **level alone**, where $\epsilon=\chi_{-3}(p)$:
$$
 \begin{array}{c|c|c}
 \epsilon & L & \text{inequality}\\ \hline
 -1&2^{\omega(p+1)} & p>2^L(L+2)\\
 +1&2^{1+\omega((p-1)/2)} &\sqrt p>2^L(L+2).
 \end{array}                                                     \tag{A}
$$
For $M=\mathbf Q(\sqrt{-3})$, $O=\mathcal O_M$, $A:y^2=z^3+1$, take the half orbit of [the rotation-independent comparison](R2119-removing-the-actual-rotation-field-from-the-large-cusp-cm-comparison.md). Its $\theta$ has order $p+1$ or $(p-1)/2$ respectively and $\theta(\zeta_3)=\zeta_3^{-1}$. Put $\Xi_\theta=\theta(\psi_A\bmod p)$. Take $x=J^{-\epsilon}$, and also $x=U^{-\epsilon},V^{-\epsilon}$ if the binary sign field is $M$, with $J=27UV,\ U+V=16$.

Then for **every** such $\theta$ and each indicated $x$, the evaluation of the actual cusp-adjusted marking on the projected CM maps of that comparison has nonzero image in
$$
      \big(A(M(A[6p],E[6]))\otimes_O\overline{\mathbf Q}\big)
                                [\kappa_x\Xi_\theta^{-1}].         \tag{B}
$$
Here nonzero image means that some projected map has nonzero evaluation, with exterior coefficients in the chosen CM embedding. In particular there is no size, support, sign or actual rotation-field hypothesis in (B). All sufficiently large $p$ outside a set of $O(X/(\log X)^{1+c})$ primes up to $X$ satisfy (A), for an absolute $c>0$.

Consequently with the exact $R_x,w_x$ of [the cubic-support theorem](R2119-a-cubic-support-bound-for-the-actual-invariant-independent-of-the-rotation-field.md), for every $\eta>0$ we have
$$
                w_x=+1\quad\Longrightarrow\quad
                   p\ll_\eta (1+R_x)^{1+\eta}.                    \tag{C}
$$
If $w_x=-1$ and $p>c_\eta(1+R_x)^{1+\eta}$, the space in (B) has dimension exactly one and the evaluated maps span it. The latter conclusion does not exclude $p$.

## 1. Quadratic convolution at an inert reference prime

Retain the nonsplit-reference notation and norm-circle factorization of [the original pole theorem, §§1–2](R2119-a-cubic-support-bound-at-one-actual-pole-without-an-archimedean-threshold.md). In particular $n=p+1$, $H=\ker(N:\mathbf F_{p^2}^\times\to\mathbf F_p^\times)$, $k=\overline{\mathbf F}_q$, $e(x)=\zeta_p^x$, $Nk_0=Db^2/4$ is nonsquare, and $\delta$ is the quadratic character of $H$. Here $q$ is the original pole characteristic, so $q\ge2p-1$. Put
$$
                  L=2^{\,\omega(n)}.
$$
Whenever $p>2^L(L+2)$, at least one primitive character in the specified cubic half has nonzero toric first coefficient in $k$ at the actual $T,U,b,q$.

Write $f(t)=e(\mathrm{Tr}(k_0t))$. The norm-circle factorization and its inverse symmetry show that a failure would force $\sum_{t\in H}\nu(t)f(t)=0$ for every primitive $\nu$ of $H$ if $4\mid n$, or for every character pulled back from a primitive character of $H/\{\pm1\}$ if $2\parallel n$. In either case the vanishing persists after convolution in the group $H$ with any function.

For $z\in\mathbf F_{p^2}$ convolve with $s\mapsto\delta(s)e(\mathrm{Tr}(zs))$. The resulting function is
$$
 F_z(t)=\sum_{s\in H}\delta(s)e(\mathrm{Tr}(C_t s)),
                 \qquad C_t=z+\bar k_0/t .
 \tag{1}
$$
Indeed the original $f(t/s)$ contributes $e(\mathrm{Tr}(\bar k_0s/t))$. We claim that for $C_t\ne0$, $F_z(t)$ is nonzero in $k$ if and only if $C_t$ is a square in $\mathbf F_{p^2}^\times$.

To check the claim, let $\chi$ denote the Legendre character of $\mathbf F_p^\times$, extended by zero. If $NC_t$ is nonsquare, the involution $s\mapsto(\bar C_t/C_t)/s$ preserves the trace but changes $\delta(s)$ by $\delta(\bar C_t/C_t)=\chi(NC_t)=-1$. Thus (1) is zero, since $q$ is odd. If $NC_t=u^2\ne0$, then $r=C_t/u\in H$. Shifting $s$ by $r$ leaves, up to the unit $\delta(r)$,
$$
     \sum_{s\in H}\delta(s)e\big(u(s+s^{-1})\big).
$$
The weighted count at trace $x\in\mathbf F_p$ is
$$
             \sum_{s+s^{-1}=x,\ s\in H}\delta(s)=\chi(x+2)-\chi(x-2).
 \tag{2}
$$
For $x\ne\pm2$ there are $1-\chi(x^2-4)$ points and each contributes $\chi(x+2)$, by $\chi(N(1+s))=\delta(s)$. At $x=2,-2$ the single terms are $1,\delta(-1)=-\chi(-1)$, also as in (2). Fourier transformation over the original $\mathbf F_p$ gives
$$
     \delta(r)\,\chi(u)\,G(\chi)\big(e(-2u)-e(2u)\big)
$$
for (1), where $G(\chi)^2=\chi(-1)p$. This is nonzero because $4u\ne0$, $e$ has exact order $p$, and $q\ne p$. Finally $\chi(NC_t)$ is precisely the quadratic character of $C_t$ in $\mathbf F_{p^2}$. This proves the claim without a comparison of complex absolute values.

If $4\mid n$, take $G=H$. The missing primitive support of $F_z$ forces
$$
                 \prod_{\ell\mid n}(1-R_{r_\ell})F_z=0
$$
for every $z$, where the product is over distinct primes, $r_\ell$ generates $G[\ell]$, and $(R_rF)(t)=F(rt)$. This follows by diagonalizing translations over $k$, where $n$ is invertible. Evaluating at $1$ gives a sum of $L$ values $F_z(c)$ with coefficients $\pm1$ and distinct $c\in H$, by coprimality of the subgroup orders.

If $2\parallel n$, take $G=H/\{\pm1\}$, and use $F_z(t)+F_z(-t)$ on $G$. It misses all the primitive Fourier coefficients of $G$, so the product over the distinct odd primes $\ell\mid n$ again kills it. In the expansion, lifting every product of translations to $H$ and using its two signs gives exactly $L$ distinct $c\in H$, each with coefficient $\pm1$. In both cases we therefore have
$$
                       \sum_{c\in\mathcal C}\varepsilon_c F_z(c)=0
                       \qquad(z\in\mathbf F_{p^2}).
 \tag{3}
$$

Fix one $c_0\in\mathcal C$. Choose $z$ with exactly $z+\bar k_0/c_0$ a nonzero square in $\mathbf F_{p^2}$ and with all the other $z+\bar k_0/c$ nonsquares. Indeed, expand the standard product of the $L$ factors $(1\pm\chi_{p^2}(z+\bar k_0/c))/2$ and sum over $z$. The empty term is $p^2/2^L$. The complete quadratic character sum for a subset of size $j\ge1$ is bounded by $(j-1)p$, by the Weil bound over $\mathbf F_{p^2}$ applied to a polynomial of $j$ distinct roots. The sum of all errors has absolute value at most $Lp$, and deleting the $L$ roots costs at most $L$. The assumed inequality gives a positive count. By (1)–(2), (3) then contains exactly one nonzero term in $k$, a contradiction.

## 2. The same evaluation in the point module

For the split reference use [the principal-series pole proof, §§1–2](R2119-the-split-reference-cubic-support-bound-at-every-original-pole.md), which gives the same unit assertion in the second range of (A). We spell out why the result concerns actual evaluations including at negative root sign.

Fix one row $x$. The projected spaces of maps on the full marking curve are carried to one another by exterior coefficient conjugation over $M$, transitively on the specified half orbit, by the period computation of the rotation-independent comparison. Conjugation of a map in this assertion acts on its coefficients only, so vanishing of all evaluations on the same marking for a single parameter implies it for the entire half orbit. The physical low lines are defined over $M$ in the finite representation, and the full $p$-normalizer fixes the torus line. Thus evaluations belong to (B) by the normalizer descent in §4 there. These are the algebraic parts of that proof and require no archimedean estimate.

At any actual pole the adjusted point differs from the point minus its Tate cusp by torsion. Under the assumed vanishing, the integral homomorphisms spanning the descended space therefore take this difference to torsion, even without knowing the rank of the ambient point module. The formal logarithm argument in §6 of the original pole theorem applies: each chosen differential has integral expansion there, $v_q(t)\ge1/6$ and its integral is zero. But by §1 here or the split proof the projected seed has unit first coefficient for some member of this half orbit, including the low factor $1$ or $1/2$. Its integral cannot vanish. This proves (B).

For (C) use the positive average and the modular rank-zero argument of the cubic-support theorem. For negative sign use instead the derivative average (9)–(10) and rank-one deduction of [the primitive-orbit proof, §3](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md). The averaging groups and exclusions for these $\Xi_\theta$ are exactly those verified in the cubic-support theorem. The split modification deletes only the two nonunit axes already absent from the ideal sum. In particular the derivative weight $E_1(uN\mathfrak a)$ on the remaining lines has the identical estimate (9), the same $O(\sqrt{C_x/p})$ off-line bound, and the same rational-axis main term in (10), of size $\gg\log p/(1+\log\log(3C_x^2))$ for $C_x\asymp R_x$ in the stated range. A member has nonzero central derivative. The induction has trivial nebentype and the quadratic self-twist, so the indicated point-space dimension is one in that CM embedding for every conjugate, by the cited rank-one deduction. The field in (B) contains the field of the finite character: the Kummer factors are the actual marked low characters. Together with (B) this proves the spanning assertion.

## 3. Counting the omitted levels

Here is a direct upper bound needing only Brun–Titchmarsh. Put $Y=\log\log X$, $r=\lfloor Y/25\rfloor$ and $z=X^{1/(3r)}$, for large $X$. For either choice of sign, write $W(p)$ for the number of distinct prime divisors $\ell\le z$ of $p\pm1$. At most $3r$ others occur since $z^{3r+1}>X+1$. If $\omega(p\pm1)>1.3Y$, then $W(p)-r\ge1.14Y$. On the other hand
$$
 \sum_{p\le X}\binom{W(p)}r
 \le \frac{4X}{\log X}\frac1{r!}
                   \left(\sum_{\ell\le z,\ \ell\ {\rm prime}}
                                      \frac1{\ell-1}\right)^r
 \le \frac{4X}{\log X}\frac{(Y+O(1))^r}{r!}.
$$
Indeed each product $d$ of $r$ distinct selected primes is at most $X^{1/3}$ and $p\equiv\mp1\bmod d$. Apply the Brun–Titchmarsh bound $2X/(\varphi(d)\log(X/d))$ (H. Montgomery and R. Vaughan, *The large sieve*, Mathematika 20 (1973), pp. 119–134), then the Mertens estimate for reciprocal primes. Each exceptional $p$ contributes at least $(1.14Y)^r/r!$. Thus the exceptional count is $O(X/(\log X)^{1+c})$, for example with $c=1/500$.

For $p\ge\sqrt X$ outside these exceptional sets we have $L\le2(\log X)^{1.3\log 2}=o(\log p)$ in (A), so both numerical conditions are met in their respective cases. The smaller primes are absorbed in the same error. This proves the count. It concerns prime levels, not the relative density among unknown exceptional primes of elliptic curves. Even (B) on every level would leave the unbounded supports and the negative-sign rank-one problem.

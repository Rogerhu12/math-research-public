# R1378 — 原 CM 截面的精确三阶接触及全部好约化类型的邻权

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-exact-cubic-contact-and-the-adjacent-original-central-weight-at-all-good-types.md)。以下保留全部证明正文。

# The exact cubic contact of the original CM section and its adjacent weight at every good reduction type

Let $D:y^2=x^3-648$, $d=-648$, $K=\mathbf Q(\sqrt{-3})$, and use the original primitive conductor $f=72$, Hecke character $\phi((b))=\epsilon(b)b$, period $\Omega>0$ and differential $\omega=dx/(2y)$. There is a nonzero value at a fixed low weight on the same original tame section:
$$
 H_D(3)=2^5 3^9=629856,\qquad
 F_D(t)=-\frac{t^3}{559872}+O(t^6).                                 \tag{1}
$$
Here $F_D(t)$ is the reduced-zeta sum on the marked family $y^2=x^3+tx+d$. In particular its zero has exact order three at the original CM point. This gives a second family of nonzero diagonal coefficients on the same curve, with computable valuations at every sufficiently large inert or split prime. Its finite angular character at the study prime is shifted by three.

For $m\ge0$ divisible by three, write
$$
 H_D(m)=6m!\,(2\pi/\sqrt3)^m\,\frac{72}{\Omega^{2m+1}}\,
             L_K(\phi^{2m+1},m+1).
$$
Indeed $2m+1\equiv1\bmod6$, so the original character on all tame marks is exactly $\epsilon^{-1}$ in the lattice sum. Both $\phi^{2m+1}$ and $\phi$ have primitive conductor $(72)$. The total degree $2m$ has positive Taylor sign, including when $m$ is odd. The argument grouping all six generators of an ideal in [the two-slot formula](../notes/2026-12-08-the-supersingular-two-slot-reduction-of-the-actual-high-central-hecke-values.md) applies unchanged. Equivalently the formula for the horizontal deformation of that full lattice sum in [the signed weight comparison, (6)](../notes/2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md) uses $\overline z^m/z^{m+1}$ with these same old weights, so
$$
 H_D(m)=m![s^m]A(t(s))F_D(t(s)),\qquad s=B(t)/(6dA(t)).
                                                                    \tag{2}
$$
The argument needs $3\mid m$, which suffices for the angular character identity. It does not impose an inert signed specialization at weight three.

## The fixed low coefficient

The real-period proof and integral rounding lattice are given explicitly in [the weight-26 certificate](../notes/2026-12-08-an-exact-weight-twenty-six-central-value-and-the-usual-thirteen-primary-group.md). At $m=3$ the same proof simplifies. In its notation $P_3=(\partial+a)^4 1/4$, since $[z^s]z/\sigma(z)=0$ for $1\le s\le4$. Therefore $4\partial^3P_3$ is integral of weighted degree seven in $(a,x,y)$, including the constant $d$ with weight six if the equation is used. For $L=72^2$, all three $La_T,L^2x_T,L^3y_T$ are algebraic integers. CM reciprocity on the complete primitive row shows the old sum is in $K$, as $\epsilon(\epsilon(b)b)=1$ on all good ideals. Its primitive complex value is real. Thus
$$
                4\,72^{14}H_D(3)\in\mathbf Z .
$$
The real lattice generator is $\Omega=\mathrm B(1/6,1/2)/(3\cdot648^{1/6})$ as in that certificate.

The associated newform $\theta(\phi^7)$ has weight eight, trivial nebentypus and level 15552. The [integer-interval certificate](../scripts/check_eminus648_cubic_cm_contact.py) computes the good prime coefficients from the power-sum recursion on the two roots for $D$ and removes the two bad primes. The Fricke-point value is strictly between $-268008$ and $-268007$, so the root number is $+1$. With $u=2\pi/\sqrt{15552}$ and $P(x)=\sum_{j=0}^3 x^j/j!$, the completed Mellin integral gives
$$
      L_K(\phi^7,4)=2\sum_{\ell\ge1} a_\ell\,\ell^{-4}e^{-u\ell}P(u\ell).
$$
The notation $a_\ell$ here includes all indices. The CM Euler factors give $|a_\ell|\le2\ell^4$. With $J=3001$, both positive tail majorants have successive ratio at most $e^{-u}/(1-4/J)<1$. The first omitted terms are bounded by $2J^4 e^{-uJ}$ and $2e^{-uJ}P(uJ)$, respectively, before the outer factor 2 for the Mellin integral. The certificate uses the same outward beta, exponential, radical and $\pi$ enclosures as at weight 26. The resulting interval for $4\cdot72^{14}H_D(3)$ contains just the integer $253487303847703401582721820000256$. The clearing factor is $402452788967166148425547776$. Exact division gives (1)'s value.

The $\mu_3$ symmetry of the full marked family gives $F_D(t)\in K[[t^3]]$. Its constant is zero by the rank-two central vanishing. The Gauss–Manin normalization gives $A(t)=1+O(t^3)$ and $s(t)=t/(6d)+O(t^4)$. It follows from (2) that $[t^3]F_D=H_D(3)/(3!(6d)^3)=-1/559872$. This is an algebraic unit away from $2,3$.

## A complete neighboring supersingular weight

For every sufficiently large inert prime $p$, set $e=p+1$ and $\kappa_D=\binom{(p-1)/2}{(p-2)/3}d^{(p+1)/6}\in\mathbf F_p^\times$. For every $k\ge0$ let $m=ek+3$. Then
$$
 \frac{H_D(m)}{k!(k+3)!}\in\mathbf Z_p,\qquad
 \frac{H_D(m)}{k!(k+3)!}\equiv
 \frac{H_D(3)}{3!}\,\kappa_D^{2k}
          \binom{m}{k}\binom{m}{k+3}\pmod p .                       \tag{3}
$$
In particular
$$
 H_D(p+4)\equiv 16\kappa_D^2H_D(3)\pmod p,\qquad
 v_p H_D((p+1)p^r+3)=\frac{2(p^r-1)}{p-1}\quad(r\ge1).             \tag{4}
$$
Thus on this infinite index sequence at each prime the valuation is exactly the factorial contribution.

Recall the scaled Picard–Fuchs estimates for $A,B$ in [the absolute supersingular reference period, (3)–(5)](../notes/2026-12-08-the-absolute-supersingular-reference-period-and-all-the-leading-diagonal-digits.md). Set $V=B/t$, $W_0=27d^2/(4t^3+27d^2)$, $a_p=p[t^e]A$ and $\varpi^e=p$. Its all-degree estimates give
$$
 A(\varpi X)\equiv1+a_pX^e,\qquad V(\varpi X)\equiv1,\qquad
                -(6d)^e a_p\equiv\kappa_D^2\pmod p.
$$
The series congruences are modulo $\varpi$. The displayed scalar congruence is in the unramified coefficient ring modulo $p$. The Wronskian in (2) gives
$$
 \frac{H_D(m)}{m!(6d)^m}=[t^m]F_D(t)W_0(t)\,A(t)^m V(t)^{-m-1}.
$$
All coefficients of the fixed marked $F_D(t)$ are integral at the primes under consideration, by étale continuation at the nonzero tame marks and the fixed division-function formula for reduced zeta. Equation (1) permits division by $t^3$ on the entire integral series. Substitute $t=\varpi X$, divide by $\varpi^3$ and take $[X^m]$. Since $\varpi^{m-3}=p^k$, this proves that $Q=p^k H_D(m)/(m!(6d)^m)$ is integral, with
$$
                    Q\equiv [t^3]F_D\,a_p^k\binom{m}{k}\pmod p .
$$
Indeed modulo $\varpi$, the divided $F_D(\varpi X)$ contributes just $[t^3]F_D\,X^3$. All other integral series except $A(\varpi X)^m$ have constant reduction. Both the coefficient $Q$ and this residue lift lie in the unramified coefficient field (in this case $H_D(m)$ is rational), so reduction modulo $\varpi$ gives the claimed precision. No bound on $k$ is used.

Finally
$$
 \frac{m!}{p^k k!(k+3)!}=\binom{m}{pk}\frac{(pk)!}{p^k k!},
 \qquad \frac{(pk)!}{p^k k!}\equiv(-1)^k\pmod p .
$$
The last quotient is the product of all units in $k$ complete blocks. Here $\binom{m}{pk}=\binom{m}{k+3}$. Multiplying by $(6d)^m$ and using (1) proves (3). For $k=1$ the two binomial coefficients reduce to $4$ and $1$ when $p>5$. The factorial ratio contributes $4$ after division by $3!$. For $k=p^r$ with $r\ge1$ one has $m=p^{r+1}+p^r+3$. Lucas's theorem gives both binomial coefficients $1\bmod p$. Legendre's formula gives $v_p((p^r+3)!)=v_p(p^r!)=(p^r-1)/(p-1)$ for $p>3$. This proves (4).

## The neighboring ordinary character

For every sufficiently large split $p$ and each $k\ge0$ there is the complementary statement
$$
                      v_p H_D(3+(p-1)k)=0.                           \tag{5}
$$
Use the ordinary Katz measure of [the split comparison, (4)–(5)](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md). Twist first by the avatar of the fixed algebraic character $\psi_3=\phi(\phi/\bar\phi)^3$ and then project onto $\Gamma^-$. This is an integral power series: the avatars on the ray Galois group take unit values, the ordinary period is a unit and $p\nmid6f$. Further evaluation at $u^k-1$ uses $u=(\widehat\phi/\widehat{\bar\phi})^{p-1}(\gamma)$ with $u-1\in p\mathbf Z_p$. This evaluates the original primitive character $\psi_m$, $m=3+(p-1)k$, in one fixed tame eigenspace. For every such $m$, both ordinary Euler quantities subtracted from 1 have valuation $m>0$ and the finite old character remains unchanged. The BK interpolation therefore reads the actual $H_D(m)$ times a unit. At $k=0$ the series value is a unit by (1). Integrality shows that every evaluation at $u^k-1$ is again a unit. This proves (5), including every nonnegative $k$.

The adjacent weight can also be read on the fixed horizontal series. If $U(s)=A(t(s))F_D(t(s))$, its third derivative has the exact coefficient $j![s^j]U'''(s)=H_D(j+3)$ for $3\mid j$. Thus (3) measures the original series after three actual horizontal differentiations. The zero-character evaluations governing the usual Selmer group use $H_D((p-\chi_K(p))k)$ itself. No implication for its order of vanishing follows just from the distinct Teichmüller component in (3) or (5).

The weight-eight certificate passed in [GitHub Actions run 48000136768, job 147252975392](https://github.com/Rogerhu12/math-research-public/actions/runs/48000136768/job/147252975392). Source SHA-256 is `fe2e64c3383982cc5b151c7975b132b7535c2992bbcbf035376c8dbd0309779d`, the weight-eight Euler coefficient list has SHA-256 `dd4156d29528416a2f757f4e1cb16ce86eba799de27466456f2c743fc85e42d6` and stdout SHA-256 is `33d59624dc41b55b995766a85dd0819ab646b2e7af2794303961a7e87ea524eb`.

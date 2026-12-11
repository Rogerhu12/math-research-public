# R2056 — A complementary diagonal for every nonzero angular residue

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-complementary-diagonal-for-every-nonzero-angular-residue.md)。以下保留全部证明正文。

# A complementary diagonal for every nonzero angular residue

Use the notation of [the physical Kronecker diagonal](../notes/2026-12-11-the-kronecker-diagonal-and-all-negative-integer-terms-of-the-original-gram.md) and [the first contribution at residue zero](../notes/2026-12-11-the-forced-first-negative-term-and-the-transition-in-the-physical-gram.md). For an inert $p$ outside the fixed exclusions take
$$
        6\le b\le p-5,\quad 6\mid b,\qquad a=p-b-1,\quad q=p^2 .
$$
In particular $4\le a\le p-7$ and $a\equiv4\bmod6$. Write $h_a(\bar\chi)$ for the true coefficient $[z^{a+1}w^a]K_{\bar\chi}(z,w)$ with the inverse of the fixed old character $\chi=\eta_{144}^{-2}$. The first negative-integer contribution has the following exact reduction:
$$
 \boxed{\displaystyle
     p^{1-a} C_{b,1}\equiv
        -a!(a+1)!\,L^{-2a}h_a(\bar\chi)^p \pmod p .}                         \tag{1}
$$
In particular if $a\ge4$ is **fixed** with $a\equiv4\bmod6$, then for every sufficiently large inert $p$, taking $b=p-1-a$ gives $v(C_{b,1})=a-1$. At all
$$
           j\ge a,\qquad d=p^j-1,\qquad n=(p+1)p^j-a-2
$$
the full normalized physical Gram satisfies
$$
         v(T_b(d))=a-1-j,\qquad
         v(G_n)=v(n!)-d+v\binom{n+1}d+a-1-j .                              \tag{2}
$$
There is no assumption on whether the moving low-weight value $G_{p-1-a}$ is a unit. The shift here is negative, and all the equalities hold for the original $\chi$ in the Gram itself.

## A longer expansion of the supersingular primitive

Let $D=d/dz$ in the invariant frame of $E:y^2=x^3+1$. Use the characteristic-$p$ functions $t_*=-D^{p-2}x/\kappa$, $c_*=-1/\kappa$ of the zero-residue proof, so $D t_*=1$ and $c_*L=1$ in the residue field. Write $Z_0(z)$ for the Laurent polynomial of the Weierstrass zeta function $\zeta=\sigma'/\sigma$ through exponent $p-2$, including $1/z$. Its coefficients are integral at $p$ by $\zeta'=-x$ and the exponential recursion. The omitted $z^{p-1}$ coefficient is zero by oddness. We claim
$$
                    t_*(z)=z+c_* Z_0(z)^p+O(z^{q-p-1})                     \tag{3}
$$
after reduction, using the Lie coordinate truncated through degree $q-1$.

Indeed on $E\times E$ one has the characteristic-$p$ addition identity
$$
 t_*(P+Q)-t_*(P)-t_*(Q)
     =c_*\left(\frac{y(P)-y(Q)}{x(P)-x(Q)}\right)^p .
$$
Fix $Q$ generic. At $P=O,-Q$ the $p$th powers of the simple poles of the zeta addition formula give precisely the principal parts on the left. There are no other poles. The constant term as $P$ tends to $O$ is zero on both sides, proving the identity. Now set the two formal parameters equal to $t(z)$ and $t(Yz)$ through degree $q-1$, where $t=-x/y$ and $Y$ is an indeterminate. Their formal sum agrees with $t((1+Y)z)$ modulo $z^q$ by the integral exponential recursion through that order. Substitution in a Laurent expansion of pole order $p$ thus agrees modulo $z^{q-p-1}$. For the simple slope on the right we need only the expansion through degree $p-2$ before taking its $p$th power. In characteristic zero this is exactly $Z_0((1+Y)z)-Z_0(z)-Z_0(Yz)$ through that order. These operations use integral coefficients, with the leading differences inverted in the rational function field of $Y$. Thus $t_*(z)-c_* Z_0(z)^p$ is additive through the claimed range: every exponent $m$ with nonzero coefficient must satisfy $(1+Y)^m=1+Y^m$. The pole cancels. The only possible positive exponents are $1,p$, by the base-$p$ binomial formula. The linear coefficient is one, and the coefficient at $p$ vanishes by the sixth-root action. This proves (3).

## Higher principal parts with the actual translation multiplier

For a unit torsion label $v$ put
$$
 G_v(z,w)=e^{-\pi z\bar z_v/A}
       \frac{\sigma(z_v+z+w)}{\sigma(z_v+w)\sigma(z)},\qquad
 F_i(z)=[w^i]\,e^{-\zeta(z)w}G_v(z,w) .
$$
In particular $G_v(z,0)=E_v(z)$. The $F_i$ are rational functions on $\mathbf C/M\Lambda$ with the same translation character as $E_v$, and pole order at most $i+1$ over the origin, with no other poles. In fact $F_i/E_v$ is constructed from the linear log coefficient $\zeta(z_v+z)-\zeta(z_v)-\zeta(z)$, the algebraic addition slope, and from differences of higher derivatives of zeta, by the ordinary exponential formula. At $z=-z_v$ apparent poles cancel already in the defining sigma quotient. Translation by $y\in\Lambda$ contributes a multiplier independent of $w$ because the extra linear exponent cancels against the zeta translation. For $0\le i<p$ all these functions reduce integrally away from the fixed exclusions: the log coefficient of index $k\ge2$ uses only division by $k!$, and the finite exponential at order $i$ only uses factorials $\le i!$. All poles away from the origins still cancel, either by the numerator expression or the same integral formal expansion in a local parameter there. Equivalently the rational formulas have no vertical pole by the generic-point integrality just proved, and their only horizontal poles are over the origin. The smooth model is normal.

For $0\le j\le p-6$ let $u=pv$ modulo $M$. We have in characteristic $p$
$$
 D^{p-1-j}E_u(z)=
 -\sum_{i=0}^j\frac{t_*(z)^{j-i}}{(j-i)!}\,c_*^i F_i(z)^p .                  \tag{4}
$$
We record the coefficient precision in proving this formula, since the pole order in a single summand can be close to $q$. Use the truncated formal coordinate $t(z)$ as in (3) in the residue field, and work modulo $W^{j+1}$. In Laurent series before taking $p$th powers,
$$
 \exp(Z_0(z)W)\sum_{i=0}^j F_i(z)W^i
                =G_v(z,W)+O(z^{p-1})\pmod {W^{j+1}}.                         \tag{5}
$$
This follows first in characteristic zero with the full exponential parameter: the left side is $\exp((Z_0-\zeta)W)G_v$, and $G_v$ has only a simple pole in $z$, whose coefficient is one independently of $W$. To compute the left through $z^{p-2}$ the truncation of $t(z)$ is immaterial: a coefficient $F_i$ has pole order at most $i+1$, and the remaining powers of $Z_0$ cost at most $j-i$ further orders. The needed orders of the parameter are therefore strictly below $q$. The left side has integral coefficients at this precision, proving the same on the right. This justifies reduction of (5) without any assertion of integrality of the untruncated zeta series.

Use a new variable $W$ after raising each coefficient of (5) to the $p$th power, sending $\sum f_i W^i$ to $\sum f_i^p W^i$. Substitute $c_* W$ for $W$. This shows that
$$
 \exp(c_* Z_0(z)^p W)\sum_{i=0}^j c_*^i F_i(z)^p W^i
  =\sum_{i=0}^j c_*^i([w^i]G_v(z,w))^p W^i+O(z^{p(p-1)}).
$$
Every coefficient on the right has pole order at most $p$. Multiplying the whole identity by $\exp((t_*-c_* Z_0^p)W)$ and using (3) thus replaces this last multiplier by $\exp(zW)$ with error $O(z^{q-2p-1})$. All the exponentials in $W$ are finite through degree $j<p$. In particular the negative of the degree $j$ coefficient, the right side of (4), has only the principal part $-z^{j-p}/j!$. This is also the principal part of the left side by Wilson. Translation gives agreement over all the poles, and the character is nontrivial, proving (4). We have further obtained the coefficient identity through every degree below $q-2p-1$:
$$
  D^{p-1-j}E_u(z)=
       -\sum_{i=0}^j \frac{z^{j-i}}{(j-i)!} c_*^i([w^i]G_v(z,w))^p
                                  +O(z^{q-2p-1}).                           \tag{6}
$$
The powers on the right are interpreted using only the reduced window of (5).

## The reflected weight

Take $j=p-b=a+1$. In (6) extract degree $pa\le q-7p$. On the left this gives $(b-1)![z^{pa+b-1}]E_u$ since $p-1-j=b-1$. Indeed $D$ acts as ordinary differentiation to this precision by the truncated exponential; the initial degree and all needed derivative orders are strictly inside its integral window. On the right only $i=j$ can contribute by the residue modulo $p$. Therefore
$$
      (b-1)![z^{pa+b-1}]E_u
                 =-c_*^{a+1}([z^a w^{a+1}]G_{u/p}(z,w))^p .
$$
Since $pa+b-1=(p-1)(p-b)-1$ and $\chi(p)=1$, summing with weight $\chi(u)$ gives $-c_*^{a+1}h_a(\bar\chi)^p$ on the right. This uses the swapped arguments in the definition of $G_v$, and $\bar\chi(u)^p=\chi(u)$ in the residue field. Substitute in equation (9) of the Kronecker diagonal. Use $1/(b-1)!=(a+1)!$ in the residue field by Wilson and parity, and $c_*=L^{-1}$. This proves (1).

For fixed $a\equiv4\bmod6$, $h_a(\bar\chi)$ is a nonzero algebraic number. Algebraicity follows from the translated sigma formulas, or the torsion calculation in [the adjoint formula](../notes/2026-12-11-the-exact-adjoint-hecke-value-in-every-sixfold-physical-hermitian-norm.md). Its lattice sum as in (7) of that proof is a nonzero period factor times the Hecke value at $1$ for the character $(\alpha)\mapsto\bar\chi(\alpha)(\bar\alpha/\alpha)^{a+1}$ with old factors removed. This time the unit condition is $\epsilon^{-2}\epsilon^{-2(a+1)}=1$ by $a\equiv4\bmod6$. Both this character and its square have nonzero infinite angle. The nonvanishing proof by $3+4\cos t+\cos 2t\ge0$ in the cited calculation therefore applies: a zero of the first $L$ at $1$ makes the Euler product upper bound $\zeta_K(\sigma)^3|L(\sigma)|^4|L_2(\sigma)|$ tend to zero, contradicting its lower bound one. Thus the algebraic number is a unit away from a fixed finite set. Formula (1) gives the claimed valuation. At $d=p^j-1$, $j\ge a$, the $h=1$ contribution in the diagonal decomposition has strictly negative valuation $a-1-j$, whereas $H_b(d)$ and all $h\ge2$ contributions are integral by the bound $(p-3)h-b$ and the elementary estimate on $v_p(p^j+h-1)$ in the zero-residue proof. This proves (2) by the unit comparison there.

# Testing the whole plus space of weight $p-1/2$

Use the notation and hypotheses of [the ramified Shimura obstruction](R2119-a-ramified-shimura-coefficient-obstruction-for-the-inert-first-lift-kernel.md). Sections 1–4 and equations (1)–(5) below refer to that proof. We also use (4) of [the ramified trace theorem](R2119-vanishing-of-all-the-ramified-coefficients-of-a-first-lift-zagier-representative.md) for the second-order Taylor expansion.

**Proposition (proved).**

One might test the vanishing of $G$ with arbitrary cusp forms $A$ in the level-four plus space of weight $p-1/2$, in place of just the $U_p\psi$ above. We show that the resulting conditions are exactly (2) of the obstruction. Here we allow all tame forms over $K$ satisfying the support condition.

## The two plus spaces lift

In each of the two weights $v=p/2,p-1/2$, the cusp space over $K$ cut out by the plus support at infinity is the reduction of its full classical Fourier-integral lattice. To see this let $m$ be the first index of a nonzero form. The orders at $0,1/2$, in local cusp parameters, are both at least $m/4$. Indeed the four translates by $j/4$ are in the span of the two Fourier characters specified by the support, and the two odd translates determine the other two by an invertible matrix, as in §1 of the inert trace form theorem. At zero, after the same $M_j$ pullback as in §3 of the obstruction, the two odd translates have order $m/4$. The square-root choices change unit constants only. Thus the valence bound on the level-four curve gives
$$
                           3m/2\le v/2 .
$$
It applies also in half-integral weight by taking fourth powers.

Write $p=12t+a$, $a\in\{1,5,7,11\}$. For $v=p/2$ one has $m\le 2t$ if $a=1,5$, with allowed positive indices $0,1$ modulo four, and $m\le 2t+1$ if $a=7,11$, with allowed indices $0,3$. In each case the list has length $t=\dim S_{p-1}$. For $v=p-1/2$ the indices are $0,1$ modulo four, and the bound is $m\le4t+(a-1)/3$ rounded down, equivalently $m\le4t,4t+1,4t+2,4t+3$ in order. The four resulting list lengths are $2t,2t+1,2t+1,2t+1$, whereas $\dim S_{2p-2}$ gives $2t,2t,2t+1,2t+1$.

In the sole excess case $a=5$, suppose $m=4t+1$. The order at zero is integral by the theta transformation under the width-four parabolic, hence at least $t+1$. These bounds already exhaust the valence, so the orders at $\infty,0,1/2$ are $4t+1,t+1,t+1/4$ and there are no interior zeros. Put
$$
              D_\infty=\eta(4\tau)^8/\eta(2\tau)^4,\qquad
              D_0=\eta(\tau)^8/\eta(2\tau)^4 .
$$
These are the standard weight-two forms with simple zeros only at the indicated cusps, by the eta transformations or the width-four Fricke involution and the valence formula. Also $\vartheta$ has order $1/4$ at $1/2$ and is a unit at the other two cusps. The quotient of the form in question by
$$
                   D_\infty^{4t+1} D_0^{t+1}\vartheta^{4t+1}
$$
is then a constant. Yet this product has coefficient $-8(t+1)+2(4t+1)=-6$ at the forbidden index $4t+2$, by the eta products. This rules out the extra index.

These upper bounds on dimension are attained by the injective reduction of the two classical lattices, by Kohnen's correspondence as in §1. This proves the claim.

## Lowering the weight

Let $\mathcal A$ denote that full plus cusp space of weight $p-1/2$. We have
$$
                         U_p:\mathcal A\longrightarrow\mathcal B.
                                                                    \tag{6}
$$
In fact $L^{p-1}A$ has pole bound $h-2$ at every supersingular point. For detail use the local coordinates of [the single integral weight test, §2](R2119-a-single-integral-weight-test-for-either-angular-trace-sign.md). Write $v=p-1/2$ and $H=\beta y u$, $dz=u^2dy$, $u(0)=1$ in a Serre frame through relative degree $h+1$. These coordinates follow by integration of $d(-1/y)/dz=\beta^2/H^2$, as $H=\beta z+O(z^3)$. Through this accuracy one has
$$
     [y^a]\big(y^j u^{v+2j} L^j A\big)
                       =(v+a)_j [y^a](u^v A),
$$
where $(t)_j$ is rising factorial. This follows by applying $y\,d/dy+v+j$ at each step to the parenthesized expression, so the precision does not decrease. For $j=p-1$ the multiplier can be nonzero only at $v+a\equiv1\bmod p$, or $a\equiv h+2\bmod p$. This proves the pole bound. Thus
$$
                         H^h A-H^{h-2}L^{p-1}A
$$
is a cusp form of weight $p^2/2$ with expansion $(U_p A)(q^p)$. The same root argument as in §2 gives (6), since the support of $U_p A$ has the required sign. Conversely $U_p$ takes $\mathcal B$ into $\mathcal A$ by §2.

## The integral-weight decomposition

One has
$$
                         S_{2p-2}=H S_{p-1}\oplus\Theta M_{p-3},
                                                                    \tag{7}
$$
where $\Theta R=H\partial R+(p-3)BR$. Indeed evaluation of $\Theta R$ at the supersingular points is $-3\beta_x R(x)$, which detects $R$ since its weight is below $p-1$. This proves injectivity and disjointness, and the dimensions add up by the level-one formula.

We also need that $T_p=U_p$ is invertible on $S_{p-1}$. Suppose to the contrary that $0\ne F\in S_{p-1}$ has $U_p F=0$. Then $\Theta^{p-1}F=F$ on expansions. At each step remove the maximal Hasse power and use the remaining weight $k$. The initial weight is $p-1$ and the final one must be the same, by the expansion principle after equalizing weights with $H$. A step raises $k$ by $p+1$ with no removal if $p\nmid k$, by the nonvanishing somewhere on the supersingular locus before the step and the formula $H\partial+kB$. Thus the first step gives $2p$, and the second gives $3p+1-s(p-1)$ with $1\le s\le2$, since removing three factors would leave weight four with no cusp forms. The first subsequent weight divisible by $p$ can occur only at step $p+1-s\ge p-1$. Therefore no further removal is possible through step $p-1$, contradicting the final weight.

## Comparison of the tests

For $A=\sum a_n q^n\in\mathcal A$ put
$$
          C_A=\operatorname{Sh}_1(A)
             =\sum_{m\ge1}\left(\sum_{d\mid m}d^{p-2}a_{(m/d)^2}\right)q^m
             =H C_0+\Theta R
$$
with $C_0\in S_{p-1}$, $R\in M_{p-3}$, by the classical lift at discriminant one, reduction and (7). The same residue computation (5) tests $P(J)\,d(C_A/H^2)$ in place of $P(J)\,d(C/H)$. For the $\Theta R$ part the sum of the supersingular residues automatically vanishes. In fact (4) of the ramified trace theorem gives
$$
    P(J)=\frac{g_f}{\beta_x}z+\frac{\partial g_f}{3\beta_x}z^2+O(z^3),
         \qquad H=\beta_x z+O(z^3).
$$
The residue contribution of the second part at each point is
$$
 -\frac{g_f\,\partial(\Theta R)+(2/3)(\partial g_f)\Theta R}{\beta_x^3}
                        =\frac{2\,\partial(g_f R)}{\beta_x^2},
$$
since $\partial B=0$ there. This sums to zero with the indicated weights by applying the residue theorem to the weight-two differential $g_f R/H^2$, as $g_f R\in S_{2p}$. Thus one tests precisely the pairing against $C_0$.

Finally taking coefficients at multiples of $p$ gives
$$
                        T_p C_0=U_p C_A=\mathcal S(U_p A)
$$
from (1) and (6). The image of $\mathcal S$ is stable under $T_p$ by §1, hence stable under its inverse by invertibility. Thus every $C_0$ obtained lies in that same image. Conversely $A=U_p\psi$ gives $C_A=H\mathcal S\psi$ by expansion, proving equality of the two sets of tests.

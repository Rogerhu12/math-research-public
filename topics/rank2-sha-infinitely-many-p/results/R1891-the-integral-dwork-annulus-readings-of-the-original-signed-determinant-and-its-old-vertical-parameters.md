# R1891 — The integral Dwork annulus readings of the original signed determinant and its old vertical parameters

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-integral-dwork-annulus-readings-of-the-original-signed-determinant-and-its-old-vertical-parameters.md)。以下保留全部证明正文。

# The integral Dwork annulus readings of the original signed determinant and its old vertical parameters

Fix the sifted split prime $q=\lambda\bar\lambda$ and use the original trivial tame order from the [signed determinant](../notes/2026-12-11-a-signed-rational-determinant-on-each-tame-order-and-the-exact-transfer-on-the-original-trivial-order.md). Write $b=b_\lambda=\lambda/\rho(\lambda)$, $A_n=A_{n,1}$, and $\phi_m=(q-1)q^{m-1}$, where $m=n-1$. Work at the opposite place and use the $q$-adic logarithm with $\log_q q=0$. There is a fixed bounded $\mathbf Z_q$-valued measure $D$ constructed from the actual opposite-place Mellin unit and a finite sum $p_m$ from its distinguished polynomial, such that
$$
 \frac{\log_q(A_{n+1}/A_n^q)}{q\phi_m}
   =\tfrac12\log_q b-\frac{q}{q-1}D(q^m\mathbf Z_q^\times)
                                    +p_{m+1}-p_m.                    \tag{1}
$$
The correction $p_{m+1}-p_m$ is $O_q(q^m)$ in valuation notation, meaning its valuation is at least $m-C_q$. In particular at all sufficiently high levels
$$
               A_{n+1}^2\equiv A_n^{\,2q}\pmod {q^n}.               \tag{2}
$$
Eventual absence of moving divisors forces
$$
 D(q^m\mathbf Z_q^\times)=\frac{q-1}{2q}\log_q b+O_q(q^m).         \tag{3}
$$
The limit on the right is nonzero. Its presence is an assertion about individual annuli of a specified bounded measure. Finite additivity alone permits such a limit.

## Descent of the logarithm

Let $F(T)$ be the original opposite-place trivial-tame series obtained by dividing the level-$n$ marked masses by $b^{n-1}$. Write $X=1+T$, let $\varphi$ denote the unramified coefficient Frobenius and let $\gamma$ be the CM scalar by which that Frobenius acts on the étale $\lambda$ axis. Removing the tame part of $\gamma$ shifts the wild exponent in every mass by the same $c\in\mathbf Z_q$, with sign fixed by the exponent convention. In particular
$$
                       \varphi F=X^c F.
$$
This follows coefficientwise on every cyclic quotient, directly from the marking and the rationality of $G$ over the opposite completion. There is no tame scalar on the specified order. By the nonzero mod-$q$ result for $F$, write $F(T)=P(T)U(T)$ with $P$ monic distinguished of degree $\kappa_1$ and $U$ integral with unit constant term. Weierstrass preparation over the completed maximal unramified integers applies since this is a complete DVR. Uniqueness gives $\varphi P=P$ and $\varphi U=X^c U$.

The additive Amice transform used in (1) is
$$
               {\cal A}_D(T)=\frac1q\log\frac{U(T)^q}
                                             {(\varphi U)(X^q-1)} . \tag{4}
$$
The quotient is in $1+q\mathcal O[[T]]$ by Frobenius and therefore its divided logarithm is integral. Under $\varphi$ the two group-like factors cancel exactly. Thus (4) has coefficients in $\mathbf Z_q$, even though the original étale marked masses need the unramified field. The definition uses no extra choices of roots of a Mellin unit.

Put $a_m=q^{-m}\sum_{\zeta^{q^m}=1}\log_q U(\zeta-1)$ and
$s_m=\phi_m^{-1}\sum_{\operatorname{ord}\zeta=q^m}\log_q U(\zeta-1)$.
The Frobenius action on $U$ multiplies its value at a torsion input by a root of unity, with zero $q$-adic logarithm. Fourier averaging (4) gives
$$
 D(q^m\mathbf Z_q)=a_m-q^{-1}a_{m-1}
                   =\frac{q-1}{q}s_m\qquad(m\ge1).                 \tag{5}
$$
The denominator of the average does not cause a loss on its left side because it selects an actual measure mass.

## The polynomial correction

Over an algebraic closure write the roots of $P$ with multiplicities as $\alpha$. For all sufficiently large $m$ set
$$
                p_m=\frac1{\phi_m}\sum_\alpha
                          \log_q\frac{\Phi_{q^m}(1+\alpha)}q .
$$
The product of $P(\zeta-1)$ at primitive roots is $\prod_\alpha \Phi_{q^m}(1+\alpha)$, since $\phi_m$ is even. Each $1+\alpha$ is principal; if it is torsion, its summand vanishes for all sufficiently high $m$. Otherwise put $x=\log_q(1+\alpha)$. Its two relevant high powers agree with $\exp(q^{m-1}x)$ and $\exp(q^m x)$. Expanding $\log((\exp y-1)/y)=y/2+O_q(y^2)$ at zero gives
$$
              p_m=\tfrac12\sum_\alpha\log_q(1+\alpha)+O_q(q^m).
$$
All constants may depend on the fixed finite polynomial and $q$.

The signed determinant at this place is $r_{n,1}=b^{(n/2-1)\phi_m}
\prod_{\operatorname{ord}\zeta=q^m}F(\zeta-1)$; the exponent of $b$ is an integer. The fixed vertical factors in $A_n$ cancel in the quotient $A_{n+1}/A_n^q$, while the pure power of $q$ has zero logarithm. Dividing the logarithm by $q\phi_m$ thus gives $\frac12\log_q b+(s_{m+1}-s_m)+(p_{m+1}-p_m)$. Formula (5) proves (1). Reducing the quotient of the two units in (1) before taking logarithms also controls its Teichmüller part. The product of the $U$-values has reduction $\overline{U(0)}^{\phi_m}=1$, since $U(0)$ is Frobenius-fixed. Each polynomial factor $\Phi_{q^m}(1+\alpha)/q$ tends to one. The remaining $b$ multiplier in the quotient is $b^{q\phi_m/2}$ and has reduction in $\{1,-1\}$. The left-hand rational quotient is a unit; the powers of $q$ have already been cleared at both levels in $A_n$. Thus the square reduces to one. The bracket in (1) belongs to $q\mathbf Z_q$ for high $m$, since $\log_q b\in q\mathbf Z_q$. This proves (2) with $\operatorname{ord}_q(q\phi_m)=m$. When the recurrence for eventual absence holds, its logarithm is zero and (1) gives (3). Finally $b$ is an algebraic $q$-adic unit with complex absolute value $\sqrt q$, so it cannot be a root of unity and its local logarithm is nonzero.

## Actual old value groups

The old vertical constants $\gamma_\ell$ of the signed determinant have no denominator three. At $2$ and $5$ take $r^3=30$. The transformation $x=r^2 X,\ y=r^3(Y+1/2)$ identifies the curve with $Y^2+Y=X^3$, a good model at both places. Hence $x^3=900X^3$, with $X^3$ nonconstant on the geometric special fibre. The valuation on $K(x^3)$ is the Gauss valuation in $x^3/900$, with value group of the unramified field $K_v$. In particular $\gamma_2,\gamma_5$ are integers.

At $3$ choose $\alpha^3=-225$ and $u^4=3\alpha^2$. In $x=\alpha+u^2X,\ y=u^3Y$ the equation becomes
$$
             Y^2=X^3+(3\alpha/u^2)X^2+X.
$$
The middle coefficient has normalized valuation $1/2$, so the special fibre is smooth. With $\delta^2=-3$, the function $(x^3+225)/\delta^7$ reduces to a nonzero scalar multiple of $Y^2$ because $v_3(u^6)=7/2$. It is another Gauss parameter and it generates $K(x^3)$ over $K$. Its value group is thus the value group $\tfrac12\mathbf Z$ of $K_v$. As the entire marked function lies in $K(x^3)$, this proves $\gamma_3\in\tfrac12\mathbf Z$. Consequently each old factor $\ell^{\phi_m\gamma_\ell}$ in the original trivial order reduces to a sign at $q$; this reduction on its own cannot exclude $A_n=\pm1$.

In fact each nontrivial signed integer itself has to be large. For all sufficiently high $n$ write $\eta_q$ for the quadratic character of the residue field at $\bar\lambda$. Then
$$
 A_n\equiv \epsilon_n\pmod {q^{n-1}},\qquad
 \epsilon_n=\eta_q(b)^{\,n-2}\eta_q(3)^{\,2\gamma_3}\in\{1,-1\}.   \tag{6}
$$
We use here precisely the original old vertical primes $2,3,5$. Further fixed good primes have zero vertical order; unramified integral vertical exponents would also give trivial residual phase. Indeed $p_m$ tends to $\frac12\log_q((-1)^{\kappa_1}P(-1))$, an element of $q\mathbf Z_q$, since $P$ is distinguished over $\mathbf Z_q$. For $m$ large both $p_m$ and $s_m$ therefore lie in $q\mathbf Z_q$. From the exact single-level product,
$$
 \frac{\log_q A_n}{\phi_m}
 =\frac{n-2}{2}\log_q b+\frac{q}{q-1}D(q^m\mathbf Z_q)
                  +p_m+\sum_{\ell\in S_0}\gamma_\ell\log_q\ell,    \tag{7}
$$
the logarithm has valuation at least $m=n-1$. Its Teichmüller part is just the sign in (6): the Mellin unit and the normalized polynomial product reduce to one, the $b$ power contributes its quadratic character to the exponent $n-2$, and only the denominator two at $3$ can contribute another sign. Hence $A_n\ne\pm1$ implies $|A_n|\ge q^{n-1}-1$ and the corresponding exterior ideal norm over $K$ is at least $(q^{n-1}-1)^2$. If all sufficiently high $A_n$ are signs, (7) forces the reductions of the actual zero-cylinder masses $D(q^m\mathbf Z_q)$ to be affine in $m$ with slope $-(q-1)\log_q b/(2q)$ modulo $q$. Formula (6) gives the size of an activated factor; it does not prove there are infinitely many activations.

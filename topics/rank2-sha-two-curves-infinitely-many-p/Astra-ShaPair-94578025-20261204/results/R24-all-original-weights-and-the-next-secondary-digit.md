# R24 — Every original weight and the next genuine secondary digit

**Status: proved intermediate result for the two original numerator maps and their original usual-primary comparisons. No infinite-prime nonvanishing is asserted. The radial reference series is reused from R27; the statements for the full numerator arrays and the true zero-secondary constraint are the additions here.**

Use $M=p+1$, the signed $\lambda=u_F/w_F$ of the actual supersingular relative Frobenius, and the same integral $Z$, $x_*$ and both genuine $J_d=\log_A P_d$ as in [the projective comparison](R20-supplement-hasse-reconstruction-and-fixed-cusp-transfer.md). All statements are for sufficiently large good inert $p$. Put $j_{d,m}=[X^m]J_d$ in the original, unscaled common source, and $a=\bar x_*=-1/\bar\lambda$. The lower-case subscript $d$ always denotes a genuine torsion numerator, with its actual zero first radial mean.

[R27, “A radial Laurent moment” and “No-carry nonvanishing of the reference”](../../Astra-TwoSha-421b40c0-20261203/results/R27-inert-signed-central-slope-and-actual-cauchy-period.md) already gives the first-shell inverse series and the Fuss–Catalan reference coefficients, with $c_a=-D_a^2$ and $\bar x_*=-1/c_a$. The next argument identifies that same series with the signed projective relative Frobenius in our common chart. Equations (3)–(9) below apply it to the actual conductor-800 numerator primitives and the genuine secondary-zero constraint.

## Rescaling the true projective elliptic Frobenius

Adjoin $\pi$ with $\pi^M=p$, substitute $t=\pi s$ and $X=\pi x$. Then $X(\pi s)/\pi$ is an integral **formal series** with marked reduction
$$
        x=\frac{s}{1+\bar\lambda s^M}.                                  \tag{1}
$$
Indeed in the inverse form of (4) of the linked comparison, $y(\pi s)/\pi\equiv s$ because $y$ is integral and has tangent one. Further, $T^\sigma(\pi^p s^p)/\pi^p\equiv s^p$ and $T^{\prime\sigma}(\pi^p s^p),B^\sigma(\pi^p s^p)\equiv1$. These are congruences modulo the maximal ideal coefficient by coefficient, even at arbitrarily large indices: the Picard–Fuchs recurrence gives $n!T_n,n!B_n\in W$, so every positive power beyond the stated leading terms costs strictly less in factorial denominators than its power of $\pi^p$. The numerator correction $pB^{\prime\sigma}(\pi^p s^p)/\pi$ reduces to zero by the same estimate. The denominator has constant coefficient one and therefore admits formal inversion over the integral coefficient ring, whether or not it has zeros at analytically evaluated boundary points. This proves (1).

Let $Y=x^M=X^M/p$, and in the angular variable set
$$
       E(Y)=Z(\pi x)/(\pi x)
           =\sum_{n\ge0}p^n[X^{nM+1}]t(X)\,Y^n .
$$
Here $Z(\pi x)$ denotes $Z$ expressed in the period coordinate $X$ at $X=\pi x$. The inverse series $t(\pi x)/\pi$ is integral by (1), and the coefficient selection defining $E$ yields an element of $W[[Y]]$. The reduction of the inverse of (1) has the form $s=x\mathcal E(Y)$, for it is the unique formal solution $s=x(1+\bar\lambda s^M)$. Thus every surviving monomial already belongs to the selected angular component, and $\mathcal E=\bar E$ satisfies
$$
             \mathcal E=1+\bar\lambda Y\mathcal E^M,\qquad
   [Y^n]\mathcal E=\bar\lambda^n{Mn\choose n}/(pn+1).                  \tag{2}
$$
The expression is reduced from the integer Fuss–Catalan coefficient by Lagrange inversion. For $0\le n<p$ it is $\bar\lambda^n$, by Lucas's congruence. The same holds through $n=p$ by the functional equation in characteristic $p$, since $Y\mathcal E^p=Y+O(Y^{p+1})$. Set
$$
                    y_0=Y\mathcal E^M=(\mathcal E-1)/\bar\lambda.
$$
It is the reduction of the original angular radial coordinate $Z^M/p$ in this weighted formal chart.

## All original numerators and all angular components

In $z=Z^M/p$ let $V_d(z)=\sum_{r\ge1}v_{d,r}z^r$ be the actual tame average of $J_d$. Its coefficients $v_{d,r}=p^r[Z^{rM}]J_d$ satisfy $v_p(v_{d,r})\ge r-v_p(r)$ since $dJ_d$ is integral and $M$ is a unit. Thus $v_{d,r}\in p^3 W$ for all $r\ge3$, and $v_{d,1},v_{d,2}\in p^2W$ by $V_d(x_*)=0$. Write $A_d=\overline{j_{d,M}/p}$. The coefficient $v_{d,1}/p^2$ reduces to $A_d$, as $Z=X+O(X^{M+1})$. The original zero mean gives $v_{d,2}/p^2\equiv- A_d/a=\bar\lambda A_d$. Averaging commutes with the change $Z=XE(Y)$ because the two parameters transform by the **same** angular character. Consequently, as integral formal series after the indicated scaling,
$$
 \sum_{j\ge1}p^{j-2}j_{d,jM}Y^j\equiv A_d(y_0+\bar\lambda y_0^2)
                         = A_d Y\mathcal E^{M+1}\pmod p.
$$
Lagrange inversion gives for every $j\ge1$,
$$
          p^{j-2}j_{d,jM}\equiv
             A_d\bar\lambda^{j-1}{Mj\choose j-1}\pmod p .               \tag{3}
$$
Indeed $[Y^{j-1}]\mathcal E^{M+1}$ is given by $\bar\lambda^{j-1}$ times the reduction of $((M+1)/(pj+2)){Mj\choose j-1}$, including when $p\mid(Mj+1)$. The displayed denominator $pj+2$ is always a unit. For $1\le j<p$, (3) reads $j\bar\lambda^{j-1}A_d$. In this range the cancellation in the two weights $j=1,2$ is controlled by the one original first mean. Formula (3) also determines every carry, for arbitrarily many base-$p$ digits.

For $0<r<M$ with $4\mid r$, one instead has
$$
    \sum_{j\ge0}p^jj_{d,r+jM}Y^j\equiv j_{d,r}\mathcal E^r,\qquad
    p^j j_{d,r+jM}\equiv
            j_{d,r}\bar\lambda^j{Mj+r-1\choose j}\pmod p .             \tag{4}
$$
Here integrality in $Z$ gives $v_p(p^k[Z^{r+kM}]J_d)\ge k-v_p(r+kM)\ge1$ for $k\ge1$. For $k=1$, $r\le p-3$ makes $r+M\not\equiv0\bmod p$. For $k\ge2$, $r+kM<(k+1)(p+1)<p^k$ at $p\ge7$. Also $[Z^r]J_d=j_{d,r}$ is integral, so only this first coefficient of the angular component survives the reduction. The Lagrange coefficient is $(r/(pj+r)){Mj+r-1\choose j}\bar\lambda^j$ with unit denominator. The genuine fourth symmetry kills the other noncentral components identically. Equation (4) is unconditional; no transfer of a zero-secondary hypothesis to those components is used.

## The next full congruence under usual infinity

If the original usual $\Sha(E_d/\mathbf Q)[p^\infty]$ is infinite, the original $\mathcal T_p(J_d)$ vanishes, as does $A_d$ by the first divided digit. Thus all $v_{d,r}$ lie in $p^3W$. Write $c_d=\overline{v_{d,3}/p^3}$. Then the exact radial polynomial remaining after this further division is
$$
                  p^{-3}V_d(z)\equiv c_d z(z-a)(z-a/2).                 \tag{5}
$$
Indeed $v_{d,r}\in p^4W$ for $r\ge4$, from $r-v_p(r)\ge4$ at sufficiently large $p$. Put $b_r=\overline{v_{d,r}/p^3}$ for $r=1,2,3$. Evaluation at the true $x_*$ gives $\sum b_r a^r=0$. From [the full true regularization preceding (14) in the R20 supplement](R20-supplement-hasse-reconstruction-and-fixed-cusp-transfer.md), divided by $p^3$, its zero gives $\sum_{r=1}^3 b_r a^r H_{r-1}=0$, where $H_0=0$ and $H_2=3/2$. To check the tails, for fixed large $p$ the single-sum $r\ge4$ has valuation at least $r-v_p(r)-\lfloor\log_p r\rfloor\ge4$ (for $4\le r<p$ clear, for $r\ge p$ use $\log_p r$ rounded down at most $r/p$). In the double sum $l_e$ has valuation $\ge e-\lfloor e/p\rfloor$. If $r+e<p$, use $v_{d,r}\in p^3W$ and $l_e\in pW$, with unit denominators; if $r+e\ge p$ the general lower bound $(r+e)(1-2/p)$ suffices. Hence only the asserted low terms survive. Solving gives $b_2=-3a c_d/2$, $b_1=a^2 c_d/2$. This proves (5) without assuming $c_d$ nonzero.

It follows, for **every** $j\ge1$ at once, that the entire arithmetic bad-prime profile in the next normalized weight array is
$$
 \sum_{j\ge1}p^{j-3}j_{d,jM}Y^j\equiv
        c_d\bar\lambda^{-3}(\mathcal E-1)\mathcal E(\mathcal E-1/2).
                                                                            \tag{6}
$$
For $1\le j<p$ this specializes to
$$
         p^{j-3}j_{d,jM}\equiv
            j^2\bar\lambda^{j-1}\,\overline{j_{d,M}/p^2}.                \tag{7}
$$
In fact through the needed terms $\mathcal E=(1-\bar\lambda Y)^{-1}$, so the right hand side of (6) is $c_d Y(1+\bar\lambda Y)/(2\bar\lambda^2(1-\bar\lambda Y)^3)$, and $c_d/(2\bar\lambda^2)=b_1$. If both usual groups are infinite, the two full arrays in (6) are proportional to the same displayed series, including the case either scalar is zero. For any positive $i,j$ the corresponding two-by-two characteristic-zero minor in the unscaled original primitives therefore satisfies
$$
 v_p\!\left(j_{137,iM}j_{219,jM}-j_{219,iM}j_{137,jM}\right)
                            \ge 7-i-j.                                    \tag{8}
$$
The corresponding unconditional proportionality from (3) gives $5-i-j$. This is a simultaneous central-weight restriction on the actual primitives. No nonzero lower bound on the degree-one or cubic scalar as $p$ varies is deduced.

There is also one simple closed expression for (3) and (6), valid at every carry. In characteristic $p$ write $D=Y\,d/dY$. Differentiating (2) and using $M=1$ in $k$ gives
$$
                   D\mathcal E=\mathcal E(\mathcal E-1),\qquad
        D^2\mathcal E=2(\mathcal E-1)\mathcal E(\mathcal E-1/2).
$$
By $b_1=c_d/(2\bar\lambda^2)$, equations (3),(6) are precisely $A_d\bar\lambda^{-1}D\mathcal E$ and $b_1\bar\lambda^{-1}D^2\mathcal E$. Together with (2) this gives for all integers $j\ge1$
$$
 \begin{aligned}
 p^{j-2}j_{d,jM}&\equiv \overline{j_{d,M}/p}\,j\bar\lambda^{j-1}{Mj\choose j},\\
 p^{j-3}j_{d,jM}&\equiv \overline{j_{d,M}/p^2}\,j^2\bar\lambda^{j-1}{Mj\choose j}
                  &&\text{if the original usual primary group is infinite}.
 \end{aligned}                                                             \tag{9}
$$
The factor $(pj+1)^{-1}$ in (2) is one modulo $p$ for all $j$. Thus exactly the same Lucas factor occurs at both stages.

## The next digit of the very same secondary from only two raw weights

Assume just $A_d=0$, so the first divided digit vanishes, and put $b_j=\overline{p^{j-3}j_{d,jM}}$ for $j=1,2,3$. These three entries are integral before reduction, since $p^{-3}V_d$ is integral and $z=YE^M$. The first-node equality, and the next digit of the original secondary, give
$$
 b_3=3\bar\lambda b_2-3\bar\lambda^2 b_1,\qquad
 \overline{\mathcal T_p(J_d)/p^3}=\frac{4\bar\lambda b_1-b_2}{2\bar\lambda^2}.   \tag{10}
$$
Indeed write $p^{-3}V_d(z)\equiv u_1z+u_2z^2+u_3z^3$, without imposing (5). Through degree three, $z=Y/(1-\bar\lambda Y)$ by (2), so $u_1=b_1$, $u_2=b_2-\bar\lambda b_1$, $u_3=b_3-2\bar\lambda b_2+\bar\lambda^2 b_1$. The zero first mean is $u_1a+u_2a^2+u_3a^3=0$, $a=-1/\bar\lambda$, which gives the first equation. By the same uniform tail bound used in (5), the *value* of the secondary divided by $p^3$ is $u_2a^2+(3/2)u_3a^3$, which gives the second equation. These equalities do not require that the usual group be infinite. Thus even on a zero of the first divided digit, a nonzero discrepancy in these same two actual raw elliptic weights certifies finiteness by the original secondary. No frequency assertion is made.


## Exact raw factorial normalization, including every carry

For each $j\ge1$ the number
$$
       R_{d,j}=\frac{(Mj)!}{(j!)^2p^2}j_{d,Mj}
$$
is integral. Indeed $(Mj)!/(p^j(j!)^2)=\binom{Mj}{j}(pj)!/(p^jj!)$ is an integer and the second factor is a $p$-unit congruent to $(-1)^j$: its factors are precisely the integers at most $pj$ not divisible by $p$, in $j$ complete Wilson blocks. Multiplying (9) gives
$$
 \bar R_{d,j}=(-1)^j j\bar\lambda^{j-1}\binom{Mj}{j}^{\!2}
                         \overline{j_{d,M}/p}.                         \tag{10}
$$
Under usual infinity replace $p^2$ by $p^3$ in the definition of $R_{d,j}$, $j$ by $j^2$ in the right side, and $j_{d,M}/p$ by $j_{d,M}/p^2$. Both conclusions keep the same physical raw coefficient and both displayed factorials.

Lucas's congruence says that the nonzero scalar factor in (10) has support exactly where $p\nmid j$ and adding $j$ to $pj$ has no base-$p$ carry. Writing $j=\sum b_i p^i$, these are $b_0>0$ and $b_i+b_{i-1}\le p-1$ for every $i\ge1$. The same support holds in the usual-infinite formula. The two original rows are therefore proportional after this normalization, even without the bad hypothesis; that unconditional proportionality must be deducted before treating an exterior valuation as new evidence from the usual groups.

## A direct formula for the next original secondary digit

Assume only that the first divided digit is zero, $A_d=0$; do not assume the whole secondary value is zero. Then $V_d\in p^3W[[z]]$, and its reduction after dividing by $p^3$ is a polynomial $a_1z+a_2z^2+a_3z^3$. Put
$$
 B_1=j_{d,M}/p^2,\qquad B_2=j_{d,2M}/p,\qquad B_3=j_{d,3M}.
$$
These three numbers are integral by the same weighted substitution, before using any vanishing of the secondary. Through degree three $y_0=Y/(1-\bar\lambda Y)$, so in the residue field
$$
 a_1=\bar B_1,\qquad a_2=\bar B_2-\bar\lambda\bar B_1,\qquad
 a_3=\bar B_3-2\bar\lambda\bar B_2+\bar\lambda^2\bar B_1.
$$
The genuine zero first mean, which holds for each original numerator, gives
$\bar B_3=3\bar\lambda\bar B_2-3\bar\lambda^2\bar B_1$ by evaluating at $a=-1/\bar\lambda$. The exact secondary regularization and the already proved tail estimates then yield
$$
 \overline{K_d/p^3}=a_2a^2+\tfrac32a_3a^3
        =\frac{4\bar\lambda\bar B_1-\bar B_2}{2\bar\lambda^2}.        \tag{11}
$$
This is the second possible nonzero digit of the original secondary, expressed in the first two original central coefficients. It is not a replacement functional obtained by additional integration. Under usual infinity it vanishes and recovers the $j=2$ case of (7). Its nonvanishing at any given prime is another sufficient original usual-primary finiteness witness; no horizontal supply has been proved.

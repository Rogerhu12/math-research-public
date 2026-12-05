# R25. A single explicit elliptic polynomial for the complete original ordinary quadratic digit

**Status: proved intermediate result. The prescribed signed evaluations are not proved nonzero for infinitely many study primes.**

Let $E:y^2=x^3-x$, $\omega=dx/(2y)$, $D=d/\omega$, $I=\mathbf Q(i)$ and $p=\pi\alpha\equiv1\bmod4$, $\alpha=\bar\pi$, with $\pi$ the actual connected Frobenius prime. In equal characteristic write $\alpha$ also for its unit residue. Put $n=(p-1)/4$ and $A_2=(p-1)^2/2$. We use the precise first digit in [R36, (5),(12)](../../Astra-ShaPair-c9c9d1e4-20261205/results/R36-the-complete-original-quadratic-cls-digit-from-taylor-coefficients.md), commit 9ba6df7d6c310a2b1a01d66639743358964056a3. The operator and polynomial below are the same for $d=137,219$. All statements exclude the same fixed set of bad primes and primes too small for the indicated exponents.

Let $v=-\alpha^{-1}D^{p-2}x$. In the notation $\zeta_\Lambda(z)=1/z-\sum_{4\mid k,\ k\ge4}G_k z^{k-1}$ in the original invariant coordinate, put
$$
 L(X)=-\sum_{j=1}^{n-1}(4j-1)!\,G_{4j} X^{n-j},\qquad
 T=L(D^4),\qquad T_-=\sum_{a=1}^{n-1}[X^a]L(X)\,D^{4a-1}.
$$
In particular $T_-$ involves only positive integer derivatives. In $k(E)$ define
$$
 K_p=T^2v-\alpha T_-(v^2-x)
       +\frac{\alpha}{6}D^{p-3}
             \left(v^3-3vx-Dx+9\alpha^{-2}x^p v\right).                 \tag{1}
$$
With $P$ running over exactly the original signed tame marks for $d$, $\gamma_P$ their Jacobi signs and $P'=[\pi^{-1}]P$ on that tame group, the complete digit in R36 (5) is
$$
                A_2\alpha \sum_P\gamma_P K_p(P').                        \tag{2}
$$
Its nonvanishing gives usual-primary finiteness for the corresponding actual curve by [the original two-digit comparison](../../Astra-ShaPair-053b0974-20261205/results/R11-period-free-etale-formula-for-original-cls-digits.md), together with [the CLS moment calculation](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md). This is the quadratic digit only. The two original rows have the same $K_p$ and different prescribed tame sums.

In fact $K_p=(y/x)\mathcal P_p(x^2)$ for a polynomial over $\mathbf F_p$ of **exact degree $3n$** with $\mathcal P_p(0)=0$ and leading coefficient $\alpha^{-1}$. All coefficients of its input $v$ and $L$ can be computed in the good reduction of the single fixed elliptic curve, with special care at the pole. The value in (2) is a prescribed signed evaluation of this entire polynomial.

## Restricted derivative and the Frobenius correction at tame points

One has $D^p=\alpha D$. Here is a normalization check. In the algebraic parameter $w=-x/y$ at $O$ the invariant logarithm satisfies $z'(w)=(1+4w^4)^{-1/2}$. Set $a=[w^{p-1}]z'(w)\bmod p=(-1)^n\binom{2n}{n}$. In positive characteristic $D^p$ is a translation-invariant derivation, thus a scalar multiple of $D$. In characteristic zero, Lagrange inversion gives
$$
 D^p w(O)=(p-1)!\,[w^{p-1}](z(w)/w)^{-p}.
$$
The degree $p-1$ term in $z(w)/w$ is $[w^{p-1}]z'(w)/p$; the lower terms are integral, with first positive degree at least four. The linear binomial term thus contributes $-a$ before multiplication by $(p-1)!$, and the other contributing binomial coefficients $\binom{-p}{j}$ with $2\le j\le(p-1)/4$ are multiples of $p$ multiplying integral products. This computes the scalar as $a$ since $Dw(O)=1$. Alternatively the elementary point count gives $a_p(E)\equiv [x^{p-1}](x^3-x)^{(p-1)/2}=(-1)^n\binom{2n}{n}\bmod p$, as summation over $\mathbf F_p$ kills the other positive exponents (degree $<2(p-1)$). The actual CM trace $a_p(E)=\pi+\alpha$ gives $a=\alpha$.

Now $D^{p-1}x-\alpha x$ has zero derivative. Its only possible pole is $O$, of order at most $p$: the a priori term of order $p+1$ has coefficient $\pm p!=0$. Over a perfect residue field it is a $p$th power. Its root has at most a single simple pole on an elliptic curve, so it is constant; both original terms change sign under $[i]$ since $p\equiv1\bmod4$. Thus $D^{p-1}x=\alpha x$ and $Dv=-x$. The only pole of $v$ is $O$ of order $p$, with leading term $-\alpha^{-1}w^{-p}$ since $D^{p-2}x$ has leading coefficient $(-1)^{p-2}(p-1)!=1$.

For the full additive correction let $k_\alpha(Z)=U([\alpha]Z)-\pi U(Z)$, where $U(z)=\zeta_\Lambda(z)-\bar z/\mathcal A$ as in R11. The rational division identity before R11 (5) is $k_\alpha=\alpha^{-1}D\log F_\alpha(x)$ with the original étale division polynomial. In the residue field its poles are simple exactly at $\mathscr H_0=E[\alpha]$, with the same residue $1/\alpha$ in the invariant differential at every point: the characteristic-zero value at $O$ is $(1-p)/\alpha$. This reduction is valid on the good curve since the nonzero étale division points remain distinct up to their signs in $x$, the divisor of $F_\alpha(x)$ has multiplicity one at each nonidentity point, and its pole at $O$ has order $p-1$. Direct differentiation gives $D k_\alpha=-\alpha x\circ[\alpha]$ in the special fiber.

The difference $k_\alpha-v\circ[\alpha]$ has zero derivative, hence is a $p$th power $h^p$ over a perfect field. At every point of $\mathscr H_0$, use the translate of $w$ for the local parameter. The étale map $[\alpha]$ has linear coefficient $\alpha$ there, so the order-$p$ leading coefficient of this difference is $\alpha^{-1}\alpha^{-p}$. Its root $h$ has the same simple principal parts as $\alpha^{-1/p}k_\alpha$ everywhere and no other poles. Both are odd, hence their constant difference is zero. This proves the entire rational-function identity
$$
                     v\circ[\alpha]=k_\alpha-\alpha^{-1}k_\alpha^p .      \tag{3}
$$
For a nonzero tame mark $R$, take a tame $Q$ with $[\alpha]Q=R$ on its old group. Then $k_\alpha(Q)\equiv U(R)$ since $\pi U(Q)$ vanishes. These fixed-order torsion values are integral at good primes and commute with Frobenius: take a fixed integer $N>2$ killing the entire tame group. The rational multiplication identity $k_N=U([N]Z)-N U(Z)=N^{-1}D\log\psi_N$ holds with the usual rational integer division function. At $Z=R+z$, its constant in the invariant $z$ coordinate after the $1/(Nz)$ pole is $-N U(R)$, by quasi-periodicity at $NR$. The coefficients of $k_N$ and of the differential and the group law are rational; the finite part is integral away from a fixed finite set and is Galois-equivariant. This proof applies at even $N$ as well, using the full $\psi_N$ on the Weierstrass curve. Consequently $U(R)^p=U([\pi]R)$ after reduction at the selected place. We obtain
$$
             v(P')=U(P')-\alpha^{-1}U(P),\qquad [\pi]P'=P.               \tag{4}
$$
No assertion that $v$ alone is the original universal coordinate has been made.

## The algebraic pole coordinate and the Hasse polynomial input

In the parameter $w$ the negative Laurent polynomial of $v$ is exactly
$$
                         -\alpha^{-1}w^{-p}+w^{-1}.
$$
Indeed $dv=-x\omega$ has only the double pole $-w^{-2}dw$ in its principal part. All additional negative powers of $v$ below $p$ would survive differentiation except its already specified first-order term. The fixed characteristic-zero Laurent expansion of $\zeta_\Lambda(z(w))$ has the same derivative $-x\omega$, leading $w^{-1}$ and zero constant by oddness. Every positive coefficient below $w^p$ is obtained by division by an integer prime to $p$. Hence, in this **algebraic $w$ coordinate**,
$$
      v(w)+\alpha^{-1}w^{-p}\equiv \zeta_\Lambda(z(w))\pmod{(p,w^p)}.    \tag{5}
$$
The right-hand side here refers only to the integral Laurent jet before degree $p$. This does not change the order-$p$ pole into an additive logarithm coordinate.

For $k=4,8,\ldots,p-5$ the coefficient $-(k-1)!G_k$ in $L$ is the constant term in the invariant $z$ of $D^{k-1}\zeta_\Lambda=-D^{k-2}x$. In the residue calculation first take the actual derivative $D^{k-1}v=-D^{k-2}x$, which has pole order at most $k$. Then the constant term can be calculated with $w(z)$ only through $z^{k+1}$, since $(w(z)/z)^{-k}$ is a unit series. The coefficients of the inverse of $z(w)$ through that degree are integral, as $k+1<p$. This recovers every coefficient of $L$ in (1) with the original normalization and no missing constant mode.

For a fully explicit primitive put $t=x^2$. The $[i]$-character of $v$ is $-i$, the same as $y/x$. Hence $v/(y/x)$ is rational in $t$. Outside $O$ this quotient has no poles, since $y/x$ has zeros precisely at the two nonzero two-torsion points with $x=\pm1$ and $v$ is odd and regular there. At the remaining nonzero two-torsion point $y/x$ has a pole, so the polynomial quotient vanishes at $t=0$. Since $x$ and $y$ have respective pole orders two and three at $O$, its degree is $n$. Write it as $V_p(t)$. The identity $Dv=-x$ becomes
$$
         (t+1)V_p+4t(t-1)V_p'=-t,\qquad
         V_p(t)=\sum_{k=1}^{n}\frac{(1/4)_k}{(3/4)_k}t^k .              \tag{6}
$$
Indeed $D(y/x)=(t+1)/x$, $Dt=4t(y/x)$, and the coefficient recurrence is $(1-4k)v_k+(4k-3)v_{k-1}=-\delta_{k,1}$. Its denominators are units through $n$, it has $v_1=1/3$, and the coefficient $4(n+1)-3=p$ terminates the polynomial as required. Its leading coefficient equals $\alpha^{-1}$ by the pole calculation.

## The full cyclic constant term and the old marks

Keep $u(z)=\zeta_\Lambda(P'+z)-\bar P'/\mathcal A$, $x(z)=x(P'+z)$ as in the last part of R36. At the nonpole $P'$, the derivatives of $u$ and $v(P'+z)$ of every positive order at most $p-3$ coincide in the residue field, since both first derivatives are $-x(P'+z)$. Their constants differ by $\alpha^{-1}U(P)$ by (4). All needed local coefficients have unit factorial denominators. Substitution in the two **complete** brackets of R36 (12) gives
$$
 \begin{split}
 B_{1,k}
    &=\tfrac12\alpha^2\sum_P\gamma_P D^{k-1}(v^2-x)(P'),\\
 B_{2,p-1}
    &=\tfrac16\alpha^3\sum_P\gamma_P D^{p-3}
             (v^3-3vx-Dx+9\alpha^{-2}x^p v)(P').                        \tag{7}
 \end{split}
$$
For the first bracket the remaining constant is $-U(P)^2/2$. For the second the terms in $U(P)v^2$, $U(P)^2v$, and $U(P)x$ cancel separately; the remaining nonconstant extra term is $3\alpha x(P)v/2$. Use $x(P)=x(P')^p$ because $[\pi]$ is the actual Frobenius, and every positive derivative of $x^p$ is zero. The leftover constants disappear because the prescribed orders are positive.

For $4\mid k$, $4\le k\le p-5$, R36 uses $H$ with coefficient $\chi D^k f_d(O)/4$ in degree $n-k/4$, $\chi=(p/d)$. The even part of the old signed $U$-sum is $-f_d/4$. Also multiplication by $[\pi]$ permutes the old marks with $\gamma_{[\pi]Q}=\chi\gamma_Q$, exactly the sign in R11 (2). Consequently
$$
       \chi D^k f_d(O)/4=-\sum_P\gamma_P D^k v(P').
$$
The weight zero completion is also valid after summing:
$$
        \sum_P\gamma_P v(P')
          =\chi\sum_Q\gamma_QU(Q)-\alpha^{-1}\sum_P\gamma_P U(P)=0
$$
by the original central identity in R11 (6). This extra zero is necessary because $L^2$ can acquire a nonzero constant on reduction modulo $X^n-\alpha$.

For a polynomial $Q=\sum_{j=0}^{n-1}q_jX^j$ one has $\mathrm{CT}_\alpha(QX^{n-j})=\alpha q_j$ for $0<j<n$. Also $v\in\operatorname{im} D$, so $(D^4)^n v=D^{p-1}v=\alpha v$. Therefore one may replace the remainder of $L^2$ by $T^2$ acting on $v$ after the preceding weight zero cancellation. R36 has $H_1=-\alpha^{-1}\sum_{j=1}^{n-1}B_{1,4j}X^{n-j}$ and $H_2=-\alpha^{-1}B_{2,p-1}$. Thus the three terms in its $\mathrm{CT}_\alpha(L^2H-2LH_1+H_2)$ are respectively
$$
 -\alpha\sum_P\gamma_P(T^2v)(P'),\qquad
 \alpha^2\sum_P\gamma_P T_-(v^2-x)(P'),\qquad
 -\alpha^{-1}B_{2,p-1}.
$$
Multiplication by the exact outer factor $-A_2$ gives (1)–(2). This uses all modes of the original cyclic polynomial and its endpoint correction.

## The exact polar divisor

Every function in (1) has poles only at $O$. The first term has pole order at most $p$: powers of $D$ on $v$ reduce using $D^p=\alpha D$, and $D^rv=-D^{r-1}x$ for $1\le r\le p-1$. In the second term every $D^r$ has $r\le p-6$; differentiating $v^2$ with one factor untouched gives pole order $\le p+r+1$, and with both hit the order is $\le r+2$. The remaining $x$ term has pole order at most $r+2$. In the last term write $s=p-3$. The greatest pole order in $D^s(v^3)$ occurs at $3v^2D^s v$, the only Leibniz terms with two untouched factors. The others have order at most $2p-1$. The terms from $D^s(vx)$ and $D^s(Dx)$ likewise have order $\le2p-1$. The term $D^s(x^pv)=x^pD^sv$ has precisely the same top order as $v^2D^s v$. Since $D^s v=-D^{p-4}x$ has leading coefficient $(p-3)!\equiv-1/2$ in degree $-(p-2)$, the sum of the two leading coefficients in (1) is
$$
          \frac{\alpha}{6}\,(3+9)\alpha^{-2}(-1/2)=-\alpha^{-1}.
$$
This is nonzero, proving exact pole order $3p-2$. All three terms of (1) have character $-i$ under $[i]$ as follows from $D$ lowering the exponent of that character by one, $[i]^*x=-x$, $[i]^*v=-iv$, and $p\equiv1\bmod4$. In particular $K_p$ is odd. The argument following (5) shows $K_p/(y/x)$ is a polynomial in $x^2$ vanishing at zero. Its leading coefficient is $\alpha^{-1}$ since $y/x=-w^{-1}$, and its degree is $(3p-3)/4$. Even with this exact pole and the explicit polynomial (6), no lower bound has been established for either prescribed signed evaluation (2) as $p$ varies.

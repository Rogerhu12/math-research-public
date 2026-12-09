# Algebraic Landen charts for the marked inert test and the dyadic cost of the radius-eight chart

Let $F=\mathcal H$ be the marked unary coefficient kernel of the degree-90 section for $E_{225}$. Write $a_i=[v^i]F$. For all sufficiently large inert primes, the original unit test reads $a_{(p-2)/3}\bmod p$. This paper gives algebraic coefficient charts of every fixed radius strictly below sixteen, retaining that index and its arithmetic normalization. We also compute the dyadic cost of the radius-eight substitution, and an archimedean estimate for the actual matrix in the preceding radius-four coefficient chart.

Set $L_0(Q)=16Q$. Successively choose the square root with leading term $4Q$ and put
$$
 S_j(Q)^2=L_j(Q^2),\qquad L_{j+1}(Q)=\frac{4S_j(Q)}{(1+S_j(Q))^2},
 \qquad v_j(w)=L_j(w/16).
$$
Then $v_j(0)=0$, $v'_j(0)=1$. On the disk of radius $R_j=16^{1-2^{-j}}$, the only zero of $v_j$ is the simple zero at the origin, and it avoids $1,\infty$. Indeed $L_0$ has these properties on $|Q|<1/16$. If $L_j$ has them on $|Q|<r$, then $L_j(Q^2)/(16Q^2)$ is a nonvanishing holomorphic unit on $|Q|<\sqrt r$. Its normalized square root exists on this disk, and $S_j$ avoids $1,-1$ there. The identity $1-L_{j+1}=((1-S_j)/(1+S_j))^2$ proves the induction. All changes of variable are fixed algebraic functions at each finite stage.

The [period-area argument](2026-12-09-the-real-jump-and-the-fixed-row-excess-for-the-original-inert-kernels-with-an-unscaled-hankel-bound.md) proves that both original periods $A,B$ are nonzero on every continued sheet over $v\notin\{0,1,\infty\}$. The old factors there are holomorphic by the two original marked theta sums. Pulling back by $v_j$ gives holomorphic single-valued kernels on $|w|<R_j$: a generator of the punctured disk maps to a loop about zero on which the specified Taylor germ is single-valued. There are no other excluded points. This applies to both original kernels $\mathcal H,\mathcal J$.

Writing $P_j(w)=v_j(w)/w$, form the fixed corrected series
$$
 K_j(w)=\frac{w v_j'(w)}{v_j(w)} P_j(w)^{2/3}\,\mathcal H(v_j(w)).
 \tag{1}
$$
Its branch is normalized by $P_j(0)=1$. For every fixed $j$ it is holomorphic on this same disk. All the algebraic coordinate units and their rational powers in (1) are integral at $p>3$ in the formal series ring: the normalized square-root recursions use denominators that are powers of two, and $2/3\in\mathbf Z_p$. Changing variables in the coefficient residue at $n=(p-2)/3$ yields
$$
 [v^n]\mathcal H(v)=[w^n] K_j(w)P_j(w)^{-p/3}\equiv [w^n]K_j(w)\pmod p .
 \tag{2}
$$
The Frobenius of the unit $P_j^{-1/3}$ is one through degree $p-1$ modulo $p$. The coefficients of $\mathcal H$ in this window through $n$ are integral by the [original marked coefficient proof](2026-12-09-fixed-coefficients-for-the-complete-marked-angle-and-its-oriented-eisenstein-square-at-every-inert-prime.md). Thus the same scalar reads the original $N_p(0)$ modulo $p$ in every chart. At each fixed stage the finite algebraic coordinate extension and the factor in (1) preserve the $O_j(m)$ row bound for nonzero Hankel minors, by the algebraic norm and ordinary-connection argument of [the first conformal chart](2026-12-09-the-slit-continuation-of-the-marked-theta-kernels-and-a-radius-four-transform-preserving-the-inert-test.md).

## The first two charts and their denominators

Here $v_1=w/(1+w/4)^2$. With $s=w/8$ one has
$$
 v_2=w\frac{1+s^2}{(1+s)^4},\qquad
 K_2=(1-s)^3(1+s)^{-11/3}(1+s^2)^{-1/3}\mathcal H(v_2).
$$
For every $n$, exactly
$$
 [w^n]K_2=\sum_{i=0}^n 8^{i-n}a_i
    [s^{n-i}](1-s)^3(1+s)^{-11/3-4i}(1+s^2)^{i-1/3}.
 \tag{3}
$$
Each bracket is $2$-integral. Its reduction is the coefficient in $(1+s)^{-4/3-2i}$, by the binomial identities over $\mathbf Z_2$ and Frobenius in the residue field. For fixed $i$ the exponent is a nonintegral rational in $\mathbf Z_2$, hence its binary expansion has infinitely many ones. The binomial series modulo two equals the product of $(1+s^{2^h})$ over its nonzero binary digits, by truncating the exponent modulo successive powers of two. Therefore the bracket is odd for infinitely many $n-i=2^h$. The individual dyadic loss $3(n-i)$ in (3) is attained at those indices. Cancellation between different input coefficients is a separate question.

In particular the valid bound for the full sum is
$$
 v_2([w^n]K_2)\ \ge\ \min_{0\le i\le n}\big(v_2(a_i)-3(n-i)\big).
$$
If an original lower bound is $-Li-C$ this gives $-\max(L,3)n-C$, with no addition of two slopes. The analogous formula for $K_1$ uses $4^{i-n}$ and the bracket from $(1-s)(1+s)^{-7/3-2i}$ with $s=w/4$. Thus its maximum compares $L$ with $2$. An archimedean improvement for the transformed coefficient matrix must be compared with these actual bounds, not counted by itself as an arithmetic gain.

## A second unchanged determinant

The first corrected kernel $K_1$ extends to the plane with the two real cuts $(-\infty,-4]$ and $[4,\infty)$. The only finite preimage of $v=0$ is the regular origin, the only preimage of $v=1$ is $w=4$, and the finite pole of $v_1$ is $w=-4$. The domain with these cuts is simply connected and the normalized multiplier in (1) is holomorphic there. At infinity the period solutions after this algebraic substitution again have only real rational Frobenius exponents and finite logarithms; the algebraic factors have Puiseux expansions. The same is true at both finite endpoints. The real-jump and signed-moment proof cited above therefore applies to the two cuts, with measure on $[-1/4,1/4]$ after inversion. One chooses endpoint zeros of the fixed regularizing polynomial at $-1/4,0,1/4$. On each open interval of this compact set the density has finite sign variation or vanishes identically, and at least one interval has nonzero density by transcendence. A single sign polynomial can match both intervals, inserting a sign change at zero when necessary. Thus every $m$ admits a nonzero minor among the first $m+d$ rows of the matrix of $K_1$ for fixed $d$. The same applies to the coefficients divided by $(3n+2)^2$: on either open cut the Euler equation expresses the derivative of the real jump times $|w|^{2/3}$ as the preceding jump times a nonvanishing real factor, so Rolle's theorem preserves finite sign variation. Applying the Euler differential operator twice preserves rationality, which excludes a rational divided function.

The map $g(u)=u/(1+u^2/64)$ is conformal from $|u|<8$ onto the two-cut domain. For instance its inverse at zero is $2w/(1+\sqrt{1-w^2/16})$; the boundary circle maps to the two cuts and the other inverse root has product $64$ with the first. We have $v_2=v_1\circ g$. For the Hankel matrix of $K_1$, or its twice-divided sequence, composing its bivariate divided-difference kernel in each variable with $g$ is a unit lower triangular change in each index. The same Cauchy–Binet estimate as in the real-jump proof gives for every $1<R<8$ and the first $m+d$ rows
$$
 \log|\det H_{I,\,0:\,m-1}|\le -m(m-1)\log R+O_{R,d}(m\log(m+1)).
$$
This is an estimate on the rational entries in the first chart, with no additional dyadic denominator from the second chart. The dyadic comparison for the first chart remains in force. One must distinguish this statement from applying $v_2$ in both variables of the original matrix: $v_2$ is not injective on its full radius-eight disk, and equality of its arguments on different sheets need not give a removable divided difference. These analytic and arithmetic estimates leave open the required global balance of denominators and prime-rank savings.

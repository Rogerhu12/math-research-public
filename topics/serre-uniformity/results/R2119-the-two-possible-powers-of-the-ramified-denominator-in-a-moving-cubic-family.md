# The two possible powers of the ramified denominator in a moving cubic family

Put $t=9u$, with $u$ a positive odd integer, and set $D_0=12u^2-1$. Suppose the positive valuations $r_q=v_qD_0$ are odd. Let $F=\mathbf Q(\theta)$, with $\theta^3+t\theta^2-t=0$. For an elliptic curve over $\mathbf Q$ whose field of definition of a nonzero two-torsion point is $F$, write $J=j(E)$. Assume

$$
                         \operatorname{den}J=D_0^e,\qquad e\ge1.

$$
There is an absolute effectively computable $t_0$ such that $t>t_0$ implies $e=1$ or $3$. For $e=3$ the invariant itself is uniquely determined:

$$
               J=\frac{256t^2(t^2+54)^3}{(4t^2-27)^3}.

$$
Both denominator exponents occur geometrically. These assertions about rational invariants have no hypothesis on a mod-$p$ representation. For a non-CM curve in the stated family, all primes $p>37$ have full residual image once $t$ is sufficiently large, *whether or not $p\mid t$*. For the remaining finitely many parameters there is an absolute effective bound on the entire product of actually attained Cartan levels.

The earlier [principal divisor at the ramified poles](R2119-a-principal-ideal-at-the-ramified-poles-of-an-original-moving-cubic.md) provides an independent obstruction for $p\parallel t/9$, also allowing unmatched poles outside this support with specified depth and mass. Here the exponent is common to the entire moving denominator. The proof first bounds it without an exceptional-prime or class-number hypothesis. A single local calculation uses all primes of $D_0$ in one rational integer.

## 1. An ordinary unit and an archimedean bound on its exponents

The polynomial of $\theta$ is irreducible by the rational-root test (a rational root $z$ would give $t=z^3/(1-z^2)$ with $z\in\mathbf Z$, forcing $1-z^2=\pm1$ and $t=0$, or no integer $z$). Its positive nonsquare discriminant is $t^2(4t^2-27)$. The three conjugates are real. At each $q\mid D_0$, the cubic algebra has a linear place and a ramified quadratic place arising from the simple root $t/3$ and the double root $-2t/3$. In particular $q\nmid6t$, and the normal closure has local ramification index two and residue degree one: adjoining the two remaining roots over the linear root gives precisely that ramified quadratic extension.

Use the normalized mark $w\in F$ of the original two-division polynomial. Its trace is 3, its norm 1 and

$$
                           (w-1)^3=(J/256)w.                       \tag{1}

$$
Equivalently, for the roots $\rho_i$ of the two-division cubic its conjugates are $-\operatorname{disc}(\rho)/\prod_{j\ne i}(\rho_i-\rho_j)^3$. At a pole above $q$ the three rationally normalized valuations are $er_q,-er_q/2,-er_q/2$. The quadratic resolvent is $\mathbf Q\sqrt{J-1728}$ and is ramified there, so $e$ is odd. The large negative-valued pair is the quadratic pair, as the linear place has integer valuation. Away from $2D_0$, (1) and its unit constant term show that $w$ is a unit. At 2 the reduction of the original polynomial of $\theta$ is the irreducible $X^3+X^2+1$; the unique place and norm one give the same conclusion.

Set

$$
    U_+=1+\theta,\quad U_-=1-\theta,\qquad V=(3\theta-t)/(3\theta+2t).

$$
The two $U$'s are units of norm one. As in the principal-divisor calculation, $V$ has norm one, valuations $r_q,-r_q$ in integral ideal normalization at the respective linear and quadratic places, and is a unit elsewhere. Indeed the two linear expressions both have norm $-t(4t^2-27)$ and vanish on opposite residue factors. At $q\mid t,\ q\ne3$, $v_q\theta=v_q(t)/3$; at three the expression $V=(3-4\theta^2)/(3-\theta^2)$ is a unit since $v_3\theta\ge2/3$. Thus $w/V^e$ is an ordinary unit of norm one.

Write $T=\log(2t)$, and number the real roots near $1,-1,-t$. The first two are $1-1/(2t)+O(t^{-2})$ and $-1-1/(2t)+O(t^{-2})$; the third follows by the sum. In the logarithms of absolute values, the two rows for $U_+,U_-$ at the first two roots are $(O(1),-\log t+O(1))$ and $(-\log t+O(1),O(1))$. All conjugate absolute values of $V$ tend to $1/2,1/2,4$. It follows that $U_+,U_-$ generate an index $I\ll T^2$ subgroup of the norm-one units. To see the uniformity, the covolume of these two columns is $O(T^2)$, while the rank-two full unit lattice has an effective absolute lower bound on its shortest vector, hence on its covolume by lattice packing. A nontrivial norm-one unit in a real cubic field generates that field and has absolute height bounded below by a positive effective absolute constant (enumerate degree at most three and height at most one). The only real root of unity of norm one is $1$. We can therefore write exactly

$$
                  w^I=U_+^A U_-^B V^{eI},\qquad A,B\in\mathbf Z.    \tag{2}

$$

Put $H_\infty=\log\max(2,|J|)$ and $P=|A|+|B|$. The inverse of the preceding two-by-two matrix and (1) give $P\ll I(H_\infty+e)/T$. In this formula $H_\infty$ can be removed from the coefficient bound. For large $|J|$, the three real roots of (1) force $J>0$, and two roots are $M+3/2+O(M^{-1})$, $-M+3/2+O(M^{-1})$, with $M=\sqrt J/16$; the third is $-M^{-2}(1+O(M^{-1}))$. The logarithm of the ratio of the two large absolute values is nonzero and has size $\asymp M^{-1}$. Multiplying it by $I$ and using (2) gives a linear form in the three real logarithms of positive conjugate ratios for $U_+,U_-,V$ (take absolute values in the chosen embedding). Their field degree is at most six, their absolute logarithmic heights are $O(T)$, and the integer coefficients are $A,B,eI$. The height bounds follow directly from the degree-three equation of $\theta$ and the rational functions defining the factors. The published [Baker–Wüstholz theorem](https://doi.org/10.1515/crll.1993.442.19), in the explicit normalization recorded in [the cubic regulator theorem, §2](R2119-the-regulator-of-the-original-two-division-cubic-field-and-the-entire-exceptional-level.md), for a nonzero linear form with degree and number of logarithms fixed, yields

$$
 H_\infty\ll T^3\log(3+P+eI)+\log(2I).

$$
Omit a zero logarithm or coefficient. Combining with the inverse-matrix estimate gives

$$
 H_\infty\ll T^3\log(3+e+T),\qquad
 P\ll (I/T)\{e+T^3\log(3+e+T)\}.                                \tag{3}

$$
For the absorption, divide the first inequality by $T^3$, bound $P+eI\ll T^5(1+e)(1+H_\infty/T^3)$, and absorb the logarithm of the last factor. All constants here and below are absolute and effective. The estimates are needed only for sufficiently large t; the finite set of smaller parameters is treated directly by the Tate pole in the final paragraph. The height of the finite denominator does not enter (3).

## 2. Two local conjugates and the three rational power series

Fix $q\mid D_0$, let $v(q)=1$, and write the two ramified roots of the polynomial of $\theta$ as $c+h,c-h$. Its third root is $(h^2-c^2)/(2c)$, by the vanishing second elementary symmetric function. Here $v(c)=0$. The sum and product of the roots give

$$
 t=-\frac{3c^2+h^2}{2c},\qquad (c^2-h^2)^2=3c^2+h^2.

$$
The other two differences with the simple root are units, so the original discriminant gives $v(h)=r_q/2$. Define $x=h/c,\ s=x^2,\ S=4t^2-27=27D_0$. Then

$$
 c^2=\frac{3+s}{(1-s)^2},\quad t=-c(3+s)/2,\quad
 S=\frac{s(9-s)^2}{(1-s)^2},\quad v(s)=r_q.                       \tag{4}

$$
Subscripts $+$ and $-$ on a value in this section refer to these two embeddings. From the formulas for $c,h,t$,

$$
    -V_+/V_-=\big((3+x)/(3-x)\big)^3.

$$
Writing $L(s)=\sum_{j\ge0}s^j/(2j+1)$, so $\operatorname{arctanh} x=xL(x^2)$, set

$$
 F_1=L(s/9),\qquad F_2=L(s),\qquad
 F_3=-\frac{1-s}{(1+s)(3+s)}L\left(\frac{s(3+s)}{(1+s)^2}\right).

$$
Use (2) on the two embeddings. Since $e$ is odd, the signed $V$-ratio and both unit ratios are in the first unit group. An exact convergent identity is

$$
 \frac{\log((-w_+/w_-)^I)}{2x}
       = eI F_1+\tfrac32(A+B)F_2+t(B-A)F_3.                     \tag{5}

$$
Indeed the product $U_+U_-=1-\theta^2=\theta^3/t$ gives the sum of their two ratio-logarithms. For their difference, the quotient of the ratios for $1-\theta$ and $1+\theta$ is
$(c^2-h^2-1+2h)/(c^2-h^2-1-2h)$; its half logarithm is $\operatorname{arctanh}(xc(1-s)/(1+s))$. This proves (5), including its signs.

Since the simple-root mark has positive valuation, the trace condition gives $v(w_++w_-)=v(3-w_{\rm lin})=0$. Hence $v(-w_+/w_- -1)=er_q/2$. This is $>1/(q-1)$. The logarithm is an isometry on that disc, and the left side of (5) has valuation

$$
                         (e-1)r_q/2+v_q(I).                        \tag{6}

$$
In particular the logarithm never vanishes.

## 3. A fixed simultaneous Padé calculation at every prime of the moving discriminant

There are three rows of rational polynomials $(P_i,Q_i,R_i)$ of degrees at most four in $S$, with leading coefficient matrix the identity, such that in $\mathbf Q[[s]]$

$$
 P_i(S)F_2-Q_i(S)F_1=O(s^6),\qquad
 P_i(S)F_3-R_i(S)F_1=O(s^6).                                      \tag{7}

$$
Prescribe the three coefficients of $S^4$ in each row. The twelve remaining coefficients are the unknowns in a rational $12$-by-$12$ system. Its determinant reduces to $84\bmod1009$, in the column order $P_0,Q_0,R_0,\ldots,P_3,Q_3,R_3$ for coefficients of degrees zero through three. Here is a reproducible certificate in Sage. All truncations in it take place strictly after the coefficients used in (7).

~~~python
K = GF(1009)
A = PowerSeriesRing(K, 's', default_prec=6)
s = A.gen().add_bigoh(6)
S = s*(9-s)**2/(1-s)**2

def L(z):
    return sum(z**j / K(2*j+1) for j in range(6))

F1, F2 = L(s/9), L(s)
F3 = -(1-s)*L(s*(3+s)/(1+s)**2)/((1+s)*(3+s))
columns = []
for j in range(4):
    for P,Q,R in [(1,0,0),(0,1,0),(0,0,1)]:
        v = S**j*(P*F2-Q*F1)
        w = S**j*(P*F3-R*F1)
        columns.append([v[i] for i in range(6)] +
                       [w[i] for i in range(6)])
assert matrix(K, columns).det() == 84
~~~

By (7), subtracting the first column multiplied by $F_2/F_1$ and $F_3/F_1$ from the respective other columns gives a determinant of order at least 12 in $s$. By (4), $S$ has order one there. The determinant is a monic polynomial of degree 12 in $S$; hence it is identically $S^{12}$. Clear coefficient denominators in the rows once and for all. The new determinant is a fixed nonzero multiple of $S^{12}$. It never vanishes at any parameter in the theorem.

We now justify the divisibility after substitution, including the primes of every fixed denominator. The cleared $P_i,Q_i,R_i$ have integer coefficients. At any prime $q\mid D_0$, rational functions $(1+s)^{-1},(1-s)^{-1},(3+s)^{-1}$ have $q$-integral series. The coefficient of $s^j$ in any expression on the left of (7) has valuation at least $-\lfloor\log_q(2j+1)\rfloor$. Indeed only terms of index at most $j$ of one copy of $L$ occur in each summand, and other power-series factors are integral. Thus if $v_q(s)=r_q$, the valuation in (7) is at least $6r_q-c_q$, with the absolute fixed loss

$$
 c_q=\max_{j\ge6}\max(0,\lfloor\log_q(2j+1)\rfloor-(j-6)).

$$
The maximum is finite and effective, and $c_q=0$ for $q>13$. Also $F_1\equiv1$ in the residue field, since $j-\lfloor\log_q(2j+1)\rfloor\ge1$ for $q\ge5,\ j\ge1$. Assume $e\ge13$. By (5)–(7) the following **three rational integers**, with exactly the same $A,B,e,I,S$ at every place, each have valuation at least $6r_q-c_q$:

$$
 Z_i=2eI P_i(S)+3(A+B)Q_i(S)+2t(B-A)R_i(S).

$$
For example $F_1 Z_i$ differs from twice $P_i(S)$ times (5) only by integral multiples of the two remainders (7). Consequently $D_0^6\mid C Z_i$ for one fixed effective integer $C=\prod_{5\le q\le13}q^{c_q}$ over primes. This holds even when all prime divisors of $D_0$ occur in $C$. The polynomial determinant shows that some $Z_i\ne0$, since $eI>0$. Their ordinary size gives

$$
         t^{12}\ll D_0^6\ll (1+|S|)^4(1+t)(eI+P)
                \ll t^9(eI+P),\qquad   t^3\ll eI+P.                \tag{8}

$$

## 4. The local upper bound and the two small exponents

At any one $q\mid D_0$, apply K. Yu, *$p$-adic logarithmic forms and group varieties II*, Acta Arith. **89** (1999), 337–378, p. 337, the consequence of Theorem 1 with (1.2), (1.8), (1.9). In its ideal normalization, for $n$ algebraic local units in a field of degree $d$, with integers $b_j$ and nonidentity product, the stated bound is

$$
 \operatorname{ord}_{\mathfrak q}\left(\prod\alpha_j^{b_j}-1\right)
 <19(20\sqrt{n+1}\,d)^{2(n+1)}e_{\mathfrak q}^{n-1}
 \frac{q^{f_{\mathfrak q}}}{(f_{\mathfrak q}\log q)^2}
 \log(\mathrm e^5nd)\prod_j\max(h(\alpha_j),\log q)\,\log B_0,
 \qquad B_0=\max(3,|b_1|,\ldots,|b_n|).

$$
One may increase a numerical constant harmlessly. If $q\equiv1\bmod4$, adjoin $i$ as required by (1.2); a simple square root of $-1$ in $\mathbf F_q$ lifts to $\mathbf Q_q$, so this does not change the chosen completion. In all cases $d\le12,\ e_{\mathfrak q}=2,\ f_{\mathfrak q}=1$. [Primary paper, pp. 337–339](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf#page=1)

Take the two conjugate unit ratios from (2) and the signed third ratio $-V_+/V_-$. The product to be tested is precisely $(-w_+/w_-)^I$, with exponents $A,B,eI$; it is not one by (6). Each height is $O(T)$, $\log q\ll T$, and (3) bounds $\log B_0\ll\log(3+e+T)$. The valuation of the product minus one in ideal normalization is $er_q+2v_q(I)$, because the valuation of the unpowered ratio minus one is $er_q/2$ when $v(q)=1$. Yu gives

$$
    e r_q\ll \frac{q}{(\log q)^2}\,T^3\log(3+e+T).

$$
As $q\le D_0\ll t^2$, an elementary absorption gives $e\ll t^2 T^4$. For instance $z/\log(3+z+T)$ is increasing and $z=Ct^2T^4$ with a sufficiently large absolute $C$ exceeds the allowed bound. Now (3) gives $eI+P\ll t^2T^6$. This contradicts (8) for all sufficiently large $t$. Hence $e\le11$, since $e$ is odd.

To finish suppose $3\le e\le11$. Now $eI+P\ll T^{O(1)}$ by (3). At every $q\mid D_0$, (6) is at least $r_q$. Reduction of (5) modulo $q^{r_q}$ uses $F_1(0)=F_2(0)=1,\ F_3(0)=-1/3$. This reduction is valid for the full convergent series since $jr_q-\lfloor\log_q(2j+1)\rfloor\ge r_q$ for $j\ge1$. It gives

$$
  D_0\mid 6eI+9(A+B)-2t(B-A).

$$
Since $4t^2\equiv27\bmod D_0$, the integer

$$
                        (6eI+9(A+B))^2-27(B-A)^2

$$
is divisible by $D_0$. It has size $T^{O(1)}<D_0$ for large $t$, so is zero. The irrationality of $\sqrt{27}$ implies $A=B=-eI/3$. The right side of (5) becomes $eI(F_1-F_2)$, whose valuation is $v_q(eI)+r_q$. Indeed $F_1-F_2=-8s/27+O(s^2)$ with every higher term strictly deeper: $q\mid12u^2-1$ excludes $q=2,3,5,7$ (2 and 3 are immediate, and 3 is a nonsquare modulo 5 and modulo 7 in the equations $u^2\equiv3$). For $q\ge11,\ j\ge2$, $jr_q-\lfloor\log_q(2j+1)\rfloor>r_q$. Comparison with (6) gives $v_q(e)=(e-3)r_q/2$. In particular $D_0^{(e-3)/2}\mid e$, so $e=3$ for large $t$.

In this last case (2) yields $w=V^3/(1-\theta^2)$, because the quotient of the two sides is an $I$-th root of unity in a real cubic field with norm one. For an explicit realization, take the cubic with roots $\rho_i=\theta_i^2+b\theta_i$. Its pair differences are

$$
 \rho_i-\rho_j=(\theta_i-\theta_j)(b-t-\theta_k)
       \quad(\{i,j,k\}=\{1,2,3\}).

$$
Thus replacing the root system $\theta$ in the mark by this new one scales its $i$-th mark by $(b-t-\theta_i)^3/N(b-t-\theta)$. At $b=t/3$ the mark is $1/(1-\theta^2)$; this also follows directly by (1) or the root-difference formula. Taking instead $b=4t/3$ multiplies that mark by $V^3$, since the two norms agree. For the latter cubic its discriminant is $t^4(4t^2-27)^3/729$, and its invariant $(\sum\rho_i)^2-3\sum_{i<j}\rho_i\rho_j$ is $t^2(t^2+54)/9$. The usual formula $J=256\,\mathrm{invariant}^3/\mathrm{discriminant}$ gives the value in the theorem. Its denominator is exactly $D_0^3$: $t^2+54=27(3u^2+2)$ and $D_0-4(3u^2+2)=-9$. For $e=1$, the original cubic with roots $\theta_i$ gives $J=256t^4/(4t^2-27)$, with denominator $D_0$. Each nonsingular cubic gives a rational curve by taking its roots as the three two-torsion abscissae.

Finally put $g=\gcd_{q\mid D_0}r_q$. If $g>1$, it is odd and at least three. In that case $12u^2-1=z^g$ for an integer $z>1$. The fixed polynomial $12X^2-1$ has two simple roots. Schinzel–Tijdeman, *On the equation $y^m=P(x)$*, Acta Arith. **31** (1976), Corollary 1 on p. 199, gives an effectively computable finite list of integer triples with $m>2, |y|>1$. Thus $g=1$ for all sufficiently large $t$. The actual Tate condition at every denominator prime gives $N\mid e\,r_q$ for the full product $N$ of attained large-prime Cartan levels, hence $N\mid e g$. As $e\in\{1,3\}$, this excludes every large-prime first layer for large $t$. For the finite exceptional set of smaller $t$, one genuine $q\mid D_0$ gives $N\mid q^2-1$, so the overall bound is effective. This argument does not infer $p\mid e$ from $p\mid e r_q$ when $p\mid g$. [Schinzel–Tijdeman, published theorem and corollary](https://matwbn.icm.edu.pl/ksiazki/aa/aa31/aa3129.pdf#page=1)

The conclusions concern this common power of the entire ramified denominator. A denominator with additional prime divisors or independently varying exponents need not have the same decomposition (2). Neither the usual Tate divisibility at a pole nor a bound on an integral invariant supplies the exponent restriction proved here.

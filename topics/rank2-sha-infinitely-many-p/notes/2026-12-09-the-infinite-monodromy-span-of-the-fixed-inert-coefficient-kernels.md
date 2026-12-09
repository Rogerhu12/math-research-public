# Infinite monodromy span of the two fixed inert coefficient kernels

We use the actual fixed functions of [the original inert coefficient formulas](2026-12-09-fixed-coefficients-for-the-complete-marked-angle-and-its-oriented-eisenstein-square-at-every-inert-prime.md). Put
$$
v=-4t^3/27,\quad W=(1-v)^{-1},\quad
A={}_2F_1(1/12,7/12;2/3;v),\quad
B={}_2F_1(5/12,11/12;4/3;v),\quad K=tB.
$$
The two functions $f(v),f_2(v)$ are the original nonzero algebraic old-level factors, with value one at zero. Consider the fixed germs
$$
\mathcal H(v)=f(v)W(v)\frac{\sqrt{A(v)}}{B(v)^2},
\qquad
\mathcal J(v)=f_2(v)W(v)\frac{A(v)^2}{B(v)^3}.                 \tag{1}
$$
The first germ reads the actual $N_p(0)\bmod p$ at index $(p-2)/3$, up to its already specified unit. The second is the fixed expression underlying the $G V^2$ term of the oriented-square formula before its exceptional coefficient is removed. We do not replace that formula by the uncorrected coefficient of $\mathcal J$.

**Proved.** Each germ in (1) has an infinite-dimensional space of analytic continuations over $\mathbf C$, even after passing to any fixed finite algebraic cover of the base. Neither is D-finite: neither satisfies a nonzero linear differential equation with coefficients algebraic over $\mathbf C(v)$. In particular their ordinary coefficient Hankel matrices have infinite rank. For each integer $r\ge1$ and for either coefficient sequence $(a_n)$ there are indices $0\le i_1<\cdots<i_r$ for which
$$
                  \det(a_{i_\alpha+j})_
                    {1\le\alpha\le r,\ 0\le j<r}\ne0.                \tag{2}
$$
This supplies genuine nonzero minors for the fixed native kernel. It does not give the bounds on their row indices, denominator cost, or bad-prime rank loss that a determinant proof of cross-prime nonvanishing would also require.

## Monodromy of the two actual periods

Both $A$ and $K$ solve
$$
 ((4t^3+27)y')'+\tfrac74 t y=0,                                  \tag{3}
$$
and their Wronskian is a nonzero constant times $(4t^3+27)^{-1}$. This is the same equation as in the original Jacobi calculation. We give the needed monodromy argument directly.

At each of the three roots $\tau$ of $D(t)=4t^3+27$, a normalized analytic solution $y_0(\tau)=1$ exists. Substitution of its power series in (3) determines each subsequent coefficient: the coefficient multiplying the new term of degree $n$ is $D'(\tau)n^2$, which is nonzero. A second local solution is
$$
                         y_0(t)\int\frac{dt}{D(t)y_0(t)^2}.
$$
The integrand has a simple pole with nonzero residue. Thus the local monodromy is a nonidentity unipotent matrix. It has determinant one, also directly from the rational Wronskian.

At infinity a trial solution $t^a$ gives the indicial equation
$$
                4a(a-1)+12a+\tfrac74=0.
$$
Its roots are $-1/4$ and $-7/4$. Their difference is not an integer, so the two Frobenius solutions give local monodromy eigenvalues $i$ and $-i$, in either orientation of the loop. In particular this monodromy has no fixed vector.

The three finite local unipotents cannot all fix the same line: their product would then fix that line pointwise, whereas its inverse is the monodromy at infinity. Two of them therefore have different fixed lines. The Zariski closure of the monodromy group is $\mathrm{SL}_2(\mathbf C)$. Indeed a nonidentity unipotent has its full one-parameter unipotent group as the Zariski closure of its powers. Two such groups with different fixed lines generate $\mathrm{SL}_2$: after putting the first nilpotent in the upper triangular form, the second has a nonzero lower left entry, and these two nilpotents and their commutators span its three-dimensional Lie algebra. The determinant is already one.

The algebraic factors in (1), as well as coefficients of a proposed algebraic differential equation, become single valued on a finite cover. Restricting to its monodromy subgroup preserves this Zariski closure. A finite-index subgroup of a group dense in the connected algebraic group $\mathrm{SL}_2$ is still Zariski dense; otherwise finitely many translates of its proper closed closure would cover $\mathrm{SL}_2$.

## Independent branches from their distinct poles

Choose an ordinary complex base point $t_*$ close to, but different from, zero, where $A,K$ and the algebraic factors are nonzero. The period ratio
$$
                              z=A/K
$$
is nonconstant, as its derivative is a nonzero Wronskian divided by $K^2$. It is a local coordinate near such a point. Write a monodromy matrix in the period basis as
$$
           \begin{pmatrix}a&b\\c&d\end{pmatrix},\qquad ad-bc=1.
$$
After the algebraic factors have been made single valued, a branch of the first germ, considered as a function of $t$, is
$$
        R_1(t) K(t)^{-3/2}
                    \frac{\sqrt{az+b}}{(cz+d)^2},
       \qquad R_1(t)=t^2 f(v)W(v),                                \tag{4}
$$
up to the harmless sign of the square root. A branch of the second is
$$
        R_2(t) K(t)^{-1}
                    \frac{(az+b)^2}{(cz+d)^3},
       \qquad R_2(t)=t^3 f_2(v)W(v).                              \tag{5}
$$
For any finite selection of monodromy paths, the paths can avoid the isolated zeros and poles involved; changing a square-root lift only changes a nonzero scalar sign.

There are infinitely many different projective rows $[c:d]$ in this subgroup. A finite orbit would be a finite subset of $\mathbf P^1$ preserved by its Zariski closure, which is impossible for $\mathrm{SL}_2$. Choose as many matrices as desired with distinct finite points $z_j=-d_j/c_j$.

The corresponding functions in (4) are linearly independent over $\mathbf C$. After removing their common nonzero factor, any proposed linear relation is a relation between algebraic functions of the local coordinate $z$. Continue this finite set of algebraic functions toward $z_j$. The $j$th one has a pole of order exactly two, because
$$
                 a_jz_j+b_j=-1/c_j\ne0.
$$
The other functions have no pole there. One of their square roots may have a branch zero there, which is bounded and cannot cancel a pole. Multiplication by $(z-z_j)^2$ and passage to the limit forces the $j$th scalar coefficient to be zero. Doing this for every $j$ proves independence. The same proof applies to (5), with poles of order three and no square-root issue.

Consequently the branches span spaces of arbitrarily large dimension. If one of the germs satisfied an equation of order $q$ with algebraic coefficients, pass to the finite cover making those coefficients and its old factor single valued. Away from the finite singular set, continuations of one solution all lie in the $q$-dimensional local solution space. Equations (4)–(5) contradict that assertion. This also proves the claim over the $v$ coordinate: an equation there would pull back by the algebraic change $v=-4t^3/27$ to such an equation in $t$.

## The actual coefficient matrices and the remaining arithmetic issue

A rational power series satisfies a nonzero linear differential equation; thus the two germs are nonrational. More directly, finite rank of a Hankel coefficient matrix forces rationality. If its first $r+1$ columns satisfy
$$
       (a_{i+r})_{i\ge0}=\sum_{j<r}d_j(a_{i+j})_{i\ge0},
$$
then $a_{i+r}=\sum_{j<r}d_ja_{i+j}$ for every $i\ge0$. Multiplying the power series by the polynomial with coefficients given by this recurrence leaves a polynomial of degree less than $r$. The generating series is rational. Any finite column relation can be solved for its last nonzero column, so nonrationality says that every initial finite collection of columns is independent. Choosing finitely many coordinate rows that detect this independence proves (2).

For any fixed disk $|v|\le R$ on which the original branch is holomorphic, let $C_R$ bound its absolute value. Cauchy's inequality and the determinant expansion give the valid bound
$$
 \left|\det(a_{i_\alpha+j})_{\alpha,j}\right|
       \le r!\,C_R^r
          R^{-\sum_\alpha i_\alpha-r(r-1)/2}.                       \tag{6}
$$
No bound on the necessary row positions was assumed. The original arithmetic unit test is still the specific coefficient $a_{(p-2)/3}$ of $\mathcal H$, and the square formula still retains its one resonant deletion and short logarithm. Neither nonrationality nor (2) says that these coefficients are nonzero modulo infinitely many inert primes. Conversely, the vanishing of that one coefficient has not been shown to give a rank loss for a whole matrix in (2). These are the precise additional steps needed to turn the new fixed-kernel formulation into a determinant argument. In particular the mere fact that the kernel is fixed does not identify its coefficient with the Frobenius trace of a fixed finite-rank linear differential equation.

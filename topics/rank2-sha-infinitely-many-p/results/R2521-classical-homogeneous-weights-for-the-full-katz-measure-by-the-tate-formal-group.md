# R2521 — Classical homogeneous weights for the full Katz measure by the Tate formal group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-classical-homogeneous-weights-for-the-full-katz-measure-by-the-tate-formal-group.md)。以下保留全部证明正文。

# Classical homogeneous weights for the full Katz measure by the Tate formal group

Use $E:y^2=x^3+225$ and the [fixed tame level measure](../notes/2026-12-12-a-fixed-tame-level-katz-measure-separating-every-integer-and-every-complete-inert-hilbert-reading.md). The study and auxiliary primes $p,q$ are inert for the target CM field with $p^m\mid q+1$, and $a>0$ is nonsquare at both. Write $M_0=\operatorname{lcm}(16N,4a)$, $N=24300$. All statements hold modulo $p^m$ over the unramified ring used there.

**Theorem.** For an integer $K\ge1$ put
$$
       R=\left\lfloor\sqrt{pqK/a}\right\rfloor,\qquad
       J=2R,\qquad e=v_p(J!),\qquad A=6m+2e+4.
$$
There are homogeneous cusp forms $F_j$, $0\le j\le J$ even, of respective weights
$$
                          A+1+j                                      \tag{1}
$$
on $\Gamma_1(M_0)$ over the coefficient ring modulo $p^m$. Their expansions through $K$ recover every individual complete reading $Z_\eta(pqk-a n^2,n)$ for $1\le k\le K$, at full precision. In particular the highest necessary weight here is at most $J+2v_p(J!)+6m+5$. The forms at the descended level lift to classical cusp forms. For these weights there is no dependence of the level on $p,q,m,K$ when $a$ is fixed.

The construction does not require a denominator from inverting an arbitrary matrix of classical powers. It uses the formal group of the **variable modular elliptic curve** at the cusp, in addition to the fixed target curve whose logarithms enter the physical readings.

## Homogeneous coefficients with integral Tate values

Use the universal short Weierstrass equation in the standard modular normalization for the invariant differential, with coefficients of weights four and six. In the odd parameter $Y=-x/y$ write its formal logarithm as
$$
                 l(Y)=\sum_{i\ge1} g_i\,Y^i/i,\qquad g_1=1.
$$
Here $g_i$ are integral away from $2,3$, of weight $i-1$, and $g_i=0$ for even $i$. Indeed differentiate the logarithm, using the invariant differential: the Laurent expansions of $x,y$ in the parameter are obtained by the Weierstrass equation over the ring of the two coefficients, and scaling gives the indicated weights. Inversion is $Y\mapsto-Y$.

Put
$$
             P_j(z)=[Y^j]\exp(z\,l(Y))=\sum_i P_{j,i}z^i.
$$
$P_{j,i}$ has weight $j-i$, is zero unless $i\equiv j\bmod2$, and $j!P_{j,i}$ is integral at $p$. For the last assertion the coefficient for multiplicities $m_t$ of the terms of $l$ has denominator $\prod_t t^{m_t}m_t!$ with $\sum t m_t=j$. This divides $j!$ by counting permutations of given cycle type.

At the Tate expansion with differential $dZ/Z$ let $1+H(Y)$ be the multiplicative parameter on the formal group. It has integral coefficients in the expansion variable $X$ and $H(Y)=Y+O(Y^2)$. Indeed the Tate parametrization about $Z=1$ gives the standard integral parameter change with leading derivative one, and passing to short form only inverts two and three. Equivalently use the integral multiplicative trivialization of the Tate curve in [Katz, §§1.1–1.2](https://web.math.princeton.edu/~nmk/old/eismeasure.pdf). Thus at this cusp
$$
      P_j(z;X)=[Y^j](1+H(Y))^z
          =\sum_{i=0}^j [Y^j]H(Y)^i\binom zi .                       \tag{2}
$$
In particular it is integral for each $z\in\mathbf Z_p$, the last coefficient is one, and $P_j(-z)=(-1)^jP_j(z)$. Homogeneity of the coefficients and integrality of the evaluated series are both essential.

## A uniform degree bound for the target reading

We detail a bound for the polynomial used for each physical line in the measure construction. In the unit chart this polynomial modulo $p^m$ may be taken of degree at most $2m$ with integral coefficients. To see this use a divided power variable $T$ on the constant crystal, imposing the line $e_2+T e_1$. Work first modulo $p^{m+1}$ in the divided power polynomial algebra with basis $T^{[i]}$, truncated by all degrees $i>2m$. The truncating ideal is stable under the divided powers; the ideal generated in the divided power sense by $p,T$ has nilpotent divided powers, by the degree truncation and $v_p(p^s/s!)\to\infty$. Grothendieck–Messing and Serre–Tate give the corresponding marked deformation. The old and auxiliary level structures are prime to $p$.

The substitution $T=p x$ over $(W/p^{m+1})[x]$ preserves divided powers: for $i>2m$ the image $p^i x^i/i!$ is zero since $i-v_p(i!)\ge m+1$. After multiplying the target image by $B_p=\#E(\mathbf F_{p^2})$ its parameter belongs to the divided power ideal. The formal logarithm is integral there, since a term of order $s$ in a parameter $z$ has the integral expression $g_s(s-1)!\,z^{[s]}$ for the target differential. It is a finite expression at this precision. Its constant term is divisible by $p$; after the substitution the other terms have a factor $p^i/i!$ for $1\le i\le 2m$. Division by $pB_p$ gives the claimed polynomial. The family specializes to the required one by functoriality. This gives one lift of the reading for use throughout the construction.

## Making each series have one weight

For a monomial $v^{A+i}$, with $i$ even and $0\le i\le J$, use degree $L=A+i-1$ in (3) of the fixed tame level measure. Its normalization is $(2\kappa)^{-L-1}$, with the notation there. For each monomial $x^t$ of the reading, $t\le2m$, the omitted unit-chart terms have valuation at least $L-t+1$ and the other chart has valuation at least $(L-t)/2$. Both bounds are at least $m+e$ by (1). Use the same lifted reading polynomial for each $i$, with global harmonic approximations to this extra precision. Let $H_i$ denote the resulting characteristic-zero theta expressions before descent, with the common integral choices of line logarithm lifts. They have weights $A+i+1$ at the initial level with $q$ present. Take
$$
                              F_j=\sum_{i=0}^j P_{j,i} H_i.           \tag{3}
$$
All nonzero terms have weight $A+1+j$.

Write $B=pqk-a n^2$, $r^2=-B$, $r\equiv\kappa n\bmod p$, $v=(r+\kappa n)/(2\kappa)$ as before. The expansion of (3) is exactly, modulo $p^m$,
$$
             \sum_{k\ge1}X^k\sum_n
                  \frac{v^A}{r}P_j(v;X)\,Z_\eta(B,n).                \tag{4}
$$
The inner series $P_j(v;X)$ must be retained in this equation. Formula (4) follows **before** reduction of the finite line weights: at each vector and line the combined expression uses the integral series (2), and the approximation errors with denominator at most $p^e$ vanish. The terms on the nonunit chart are zero. Hence the expansion is integral.

The same argument works for the slashes used to remove the auxiliary level. The $P_{j,i}$ have level one with their indicated weights, so their expansions after slashing are unchanged. The lattice operator on the theta residue labels is independent of $i$. Formula (2) applies on the old unit chart even at the fractional indices occurring in those slashes. Thus after combining the terms we may use the finite-ring constant and split error cancellations of the measure construction: the factor $v^A P_j(v;X)/r$ is constant at each fixed $B,n$ and selected type. This proves the congruence on $\Gamma_1(M_0)$ without requiring extra divisibility of $q+1$. Since (3) has a single weight we obtain a cusp section at this level modulo $p^m$ by the expansion principle and prime-to-$p$ auxiliary descent. It lifts to a characteristic-zero cusp form at the same level: the obstruction group on the special fiber is $H^1(\omega^{A+1+j}(-\mathrm{cusps}))$, dual by Kodaira–Spencer to $H^0(\omega^{2-(A+1+j)})=0$ since the weight is greater than two. Successive lifting and proper formal functions give the assertion over the complete coefficient ring.

## Exact interval interpolation

Recover the unknowns in increasing order of $k$. Earlier terms of (4) are now known, so subtract their entire contribution to index $k$. The remaining equations use only $P_j(v;0)$ for even $j$. Assign zero mass at each unused integer of the interval $[-R,R]$, including zero. For every $n$ prime to $p$ in the interval take as coordinate the unique unit $v_n\equiv n\bmod p$ satisfying
$$
                         n=v_n+\frac{pqk}{4a v_n}.
$$
This exists by Hensel even at unused indices. For $p\mid n$ use $v_n=n$. The coordinates satisfy $v_{-n}=-v_n$ and
$$
                 v_p(v_n-v_{n'})=v_p(n-n')\qquad(n\ne n').
$$
For two units subtract the displayed equations; for a unit and a nonunit both sides are zero. The two nonunits case is immediate.

The evaluation matrix of all $P_j(z;0)$ for $0\le j\le2R$ at these coordinates has integral entries and unit determinant. Indeed the leading coefficient of $P_j$ is $1/j!$. The Vandermonde product has the same valuation as that on $2R+1$ consecutive integers, which is the valuation of $\prod_{j=0}^{2R}j!$. This proves the unit assertion. The even masses $v_n^A Z_\eta(B,n)/r$ have zero odd moments by symmetry, so the even rows alone suffice. Inversion recovers the masses, and the multiplier at every used index is a unit. This proves the theorem.

In particular the individual complete Hilbert reading problem can be examined in ordinary homogeneous classical weights with an explicit linear dependence on the length of the unary interval. The argument supplies an exact interpolation bound, not the nonzero full-orbit input at infinitely many study primes.

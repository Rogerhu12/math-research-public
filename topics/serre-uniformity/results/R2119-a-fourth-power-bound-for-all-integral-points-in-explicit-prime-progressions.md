# A fourth-power bound for all integral points in explicit prime progressions

**Theorem (proved).** Let $p\equiv1\bmod4$ be a sufficiently large nonsplit-normalizer prime of a non-CM rational elliptic curve. Write $s=(p-1)/2=Nm$ with $N$ a power of two and $m$ odd. If some $k\mid m$, $k>1$, satisfies
$$
                                 p>(2Nk)^{Nk},                          \tag{1}
$$
then every **integral** invariant satisfies the absolute effective bound
$$
                               \boxed{\,h(J)\ll p^4\,}.                  \tag{2}
$$
There is no test on the real marking, the reduction at two or three, class numbers or a character table. In particular (2) holds for every sufficiently large $p\equiv13\bmod24$ and more generally on each progression fixing $N\ge2$ and requiring any fixed odd $k>1$ to divide $m$.

For $J=A/B^p$ reduced with $B$ square, put
$$
                       b(k)=1+\sum_{d\mid k,\ d>1}
                                  \frac{\varphi(d)}{\operatorname{ord}_d(2)} .
$$
There are at least $r=b(k)-1$ simultaneous split directions. For the corresponding labels $x_v\in\mathbf F_2^r$ on the actual poles and the real place, $H_v=\log^+|J|_v$, $H=\sum H_v$, $0<\delta\le1/4$, one has
$$
           H\ll\delta^{-2}p^4\quad\text{or}\quad
     \left|\sum_v(-1)^{l(x_v)}H_v\right|\le\delta H
                        \quad\text{for every nonzero linear }l .         \tag{3}
$$
In particular if (1) holds along a sequence with the number of divisors of $k$ tending to infinity, then the guaranteed dimension tends to infinity, since $b(k)$ is at least that divisor count.

## 1. A small-support independence lemma

For $x\in\mathbf F_p$ let $h_0(x)$ be parity of the absolute value of the representative between $-s$ and $s$. Thus $h_0(0)=0$. If $a_1,\ldots,a_t$ are distinct modulo sign and nonzero, then
$$
                 p>(2t)^t\quad\Longrightarrow\quad
       \sum_{i=1}^t h_0(a_i x)\ \text{is nonconstant on }\mathbf F_p^\times .
                                                                            \tag{4}
$$
The assertion also holds for $p\equiv3\bmod4$.

Take a primitive $p$-th root $\xi$ over $\overline{\mathbf F}_2$. For $z\ne0$,
$$
                 \sum_x h_0(x)\xi^{2zx}
                         =\frac{1}{\xi^z+\xi^{-z}} .
$$
Indeed for $s$ even the odd representatives form the progression $1-s,3-s,\ldots,s-1$, and for $s$ odd they form $-s,2-s,\ldots,s$. Summing the progression gives the same expression using $2s\equiv-1$ or $2(s+1)\equiv1\bmod p$. This is the additive transform used in [the Sylow comparison](R2119-the-sylow-two-component-of-the-real-marking-and-the-two-ordinary-disks-at-primes-one-modulo-four.md).

If the sum in (4) is constant $b\in\mathbf F_2$ off zero, its transform is $b$ at every nonzero frequency. For $t=1$ nonconstancy is immediate. For $t\ge2$ choose a common nonzero dilation $u\bmod p$ such that the least absolute representatives $l_i$ of $u/a_i$ satisfy
$$
                           0< l_i < p/(2t).
$$
Here the signs have been discarded. Indeed place the $p$ points with coordinates the least nonnegative residues of $v/a_i$ divided by $p$, $v\bmod p$, in $(2t)^t$ equal half-open boxes in $[0,1)^t$. Take $u$ the difference of two indices in a shared box. The $l_i$ are distinct.

Set $D_i(X)=X^{l_i}+X^{-l_i}$. Clearing the transform identity at the frequencies $uz$ gives
$$
             \sum_i\prod_{j\ne i}D_j(X)+b\prod_j D_j(X)=0
                                      \qquad(X=\xi^z).
$$
This holds even for $z=0$ since $t\ge2$. The exponents lie in an interval of length at most $2\sum l_i<p$. Yet the highest exponent occurs once: for $b=1$ use all positive terms, and for $b=0$ omit the unique smallest $l_i$ and use all other positive terms. Multiplying by the lowest required monomial yields a nonzero polynomial of degree less than $p$ vanishing on all $p$ roots. This proves (4).

## 2. The number of character orbits

Use $G=\mathbf F_p^\times/\{\pm1\}=G_2\times G_o$ with $|G_2|=N$, and the $U_o$ of [the maximal odd quotient theorem](R2119-split-lifts-and-simultaneous-pole-balance-on-the-maximal-odd-quotient-at-every-prime.md). Put
$$
                     h_N(x)=\sum_{z\in G_2} h_0(zx),\qquad x\in G_o .
$$
Using the odd-order lifts and $h_0(y)=\varepsilon(y)+\varepsilon(y/2)$ gives
$$
                       h_N(x)=U_o(x)+U_o(x/\bar2)+\text{constant}.
$$
In fact $h_0(y)$ for a residue in the lower half is its parity, and on the upper half the parity is reversed. The constant arises from changing the lifts of $G_2$ after multiplying by $1/2$.

Let $C\subset G_o$ have order $k$. The $k$ translates $h_N(ax)$ for $a\in C$ are independent **modulo constants** by (4). A nonempty sum corresponds to a union of distinct cosets of $G_2$, containing at most $Nk$ labels. A constant on $G_o$ would then give a constant on all nonzero residues. The span in the quotient by constants thus contains the regular module for $C$.

After extending scalars, every character of $C$ occurs, including the trivial one since we have a regular module even in the quotient by constants. Thus for every Frobenius orbit of characters of $C$ there is some **nontrivial** $\psi$ of $G_o$ restricting into it with
$$
                    \widehat U_o(\psi)\ne0,\qquad \psi(\bar2)\ne1.       \tag{5}
$$
Indeed the Fourier support of the translates is contained in that of $h_N$ off the trivial character, and the nontrivial coefficients of the latter are $(1+\psi(\bar2)^{-1})\widehat U_o(\psi)$. Distinct restricted orbits need distinct source orbits. This proves the lower bound $b(k)$.

## 3. Why one transform suffices here

We use the **actual** real label $a_0$, without identifying it by a comparison at two. In this setting one does not need the transform at the inverse character, even for square $B>1$. We spell out the component convention.

Let $T=F^{G_2}$ for $F=\mathbf Q(\zeta_p)^+$. On a signature function $v(x)=\operatorname{sgn}_2(\sigma_x u)$, the action of $\sigma_y$ sends $v(x)$ to $v(xy)$. Call the simple component on which the functions $\psi(x)$ and their Frobenius conjugates lie $S$. The norm to $T$ of a sine ratio for an odd generator has nonzero signature projection to $S$ by (5). Thus signatures are injective on the unit component $S$ modulo squares, of dimension $\dim S$. Also the $S$ component of $\operatorname{Cl}(T)[2]$ vanishes, by the argument of [the circular-unit theorem, §1](R2119-no-loss-to-the-class-group-on-the-signature-components-and-a-lift-criterion-with-arbitrary-poles.md). Specifically C. Greither, [*Class groups of abelian fields, and the main conjecture*](https://doi.org/10.5802/aif.1299), 1992, Theorem 4.14 and proof of Corollary 4.15, pp. 495–496, compares the small circular index and the class group on the **same** module component, with one extra copy modulo two for the index. The normed sine ratio is primitive there and its square is small circular. Hence the index has length at most one and the class component has length zero. No pairing with an opposite character enters.

On the inverse input summand for the half products the leading function is $u_e(x)=\sum_v e(v)U_o(xv/c)$, which maps isomorphically onto $S$. The value class is also on $S$: translating $v$ by $y$ acts on the value by $\sigma_{y^2}$ and on the leading class by $\sigma_y$. The inverse of squaring on the odd group permutes the same Frobenius orbit of characters. For the quadratic layer the same observation applies to each block separately under the odd subgroup. The half-divisor map, the norm to $T$ and the unique descent on a nontrivial component in §2 of [the first even layer theorem](R2119-split-directions-from-the-first-even-layer-when-the-odd-value-map-vanishes.md) all commute with that odd group action. In particular after descent the even-valuation class is a unit modulo squares by the vanishing just proved. This justifies the use of only (5) in both constructions.

## 4. Split directions for every marking

For each of the $b(k)$ orbits choose the actual $a_0$ in the sense of the maximal odd quotient theorem, the same label for all of them. If $\psi(a_0)\ne1$, use the trace solution in §3 there, giving one match before the order equation. If $\psi(a_0)=1$, use the first even layer theorem, giving $\dim S$ matches before that equation. Inputs for different orbits are independent and each nonzero sum gives a nonconstant vector of half-product exponents. Thus the geometric nonsquareness test applies. The condition of even order at the actual cusp is just one linear equation on their sum. This leaves at least $b(k)-1$ independent split directions. The real sign is positive at even order, as in the two constructions.

For every nonzero linear combination use [the character-period estimate](R2119-simultaneous-vanishing-on-a-cusp-orbit-and-a-height-bound-by-the-character-period.md) with period at most $2m\le s$, using the two-block balanced lifts when necessary. Within each parity block the binary adjacent vector has even support and can be lifted with signs of sum zero. All pole and leading-unit bounds therefore persist for such sums. This proves (3). For integral $J$ the only mass is at infinity and $b(k)\ge2$, giving (2) with any fixed $\delta$ in the indicated range.

The argument does not require the odd quotient to have a fixed small divisor across the entire sequence, but (1) is a real restriction. The polynomial window in (2) also remains open.

# Four Hasse coefficients and one Frobenius correction for the first joint Hermite digit

Use the fixed weight-one section $F_2(t)$ and two period solutions $A(t),tB(t)$ of [the Mehler three-isogeny formula](2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md). Put $W=27/(4t^3+27)$ and $Z=tB/A$. The equality of the two separate original order-$n$ angles gives the characteristic-zero coefficient $[Z^n] AF_2$. Here $F_2=t^6+O(t^9)$ is algebraic over $\mathbf Q(t)$. We compute its first inert digit at $n=p+1$ through $p^2$ using integer polynomial coefficients of the one Weierstrass family $Y^2=f(X)$, $f(X)=X^3+tX+1$. After this replacement the residue can be taken on the fixed algebraic curve on which $F_2$ is a function.

For every positive odd integer $M$ prime to three write
$$
 H_M(t)=[X^{M-1}] f(X)^{(M-1)/2}.
$$
These are also the coefficients $M[T^M]\log_E(T)$ in the parameter $T=-X/Y$ of the same family. Indeed put $w=X^{-1/2}$; $T=w/\sqrt{1+t w^4+w^6}$ and the invariant differential is $dw/\sqrt{1+t w^4+w^6}$. Changing the residue for the coefficient of the logarithm, or differentiating the inverse by Lagrange's formula, gives $[w^{M-1}](1+t w^4+w^6)^{(M-1)/2}$. Reversing the cubic gives the displayed $X$-coefficient.

## Two terminating parameter families

For $M=6h+1$ put $c_M=H_M(0)=(3h)!/((2h)!h!)$. For $M=6h-1$ put $d_M=[t]H_M=(3h-1)!/((2h-1)!(h-1)!)$. With $v=-4t^3/27$ there are equalities of polynomials
$$
\begin{aligned}
 H_M/c_M&={}_3F_2\left((1-M)/3,(1-M)/12,(7-M)/12;
                                     1/3,2/3;v\right),&&M=1\bmod6,\\
 H_M/(t d_M)&={}_3F_2\left((2-M)/3,(5-M)/12,(11-M)/12;
                                    2/3,4/3;v\right),&&M=5\bmod6.
\end{aligned}                                                        \tag{1}
$$
In the first case a term $t^{3j}$ uses $2h-j$ cubic factors, $3j$ linear factors and $h-2j$ constant factors. In the second case $t^{1+3j}$ uses $2h-1-j,1+3j,h-1-2j$ factors, respectively. Successive ratios give (1), including the first zero after the final nonzero multinomial coefficient. At parameter $M=0$ the first hypergeometric series cancels the common $1/3$ and gives $A(t)$, and the second cancels the common $2/3$ and gives $B(t)$. Here evaluation at zero refers to the coefficients as polynomials in the free parameter, before fixing a terminating integer.

Let $p=6k-1$ be a sufficiently large prime. Work first modulo $t^{p-4}$, retaining degrees at most $p-5$. Every coefficient on the right of (1), viewed as a polynomial in $M$, has coefficients in $\mathbf Z_p$ in this window. In fact $3j\le p-5$ guarantees that $j!$ and the factors from $(1/3)_j,(2/3)_j,(4/3)_j$ are units. It follows by linear interpolation in this parameter that
$$
 \begin{aligned}
 J&=\tfrac16\big(11H_{5p}/c_{5p}-5H_{11p}/c_{11p}\big)
                                   \equiv A\pmod{p^2},\\
 B_*&=\tfrac16\big(7H_p/(td_p)-H_{7p}/(td_{7p})\big)
                                   \equiv B\pmod{p^2}.
 \end{aligned}                                                       \tag{2}
$$
These are congruences in the truncated integral ring. The factors $11$ and $5$, or $7$ and $1$, cancel the actual linear coefficient of the corresponding parameter polynomial. In particular (2) pays the first-order parameter change in replacing an analytic period by a terminating Hasse coefficient.

Globally $H_p$ is the ordinary Hasse polynomial of the displayed cubic. Three other integer-coefficient identities modulo $p$ are
$$
          H_{5p}\equiv2t^p H_p,\qquad H_{7p}\equiv3H_p,\qquad
                      H_{11p}\equiv20t^p H_p .                       \tag{3}
$$
For $M=jp$ factor the exponent into $(p-1)/2+p(j-1)/2$, and apply the freshman's dream to the second factor. In the first factor the only available index congruent to $-1\bmod p$ is $p-1$, since its degree is $3(p-1)/2$. This leaves the coefficients of $X^{j-1}$ in $(X^3+t^pX+1)^{(j-1)/2}$, giving (3). The factorial formulas show $v_p(c_{5p})=v_p(c_{11p})=1$ (the respective triples of integer-part valuations in the factorials are $(2,1,0)$ and $(5,3,1)$). The integers $d_p,d_{7p}$ are units by their formula and (3). Thus we may, and now do, replace $H_{5p}$ in $J$ by $H_{5p}-2t^p H_p$ and $H_{11p}$ by $H_{11p}-20t^p H_p$. This gives a globally $p$-integral polynomial $J$ of constant term one with the very same coefficients in (2). The polynomial $K=t B_*$ has $[t]K=1$ and $K\equiv H_p/d_p\bmod p$ globally.

## A residue on the fixed algebraic base

Let $o$ be the branch of $F_2$ above $t=0$ defining the rational Taylor expansion. Its local parameter is $t$. For all sufficiently large $p$,
$$
 [Z^{p+1}] A F_2\equiv
    \operatorname{Res}_{o}\left(
              F_2(t) W(t)\frac{J(t)^{p+1}}{K(t)^{p+2}}\,dt\right)
                                                         \pmod{p^2}. \tag{4}
$$
To see the precision directly, change the residue by $Z=tB/A$ and $dZ=W\,dt/A^2$. The exact expression is $[t^{p+1}]F_2W A^{p+1}B^{-p-2}$. Since $F_2$ vanishes to order six, (2) provides every term of $A$ and $B$ that enters. Both constant terms are one. Replacing these units through $p^2$ and using $K=tB_*$ gives (4). No formal Schwarz differential or logarithmic kernel remains in this algebraic residue. One may alternatively take $[t^{p+1}] F_2 W J^{p+1} B_*^{p^2-p-2}$: the binomial expansion of $B_*^{p^2}$ is one modulo $p^2$ in the required window, since its positive terms start at degree three and fewer than $p$ such factors can contribute.

In particular the residue in (4) is in $p\mathbf Z_p$. Its quotient by $p$ is nonzero modulo $p$ exactly when $N_p(0)$ of the fixed degree-fourteen section is a unit. Indeed (1) of the Mehler formula gives $v_p([Z^{p+1}]AF_2)=2v_p(u_{p+1})-1$, and $v_p((p+1)!)=1$. The equality applies to the original full conductor and the normalized spherical angle. Its full seven-cutoff multiplicative factor at the endpoint is in the degree-fourteen proof.

## The same four coefficients from the first two Frobenius corrections

Put
$$
 Q(X)=\big(f(X)^p-(X^{3p}+t^p X^p+1)\big)/p\in\mathbf Z[t,X],\qquad
 I_{a,b}(t)=[X^{bp-1}]f(X)^{(p-1)/2}Q(X)^a .
$$
For $0\le a\le2$ the polynomials $\sum_{b\ge1} I_{a,b}Y^{b-1}$ have $Y$-degrees at most $3a$, independently of $p$. This follows from $\deg_X Q\le3p-1$ and $\deg_X f^{(p-1)/2}=3(p-1)/2$. They are the coefficient extractions at indices $-1\bmod p$ in the single, untwisted $X$-variable with the original family variable $t$ retained.

For clarity in this calculation we may work up to and including degree $p-4$ in $t$, still below $p$; the extra coefficient is available when dividing a polynomial by $t$. With $I_{0,1}=H_p$ the necessary formulas are
$$
 \begin{aligned}
 H_{5p}&=2p I_{1,2}+p^2 I_{2,5},\\
 H_{7p}&\equiv3H_p+3p(I_{1,1}+2I_{1,4})\pmod{p^2},\\
 H_{11p}&\equiv20p I_{1,2}
                       +10p^2(I_{2,2}+3I_{2,5})\pmod{p^3}.
 \end{aligned}                                                       \tag{5}
$$
The first equality is exact in the truncated ring. Write $m=(j-1)/2$ and expand
$f^{(jp-1)/2}=f^{(p-1)/2}((1+X^{3p}+t^pX^p)+pQ)^m$. In the specified $t$-window one may set $t^p=0$ throughout. At step $a$ the remaining coefficient is
$$
 \binom ma p^a
 [Y^{j-1}](1+Y^3)^{m-a}\sum_b I_{a,b}Y^{b-1}.
$$
Extracting the coefficients for $j=5,7,11$ proves (5). The first and third rows require precision through $p^3$ because their normalizing constants have valuation one. Only the indicated terms are used in (4). The $X$-dimension of these extractions stays bounded. The polynomials in $t$ still vary with $p$.

There is a geometric check on the complementary period at the first precision. Write $K_0=H_p/d_p$ over $\mathbf F_p$. It solves (5) of the Mehler formula, as follows directly from the coefficient ratio in (1) after the common parameter cancellation: when applying the second-order equation to the polynomial the terminating coefficient also kills the next term modulo $p$. At a simple zero $\xi$ of $K_0$ with $4\xi^3+27\ne0$, the double-pole differential $W\,dt/K_0^2$ has residue zero, since $K_0''(\xi)/K_0'(\xi)=W'(\xi)/W(\xi)$. This includes the marked simple zero at $0$. On the smooth locus all zeros are simple: the order of $K_0$ is less than $p$ and the regular second-order equation forbids any multiplicity between $2$ and its degree. At the three singular fibres $4t^3+27=0$, the cubic factors as $(X-b)^2(X+2b)$ with $b\ne0$; expanding $(X-b)^{p-1}(X+2b)^{(p-1)/2}$ after translation gives $H_p=(3b)^{(p-1)/2}\ne0$ there. The coefficient at $X^{p-1}$ is unchanged by translation for a polynomial of degree $<2p-1$ in characteristic $p$. Thus this complementary-period differential has its logarithmic residues only at the fixed singular fibres (with the point at infinity checked by degree).

In (4) the factor $F_2 J^{p+1}/K^{p+2}$ retains the actual section and the higher pole orders. Its poles above supersingular points cannot be discarded by the simple-residue check on $W\,dt/K_0^2$. Nonvanishing of (4) after division by $p$ for infinitely many inert primes would imply the requested infinitude of finite usual primary groups. The four polynomial reductions and their Frobenius corrections compute the specified residue and leave that nonvanishing to be proved.

# Two full scheme traces on the ordinary étale kernel for the second and third Teichmüller coefficients

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $M=90$, and $\nu=dx/(2y)$. For a sufficiently large good ordinary prime $p$ use the marked embedding of $K$ in $\mathbf Q_p$, and put $\pi=\psi(\mathfrak p)$, $\pi\bar\pi=p$, with $\pi$ a uniformizer there. Write $a_p=\pi+\bar\pi$. Use the rational function $F$ and the finite images of the genuine ordinary measure $C_p$ of [the fixed elliptic function for the ordinary residue classes, (1)–(2)](2026-12-09-the-ordinary-residue-masses-as-values-of-one-fixed-elliptic-function-and-the-integral-addition-kernel-at-all-depths.md). In particular $F$ retains all conductor-$90$ marks of $E$ and uses their original weights. It is invariant under $\mu_6$, vanishes at $O$, and has simple poles supported on the nonzero $M$-torsion. If $B$ is such a pole, write $r_B=\operatorname{res}_B F\nu$.

For a positive integer $m$ use the division function $\psi_m$ with divisor $[m]^*[O]-m^2[O]$, and put $J_m=d\log\psi_m/\nu$. Take $J_1=0$. The choice of scalar of the division function has no effect. In characteristic zero set
$$
                    h(B)=-J_{91}(B)/(90\cdot91).
$$
At these nonzero old points this also equals the original reduced zeta value $Z(B)$, by the division identity in (8) with $91$ in place of $p+1$. Set $F_0=F$. There are unique fixed rational functions $F_s$, for $s=1,2,3$, with only simple poles allowed at the same old points, whose residues against $\nu$ are $r_Bh(B)^s$, and which satisfy $F_s([v]P)=v^{-s}F_s(P)$ for $v\in\mu_6$. Their existence and the stated normalization will be proved below. All four are defined over a fixed number field. Exclude finitely many primes of bad reduction of the curve, normalized functions, and their old divisor, including those dividing $90\cdot91$.

Work over a good unramified coefficient ring $I$ containing the fixed data at the marking. In the coordinate algebra
$$
                 A=\mathcal O(E[\bar\pi]\setminus\{O\})
$$
over $I$, define
$$
       K_p=J_{p+1},\qquad W_p=(K_p^{p-1}/a_p-1)/p.                 \tag{1}
$$
This is a finite étale algebra of rank $p-1$. The function $K_p$ is a unit and $W_p$ is integral in this algebra. Write bars for reduction to its residue algebra, and take the following two traces in characteristic $p$:
$$
 T_j=\operatorname{Tr}_{(A/p)/(I/p)}
       \left(\sum_{s=0}^j {j\choose s}(-\bar W_p)^{j-s}
                         \frac{\bar F_s}{\bar K_p^s}\right),
                        \qquad j=2,3.                              \tag{2}
$$
With $X=[1+p]-1$ as Iwasawa parameter, one has
$$
               C_p(X)\in(p,X^4)\quad\Longleftrightarrow\quad
                              T_2=T_3=0.                             \tag{3}
$$
Thus a nonzero entry is a sufficient test for finiteness of the usual $p$-primary group on the original curve, by [the ordinary comparison](2026-12-09-the-exact-common-denominator-exponent-of-the-original-ordinary-moments-after-removing-the-horizontal-factors.md). Vanishing on the right determines a reduction modulo $p$. The order of the characteristic-zero series can require more precision. Formula (2) sums over the entire primitive étale kernel. All Teichmüller representatives and the higher-level points used to prove it have disappeared from the test.

## A cyclic trace in characteristic p

In this part work over the algebraic closure of the residue field. Put $\phi=[\bar\pi]:E\to E$ and $\lambda=\bar\pi\bmod\mathfrak p$, so $\phi$ is separable of degree $p$ and $\phi^*\nu=\lambda\nu$. For the proof let $P$ be the reduction of $[M]^{-1}Q_2$ with the precise pairing convention of the linked ordinary mass formula. Write $x=\phi P$ and $T=[p]P$. These two points have exact order $p$, and $T$ generates $\ker\phi$. All assertions about rational functions below are independent of this generator up to the explicit normalizations.

Let $D=\phi^*[O]$. The space of functions with poles bounded by $D$ has dimension $p$ by Riemann–Roch. The invariants of translation by $T$ in this space descend under the cyclic étale quotient and have poles bounded by $[O]$ there. They are the constants. The translation is unipotent in characteristic $p$, so the dimension of the invariant space gives exactly one Jordan block. There is a function $U$ with $U(Z+T)-U(Z)=1$. Replacing it by $(U(Z)-U(-Z))/2$ preserves this difference and makes $U$ odd. All its poles are simple, and the residues of $U\nu$ at the kernel points have the same nonzero value $d$: translation moves them transitively and $U$ is nonconstant. Put $L=U/(\lambda d)$ and $\gamma=1/(\lambda d)$. Then
$$
                   L(Z+T)=L(Z)+\gamma.
$$
The residue of $L\nu$ at each kernel point is $1/\lambda$. For a sixth root $v$, the functions $L([v]Z)$ and $v^{-1}L(Z)$ have equal principal parts at every kernel point. Oddness gives equality.

For every positive $m$ prime to $p$ there is a useful exact addition formula:
$$
            L([m]Z)=mL(Z)+m^{-1}J_m(\phi Z).                       \tag{4}
$$
Indeed the difference $L([m]Z)-mL(Z)$ is invariant under translation by $T$, and descends to a function on the target of $\phi$. Its poles are at most simple. At a nonzero target point with $[m]Y=O$, its residue against $\nu$ is $1/m$. The residue at $O$ is $1/m-m$. The factor $\lambda$ from descending a residue cancels the factor $1/\lambda$ in the residue of $L$. These are exactly the residues of $m^{-1}J_m\nu$, by the divisor of the division function. Both functions are odd and therefore their difference is zero. This also proves the formula when the residues vanish at a particular point.

Define $S_s$ on the target by
$$
           S_s(\phi Z)=\lambda^{-1}
                    \sum_{i\bmod p} L(Z+iT)^s F(Z+iT),
                              \qquad 0\le s\le3.                    \tag{5}
$$
For $s=0$ the function is $F$. To verify this with the old marking, the residue of $F\nu$ at an $M$-torsion point $B$ in its old pole support is $M^{-1}$ times the finite alternating Fourier sum of the old weights at that frequency. Multiplication by $\bar\pi$ on frequencies is adjoint to multiplication by $\pi$ on the old arguments, and $\eta(\pi)=1$. Thus $r_{\phi B}=r_B$ and the support is permuted. The two functions in (5) at $s=0$ consequently have the same poles and residues. Their values at $O$ agree: $\sum_{i\bmod p}F(iT)=0$ follows by summing the original masses in the zero residue class from level two to level one, both of whose zero masses vanish. This also gives the required identity in the residue field.

For $s\ge1$, apply (4) with $m=91$ at an old pole. Since $[91]B=B$, it gives $L(B)=h(\phi B)$. Over the old divisor, exactly one possible pole of $F$ belongs to each fiber of $\phi$, as $\phi$ permutes $E[M]$. The residue of $S_s\nu$ at the image point is consequently $r_{\phi B}h(\phi B)^s$. The only additional possible pole is $O$, of order at most $s$. The coefficient of its top order is proportional to $\sum_i F(iT)=0$, using the equal principal parts of $L$ at the kernel. Moreover $S_s([v]Z)=v^{-s}S_s(Z)$. In a local parameter linear under $\mu_6$ (for instance $-x/y$), no negative exponent strictly between $-s$ and zero has this character for $s=1,2,3$. Thus $S_s$ is regular at $O$.

The sum of the fixed algebraic numbers $r_Bh(B)^s$ vanishes in characteristic zero: it reduces to zero by the residue theorem just proved at all sufficiently large ordinary primes. There are infinitely many split primes. In characteristic zero the residue sequence for differentials with simple poles on a smooth projective curve now supplies a differential with these residues. Divide by $\nu$ and project onto the $v^{-s}$ character. The residues already have that character for the function (the pullback of $\nu$ scales by $v$), so projection preserves them. The only ambiguity was a constant function and its projection is zero. This constructs $F_s$ over a fixed number field. After spreading out, (5) equals the reduction of $F_s$ by the same uniqueness. In particular all $S_s$ are obtained from the four characteristic-zero functions specified above.

## Exact weights on every Teichmüller orbit

For $1\le r<p$, let $P_r=[r^p]P$ and $q_p(r)=(r^{p-1}-1)/p\bmod p$. The integer $r^p$ is the Teichmüller representative modulo $p^2$. Multiplication of this representative by $(1+p)^b$ gives the point $P_r+brT$, $0\le b<p$. By (4) and the translation formula,
$$
 \frac{L(P_r)}{r}=L(P)+\beta_r,\qquad
          \beta_r=\frac{J_r(x)}{r^2}+\gamma q_p(r).            \tag{6}
$$
Here and below divisions by $r$ are in the residue field. Taking $m=p+1$ in (4) at $P$ gives $\gamma=J_{p+1}(x)\ne0$. More generally taking it at $[r]P$ gives $J_{p+1}([r]x)=r\gamma$. The endomorphism induced by arithmetic Frobenius on $E[p]^{\mathrm{et}}$ acts by $a_p\bmod p$ (also by the characteristic polynomial $X^2-a_p X+p$). The function $J_{p+1}$ is defined over $\mathbf F_p$, so
$$
                        \gamma^{p-1}=a_p\bmod p.                    \tag{7}
$$

We next use the characteristic-zero étale kernel on the canonical CM model to identify the combined correction in (6), including its Fermat quotient. For any nonzero point $y$ in that kernel take an additive uniformizing representative $z_y$ on the complex curve and $Z(y)=\zeta(z_y)-\bar z_y/A_\Lambda$. This quantity is algebraic on the marked torsion. For $N=p+1$, $[N]y=y$. Logarithmically differentiating $\sigma(mz)/\sigma(z)^{m^2}$ gives $J_m(y)=m Z([m]y)-m^2 Z(y)$ whenever both arguments are regular. Consequently
$$
 K_p(y)=-p(p+1)Z(y),\qquad
 \frac{K_p([r]y)}r-K_p(y)=-p(p+1)\frac{J_r(y)}{r^2}.              \tag{8}
$$
These algebraic identities pass to the marked local field. All division functions used in (8) have integral logarithmic derivatives at the indicated nonzero étale points: their degrees are prime to $p$ and the respective kernels have disjoint reductions there. The special-fiber calculations preceding (7) show that $K_p$ is a unit everywhere on the finite étale scheme and that $K_p^{p-1}-a_p$ vanishes identically on its reduced special fiber. This proves the integrality in (1), without choosing a point for the definition of $W_p$.

For $y$ lifting $x$, equation (8) gives
$$
 \frac{(K_p([r]y)/K_p(y))^{p-1}-1}{p}
        \equiv q_p(r)+\frac{J_r(x)}{r^2\gamma}
                         =\beta_r/\gamma\pmod p .
$$
In fact $K_p([r]y)/(rK_p(y))=1-p(p+1)J_r(y)/(r^2K_p(y))$, and $-(p-1)(p+1)\equiv1\bmod p$. Multiplying by $K_p(y)^{p-1}/a_p\equiv1$ proves the exact relation
$$
                       \bar W_p([r]x)-\bar W_p(x)=\beta_r/\gamma .
                                                                       \tag{9}
$$

It remains to insert these identities into the original group ring. For $Z=P_r+brT$ one has $b=L(Z)/(r\gamma)-L(P)/\gamma-\beta_r/\gamma$. By (9) this becomes
$$
 b=\frac{L(Z)}{\bar K_p([r]x)}-\bar W_p([r]x)+c,
                  \qquad c=\bar W_p(x)-L(P)/\gamma .
$$
For this fixed $r$ the $p$ choices of $b$ run through the whole fiber at $[r]x$. Equation (5) calculates the sum of each power of $L(Z)$ against $F(Z)$. Summing over all $r$ therefore gives the raw $j$th power moment $\sum_{r,b} b^j F(P_r+brT)=\lambda\sum_{i=0}^j\binom ji c^{j-i}T_i$, with $T_0,T_1$ given by the same trace expression as in (2). The finite image of $C_p$ has the additional unit factor $\bar\pi^{-2}$ and uses the binomial coefficients $\binom bj$ for its $X^j$ coefficients. All these normalizations are units or lower-triangular basis changes for $j\le3$. The two lowest moments of $C_p$ vanish by the unconditional rank-two zero, as in [the ordinary moment criterion](2026-12-09-the-exact-common-denominator-exponent-of-the-original-ordinary-moments-after-removing-the-horizontal-factors.md), so $T_0=T_1=0$. This gives (3); if $T_2=0$ the cubic coefficient reduces to $\bar\pi^{-2}\lambda T_3/6$, and the quadratic coefficient always reduces to $\bar\pi^{-2}\lambda T_2/2$. Passing to the quotient at level two retains all degrees below four modulo $p$, since $(1+X)^p-1=X^p$ there.

The four characteristic-zero functions in (2) have fixed old pole divisors. The remaining inputs are the primitive étale kernel, its full algebra trace, and the first $p$-adic digit of the single division logarithm in (1). Infinitude would follow if either trace in (2) were nonzero for infinitely many ordinary primes. This nonvanishing has yet to be proved.

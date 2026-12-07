# R135 supplement. A fixed Riemann–Roch space and a common coefficient bound for the two actual auxiliary traces

This uses the signed tables of R132 and R134 with their absolute normalizations R133 and R135. Write $d=137,219$ and respectively $d'=1,3$, $P_{d'}=U,P_3$, $\delta=11-4i,3-8i$, $N\delta=d/d'$. Put $K=\mathbf Q(i)$, $E:y^2=x^3-x$, $T=(0,0)$, and use the common analytic uniformization and differential $\omega=dz$. On the doubled-period curve $E'$ of R87 put
$$
       s=\Sigma/U,\qquad X=s^4=\wp(z)^{-2},\qquad t=s',\quad t^2=1-X .
$$
In particular $ds=t\omega$. The coefficients of all the polynomials below use the same $s,X,t,U(0)=1$ normalization at every prime.

Let $Q=\pi\bar\pi=1\bmod8$ be a sufficiently large good prime and $i_Q=i\bmod\bar\pi$. Write $m=Q-1,\ n=m/4$. For any original angular label $u\in\mathbf F_Q^\times/\mu_4$, choose a representative and take a primitive norm-$Q$ quaternion $A+Bj$ with
$$
                B/A=i_Q/u \pmod{\bar\pi}, \qquad NA+NB=Q.                  \tag{1}
$$
One may take $A=x+iy,\ x=1\bmod4,\ y$ even, and $B=z+iw$ with $z,w$ even. The norm-$Q$ representatives in the R108 certificate give all nonaxis row slopes $B/A$: the $Q+1$ distinct kernels in the split Hamilton order correspond to the projective lines and the first row is $(A,B)$ off the two axes. Its sign convention for the displayed angle $-B/A$ simply permutes the lines available for (1). This choice is an interpolation of the required argument $i_Q/u$; the old coefficient at $u$ is still the one computed by R133 or R135. In particular $A,B$ have nonzero reduction at the named Gaussian prime. Put $\kappa=\bar\delta B$ and form the **characteristic-zero** rational function
$$
                 F=\frac{P_d(Az)P_{d'}(\kappa z)}{U(z)^{dQ}} .              \tag{2}
$$
There exist polynomials $g=g_{d,A,B}\in\mathbf Z[i,1/2][X]$ such that $F=g(X)$ for $137$ and $F=t\,g(X)$ for $219$. Their degrees are at most $\lfloor137Q/4\rfloor$ and $\lfloor(219Q-2)/4\rfloor$, respectively.

Indeed the quadratic parts of the line multipliers cancel because $dNA+d'N\kappa=dQ$. If the two coordinates of a Gaussian integer $\alpha$ are not both odd, the semicharacter of $U(\alpha z)$ is that of $U(z)^{N\alpha}$; on $a+ib$ their ratio is $(-1)^{\Re\alpha\,\Im\alpha(a+b)}$. This applies to $A,\kappa$. The extra sign of $P_{219}$ and $P_3$ is $(-1)^{a+b}$. Pullback through the odd $A$ preserves that character; pullback through the even $\kappa$ kills it. Thus in the 219 case division by $t$ removes the remaining character. Both final quotients are elliptic and invariant under $i$, so belong to $K(X)$. Their coefficients descend to $K$ by their expansions at zero, since $X=z^4+\cdots$. At the finite value $X=1$, a pole of the 219 quotient would give a pole even after multiplication by $t$, as $t^2=1-X$; this contradicts (2). The only other possible pole lies above $X=\infty$, at $T$. There $U$ has a simple zero and $t$ a pole of order two. This proves polynomiality and the degree bounds.

For precise integrality put $D_\alpha=U(\alpha z)/U(z)^{N\alpha}$ for $\alpha=A,\kappa$. Each is a polynomial in $X$ with constant one and no finite roots outside $X(S)$ for $[\alpha]S=T$. Hence, with the multiplicities of its finite roots, it is a product of $1-x(S)^2X$. At every odd place, including those dividing $N\alpha$, such $S$ have nonzero good reduction because $[\alpha]S=T$ does. Thus $D_\alpha\in\mathbf Z[i,1/2][X]$. In the true local variable $s$, the formal group of $E$ is integral away from two. Indeed $s^2=1/x$ and $s$ is the unique unit-linear square-root change of parameter from $-x/y$ at the origin; the coefficients and those of its inverse are integral after inverting two. All Gaussian endomorphisms preserve this formal group. Thus $s(\alpha z)$ and $t(\alpha z)=\sqrt{1-s(\alpha z)^4}$ with constant $1$ in the latter are integral there. With the actual integral $A_d$ polynomials of R43, $g$ is given in this formal coordinate by
$$
 D_A^d D_\kappa^{d'} A_d(X(Az))
 \times
 \begin{cases}1&d=137,\\
 t(Az)t(\kappa z)/t(z)&d=219 .
 \end{cases}                                                               \tag{3}
$$
Since $X=s^4$, every coefficient of the already established polynomial is in $\mathbf Z[i,1/2]$.

**Cartier and the original value.** Reduce at $\bar\pi$. Use the relative Cartier operator ${\cal C}$ over the ground field $\mathbf F_Q$, with its usual identification after Frobenius of constants. Applying its monomial rule in the separable variable $s$ gives
$$
 {\cal C}(F\omega)=
 \begin{cases}
 \displaystyle\omega\sum_{h=0}^{34} [X^{n+hQ}]\bigl((1-X)^{m/2}g(X)\bigr)X^h,
                                                        &d=137,\\[4pt]
 \displaystyle t\omega\sum_{h=0}^{54}[X^{n+hQ}]g(X)X^h,&d=219 .
 \end{cases}                                                               \tag{4}
$$
In the first row write $g\omega=t^{-Q}(1-X)^{m/2}g\,ds$; the second is just $g\,ds$. A monomial $s^{4r}ds$ survives precisely for $r=n+hQ$, and its image is $s^{4h}ds$. Direct degree counting gives the upper limits. Equivalently the pole allowance at the fixed horizontal divisor has descended by Frobenius.

The constant coefficient in (4) is the actual divided trace of R133 or R135. In their tame formal parameter $v$, $L(v)=v+O(v^Q)$ in the flat variable of (2). The denominator $U(L(v))^{dQ}$ has constant term one and no positive coefficient of degree below $Q$ after reduction, by the integral ordinary germ and Frobenius. The coefficient of degree $Q-1$ in $F\,\omega/dv$ equals the source coefficient: $L'(v)$ is one through degree $Q-2$, and $F(0)=0$ removes its possible next term. Evaluate through degree $m$ before reducing. The replacement $z\mapsto Az$ in the flat coefficient multiplies it by $A^m=1\bmod\bar\pi$ and changes the second input to $\bar\delta_X i_Q z/u$ after division by the first; this is exactly the genuine generator ratio. Since $s'(0)=t(0)=1$, (4) therefore gives
$$
        H_Q(u)\equiv \frac{2}{A_{\rm abs}e s_Q}
                      \left.\frac{{\cal C}(F\omega)}{\omega}\right|_O
                                \pmod{\bar\pi},
 \quad A_{\rm abs}=-2\ (137),\quad -1\ (219).                               \tag{5}
$$
The other $34$ and $54$ coordinates are explicit finite-field data, not extra Selmer tests. For example, even after separating homogeneous Taylor jets in a flat variable, an increment $4h>0$ changes a Gaussian dilation character by $\alpha^{4h}$. At a sufficiently large split study prime its reduction on all tangent units is nontrivial for every one of these fixed $h$. The identification (5) does not give an equivariant identification of the other rows with the same usual line.

**A common characteristic-zero coefficient height.** Let $H\ge2$. Over all such $Q\le H$, all angular labels and both curves, every coefficient of $g$ and of the two characteristic-zero polynomials sampled in (4) has complex absolute value at most $\exp(C H)$ at both embeddings. They have a **common** denominator $2^{\lfloor C' H\rfloor}$. The constants depend only on the two fixed sources and normalizations.

In fact the coefficient of $X$ in $g$ is $c_d A^4$, where $c_{137}=1360,\ c_{219}=-960$; there is a simple zero at $X=0$. Every other finite root of $g$ is either the fixed special value $1$, or is $1/x(S)^2$ where $[A]S$ or $[\kappa]S$ belongs to the fixed zero divisor of $P_d$ or $P_{d'}$. This follows directly from (2) away from $T$, including after passing to the doubled lattice to follow the order-two line; multiplication by $2$ identifies its division and heights with the original elliptic curve up to a fixed factor. These zero divisors have fixed algebraic support by the given polynomial descriptions. The canonical height of such $S$ is bounded uniformly, by the CM multiplication formula $\widehat h([\alpha]S)=N\alpha\,\widehat h(S)$. Bounded difference between the naive $x$-height and twice the canonical height gives an absolute Weil-height bound independent of $A,B,Q$ for every $x(S)^2$. Factor $g$ as $c_d A^4 X$ times the product of the corresponding $1-x(S)^2X$, including multiplicities and the possible factor $1-X$. There are $O(Q)$ factors. The global affine height of the entire coefficient vector is $O(Q)$ by the coefficient product bound (at archimedean places use the product of the coefficient-one norms of the factors, at finite places use Gauss norms). The initial $c_d A^4$ costs $O(\log Q)$. The additional polynomial $(1-X)^{m/2}$ also has coefficient-one norm at most $2^{m/2}$ and is integral. The fixed base field $K$ and (3) now give the common dyadic denominator and both complex bounds as stated. This estimate compares lifts of the actual two traces in one ring; it supplies no joint divisibility of their higher coordinates.

## Status and registered inputs

These are proved identities and uniform bounds for the original two sources. No horizontal nonvanishing and no new usual Selmer rank test is asserted for the higher coordinates. The original 137 table and rigidified trace are R132–R133; the complete 219-by-3 table and absolute scalar are R134–R135. The polynomial sources are the full R43 expressions. The fixed-degree target is the actual Cartier image of the rational function (2), with the signed angular argument fixed in (1), rather than an independently chosen donor.

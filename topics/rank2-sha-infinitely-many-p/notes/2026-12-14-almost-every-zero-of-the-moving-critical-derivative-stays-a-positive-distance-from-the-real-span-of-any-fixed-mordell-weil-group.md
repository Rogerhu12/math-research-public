# Almost every zero of the moving critical derivative stays a positive distance from the real span of any fixed Mordell–Weil group

Let $G$ be the original conductor-ninety function on $E:y^2=x^3+225$, and let $D$ be its number of simple poles. Fix a number field $F$ containing $K=\mathbf Q(\sqrt{-3})$, write $R=\operatorname{rank} E(F)$, and give $E(\overline{\mathbf Q})\otimes_{\mathbf Z}\mathbf R$ its canonical height norm $\|Z\|=\sqrt{\widehat h(Z)}$. Put $W_F=E(F)\otimes_{\mathbf Z}\mathbf R$.

There is an $\epsilon_F>0$ such that, for every sufficiently large ordinary prime $p$, at least
$$
               Dp-O_{G,F}\bigl(1+(p\log p)^{R/(R+2)}\bigr)
$$
distinct simple poles $Z$ of the genuine function $G/\Theta_p$, where $\Theta_p=\partial^{p-1}G/(p-1)!$, satisfy $\operatorname{dist}(Z,W_F)\ge\epsilon_F$. One may choose a positive proportion of these poles with $\widehat h(Z)\ll_G\log p$. This applies with $F$ containing the coordinates of all the zeros of $G$ and any finite list of previously chosen points. Successively increasing the study primes therefore gives an infinite sequence of such simple poles independent over the CM endomorphism ring modulo torsion.

## A fixed division level near the real span

Write $\mathcal Z$ for the union of the zero sets of all sufficiently large even invariant derivatives of $G$. There is a fixed complex open disk of positive Haar measure containing no conjugates over $F$ of any member of $\mathcal Z$. The disk lies in a region where the derivative expansion has a unique strictly closest pole, as proved in [the zero-divisor theorem](2026-12-14-all-but-boundedly-many-zeros-of-the-original-moving-critical-derivative-are-simple-nontorsion-points-of-uniformly-positive-canonical-height.md).

We claim there are an integer $N_F\ge1$ and an $\epsilon_F>0$ such that
$$
   Z\in\mathcal Z,\quad \operatorname{dist}(Z,W_F)<\epsilon_F
                   \quad\Longrightarrow\quad [N_F]Z\in E(F).
   \tag{1}
$$
Otherwise choose $Z_j$ with distance less than $1/j$ and $[j!]Z_j\notin E(F)$. Since the action over $F$ is isometric and fixes $W_F$ pointwise,
$$
             \sup_{\sigma\in\operatorname{Gal}(\overline F/F)}
                       \|\sigma Z_j-Z_j\|<2/j.
$$
If the degrees over $F$ are unbounded, pass to a subsequence with degrees tending to infinity. These are almost division points over $F$. The only proper abelian subvariety of an elliptic curve is zero, and the degrees in the quotient by zero tend to infinity. The coherent limit in Zhang's Theorem 1.1 therefore has full abelian subvariety $E$. The conjugate measures converge to Haar measure, contradicting the fixed omitted disk. If degrees are bounded by $d$, every conjugate difference has degree over $F$ at most $d^2$. Its height tends uniformly to zero. By Northcott's theorem, for all large $j$ the differences lie in one finite set of torsion points. An integer $N$ killing that set gives $[N]Z_j\in E(F)$ for all such $j$, which contradicts the choice whenever $N\mid j!$. This proves (1).

[Shou-Wu Zhang, *Distribution of almost division points*, Duke Mathematical Journal 103 (2000), 39–46, Theorem 1.1](https://web.math.princeton.edu/~shouwu/publications/dadp.pdf).

## Height of the entire zero divisor

For positive even $n$ put $H_n=\partial^nG/n!$. We have
$$
          \sum_{H_n(Z)=0}\operatorname{ord}_Z(H_n)\widehat h(Z)
                   \ll_G n\log(n+2).
          \tag{2}
$$
The even function $G$ is $P(x)/Q(x)$ with integral polynomials over $K$ after a fixed common scaling. Differentiating twice acts on rational functions of $x$ by $4(x^3+225)d^2/dx^2+6x^2d/dx$, for the differential $dx/(2y)$. Any fixed change of differential multiplies each derivative by a scalar and preserves its divisor. Without dividing by $n!$, use denominators $Q^{n+1}$. In one rational differentiation the new numerator is $A'Q-sAQ'$ when the previous denominator is $Q^s$. Consequently each step of two differentiations increases numerator degree by a bounded amount. If the previous degree and denominator exponent are $O(n+1)$, the sum of absolute values of coefficients at each archimedean embedding grows by a factor at most $C_G(n+2)^2$ under this two-step operator, after clearing the new denominator. All numerators are integral. Thus their degrees are $O_G(n)$ and the logs of their archimedean coefficient norms are $O_G(n\log(n+2))$.

The sum of absolute logarithmic heights of the roots of an integral polynomial, counted with multiplicity, is bounded by the logarithmic height of its coefficient vector plus the logarithm of its degree plus one. This follows by factoring its Mahler measure at every place and bounding the archimedean Mahler measure by the coefficient sum. Clearing a superfluous polynomial factor only adds roots of nonnegative height. The map $x:E\to\mathbf P^1$ has degree two and $\widehat h(Z)=\frac12 h(x(Z))+O_E(1)$. Counting ramification multiplicities gives (2), with the point at infinity contributing zero.

## Counting and independence

The group $[N_F]^{-1}E(F)$ is finitely generated of rank $R$, with finite kernel for multiplication by $N_F$. Its number of points of height at most $B$ is $O_F((1+B)^{R/2})$, where $N_F$ of (1) is fixed. Among the distinct zeros of $H_n$, the number in the $\epsilon_F$-neighborhood of $W_F$ is consequently
$$
                       O_{G,F}\bigl((1+B)^{R/2}+n\log(n+2)/B\bigr).
$$
Taking $B=(n\log(n+2))^{2/(R+2)}$ gives the asserted error. The zero-divisor theorem gives $D(n+1)-O_G(1)$ distinct simple zeros away from $\operatorname{div}(G)$. Substituting $n=p-1$ completes the count. Equation (2) gives the positive-proportion height bound by taking a sufficiently large fixed multiple of $\log p$.

For the independence assertion, first choose $F$ to contain all the fixed data and then adjoin each successively chosen pole. All CM endomorphisms are defined over $K$, so each resulting real span contains the endomorphism module generated by all earlier poles and its division hull modulo torsion. The next pole lies a positive distance from that span. The gap can depend on the enlarged number field at each step.

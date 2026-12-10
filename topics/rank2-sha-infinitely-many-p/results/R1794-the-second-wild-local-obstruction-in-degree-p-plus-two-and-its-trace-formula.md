# R1794 — The second wild local obstruction in degree p plus two and its trace formula

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-second-wild-local-obstruction-in-degree-p-plus-two-and-its-trace-formula.md)。以下保留全部证明正文。

# The second wild local obstruction in degree p plus two and its trace formula

Use the totally ramified dihedral completion $D_w/\mathbf Q_p$ of degree $2p$ in [the cubic test](../notes/2026-12-10-a-wild-degree-p-trace-at-moving-discriminant-minus-p-and-the-cubic-local-test-for-the-entire-usual-primary.md), with $p\ge7$, $\sigma$ a generator of the order-$p$ subgroup, $z=\sigma-1$, $N=\sum_{i=0}^{p-1}\sigma^i$, $M=\mathfrak m_w$ and
$$
                       C=\ker(N:M\longrightarrow M).
$$
Here $N$ denotes the local norm operator on the additive module. Fix a reflection $\tau$. We use a uniformizer $T$ satisfying
$$
                  \tau T=-T,\qquad
                  \sigma T=T/(1+T)\bmod M^{p+3}.                     \tag{1}
$$
We prove its existence below. Expand $A\in C$ with $\tau A=-A$ as
$$
                         A=\sum_{j=1}^{2p} a_j T^j \bmod pM,
                              \qquad a_j\in\mathbf F_p .
$$
The coefficients are well defined since $pM=M^{2p+1}$, including the last coefficient. We have $a_1=0$ and all even coefficients vanish. The following maps are isomorphisms on the indicated quotients.
$$
  \boxed{\begin{aligned}
         (C/z C)^- &\longrightarrow \mathbf F_p,
                          & A&\longmapsto a_3-a_{p+2},\\
         (C/z^2 C)^- &\longrightarrow \mathbf F_p^2,
                          & A&\longmapsto(a_3,a_{p+2}) .
  \end{aligned}}                                                     \tag{2}
$$
Moreover for $X=1/T$ we have
$$
    \frac12\operatorname{Tr}_{D_w/\mathbf Q_p}(XA)
       \equiv (a_3-a_{p+2}) T^{2p} \bmod pM.                          \tag{3}
$$
Thus after the cubic test vanishes a **single rational trace divided by $p$ and reduced modulo $p$** still tests an independent local coordinate.

For the actual point $P$ of the cubic test, or any $P_s$ of [the mixed test](../notes/2026-12-10-the-three-horizontal-coefficients-of-the-ramified-heegner-trace-and-every-mixed-tame-slope.md), take $A=\log_E([p+1]P)$ and choose the reflection giving the negative of $P$ in the completion. Such a reflection exists by the conjugation rule up to a translate. In this case **either** $a_3\ne0$ **or** $a_{p+2}\ne0$ proves $\Sha(E/\mathbf Q)[p^\infty]=0$ by the global inclusion in $z^2L$ under the contrary Selmer hypothesis. The logarithm identifies the local completed point group with $M$ equivariantly. The independence statement in (2) concerns the whole local lattice. We do not claim that the global points occupy it.

## A parameter to sufficient precision

Write $F_{\mathfrak p}$ for the fixed field of $\sigma$. The trace ideal formula of the cubic test gives
$$
            NM^{p+1}=\mathfrak p^2,\qquad NM^{p+2}=\mathfrak p^3 .
$$
Choose $B\in M^{p+1}$ with $NB=p$. Then $1-B$ has zero trace. For an arbitrary uniformizer $\varpi$, $z\varpi^{-1}$ is a unit by break one. Subtract an integer multiple of it from $1-B$ to get an element of $C$. We have $C=zM$ since $M$ is free of rank two over $\mathbf Z_p[\langle\sigma\rangle]$. Indeed the two lifts giving the free module modulo $p$ in the cubic test also give freeness integrally by Nakayama and equality of $\mathbf Z_p$-ranks. Thus there is $X_0$ of valuation $-1$ with $zX_0=1-B$. Take $X=(X_0-\tau X_0)/2$. Its valuation is still $-1$ by tame reflection on the leading term. The relation $\tau\sigma\tau=\sigma^{-1}$ gives
$$
                        zX=1-(B+\sigma\tau B)/2 .
$$
Inversion gives (1).

## Reading the two derivatives

On $M/pM$, write $U$ for substitution by $T/(1+T)$, using the coefficient expansion above. Both $U-1$ and $z$ raise the filtration by at least one. By (1), $\sigma-U$ raises it by at least $p+2$. Modulo $p$ the derivative operators satisfy
$$
 \begin{aligned}
          N&=z^{p-1},\\
          D_1=\sum_i i\sigma^i&=-\sigma z^{p-2},\\
          D_2=\sum_i\binom i2 \sigma^i&=\sigma^2 z^{p-3}.
 \end{aligned}
$$
These identities follow by differentiating the norm polynomial in characteristic $p$. Thus $N$ on $M$, $D_1$ on $M^2$ and $D_2$ on $M^3$ may be computed modulo $pM$ by replacing $\sigma$ by $U$. For example in the last product every error term raises order by at least $p+2+p-4=2p-2$, sufficient from order three. This precision check avoids summing individual substitution errors at insufficient precision.

The trace formula $NM=\mathfrak p$, $NM^2=\mathfrak p^2$ kills $a_1$ on $C$, and oddness kills all even coefficients. Use
$$
       U^i T^j=T^j\sum_{n\ge0}(-i)^n\binom{j+n-1}{n}T^n.
$$
For $D_1$ and odd $j\ge3$ only $n=p-2$ or $2p-3$ can contribute up to order $2p$. For $n=p-2$ the binomial coefficient is nonzero modulo $p$ in the allowed range only for $j=p+2$, by the base-$p$ digits. Its value is $-1$. For $n=2p-3$ only $j=3$ occurs, with binomial coefficient $1$ modulo $p$. Taking the two power sums gives
$$
                    D_1 A=(a_3-a_{p+2})T^{2p}\bmod pM .              \tag{4}
$$
For $D_2$, the first contributing exponent $n=p-3$ gives coefficient $-a_3/2$ at $T^p$ and no smaller power occurs.

For $A\in C$, the test $D_1 A=0\bmod pM$ is equivalent to $A\in zC$, and the test $D_2 A=0\bmod pM$ to $A\in z^2 C$. Indeed in the free module modulo $p$ these kernels are the images of $z^2,z^3$, respectively. If $A=z^i B+pB'$ with $i=2$ or $3$, then $B'\in C$ by taking the trace. We have $p C\subset z^{p-1} C$ since $C$ is a module over $\mathbf Z_p[\zeta_p]$ with $\sigma$ acting by $\zeta_p$. This gives the equivalences. In particular (4) identifies the first kernel, and $z^2 C$ lies in the common kernel of the two coefficient maps in (2).

For the converse, if $a_3=a_{p+2}=0$, only odd $j\ge5$ different from $p+2$ remain. The power sums for $D_2$ can then use only $n=p-3,p-2$ through order $2p$. In the first case the binomial coefficient is zero modulo $p$ except possibly for $j=p+1,p+2,p+3$ in this range. The second case has already been checked. Therefore $D_2 A=0\bmod pM$ and $A\in z^2C$.

Finally $C$ is free of rank two over $\mathbf Z_p[\zeta_p]$, by the integral regular module description. Multiplication by $z$ identifies $C/zC$ with $zC/z^2C$ reversing reflection sign, since $\tau z\tau=-\sigma^{-1}z$. Hence the negative part of $C/z^2 C$ has dimension two, and its injection in (2) is bijective. The first map is then onto as well. Taking negative parts is exact since $p$ is odd.

## Rational trace and variation of the second coordinate

For any $B'=\sum b_j T^j\in M$ considered modulo $pM$, the same substitution for $N$ gives
$$
               NB'=-b_1(T^p+T^{2p-1})+(b_2-b_{p+1})T^{2p}
                                                         \bmod pM.  \tag{5}
$$
Indeed $n=p-1$ contributes only for $j=1,p+1$ and $n=2p-2$ only for $j=1,2$. The unknown terms of $A$ in $pM$ contribute to $N(XA)$ only in $\mathfrak p^3$, by the trace ideal formula, since $X pM\subset M^{2p}$. Apply (5) to $XA$, whose order is at least two. This gives (3), since $XA$ is reflection invariant and $T^{2p}/p$ is a unit.

Over a finite unramified extension all these computations still hold with coefficients lifted in the unramified base and with the same inertia action. Indeed each totally ramified field and its maximal ideal are extended by tensoring with the unramified integers. The trace kernels and their quotients therefore also extend by scalars. For arbitrary $B'\in M$ let $b_j(i)$ be the coefficients of $\sigma^{-i}B'$. Through order $p+2$, formula (1) suffices for individual substitutions. The digits of $p+1$ yield
$$
 \begin{aligned}
    b_3(i)&=b_3+2i b_2+i^2 b_1,\\
    b_{p+2}(i)&=b_{p+2}+i(b_{p+1}+b_2)+i^2 b_1.
 \end{aligned}                                                       \tag{6}
$$
Here $i\in\mathbf F_p$, so $i^p=i$. The difference of the two coordinates varies only linearly, by $i(b_2-b_{p+1})$, which is exactly $i$ times the coefficient of $T^{2p}$ in the even part of (5) for the reflection in (1).

In the mixed test use the common completion after unramified base extension and take $B'_h$ to be the formal logarithm of $\phi(y_h)$ after subtracting the unique prime-to-$p$ torsion lift of its reduction. Such a lift exists by good reduction and supersingularity, since every geometric residue point has order prime to $p$. Then $NB'_h$ is the negative of the analogous logarithm at the unique horizontal neighbor of the preceding point, by the Hecke relation at $p$. Thus (6) identifies the extra linear term in the difference at slope $s$ with the negative of the weighted even part of the preceding horizontal logarithms, using weights $s(h)$. Summing these logarithms gives the desired coefficients of $\log_E([p+1]P_s)$ since multiplication by $p+1$ is the identity modulo $pM$ on logarithms. A common reflection need not give the negative of every $P_s$. However, for a trace-zero sum of order at least three, (5) gives $b_{p+1}=b_2=0$, so (6) shows directly that both coefficients are independent of the chosen translate. Replacing a point by a translate can always arrange the required negative sign for a chosen reflection, since squaring on the rotation group is bijective.
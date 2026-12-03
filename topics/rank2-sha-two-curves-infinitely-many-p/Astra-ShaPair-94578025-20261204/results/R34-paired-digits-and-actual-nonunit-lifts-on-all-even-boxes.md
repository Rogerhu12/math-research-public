# R34 — Paired digits and the actual nonunit lifts on every even-length box

**Status: proved intermediate result.** This estimates the number of deep elementary divisors of the two original matrices; it does not prove finiteness of a usual primary Tate–Shafarevich group for infinitely many primes.

Original inputs: [R27, including its critical exponential lemma](R27-all-even-digit-boxes-of-the-original-kronecker-kernels.md), [R33, the full original matching remainder](R33-the-full-original-tame-projection-and-nine-primitive-coefficients.md), [R18, the actual first Bockstein](R18-first-bockstein-of-each-original-inert-block.md), and the original quadratics and R4 column selection recorded in those results. All matrices below use those same sources and their original normalizations.

Fix a sufficiently large inert $p$ and $N=p^h$ with even $h=2e\ge2$. Use the original scaled matrices $C_d=(\xi^{k+l+1}h_{k,l,d}/(k!l!))$ of R27. In these matrices, and in the R4 squares after the same explicit factorial scaling, every Smith exponent beyond $h+\lambda+2/(p+1)$ belongs to a set of cardinality at most
$$
   \frac{N}{p^2}\big(2\sqrt{8p}+5\big)+O_d(\sqrt N+1) .             \tag{1}
$$
The error is unnecessary for the consecutive augmented square. Here $v_p(p)=1$, $\lambda=p/(p^2-1)$, with every zero elementary divisor counted at $+\infty$. Formula (1) holds for *each* of the two original rank-two sources. Its proof uses the first genuine nonunit branch equations in R18, replicated at arbitrary lengths by a different integral normalization of the original Kronecker entries. It is an unconditional upper bound on the number of possibly deep directions. An upper bound for their sum would additionally need to control their sizes.

## The new integral normalization and the two actual leading operators

Write $q=p^2$, $M=q-1$, $k=\sum_{j=0}^{e-1}k[j]q^j$, and put $v(D'_{kk})=\sum k[j]/M=:w'(k)$, taking
$$
              D'_{kk}=\pi^{\sum_j k[j]/(p+1)},\qquad\pi^{p-1}=-p .
$$
Take roots compatibly in one finite extension. Set $t'=\xi/\pi^{1/(p+1)}$; $v(t')=1/(p+1)$. The function $w'$ is subadditive by base-$q$ carrying. For each term of $E=\exp(\pi(u^pz+uz^p))$ with $k=pa+b,l=a+pb$, the valuation $(s_p(a)+s_p(b))/(p-1)$ is at least $w'(k)+w'(l)$. Indeed allocate each single digit of $a,b$ to its two output positions: its weights sum to $(1+p)/M=1/(p-1)$; internal carries from an even digit to the next odd digit are free, while any carry crossing a $q$-digit boundary lowers the output weight by one. Terms leaving the box are discarded. Thus the exponent matrix divided by $D'$ on both sides is integral. Its determinant is a unit by R27's exact exponential determinant: $2\sum_{k<N}w'(k)=Nh/2$, since the mean of each $k[j]$ is $M/2$. Denote its invertible reduction by $E'$.

Write $B_d^\circ$ for the actual unsmoothed remainder of R33. All of its coefficients of total degree $<M$ are integral. For $n=i+j$ in that range, the weighted valuation of $\xi^n[U^iZ^j]B_d^\circ$ is at least $n(\lambda-1/M)=n/(p+1)$ after subtracting $w'(i)+w'(j)$. For $n\ge M$, the true radius bound in R33 gives a still sufficient bound $n(\lambda-\rho-1/M)=n(1/(p+1)-\rho)>2/(p+1)$, where $\rho=1/(3(p-1))$. The constant and linear terms vanish for these two original sources. The actual quadratic Taylor term $Q_d(U,Z)=c_{20}U^2+c_{11}UZ+c_{02}Z^2$ is exactly that of R7 and R18, where coefficients include the original small factorials.

Hence $M'_d=(\xi (t')^2)^{-1}(D')^{-1}C_d(D')^{-1}$ is integral. After the common right change by $(E')^{-1}$, its entire reduction is the normally ordered $Q_d(X,Y)=c_{20}X^2+c_{11}XY+c_{02}Y^2$ acting on
$$
    V_e=\kappa[x_0,\ldots,x_{e-1}]/(x_0^q,\ldots,x_{e-1}^q).
$$
Here the target digit $k[j]$ indexes the power of $x_j$, $X$ multiplies by $x_0$, and $Y=E' L_0(E')^{-1}$, with $L_0$ the digit-zero lowering by one on the coefficient source basis (no borrow out of a $q$ digit). Indeed these are the reduced row and transposed column shifts, each multiplied by $\pi^{1/(p+1)}$. For degree two the same statement applies to their squares and the ordered product. The operators need not commute.

## A free coefficient ring centralizing the genuine leading map

Use formal source coefficient variables $y_0,\ldots,y_{e-1}$, truncated at degree $q$ in each. Write $e_p(v)=\sum_{a=0}^{p-1} v^a/a!$. The generating polynomial for the actual matrix $E'$ is
$$
 \prod_{j=0}^{e-1} e_p(x_j^p y_j)e_p(x_j y_j^p)
 \prod_{j=0}^{e-2} e_p(x_j^p y_{j+1})e_p(x_{j+1} y_j^p).            \tag{2}
$$
This follows by allocating each digit of $a,b$ as in R27: the factorial units are $1/\prod a_i!b_i!$, and truncation at $q$ allows precisely the internal base-$p$ carries of cost zero. Differentiating at any $j\ge1$ gives $\partial_{x_j}E'=(y_j^p+y_{j-1}^p)E'$ and $\partial_{y_j}E'=(x_j^p+x_{j-1}^p)E'$. The derivative of each relevant truncated exponential is exact here since its constant multiplier has $p$th power zero. Therefore the operators
$$
           A_j=x_j^p+x_{j-1}^p,\quad B_j=\partial_{x_j}
                 \qquad (1\le j<e)
$$
commute with each other and with $X,Y$. For $Y$ this uses their source representatives $\partial_{y_j}^{\,t}$ and the transpose of multiplication by $y_j^p+y_{j-1}^p$, which commute with lowering in the first source digit. For $X$ it is immediate. Each $A_j,B_j$ has $p$th power zero.

The space $V_e$ is free of rank $q$ over the ring
$R=\kappa[A_1,\ldots,A_{e-1},B_1,\ldots,B_{e-1}]/(A_j^p,B_j^p)$, of length $q^{e-1}$. Indeed split each monomial into low powers $<p$ and high powers of $x_j^p$. On high powers the change to $x_0^p,A_1,\ldots,A_{e-1}$ is invertible in the truncated polynomial algebra. On each low power space for $j\ge1$ differentiation is a single regular Jordan block; take its divided-power basis and reverse it. The low and high digit at $j=0$ provide the remaining $p^2$ free basis choices. The commutation just proved makes $Q_d(X,Y)$ $R$-linear.

In the residue fiber at $A_j=B_j=0$ one sets $x_j^p=(-1)^j x_0^p$ and extracts the single remaining low coefficient of $x_j^{p-1}$ for $j\ge1$. The resulting target has basis $1,x_0,\ldots,x_0^{q-1}$, times the common low top monomials suppressed. Projection of the polynomial (2) to this target gives exactly
$$
 e_p(x_0^p y_0)e_p(x_0 y_0^p)\prod_{j=1}^{e-1}
                    (y_j^p+y_{j-1}^p)^{p-1}/(p-1)!.                 \tag{3}
$$
To check this, the factors involving $x_j^p$ combine, after the substitutions, to $e_p(x_0^p y_0)$ by telescoping; their common nilpotent scalar $x_0^p$ has $p$th power zero. In the two low $x_j$ factors the maximal ordinary degree is $2p-2$, so only the exact degree $p-1$ contributes to the retained low digit, even after replacing $x_j^p$. Its coefficient is exactly the displayed binomial power. The $j=0$ low factor remains $e_p(x_0 y_0^p)$.

Choosing the source monomial with each $j\ge1$ exponent $q-p$ in (3) gives a common unit times precisely the $e=1$ kernel $E'_2=e_p(x_0^p y_0)e_p(x_0 y_0^p)$ on the first pair. Indeed the last source exponent forces all $y_{e-1}^p$ terms in the last factor, after which the same argument descends to the first. These $q$ source columns form a basis after target projection, since $E'_2$ is the invertible digit swap times digit-factorials. They are stable under first-pair source lowering. Thus the *same* $X,Y$ on the residue fiber are exactly their $h=2$ operators. In particular if the fiber corank is $b$, the full cokernel is generated by $b$ elements over $R$ by Nakayama. Its dimension over $\kappa$ is at most $b\,N/q$.

## The actual paired-carry plane and the R18 branch lifts

In the fiber coordinates write $x^i y^v$ for $x_0^{i+p(p-1-v)}/(p-1-v)!$, where $0\le i,v<p$. With $C_x$ extracting the coefficient of $x^{p-1}$ and $C_y$ extracting $y^{p-1}$, the precise two operators on $T=\kappa[x,y]/(x^p,y^p)$ are
$$
                       X=x-\partial_y C_x,\qquad
                       Y=y+\partial_x C_y.                            \tag{4}
$$
For $X$, a low overflow $i=p-1$ raises the high physical digit and attaches the factor $p-v=-v$, lowering $v$; if $v=0$ the box truncates to zero. For $Y$, conjugate the lowering by the actual $e=1$ exponential swap: its column $a+pb$ maps to the monomial with target $b+pa$ times $1/(a!b!)$. If $a>0$, lowering produces the ordinary $y$ shift in the reverse divided basis; if $a=0,b>0$, the borrowed digits are $p-1,b-1$ and the coefficient after the same divided basis is $b$, giving $+\partial_x$. If $a=b=0$ there is no borrow.

Write $Q$ for ordinary multiplication by $Q_d(x,y)$ on $T$, of degree two. In (4) a single carry changes the degree shift from $+1$ to $-p$. There are no double-carry terms in the quadratic because such a term would lower total degree by $2p$, exceeding the largest possible $2p-2$. Thus the paired operator is $Q+J$ where $J$ lowers degree by $p-1$. For a source $x^j y^v$ and target $x^a y^t$, its one-carry formula is, adding contributions when applicable,
$$
 J_{(a,t),(j,v)}
   =-(t+1)g_{p+a-j,t+1-v} +j g_{a+1-j,p+t-v},                        \tag{5}
$$
where $g$ are the three coefficients of the original quadratic, zero on other indices. In the horizontal term the two $Y$ and $X$ powers are normally ordered, so the differentiated $y$ power is the target power plus one; the vertical carry differentiates just the original source $x$ power. More explicitly $X^uY^w$ applies the vertical shifts first. If their carry overflows $v+w=p+t$, it takes $\partial_x$ before the $u$ horizontal steps. In the horizontal carry, $j+u=p+a$ and the derivative lowers $v+w$ by one. Both formulas also give zero at an extreme box endpoint where the differentiated monomial vanishes.

Let $1\le n\le p-2$. For the residual class modulo $p+1$ with lower output degree $n$, the source degrees are $n-2$ and $p-1+n$, taking negative or excessively high degrees as zero, and the target degrees are $n$ and $p+1+n$. The low source maps to degree $n$ by $Q$ alone. The high source maps to the high target by $Q$ and to the low target by (5). On $\ker Q$ in that high degree to $\operatorname{coker}Q$ in the low degree, (5) is minus the original unit $\eta_p$ times the **actual** R18 one-carry two-branch matrix $B_n$, with the common nonzero quadratic scale as in R18 (3). Indeed the two coefficient rules are precisely R18 (2) on its homogeneous quadratic inputs, with both signs reversed; in the nonzero horizontal case $p+a-j\le2$ implies $j>a+1$ for large $p$, and similarly the vertical case has $v>t+1$. Those are exactly R18's conditions. Its homogeneous branch source is $(x+r y)^{p-1}y^n$ or the other true linear factor to the same power, and its target is obtained by evaluating on the two branches. The proof of R18 (3) already computes this homogeneous map coefficientwise, including the correction when $y^{p}$ terms of these inputs were truncated. No coefficient of a new or modified divisor occurs in (5).

The source in degree $n-2$ has zero kernel under $Q$: the annihilator of the split node starts in degree $p-1$. In degree $p-1+n$ the kernel has dimension two, and the target degree-$n$ quotient has dimension two, by changing to the two distinct linear factors. Thus whenever $B_n$ is invertible the entire combined block has zero kernel. For the at most $1+\sqrt{8p}$ exceptional interior degrees from R18 the kernel dimension is at most two. At $n=0$ the high degree-$p-1$ kernel has dimension two and the lower quotient has dimension one. At $n=p-1$ the high source is the one-dimensional socle. Counting both conservatively costs at most three. The remaining class $n=p$ has only source degree $p-2$, with no kernel. Hence the fiber corank is at most $2\sqrt{8p}+5$.

Finally $D'$ has all valuations between zero and $h/2$. An invertible residual minor at the computed rank, followed by undoing the two diagonal factors, therefore yields that many Smith exponents of $C_d$ of valuation at most $h+\lambda+2/(p+1)$. Passing to R4's positive rows and first-independent columns costs $O_d(\sqrt N+1)$ as in R27; no nonconsecutive multiplication rule is required. This proves (1). The result applies on a subsequence at each fixed $p$, and bounds the number of remaining possible deep elementary divisors by $O(Np^{-3/2})$. Their maximum valuation is not bounded here by $O(N)$; thus no summable upper bound for the total residual length or contradiction from simultaneous usual infinitude has yet been established.

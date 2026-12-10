# R57.435. Exact growing determinant denominators at simultaneous inert primes

Use R431–434 with the original label $e=137$, and write
$$
 B(Z)=\sum_{n\ge0} b_n Z^n,\qquad b_n=
   \begin{cases} C_e(n/2)/n! & 80\mid n,\\ 0&\text{otherwise},\end{cases}
 \qquad H(W)=B(\mathcal L(W)),\quad h_n=[W^{4n}]H(W).
$$
Let $j_0$ be the first nonzero index of $B$, finite by R429 and positive by the ground ranks. Choose the normal field of R431 including $\mu_{80}$. We now use sufficiently large primes with Frobenius conjugate to complex conjugation in that field, taking a place with Frobenius equal to the chosen complex conjugation. This is a positive density set. Both quadratic imaginary fields are inert and $p\equiv-1\bmod80$.

For $1\le r\le p-1-j_0$, $m\ge1$ and $4(m-1)<p-r-j_0$, put
$N=(r(p+1)+j_0)/4-(m-1)$. Then
$$
                 v_p\det(h_{N+i+j})_{0\le i,j<m}=-rm.               \tag{1}
$$
For instance $r=\lfloor p/2\rfloor,\ m=\lfloor p/10\rfloor$ work. Thus an entire growing matrix can realize the full leading denominator, even though its ground value is zero. The calculation also gives all leading residues before degree $p^2$.

## 1. Invariant differentiation

Let $\mathscr D$ be differentiation for $dx/(2y)$ on $E_1$ over $\overline{\mathbf F}_p$. Then
$$
             \mathscr D^p=0,\qquad
             \mathscr D^{p-1}x=u\in\mathbf F_p^\times .
$$
Here are details. The $p$-th iterate is an invariant derivation, hence a constant times $\mathscr D$. In the parameter $W$ of R432 the truncated integral of $(1-W^4)^{-1/2}dW$ through order $p-1$ gives a local coordinate $v$ with $\mathscr Dv=1+O(W^p)$, since $p-1\not\equiv0\bmod4$. Thus $\mathscr D^p v$ vanishes at the origin, giving the first identity. The rational function $\mathscr D^{p-1}x$ has only a possible pole of order at most $p+1$ at the origin. It is in the kernel of $\mathscr D$, hence a $p$-th power, and even under negation. Any pole order would be divisible by $2p$, proving constancy. It cannot be zero. The function field is of dimension $p$ over its $p$-th powers and the derivation has one-dimensional kernel (the field of $p$-th powers, by the degree and nontriviality of the derivation). Its nilpotent matrix has one Jordan block, so $\ker\mathscr D^{p-1}=\operatorname{im}\mathscr D$. But $x\,dx/(2y)=W^{-2}(1-W^4)^{-1/2}dW$ has nonzero coefficient $4^{-a}\binom{2a}a$ at $W^{p-1}dW$, $a=(p+1)/4$. An exact differential has zero such coefficient.

## 2. Mixed derivatives of the true marks

Use a summand of R431 after scaling as in R434, putting $d=\zeta\delta_{\mathfrak a}$, $\zeta^{80}=1$, to include the filter of R432. Write
$$
 D(X,Y)=\prod_{i=1}^2\Theta_{P_i,Q_i}(d x_i X,y_i Y),\qquad
 M_{a,b}=(\partial_X^a\partial_Y^b D)(0,0).
$$
All marks and their sums are nonzero as in R434. All jets $M_{a,b}$ are integral at these primes. Indeed the constant value and first logarithmic derivatives are fixed algebraic numbers, the constant value a unit outside a fixed set. The logarithmic second derivatives of a single factor before rescaling are
$$
 \partial_X^2\log\Theta_{P,Q}
   =-\wp(P+Q+X+Y)+\wp(P+X),\qquad
 \partial_Y\partial_X\log\Theta_{P,Q}=-\wp(P+Q+X+Y)
$$
and the corresponding formula with slots reversed. These follow from the theta quotient, since the Gaussian lattice has vanishing reduced quadratic correction by multiplication by $i$ (even a constant correction in the mixed identity would drop out below). All higher derivatives at the origin are integral by invariant differentiation on the good elliptic model. The first derivative equations then give the assertion recursively by Leibniz.

Reduce the full arrays of derivatives modulo the chosen place, using divided powers in both variables. Thus multiplication uses binomial convolution, differentiation shifts the array, and any element has $p$-th power equal to the $p$-th power of its constant term (each positive divided monomial has vanishing $p$-th power by the factorial formula). Write $L_X=D^{-1}\partial_X D$ in this ring. Then
$$
 P_X=D^{-1}\partial_X^p D=\partial_X^{p-1}L_X+L_X^p.
$$
Indeed in the derivative formula the terms correspond to partitions of $p$ labelled positions, a block of size $a$ giving $\partial_X^{a-1}L_X$. This follows by induction from $\partial_X D=L_XD$. Cyclic permutation cancels every orbit except the single block and the singleton partition in characteristic $p$.

By §1 and the second derivative formulas,
$$
 \partial_XP_X=0,\qquad
 \partial_YP_X=-u\sum_i(d x_i)^p y_i=-u d^p .
$$
In the last equality Frobenius acts by complex conjugation, so the sum with $d$ removed is the conjugate of the $(1,1)$ entry of $AA^{-1}$, by the explicit $x_i,y_i$ of R434. Moreover $P_X(0,0)=0$. In fact with the second variable zero each unscaled translated factor is elliptic on a fixed cover by its torsion multiplier, a rational function over a number field regular at zero by the same divisor and value argument as in R434. Its $p$-th invariant derivative reduces to zero by §1. This remains true upon multiplying by the scalar to the $p$-th power for a change of variable, and for the product by Leibniz. The reversed argument also applies. In the divided power ring the two derivatives determine an element up to its constant, giving
$$
        \partial_X^p D=-u d^p YD,\qquad
        \partial_Y^p D=-u d XD.
$$
The two $p$-th derivatives are derivations and kill ordinary linear factors. Thus for $0\le r,a<p$
$$
       M_{rp+a,rp+a}\equiv
       \begin{cases}
        u^{2r}\left(a!/(a-r)!\right)^2 M_{a-r,a-r}&a\ge r,\\
        0&a<r .
       \end{cases}                                                   \tag{2}
$$
Here $d^{p+1}\equiv1$ since $d\bar d=1$. This use of Frobenius keeps the entire ray sum and the filter in the same formula.

## 3. Blocks and anti-diagonal

By R431 and the filter, the weighted sum of $M_{n,n}$ is $n! b_n$. Since
$(rp+a)!/p^r\equiv(-1)^r r!a!\bmod p$
by Wilson, (2) gives integrality and the following exact leading residue
$$
      p^r b_{rp+a}\equiv
       \begin{cases}(-u^2)^r\binom ar b_{a-r}& a\ge r,\\
                    0& a<r
       \end{cases}\pmod p.                                           \tag{3}
$$
In particular this yields no artificial residue at unselected indices. For the composition $H$, since $\mathcal L$ is integral at inert primes, lower blocks disappear after scaling by $p^r$, and $(\mathcal L(W)/W)^{rp}\equiv1\bmod (p,W^p)$. Hence
$$
 p^r[W^{rp+a}]H(W)\equiv(-u^2)^r
       \sum_{d=r}^a\binom dr b_{d-r}[W^a]\mathcal L(W)^d\pmod p.      \tag{4}
$$
The first nonzero residue in block $r$ for the range in (1) is exactly at $a=r+j_0$. There it equals
$(-u^2)^r\binom{r+j_0}r b_{j_0}\ne0\bmod p$ outside a fixed finite set.

All degrees $4(N+i+j)$ in (1) are strictly below $(r+1)p$, by the upper bound on $m$. Multiplying the matrix by $p^r$ therefore makes it integral. Every entry before its anti-diagonal vanishes modulo $p$ by (4) or the lower block bound. The whole anti-diagonal is the same unit by the first nonzero residue. Reversal of columns proves (1). This exact local cost rules out discarding these primes merely on the grounds that the original constant term vanishes. It gives no contradictory upper estimate at the ordinary primes.

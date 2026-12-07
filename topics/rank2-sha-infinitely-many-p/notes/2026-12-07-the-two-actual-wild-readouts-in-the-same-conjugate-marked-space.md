# Comparing the two genuine wild readouts on the same conductor marking

Use the fixed curve, weights and primitive in [R1237](../results/R1237-four-derivatives-determine-the-complete-marked-value.md) and the [exact mixed readout](2026-12-07-the-strict-mixed-wild-coefficient-and-two-digit-elliptic-faber-reciprocity.md). Keep $j=1,3$ and restrict to sufficiently large primes $p\equiv-1\bmod222$. This is an infinite inert progression. Write $q=p^2$, $C=C_p$, $B_0=D^{p-2}x=F_p$ and $DB_0=-c=C^{-1}$. The last identification follows from the two principal parts, the nontrivial character and the normalizations of the derivative. Let
$$
 v=y+xu,\qquad F=\widehat D^{p-4}(v^2),\qquad W=\widehat L^2 F,\qquad Q=x^p F.
$$
Here $\widehat D u=-x$. We use the notation $D$ on scalar elliptic functions, $\widehat D$ on the extension, and $L=D^p/p$ before reducing scalar functions. The first genuine mixed descent is $J=A+C u B$ with $B=F_{q+2p-1}$ and $\widehat D^2J=F_{q+p+1}$. The two original usual-primary implications force their specified marked sums for $J$ and $W$ to vanish. The function $Q$ is the visible homogeneous component in the equation for $W$.

## A simultaneous second descent at the actual points

The $q$-power Frobenius on $E$ is $[-p]$, which is the identity on the whole original $E[2\sqrt{-3}\,37]$ for this progression. Thus $a_T^{1/p}=a_T^p=B_0(T)$ on all original marks, by Galois equivariance of the canonical lift. Let $\tau$ denote the inverse of the semilinear rational map
$$
 \iota(H)=\sum h_i^p B_0^i,\qquad H=\sum_{i=0}^{p-1}h_i u^i .
$$
This map is bijective from the indicated polynomials to the scalar function field: $DB_0\ne0$ and the field has degree $p$ over its $p$th powers. Define, additively,
$$
       \mathcal T(H)=\sum_i B_0^i\,\tau(h_i).
$$
For the three sources it gives
$$
 \mathcal T(H)(T,a_T)=H(T,a_T)^{1/p},\qquad
 \iota(\mathcal T(H))=H(P,F_q(P)),\qquad F_q=B_0^p.                 \tag{1}
$$
These hold for all the fixed marks with the original phases. In particular $h_{p+2}^{1/q}=-\sum e_T^p\mathcal T(J)(T,a_T)$, and the sums for $\mathcal T(W),\mathcal T(Q)$ with the very same $e_T^p$ are the $p$th roots of the original two marked evaluations. The normalized comparison after two derivatives reads
$$
            \iota\big(\widehat D^2\mathcal T(H)\big)=
                        L^2\big(H(P,F_q(P))\big)                    \tag{2}
$$
by R1237(6). In (1) and (2) the increasing order $q$ of the graph function is kept.

All these descended functions have vertical degree $<p$. If $h$ is scalar of only pole order $d$ at $O$, write $\tau(h)=\sum r_i u^i$. Taylor elimination with respect to the variable $B_0$, on which $D$ is the constant $-c$, gives
$$
 r_i^p=\sum_{k=i}^{p-1}
       \frac{(-B_0)^{k-i}(-c)^{-k}}{i!(k-i)!}D^kh .
$$
Indeed it extracts the $i$th coefficient of any polynomial of degree $<p$ in $B_0$ over the $p$th powers. Regularity off $O$ is preserved. The pole order of $r_i$ plus $i$ is at most $\lfloor(d+p-1)/p\rfloor+p-1$. For $A$ of order at most $q+2p$ this is at most $2p+1$. Further $\tau(B)=U+CuV$ with $U$ of order at most $p+3$, $V=F_{p+2}$. It follows that $\mathcal T(J)$ has total pole bound at most $2p+3$. For $W,Q$ the input has total bound $3p+2$ and vertical degree at most two, giving $\mathcal T(W),\mathcal T(Q)$ total bound at most $3p+O(1)$.

On this space the original comparison argument for **two** derivatives also holds for the conjugate weights. In fact if $\widehat D^2H=0$ under these bounds, $\widehat D^p=c\partial_u$ implies that $H$ is scalar. As in R1237 it is $R_0^p+S R_1^p$ with $S=CB_0$, $\deg_O R_0\le4$, $\deg_O R_1\le3$ and no poles off $O$. In the $e_T^p$ evaluation a monomial of pole degree $d$ in $R_i$ can survive the six units only if $i+d\equiv5\bmod6$. But $i+d\le4$. Thus equality in (2) would give equality of the full conjugately weighted values. This argument uses only the complete native points.

## Two cancellations and the next actual Laurent terms

The coefficient of $u^2$ in $F$ is
$$
       D^{p-4}(x^2)=B_0/6,
$$
since $D^2x=6x^2$. The highest vertical coefficient of $\widehat L$ agrees with the scalar $L$ applied to that coefficient: in an invariant $p$th derivative, any derivative falling on $u$ lowers the degree, as does the subtracted vertical operator. From $LB_0=x^p$ and $L(x^p)=-(Dx)^p$ one obtains $[u^2]W=-y^p/3$. Consequently
$$
 [u^2](W-2Q)=-\tfrac13(y^p+x^p B_0)
             =-\frac1{3C}F_{2p-1}.                                \tag{3}
$$
For the last assertion $B_0=C^{-1}Y+Z^p$, where $Z=Y^{-1}+O(Y^5)$ is the true germ. Thus $C(y^p+x^pB_0)=Yx^p+C(y+xZ)^p$ has the single principal part $Y^{-2p+1}$ and zero constant. It is the stated global rational Faber function. Set
$$
 R(P)=\left(W-2Q+\frac{J}{3C^2}\right)(P,F_q(P)).
$$
Its two originally leading contributions of orders $2q+3p$ and $2q+2p-1$ have canceled. Above pole order $q+3p+O(1)$ the remaining Laurent part is exactly that of
$$
   \frac{F_q}{3C}\big(F_{q+2p-1}-F_q F_{2p-1}\big).                \tag{4}
$$
This uses the bounds for the coefficients below $u^2$ and the actual term $C u B$ in $J$.

The next two terms are explicit and nonzero:
$$
 R=\frac2{15}Y^{-2q+3p}+\frac1{21C}Y^{-2q+4p+1}
                          +O(Y^{-2q+9p})                           \tag{5}
$$
for sufficiently large $p$. To compute them, $x=Y^{-2}-Y^4/7+O(Y^{10})$, $y=-Y^{-3}-2Y^3/7+O(Y^9)$ and $Z=Y^{-1}+Y^5/35+O(Y^{11})$. Hence $y+xZ=-2Y^3/5+O(Y^9)$ and
$$
 F_{2p-1}=Y^{-2p+1}-2C\,Y^{3p}/5-Y^{4p+1}/7+O(Y^{9p}).
$$
Use this in (4); $F_q=Y^{-q}+O(Y^p)$ and $F_{q+2p-1}$ has just its prescribed principal part. All the other terms have order above the stated cutoff as Laurent series for large $p$.

For completeness the strict Laurent form of the scalar divided derivative on a monomial is
$$
 L(Y^r)=-\binom rpY^{r-p}-rY^{r-p+q-1}\pmod p.                     \tag{6}
$$
For negative integers use the usual generalized binomial coefficient. The strict logarithm gives $(\ell')^{-1}\equiv1+p\sum_{h\ge0}Y^{(q-1)q^h}\bmod p^2$. In the first-order expansion of $((\ell')^{-1}\partial_Y)^p$ the sum of the terms differentiating this correction $i$ times has multiplier $\binom p{i+1}$, so only $i=p-1$ survives after division by $p$ and reduction. Only the term $Y^{q-1}$ has nonzero $(p-1)$st derivative, equal to $-Y^{q-p}$; the direct $\partial_Y^p/p$ gives $-\binom rpY^{r-p}$. This proves (6). Equations (5) and (6) show that $L^2R$ has a nonzero term $(4/5)Y^{-2q+p}$, and $L^4R$ has a nonzero term $(24/(21C))Y^{-2q+1}$ after the first term in (5) is killed by four such operations. Thus the two pole cancellations in (3)–(4) do not make the entire normalized scalar connection source vanish. This conclusion concerns the rational-function comparison, and leaves open cancellation in the complete fixed weighted evaluations.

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


## The division function cutting out the actual rational marks

The graph in (1) has a group-theoretic interpretation. The addition identity for the pole-$p$ primitive is
$$
 B_0(P+Q)=B_0(P)+B_0(Q)+m(P,Q)^p,
 \qquad m(P,Q)=\frac{y(P)-y(Q)}{x(P)-x(Q)} .
$$
See the [rational primitive and its fixed torsion marks](2026-12-07-rational-primitive-for-the-inert-plus-four-coefficients.md). Thus $P\mapsto(\operatorname{Fr}_p P,B_0(P))$ is a rational group map into the vector extension and extends across $O$. Composing with the $p$-power Frobenius gives a group lift of $\operatorname{Fr}_q$ with second coordinate $F_q$. Multiplication by $-p$ on the vector extension kills its additive subgroup, so likewise factors through $E$ and gives a lift of $\operatorname{Fr}_q$. Their difference factors through a group map from the proper elliptic curve to $\mathbf G_a$, hence is zero. It follows that the canonical points used in (1) belong to the kernel of $[p+1]$ on the vector extension.

There is a corresponding exact division identity. Normalize the division function $\psi_n$ by $\psi_n(z)=n z^{1-n^2}(1+O(z))$. For $p\nmid n$ the standard zeta division law gives
$$
       [n]^*u=n u+n^{-1}D\log\psi_n .
$$
For $n=p+1$, subtract the above lift of $\operatorname{Fr}_q$ from $(P,u)$ using the vector extension addition law. This proves on the special fibre
$$
                 D\log\psi_{p+1}
                  =-F_q+\frac{y+y^q}{x-x^q}.                        \tag{7}
$$
At every primitive mark the slope and logarithmic derivative have the same simple pole. Formula (7) includes their finite difference; replacing that difference by either individual pole gives a different evaluation.

Even in characteristic zero the unit slopes on these particular marked branches are fixed powers. Put $d=222$, $n=p+1$ and $m=n/d$. For every original primitive $T\in E[d]$ put $\gamma_T=D\psi_d(T)/d$, which is nonzero. The exact composition $\psi_n=(\psi_m\circ[d])\psi_d^{m^2}$ near $T$ gives
$$
       \frac{D\psi_n(T)}{n}=\gamma_T^{m^2}.                           \tag{8}
$$
Indeed $\psi_d(T+z)=D\psi_d(T)z+O(z^2)$ and $[d](T+z)$ has logarithm $dz$ in the formal disc; the leading factor of $\psi_m(dz)$ is $m(dz)^{1-m^2}$. In particular the full $p$-adic logarithm of the left side in (8) is $m^2\log_p\gamma_T$ outside the fixed bad primes. One can adjoin fixed choices $\xi_T^{d^2}=\gamma_T$ and restrict to a Frobenius of order two, for example a complex-conjugation class in the Galois closure also containing $\mu_{222}$. At a marking with this Frobenius $\sigma$, the reduction of (8) is $(\xi_T\sigma(\xi_T))^2$ since $(p+1)^2=(q-1)+2(p+1)$. The exponent identity is used only after reduction. Finally $\gamma_{\nu T}=\nu^{-d^2}\gamma_T=\gamma_T$ for $\nu\in\mu_6$. Thus their bare logarithms have zero sum with the original nontrivial unit character. The positive Taylor coefficients of $D\log\psi_n$ also discard the multiplicative constant in (8); recovering the native residual sum requires its original weights and the remaining marked germs.


## Matching the whole linear coefficient with the divided Lamé operator

There is an exact simplification of $B=F_{q+2p-1}$, including its lower polar data. Let $w$ be the scalar coefficient of $\widehat L v$ and retain $V=F_{p+2}$. Then
$$
 \tau(B)=C\widehat L v+\alpha_p x .                                 \tag{9}
$$
The last scalar can be removed without changing either original readout.

Indeed work before reduction with the central integral operator $\widehat L=(\widehat D^p-k_p\partial_u)/p$ of [R1236](../results/R1236-the-relative-primitive-and-the-complete-fixed-vector-extension-source.md), $k_p=6H'(0)$ in its normalization. Set $\kappa_p=-(p+1)!/p\equiv1\bmod p$. The linear coefficient of $\widehat L v$ is $Lx=\kappa_p g_{p+2}(P)$ in characteristic zero and is $V$ after reduction. On the analytic graph $u=\zeta(z)$ one has $d\zeta/dz=-x$ and $y+x\zeta=O(z^3)$ at $O$. Therefore as a characteristic-zero principal part, with $w$ here represented by the integral lift,
$$
 \operatorname{PP}(w)=
       -\kappa_p\operatorname{PP}(\zeta(z) z^{-p-2})
       -(k_p/p)z^{-2}.
$$
This follows by evaluating the full operator at the analytic graph, where the ordinary $p$th derivative of $y+x\zeta$ has no pole. In the term subtracted from the graph evaluation one may replace $g_{p+2}$ by its principal part $z^{-p-2}$, as its nonpolar part has zero constant. Through these pole orders the strict $Y$ and $z$ give the same principal parts. The true formula $\tau(B)=U+C uV$ has $\operatorname{PP}(U)=-C\operatorname{PP}(Z Y^{-p-2})$. The two scalar principal parts cancel except possibly at order two by the strict germ calculation. The functions have the same nontrivial $\mu_6$-character and only pole at $O$. Hence their difference is the specified multiple of $x$, with
$$
 \alpha_p=C\big(\kappa_p[z^p]\zeta+k_p/p-[Y^p]Z\big)\pmod p .
$$
The first two terms inside the parentheses are reduced together: the preceding principal part of the integral $w$ proves that their sum is integral.

In the special fibre put $Y^\sharp=Y+dY^q$, $d=-\alpha_p^p$. This is a parameter with the same invariant differential and the same Teichmüller equivariance as $Y$. For the projected conductor series $\sum h_lY^{l(q-1)}$, the residue change of variable through degree $(p+2)(q-1)$ gives
$$
 h^\sharp_3=h_3+2d h_2+d^2 h_1,\qquad
 h^\sharp_{p+2}=h_{p+2}+d h_{p+1}+d^p h_2+d^{p+1}h_1 .
$$
The numerator power in the latter change is $(1+dY^{q-1})^{p+1}$; the first term from the denominator has degree $q(q-1)$ beyond the window. Since $h_1=h_2=h_{p+1}=0$ for both native rank-two markings, both readouts retain their original values. On the other hand $F_p,F_{p+2}$ are unchanged by their pure principal parts, and
$$
 F^\sharp_{q+2p-1}=B+dF_{2p}=B+d x^p,\qquad
                 \tau(F^\sharp_{q+2p-1})=C\widehat L v .            \tag{10}
$$
Here the next term after $Y^{-q-2p+1}$ in $(Y^\sharp)^{-q-2p+1}$ is $dY^{-2p}$ and all further terms have nonnegative degree. Equation (10) matches the entire linear coefficient of the mixed source with the original divided operator. The corresponding scalar $A$ also changes under this coordinate choice and remains part of its marked evaluation.


## Both lower native equations on the same fixed operator

Put $\mathcal A_j^\vee(H)=\sum_Te_T^pH(T,a_T)$. The two unconditional lower moments give
$$
 \mathcal A_j(\partial_u\widehat L F)=0,\qquad
 \mathcal A_j^\vee(\widehat D\widehat L F)=0.                       \tag{11}
$$
These are values with specified weights; they do not follow from differentiating a vanishing value.

First $\widehat D F=c(x-u^2)/6$. Taking a further derivative gives R1237's $\widehat D^2F=cv/3$. The difference is killed by $\widehat D$, hence by $\partial_u$ since $\widehat D^p=c\partial_u$. Its degree in $u$ is less than $p$, so it is a scalar $p$th power. Its bound $p+3$ makes the root have at most a simple pole at $O$, and the nontrivial character excludes a constant.

Let $B'=F_{q+p-1}$. Formula (6) gives $L B'=B-x^p$ by its two principal terms and the nontrivial phase. Positive terms in $B'$ contribute no pole under (6). Consequently $\widehat D\tau(B')=x-\tau(B)$ and (9) gives
$$
       \tau(B')=\tfrac C2\widehat L(u^2-x)+(\alpha_p-1)u .          \tag{12}
$$
For the integration step the derivative of the difference is zero. Since $D B'=F_{p+1}^p$ and $D^2B'=0$, its inverse $\tau(B')$ has degree one with bound $p+2$: the scalar part has principal part $-C\operatorname{PP}(Z Y^{-p-1})$, as in (7) of the mixed note. The same bound holds on the right of (12), which has vertical degree at most one because its top scalar coefficient before $\widehat L$ is constant. Thus the derivative-zero difference again has a scalar $p$th root of pole order at most one and is zero by its phase. Now $F_{(p+1)(q-1)+1}=(B')^p$ and $h_{p+1}=0$ give $\mathcal A_j^\vee(\tau(B'))=0$. In detail the weight for $h_{p+1}^{1/q}$ is $-e_T^p$, as in (1); the extra powers of $p$ are field Frobenius. Also $\mathcal A_j^\vee(u)=0$ is the original weight-one central value. Substituting $\widehat DF=c(x-u^2)/6$ in (12) proves the second equation in (11).

For the first, the $u$ coefficient of $\tau(F_{2q-1})$ is $C x^p$ by $D F_{2q-1}=F_{2p}^p$ and $D^2F_{2q-1}=0$. It is also the $u$ coefficient of $3C\partial_u\widehat L F$ by $[u^2]F=B_0/6$ and $LB_0=x^p$. The difference is scalar. Formula (6) shows $LF_{2q-1}=-F_{q+p}+\mathrm{constant}$, and $F_{q+p}=F_{p+1}^p$. On the other side $\widehat D(3C\partial_u\widehat L F)=\widehat L u$ and $\widehat L u=F_{p+1}+\mathrm{constant}$. Indeed $D\widehat L u=-Lx=-F_{p+2}=DF_{p+1}$, and the remaining $p$th power has root of pole order at most one. Thus the derivative of the scalar difference is constant. Subtracting a multiple of $S$ leaves a $p$th power of a function of pole order at most two, since each original term has bound $2p+O(1)$. Its root is a combination of $1$ and $x$, both excluded by the weight of the difference. It follows that
$$
       \tau(F_{2q-1})=3C\partial_u\widehat L F+\lambda_0 S
$$
for a scalar $\lambda_0$. The true $h_2=0$ gives $\mathcal A_j(\tau(F_{2q-1}))=0$ and the original $h_1=0$ gives $\mathcal A_j(S)=0$. This proves the first equation.

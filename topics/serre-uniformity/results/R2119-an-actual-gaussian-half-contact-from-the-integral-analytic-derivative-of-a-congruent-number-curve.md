# An actual Gaussian half-contact from the integral analytic derivative of a congruent number curve

**Proved.** Let $E/\mathbf Q$ be non-CM, with a sufficiently large actual exceptional prime $p$ whose rotation field is $I=\mathbf Q(i)$; hence $p=3\bmod4$. Write $J=j(E)$, $H=h(J)$ and $X=\log^+|J|_\infty$. Use the orientation of [the Gaussian squareclass theorem](R2119-the-odd-squareclass-and-symplectic-type-of-the-original-gaussian-quartic-target.md) and take
$$
     x=b^3/\Delta,\qquad
     R=\prod_{\substack{q\ {\rm odd},\ q\ne p\\4\nmid v_qx}}q .
$$
If $J=t^3$ and $v_p(t-12)$ is even we may instead use $x=(b^3/\Delta)(t-12)^2$ and its own $R$. Assume the positive reduced denominator of $J$ is a square. Write $x^+=x$ if $x>0$ and $x^+=-4x$ otherwise, and take $j_0=v_2(x^+)\bmod4$ in $\{0,1,2,3\}$. Suppose $j_0$ is even and put
$$
    m=2^{j_0/2}pR,\qquad C_m:\quad Y^2=X_0^3-m^2 X_0,\qquad
    k=\omega(pR).
$$
For $m=5,6,7\bmod8$ we have the following alternative. Either $L(C_m,s)$ has order at least three at $1$, or for every $\epsilon>0$
$$
     X\ll_\epsilon \frac{p\,m^{7/8+\epsilon}}{4^k}
                  \log(2p(1+H)).                                      \tag{1}
$$
In particular, for integral $J$ and analytic rank one,
$$
                           R\gg_\epsilon p^{1/7-\epsilon}.             \tag{2}
$$
For **$j_0=2$** there is an unconditional support test. Suppose all primes in $R$ are $1\bmod8$ and join two distinct primes of $pR$ if they are quadratic nonresidues of one another. If this graph has an odd number of spanning trees, then (1) and, in the integral case, (2) hold. In particular an integral original point cannot have $j_0=2,\ R=1$ for sufficiently large $p$. This treats the specified side without a prior bound on the other side. When $j_0=0$, the same tree condition with $p=7\bmod8$ gives (1) and (2); at $p=3\bmod8$ the squareclass theorem already rules out that tree condition for the unexchanged row, by descent.

## The analytic estimate, with a fixed level before twisting

The Gaussian squareclass theorem gives $4\mid v_p(x)$ and even valuations at all odd places when the denominator is a square. Both hold also for the permitted exchange since the extra factor is a square with fourth-power valuation at $p$. Thus $p^2x^+$ represents $m^2$ modulo rational fourth powers. The third genuine target of [the rank-uniform regulator theorem](R2119-rank-uniform-regulator-bounds-on-the-original-gaussian-and-eisenstein-twists.md) has parameter $p^2x$ modulo fourth powers, since $b^4$ is a fourth power. The optional change $x\mapsto-4x$ costs only a rational two-isogeny. At rank one the regulators on either side are within a factor two, since the isogeny and dual multiply heights by two. Hence if the analytic rank is one, so is the rational rank by Gross–Zagier and Kolyvagin, and
$$
           X\ll p\log(2p(1+H))\operatorname{Reg} C_m .
$$

For $m=5,6,7\bmod8$ the root sign is negative. In analytic rank one use Tian–Yuan–Zhang, [*Genus periods, genus points and congruent number problem* (2017), pp. 722–723, Theorem 1.4](https://archive.ymsc.tsinghua.edu.cn/pacm_download/355/9144-cn.pdf#page=2). Their integer $\mathscr L(m)$ is nonzero and satisfies
$$
       L'(C_m,1)=2^{2k-2-a(m)}\,\Omega_{m,\infty}
                    \operatorname{Reg} C_m\,\mathscr L(m)^2 ,
$$
with $a(m)=0$ for even $m$, $1$ for odd $m$, and $\Omega_{m,\infty}\asymp m^{-1/2}$. Their curve $my^2=x^3-x$ is our $C_m$ by rational scaling. A fixed normalization of the canonical height in rank one affects at most an absolute factor. No assumption that the analytic order of Sha equals its arithmetic order is needed.

Write $u=pR$ and $u^*=(-1)^{(u-1)/2}u$. The form of $C_m$ is the twist of that of $C_{2^{j_0/2}}$ by the primitive quadratic character of odd conductor $u$ corresponding to the fundamental discriminant $u^*$. Indeed a twist by $-1$ does not change the short model. The two possible fixed levels are powers of two. Apply Blomer–Harcos, [*Hybrid bounds for twisted $L$-functions* (2008), Theorem 2](https://www.renyi.hu/~gharcos/hybridbounds.pdf), with [the 2014 Addendum, Theorem 2′](https://www.renyi.hu/~gharcos/hybridbounds_addendum.pdf). In arithmetic normalization this gives $L(C_m,1+it)\ll_\epsilon m^{3/8+\epsilon}(1+|t|)^C$.
 The derivative at the center has the same bound with an arbitrarily small increase of $\epsilon$: on the strip from 1 to 2 interpolate with absolute convergence on the right, after dividing by a sufficiently large fixed power of $s+3$. Use the functional equation of conductor $\ll m^2$ on the left of the center. On the circle of radius $1/\log(2m)$ the extra conductor factor is bounded, and Cauchy's estimate costs one logarithm.

Consequently $\operatorname{Reg} C_m\ll_\epsilon m^{7/8+\epsilon}/4^k$, proving (1). For integral $J$ the rank-uniform theorem gives the lower bound $\gg p/\log(2p)$, so
$$
             4^k p/\log(2p)\ll_\epsilon (pR)^{7/8+\epsilon}.
$$
With a smaller choice of the exponent on the right this implies (2).

## A tree test on the same support

Put $u=pR$ as above, and now assume all $q\mid R$ are $1\bmod8$. The graph is well defined by reciprocity. For $F=\mathbf Q(\sqrt{-2u})$ let $D_F$ be its discriminant. Then
$$
             D_F=8\cdot(-p)\prod_{q\mid R} q
$$
is its decomposition into prime discriminants. We check that the hypothesis of an odd tree count gives
$$
  \dim_{\mathbf F_2}\mathrm{Cl}(F)[4]/\mathrm{Cl}(F)[2]
         =\begin{cases}0 & p=3\bmod8,\\1 & p=7\bmod8 .\end{cases}     \tag{3}
$$

Here are elementary details. Every class of order dividing two is represented by a product of ramified prime ideals with exponents $e_l\in\mathbf F_2$, $l\mid 2u$. Indeed if $\bar{\mathfrak a}=\alpha\mathfrak a$, the norm of $\alpha$ is one by positivity and Hilbert 90 allows rescaling to a conjugation-invariant ideal. Remove rational factors. The only relation is the all-one vector: the full product is generated by $\sqrt{-2u}$, and if a proper nonempty product is principal then its generator has norm a proper squarefree divisor $a>1$ of $2u$, impossible from $x^2+2uy^2=a$.

For this product to be a square class its norm $a=\prod l^{e_l}$ must be a norm from $F^\times$, by taking ideal norms in an expression as a principal ideal times an ideal square. At each odd $l\mid u$, divide by the norm $(2u)^{e_l}$ so the resulting rational number is a local unit. Its residue must be a square because $l$ ramifies. Thus
$$
    \sum_{\substack{q\mid u\\q\ne l}}[(q/l)=-1](e_q+e_l)
                         +[(2/l)=-1](e_2+e_l)=0
                      \quad\text{in }\mathbf F_2 .
$$

Only $l=p$ can have nonzero second term. Summing over $l$ cancels the first terms in pairs, and forces $e_p=e_2$ when $p=3\bmod8$. The odd-prime vector is now in the kernel of the graph Laplacian over $\mathbf F_2$, which consists just of constants by the matrix-tree identity. Modulo the all-one relation this proves the asserted upper bounds, since the square classes in the two-torsion form precisely the image of $\mathrm{Cl}(F)[4]$ under squaring.

When $p=7\bmod8$, every prime in $u$ splits in $\mathbf Z[\sqrt2]$. This ring is norm Euclidean by rounding the two coordinates (the absolute norm of the remainder ratio is at most $1/2$), with a unit of norm $-1$. Thus $u=b_1^2-2a_1^2$, with $b_1$ odd and $(a_1,b_1)=1$ since $u$ is squarefree. In $F$, $2a_1+\sqrt{-2u}$ has norm $2b_1^2$. No prime over an odd prime dividing $u$ divides this element, and away from $2u$ its ideal and conjugate are coprime. Thus its principal ideal is the ramified prime above two times a square. This gives the required nontrivial square class and proves (3).

Now use Ye Tian, [*Congruent numbers and Heegner points* (2014), Theorem 1.3](https://archive.ymsc.tsinghua.edu.cn/pacm_download/232/8762-35_Ye_Tian_Congruent_Numbers_and_Heegner_Points.pdf#page=2) with $p_0=p$. For $j_0=2$, $2u=6\bmod8$; for $j_0=0,\ p=7\bmod8$ we have $u=7\bmod8$. Equation (3) is exactly the class-group input of that theorem. Thus analytic rank one holds, proving the stated tests. The one-vertex graph has one spanning tree. A growing product on one side or a failure of this tree condition need not give a contradiction.

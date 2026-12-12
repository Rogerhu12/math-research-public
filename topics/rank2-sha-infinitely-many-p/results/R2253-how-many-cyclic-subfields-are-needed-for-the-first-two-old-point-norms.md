# R2253 — How many cyclic subfields are needed for the first two old point norms?

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-how-many-cyclic-subfields-are-needed-for-the-first-two-old-point-norms.md)。以下保留全部证明正文。

# How many cyclic subfields are needed for the first two old point norms?

Keep $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, and $p$ sufficiently large split in $F$ and in the CM field. Write $M_L=E(L)^\wedge_p$, $M^+=M_{\mathbf Q}$,
$$
        T=\Sha(E/\mathbf Q)[p^\infty],\quad
        \delta=\operatorname{corank} T,\quad
        w=\tfrac12\ell(T/T_{\rm div}),\qquad r=\delta+1 .
$$
For a bicyclic field $D/F$ with group $G=C_{p^B}^2$ let $\mathcal S$ be a set of cyclic subfields of degree $p^B$ over $F$, and put
$$
 \begin{split}
 M_D(\mathcal S)&=M_D\cap
         \left(M_F\otimes\mathbf Q_p+
                    \sum_{C\in\mathcal S} M_C\otimes\mathbf Q_p\right),\\
 U_D(\mathcal S)&=
  \big(\operatorname{Tr}_{D/F}M_D(\mathcal S)\cap M^+\big)/p^{2B}M^+ .
 \end{split}                                                       \tag{1}
$$
Thus all denominators allowed by **saturation in the actual Mordell–Weil group** are permitted. Smaller cyclic fields can always be included by extending their rows. Every field is stable under complex conjugation and $p$ is odd, so the intersection with $M^+$ is equivalently positive projection. We measure both norms on the same set of directions.

**Theorem.** At every depth one can take a full-spectrum, acyclic split ring class field $D_B$ with
$$
 \boxed{\qquad
   \max_{|\mathcal S|\le k}\ell U_{D_B}(\mathcal S)
      = B\min\{2,\max(0,k-\delta)\}+O_p(1)
                       \qquad(k\ge0). \qquad}                       \tag{2}
$$
The constants are uniform in $B$ and $k$. The upper bounds for $k\le\delta+1$ hold even for directions coalescing to arbitrary precision. For $k=\delta+1$ at most one elementary length can be unbounded. At $\delta+2$ both can reach $B-O_p(1)$ on one set. If $w=0$ and $r\le p$, all errors in (2) can be taken zero. The fields can also have disjoint conductor supports on the two defining axes.

In particular a positive corank implies the existence of full fields in which **all** old positive point norms from the saturation of any two cyclic subfields are in $p^{2B-O_p(1)}M^+$. If $T$ is finite and $M^+$ in (1) is replaced by $M_F$, every full field has length at least $B-w$ from each cyclic direction by the cyclic trace comparison. In the constructed fields the simultaneous cyclic calculation already proves positivity of the cyclic image.

## Placing the point plane

Use the [tridiagonal construction](../notes/2026-12-12-a-full-bicyclic-heegner-spectrum-and-the-triangular-growth-of-the-actual-point-index.md) with the [integral prescription](../notes/2026-12-12-integral-prescription-of-the-two-first-tame-blocks-with-disjoint-conductors.md). In the formal ring $\mathcal R=\mathbf Z_p[[u,v]]$ in odd parameters with $\mathfrak m=(u,v)$, let $f$ be the signed Pfaffian column. Its ideal satisfies, uniformly in $B$,
$$
               p^e\mathfrak m^r\subseteq(f_i)_i\subseteq\mathfrak m^r
                                                                     \tag{3}
$$
for some $e=e(p)\ge w$. This is (6) of the tridiagonal construction. For $w=0$ one may take $e=0$ by the residual basis and Nakayama. The entire degree-$r$ vector is $p^w H(u,v)$ on the free positive block $V$ of rank $r+1$, zero off it. Its components in $V$ are an integral basis of the forms of degree $r$, as shown in the [cyclic simultaneous calculation](../notes/2026-12-12-simultaneous-optimal-cyclic-point-norms-and-a-permutation-of-all-divisible-directions.md). Let
$$
          \theta:V^\vee\xrightarrow{\ \sim\ }\mathbf Z_p[u,v]_r,
                              \qquad a\longmapsto aH .
$$
The old point plane $M^+$ is saturated in $V$ by the compact Kummer sequence.

Let $\mathcal O$ be the unramified quadratic integer ring and take $\eta$ reducing outside $k_0=\mathbf F_p$. Under the dual identification of $V$ with the dual of the degree-$r$ forms, arrange that $M^+$ corresponds to the two coordinates of
$$
                     P\longmapsto P(1,\eta)\in\mathcal O              \tag{4}
$$
in the basis $1,\eta$. These coordinates are a primitive pair, as is seen from $u^r,u^{r-1}v$. The free constant basis can be chosen for this purpose before prescribing the tridiagonal row and quadratic block. Indeed those prescribed blocks produce a fixed integral basis of forms in the chosen coordinates: the prefix minors in the tridiagonal calculation are integral polynomial identities, and the wedge ambiguity in (1) of the integral prescription disappears. A free basis change transforms the Pfaffian vector by the vector change and a common unit. In fact it suffices throughout for the placement (4) to hold modulo $p$.

For any product $L$ of primitive linear forms, $L(1,\eta)$ is a unit. Thus if $L$ has degree $r$ its corresponding functional on $M^+$ is primitive. If it has degree $r-1$, the two functionals for $uL,vL$ form a basis on $M^+$ by multiplication by this unit. This statement is uniform even when the factors of $L$ coincide.

## A test on the entire saturation

Write $\sigma,\tau$ for group generators. For each quotient row $[a_i:b_i]$ of a field in $\mathcal S$ take a primitive integral lift. The element
$$
                       \sigma^{b_i}\tau^{-a_i}-1
$$
vanishes on every character factoring through the corresponding cyclic quotient. Its formal lift has linear form $b_i u-a_i v$ since the odd parameters have linear coefficient one. Use the product of these factors and extend to degree $r$ by additional factors with any primitive linear parts, when $|\mathcal S|\le r$. Call the resulting formal product $g$, and its homogeneous degree-$r$ part $P$. By (3) there is an integral formal row $A$ with
$$
                           Af=p^e g .
$$
Taking degree $r$ gives
$$
                       A(0)|_V=p^{e-w}\theta^{-1}(P).              \tag{5}
$$
Now take **any** $x\in M_D(\mathcal S)$ with parameter vector $X$ over the integral group ring of $G$. Off the trivial character every nonzero specialization of $X$ lies on the Pfaffian line, by fullness. Its character is in the specified union, so $AX$ vanishes there. Outside the union $X$ itself vanishes. Thus $AX$ is an integral multiple of the full group sum, by constancy of the coefficients. Augmentation gives
$$
                         A(0)\operatorname{Tr}_{D/F} x
                                      \ \in\ p^{2B}\mathbf Z_p .    \tag{6}
$$
This argument uses neither a decomposition of the integral point as a sum of points of the individual fields nor any bound on an interpolation determinant.

For $|\mathcal S|\le r-1$, choose common factors up to degree $r-1$ and the two final factors with linear parts $u,v$. By (4)–(6) both old coordinates of a positive trace are divisible by $p^{\max(0,2B-e+w)}$. At $|\mathcal S|=r$ the same conclusion holds for one primitive functional.

In every case
$$
                        \operatorname{Tr}_{D/F} M_D\cap M^+
                                            \subseteq p^B M^+ .      \tag{7}
$$
For $\delta>0$ every rational value $H(a,b)$ is outside the old plane modulo $p$. For $r\ge3$ use the linear factor vanishing there extended to degree $r-1$, then the two last factors just used. Thus the simultaneous cyclic calculation gives trace $p^B M_F$ from every full cyclic subfield, and (7) follows by transitivity. For $\delta=0$ the cyclic norm modulo $p^B$ is on the line of $H(a,b)$. Take two distinct residual directions: $H$ is then linear and the two lines are independent. Their intersection is zero. This also proves (7). Together with (6) this gives all upper bounds.

## Realizing the lower bounds by points

For each cyclic row $t=[a:b]$ there is a trace-zero completed point $X_t$ over its field with parameter modulo $p^B$ equal to the restriction of $p^w H(a,b)$ in the old finite Selmer group. Indeed the divided cyclic Pfaffian parameter has this constant value, and multiplying a lift by the cyclic group sum minus $p^B$ gives such a point by the [cyclic trace comparison](../notes/2026-12-10-exact-largest-cyclic-capitulation-and-smallest-point-norm-at-every-depth.md), following its formula (3). This works for every value of $\delta$.

Choose $r+1$ distinct projective rows over $\mathbf Z_p$ once and for all. The vectors $H(t_i)$ form a basis over $\mathbf Q_p$ with Vandermonde determinant of fixed valuation $c$, independent of $B$. Here the rows can be fixed before the quotient fields vary, and are distinct modulo $p^B$ for $B$ sufficiently large. The span over $\mathbf Z_p$ contains $p^c V$. If $r\le p$, one can arrange $c=0$ by distinct residual rows. For the first $r$ rows their rational span is a hyperplane. It contains a primitive vector of $M^+$, by intersecting with the two-dimensional rational point plane and rescaling. Multiplying this vector by $p^c$ puts it in the integral span of those first $r$ vectors, by the inverse matrix formula. With all $r+1$ rows one can do this for a basis of $M^+$.

For each old vector $P_0$ so obtained write $p^c P_0=\sum_i d_i H(t_i)$ with integral coefficients on the selected rows. The completed point
$$
                \frac{p^{w+c}P_0-\sum_i d_i X_{t_i}}{p^B}
$$
belongs to $M_D$ by the finite Kummer congruence above. It lies in the saturation (1), and its trace is $p^{B+w+c}P_0$. For $r$ rows this supplies one elementary length at least $B-w-c$, and for $r+1$ rows it supplies two. Finitely many smaller depths are absorbed into the uniform constant. When $w=0$ and $r\le p$ all arguments give the claimed exact lengths at every depth.
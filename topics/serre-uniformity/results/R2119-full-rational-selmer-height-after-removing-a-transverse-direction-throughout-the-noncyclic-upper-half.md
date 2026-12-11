# Full rational Selmer height after removing a transverse direction throughout the noncyclic upper half

Assume the noncyclic second local projective hypothesis of [the sharp relative norm theorem](R2119-sharp-relative-norms-and-every-invariant-selmer-height-in-the-noncyclic-projective-tower.md). Use the projective fields $K_i$, with $P_i$ the principal projective subgroup of level $i$. The first principal group occurs in full already on local inertia, so the global principal index is one. Take integers
$$
                  m=b+r,\qquad 1\le r\le b,\qquad
                  A=P_b/P_m=\mathfrak{sl}_2(\mathbf Z/p^r).
$$
The identification uses the trace-zero first matrix difference after division by $p^b$. For a free rank-one direct summand $U$ of $A$ let $Z_U=K_m^U$. Assume the reduction of $U$ differs from the nonsplit axis. This condition is common to all places over $p$, since the residual normalizer preserves the axis.

**Theorem.** For every admissible receiver $t$ and completion $Z$ of $Z_U$ above $p$ the norm on the actual completed localized points is
$$
                       N_{Z/\mathbf Q_p}B(Z)=p^{m-2}B^2 .                  \tag{1}
$$
Here $B^2$ is the rational free complement of [the rational norm theorem](R2119-the-exact-norm-ideal-of-the-receiving-formal-group-along-the-good-projective-tower.md). Thus removing this direction in each of the last $r$ layers gives the same rational image as the whole level $m$.

Suppose now that $t$ has infinite-order projective Frobenius with first principal index $e$ and $b\ge e+1$. The rational line $\mathscr L$ of [the exact invariant theorem](R2119-every-selmer-height-at-each-sufficiently-high-good-projective-level.md) gives a cyclic subgroup of order $p^{m-2}$ in the localized $p^\infty$ Selmer group over every $Z_U$. Let $p^{d_U}$ be the order of its image in the localized Tate–Shafarevich group there. Write $V(m)$ for the localized rational Mordell–Weil representation over $K_m$.

For every $U$ generated modulo $p$ by a nonsplit semisimple element, still different from the axis, put $s=r-d_U$. If $s\ge1$ then
$$
                      \dim V(m)\ \ge\
                            p^{2(s-1)}\varphi(p^{b+s-1})
                              =(1-1/p)p^{b+3s-3}.                         \tag{2}
$$
In particular at $m=2b$ there are $(p(p-1)/2-1)p^{2b-2}$ such fields. If $\dim V(2b)=o(p^{4b})$ along any infinite sequence then the Tate–Shafarevich orders tend to infinity uniformly in all these fields along it. The estimate $\dim V(2b)\ll p^{(4-\varepsilon)b}$ for $0<\varepsilon\le3$ gives $d_U\ge\varepsilon b/3-O(1)$.

## 1. The local tower with one omitted direction

Use the fixed prime-to-$p$ enlargement over the coefficient prime of §1 of the sharp relative norm theorem, with bottom field $L_1$ of absolute index $n=p+1$ containing $\mathbf Q_p(\varpi)$, $\varpi^n=p$. Write $L_k$ for the enlarged complete projective levels and $D_k$ for the fields in our tower, equal to $L_k$ up through $k=b$, and for $b<k\le m$ the fixed fields of the images of $U$ in $P_b/P_k$ inside $L_k$. Here $U$ is transported to the chosen place by conjugation. Since $P_b/P_m$ occurs in full locally, $D_m$ is the corresponding enlargement of $Z$. Norm images down to $\mathbf Q_p$ are unchanged under the enlargement by prime-to-$p$ degree.

Write $s_k=e(D_k)/n$. This is $p^{3(k-1)}$ for $k\le b$ and $s_b p^{2(k-b)}$ thereafter. Write $j$ for the transverse jump and put
$$
          \beta_3=\frac{j+(n-j)p^2}{p^3-1},\qquad
          \beta_2=\frac{j+(n-j)p}{p^2-1},\qquad
          \rho=\beta_3(s_b-1)-\beta_2 s_b .
$$
At each $k\ge b$ below $m$, the step $D_{k+1}/D_k$ is elementary abelian of order $p^2$ with breaks
$$
                c_k=j s_k+\beta_2 s_k+\rho,\qquad
                u_k=c_k+(n-j)p s_k .                                      \tag{3}
$$
Indeed above $L_b$ the full extension is abelian. In each principal grade the two jumps of [the full filtration](R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level.md) leave first the axis and then zero. Quotienting by $U$ leaves both jumps with dimension one each, by upper numbering in quotients. More explicitly the image of the axis plus all higher grades is the axis image plus all higher quotient grades, and the axis image is nonzero since the reduction of $U$ differs from the axis. Expressed in upper numbering over $L_b$, the first jump is $j s_b+\beta_3(s_b-1)$ and the successive gaps are $(n-j)s_b,j s_b$ alternating. Converting to lower numbering multiplies the gap after each jump by the current index. This gives (3), including the relative breaks by intersection with the last-layer subgroup.

The relative different exponent in $D_{k+1}$ is therefore
$$
        (p^2-1)(c_k+1)+(p-1)(u_k-c_k)
                             = n s_{k+1}+(p^2-1)(1+\rho).                \tag{4}
$$
In the full steps $k<b$ it is $n s_{k+1}+(p^3-1)(1-\beta_3)$ by the sharp relative norm theorem. In those steps one may also take a subextension of degree $p^2$ retaining one transverse direction and the axis, by quotienting by a transverse line. Its two breaks are $c_k=j s_k+\beta_3(s_k-1)$ and $c_k+(n-j)p s_k$, as follows directly by upper numbering. In both kinds of degree-$p^2$ extension factor through the degree-$p$ field fixed by the last ramification group. Both successive cyclic degree-$p$ steps have traces of integers of absolute valuation at least $1/5$, by the inverse different: the lower break is at least $j s_k$ in the first step and at least $(n-j)p s_k$ in the second, with $n/3-1\le j\le2n/3-1$.

## 2. A subgroup preserved after dividing the norm by the coefficient prime

In the coordinate over $\mathbf Q_p(\varpi)$ of the sharp relative norm theorem define $W(F)$ to consist of formal points whose parameter modulo $p$ is a finite sum
$$
                         \sum_\nu a_\nu v_\nu^p,\qquad
             a_\nu\in\mathcal O_{\mathbf Q_p(\varpi)},\quad
                         v_\nu\in\mathfrak m_F.
$$
This is a subgroup, by the integral formal law and inverse, since such sums are closed under products and every series on the maximal ideal truncates modulo $p$. It is preserved by point norms under any Galois step over the coefficient field. Indeed expand the symmetric formal sum and group monomials in the conjugate variables $v_\nu$ by orbits. Their coefficients are in the coefficient field and each orbit sum of $p$-th powers equals a $p$-th power modulo $p$, with the element before powering invariant. Likewise the ordinary norm of such a parameter has the same form.

Take either degree-$p^2$ extension in §1 and write it as $L/M/K$ with both steps cyclic of degree $p$. Use $v(p)=1$, set $s=e(K)/n$, and denote depth subgroups of points over $K$ by $B(K)^a$. We claim
$$
 \begin{split}
                  N_{L/K} B(L)&\subset W(K)+B(K)^{2s},\\
                  N_{L/K} W(L)&\subset p\big(W(K)+B(K)^{2s}\big).
 \end{split}                                                               \tag{5}
$$
For the first inclusion all nontrivial intermediate fields have trace of integers to $K$ of valuation at least $1/5$, since every degree-$p$ quotient has break at least the first break. Thus (7) of [the uniform norm theorem](R2119-a-uniform-relative-height-for-divisibility-of-all-local-norms.md) with $c=2$ there gives the image modulo valuation $1/5$ as $[p]f_0(\nu_{L/K} x)$, where $\nu$ denotes ordinary norm on parameters and
$$
                   V(X)=\sum_{k\ge1} b_{pk} X^k
                         = f_0(X^p)+\varpi^2g(X),\qquad
                     [p](X)=\sum b_k X^k .
$$
Here $f_0,g$ are integral with zero constant term. The multiplication series itself has only $p$-multiple powers modulo $p$. This proves the first inclusion since $1/5>2/n$.

For the second take $x\in W(L)$. The same orbit argument on the top step gives
$$
                     N_{L/M}x\equiv V(z)\pmod p,\qquad
                        z=\nu_{L/M}x\equiv\sum_\nu a_\nu v_\nu^p\pmod p
                                                                            \tag{6}
$$
with $v_\nu\in\mathfrak m_M$. For the first congruence, every nonfixed monomial of the formal sum gives a trace of a sum of coefficient multiples of $p$-th powers modulo $p$. These traces vanish modulo $p$ since the trace before powering has valuation at least $1/5$. The fixed coefficients agree with the multiplication coefficients modulo $p$. The assertion for $z$ was proved above.

For $v_\nu$ one has $v(v_\nu^p-\nu_{M/K}v_\nu)\ge1/5$ by evaluating its conjugate monic degree-$p$ polynomial, whose intermediate coefficients are sums of traces of integers. Consequently
$$
              v\big(v_\nu^{p^2}-(\nu_{M/K}v_\nu)^p\big)\ge1 .
$$
Thus $f_0(z^p)$ modulo $p$ is the parameter of a point $y\in W(K)$: use $f_0(\sum a_\nu^p(\nu_{M/K}v_\nu)^p)$. Formally subtract $y$ from (6). The error $e$ has valuation at least $2/n$ and is a sum of coefficient multiples of $p$-th powers modulo $p$, each coefficient divisible by $\varpi^2$. Indeed $V(z)$ differs from $f_0(z^p)$ by $\varpi^2 g(z)$, and the formal difference is the ordinary difference times an integral unit series.

The error is in the isometric logarithm range. Its trace in logarithms has valuation at least $1+2/n$. To check this, all logarithm terms of degree $k<p$ have integral coefficients in the coefficient field. Modulo valuation at least one they have the same form as $e$, with coefficient multiples of $\varpi^2$. A trace of a $p$-th power is zero modulo $p$ by the trace estimate for $M/K$, and the discarded terms of valuation at least one have traces of valuation at least $1+1/5$. For $k\ge p$, the logarithm terms have valuation at least
$$
                         2k/n-v_p(k)\ge 2p/n-1,
$$
and gain at least $1/5$ under the trace. This too exceeds $1+2/n$ for sufficiently large $p$. We conclude $N_{M/K}e\in p B(K)^{2s}$ since the norm stays in the logarithm range. The norm of $y$ is $[p]y$, proving (5).

Both inclusions of (5) apply to the full degree-$p^3$ steps as well, by taking the norm first to the indicated degree-$p^2$ subextension. For the second inclusion use preservation of $W$ by this preliminary norm.

## 3. Controlling the depth through all steps

Write $B_k=B(D_k)$. Use cutoffs $a_k$ as follows. For $k\ge b$ put
$$
           L_0=\min(0,\lfloor1+\rho\rfloor),\qquad a_k=2s_k+L_0 .
$$
For $k<b$ define downwards
$$
           a_k=\min\left(2s_k,\
                      \left\lfloor\frac{a_{k+1}+(p^3-1)(1-\beta_3)}
                                               {p^3}\right\rfloor\right).
$$
These cutoffs satisfy
$$
        a_1=2,\qquad n s_k/(p-1)<a_k\le 2s_k .
$$
Indeed $\beta_2,\beta_3\in(1/4,3/4)$ and $|\beta_3-\beta_2|<2/p$ for large $p$. When $b=1$, $L_0=0$. Otherwise $L_0\ge-2s_b/p-1$ and, by composing the floors,
$$
       a_k-2s_k=\min\left(0,\
          \left\lfloor \frac{L_0}{p^{3(b-k)}}+
                  (1-\beta_3)(1-p^{-3(b-k)})\right\rfloor\right)
                                             \quad(k<b).
$$
The truncation at zero is harmless since zero offset maps to zero offset at the next step. This proves the inequalities at $k\ge2$ using $s_k\ge p^2$ and gives zero offset at $k=1$.

The norm out of level $k+1$ takes $B_{k+1}^{a_{k+1}}$ into $p B_k^{a_k}$ by the logarithm and inverse different. For $k<b$ this is the defining floor above. For $k\ge b$ use (4) and $L_0\le1+\rho$, giving
$$
              \left\lfloor\frac{a_{k+1}+(p^2-1)(1+\rho)}{p^2}\right\rfloor
                                           \ge a_k .
$$
The point norm itself stays in the injective logarithm range by the valuation of the inputs. Now use the first inclusion of (5) at the top and the second with the deep subgroup bound on all further steps. We obtain
$$
                    N_{D_m/L_1}B_m
                      \subset p^{m-2}(W(L_1)+B_1^2)=p^{m-2} B_1^2
$$
since every parameter defining $W(L_1)$ has depth at least $p$. The final norm to $\mathbf Q_p$ preserves the depth-two condition by integrality of descent, giving the upper containment in (1). The reverse containment follows by taking the norm from the full level $L_m$ through $D_m$ and applying (1) of the sharp relative norm theorem.

## 4. Global classes and characters

At $p$ the local Selmer condition on rational classes over $Z_U$ is the same as over $K_m$ by (1) and local duality. At $t$ it holds on restriction to $K_b$ already by the condition on $e$. Elsewhere the rational line is unramified. The classes keep their order since restriction to $K_m$ is injective on rational cohomology by the exact invariant theorem and its descent proof. This proves the assertion about $\mathscr L$.

Suppose $s=r-d_U\ge1$ and $m-2-d_U>0$. A generator of $\mathscr L[p^{m-2-d_U}]$ now comes from the point term over $Z_U$. Lift its point class to a rationalized Mordell–Weil vector there and then to $V(m)$, fixed by $U$. Its $A$-span contains a character of order $p^l$ for some $s\le l\le r$. Indeed otherwise the vector is fixed by $p^{s-1}A=P_{b+s-1}/P_m$, so descends to $K_{b+s-1}$ by averaging. As in §2 of [the good-case intermediate-field theorem](R2119-large-ranks-or-large-tate-shafarevich-exponent-over-each-of-many-intermediate-fields.md), the rational class over $F_{b+s-1}$ then differs from a Kummer class by an inflation from
$$
                  H^1(\operatorname{Gal}(F_m/F_{b+s-1}),C).
$$
This is a dual adjoint grade with no trivial quotient for the residual local normalizer. Indeed the first principal grade is full and higher grades are generated by successive powers. The residual rotations have order at least $(p+1)/6$, fixing only the nonsplit axis for the adjoint action, and a reflection negates this axis. The residual group has order prime to $p$ and the principal subgroup acts trivially on that cohomology. Modulo Kummer classes the image of the error is fixed by local Galois since the original class is rational, so it must be zero. But the rational threshold over $F_{b+s-1}$ allows only order $p^{b+s-3}$, whereas the chosen generator has order $p^{b+s-2}$. This proves the character assertion. Under $b\ge e+1\ge2$ we always have $b+s-2>0$.

Write the character by the trace pairing with a primitive parameter $X$ modulo $p^l$. Then $X$ is orthogonal to $U$ and has unit determinant. Indeed a nonzero nilpotent trace-zero matrix orthogonal to the generator of $U$ modulo $p$ would have kernel equal to image, a line preserved by that generator as seen in a Jordan basis. This contradicts nonsplit semisimplicity.

Apply the argument of §3 of the good-case intermediate-field theorem with global principal index one. For an integral lift $\widetilde X$ the class of $1+p\widetilde X$ stabilizes the character and its $p^{b-1}$-th power in $A$ has primitive evaluation by $\operatorname{tr}(X^2)=-2\det X$. Thus the character line modulo $p^s$ supports at least $\varphi(p^{b+l-1})$ rational dimensions, by conjugating an eigenvalue of that order over $\mathbf Q_p$. Conjugation by $P_1$ gives $p^{2(s-1)}$ distinct parameter lines modulo $p^s$ by the regular centralizer count there. These supports are disjoint, proving (2).

Finally there are $p^2+p+1$ residual projective lines. Of these $p+1$ are nilpotent by their kernel line, and $p(p+1)/2$ are split semisimple by their unordered pair of eigenlines. The remaining $p(p-1)/2$ are nonsplit. Remove the axis and lift each remaining line in $p^{2(r-1)}$ ways, proving the count. The growth statements follow immediately from (2).

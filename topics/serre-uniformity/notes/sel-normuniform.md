# A uniform relative height for divisibility of all local norms

Let $(E,p)$ be a sufficiently large actual non-CM exceptional pair and $F_i$ compatible completions at $p$ of $K_i=\mathbf Q(\mathbf P E[p^i])$. For **every** admissible receiving prime $t$ let $B(F)$ denote the actual completed localized points at the fundamental system. We impose no hypothesis on the projective Frobenius at $t$.

**Theorem.** For every $i,l\ge1$,
$$
             N_{F_{i+d}/F_i} B(F_{i+d})\ \subset\ p^l B(F_i)
                                  \qquad(d\ge 2l+1).                       \tag{1}
$$
If the second local projective principal layer is noncyclic, in the sense of [the ramification calculation](R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level.md), one may use
$$
                                      d\ge l+1 .                            \tag{2}
$$
The inclusions are full divisibilities, including any torsion coordinate. Thus every local class in $H^1(F_i,T_t/p^l)$ becomes Kummer at these heights by local duality. In the good-up-to-twist case the uniform threshold (1) is sharp already for $i=1$: at $d=2l$ the norm further down to $\mathbf Q_p$ fails the same divisibility by [the exact norm theorem](R2119-the-exact-norm-ideal-of-the-receiving-formal-group-along-the-good-projective-tower.md).

## 1. A single path over an arbitrary starting level

Use $v(p)=1$, $n=p+1$, and $D_1,B_j,F_j'=F_j D_1$ of §§1–2 of [the cyclic-path theorem](R2119-arbitrary-selmer-heights-for-every-exceptional-pair-via-the-different-of-a-single-cyclic-path.md). In particular $D_1$ has absolute ramification index $p^2-1$ and degree prime to $p$ over $\mathbf Q_p$, contains the good-model field for the receiver and fixes $E[p]$. The $B_j$ are the fields of a compatible single path of cyclic subgroups of order $p^j$ over $D_1$. In this section $B_j$ with subscript denotes that field, while $B(F)$ denotes points. Write $\partial(L)=v(\mathfrak D_{L/D_1})$ for any local field containing $D_1$.

By (4) of that theorem
$$
                       \partial(B_j)=j-1-\frac{p}{p^2-1}(1-p^{1-j}).
                                                                            \tag{3}
$$
We need the complementary uniform upper bound
$$
                       \partial(F_j')\le j-1+\frac1{p^2-1}.                 \tag{4}
$$
Each $B_{j+1}/B_j$ is cyclic of degree $p$. Indeed its degree follows from the torsion and scalar counts there, and the stabilizer acts by translations on the $p$ continuations since it is trivial modulo $p$. It is totally ramified. Its break is
$$
                               b_{j+1}=n(p^j-1).
$$
In fact subtract successive terms in (3), multiply by the upper index $(p^2-1)p^j$, and equate to $(p-1)(b_{j+1}+1)$. This holds for every initial line and choice of path. The last upper change over $D_1$ in the action on a path of length $j$ occurs at $(p^2-1)(j-1)$. To see this, take $b_1=0$ and compose the cyclic Herbrand functions as in §1 of the ramification calculation. Explicitly the passage from the break $b_j$ to $b_{j+1}$ above the preceding steps adds
$$
                         p^{1-j}(b_{j+1}-b_j)=p^2-1
$$
in the initial upper numbering. This is restriction of the absolute upper filtration along the successive cyclic extensions, and does not require the entire path field to be Galois. Fixing all the paths is exactly projective triviality. Thus the same last upper bound applies to $F_j'/D_1$. The different formula in upper numbering gives (4): the inertia term contributes at most $1/(p^2-1)$ in absolute valuation, and the positive upper integral has integrand $1-1/|G^u|\le1$ before division by $p^2-1$.

Now fix $i$, and insert fields
$$
                  C_k=F_i' B_{i+k}\quad(0\le k\le d),\qquad
                       C_0=F_i',\quad C_d\subset F_{i+d}'.
$$
From (3)–(4) and $B_{i+k}\subset C_k\subset F_{i+k}'$ we have for **all** $a\ge0$,
$$
                        v(\mathfrak D_{C_{k+a}/C_k})
                                  \ge a-\frac1{p-1},                       \tag{5}
$$
whenever the indices are in range. Every step $C_{k+1}/C_k$ is a base change of a cyclic degree-$p$ extension, and (5) forces it to remain totally ramified of degree $p$. In particular its trace of integers has valuation at least $1-2/(p-1)$ by the inverse different, allowing rounding by at most the reciprocal of the lower index.

## 2. A congruence for formal norms

Over the good-model field use the height-two one-dimensional formal group $\mathcal F$ of the receiving system as in §1 of the cyclic-path theorem. All completed points are formal there and over the fields above it. Write
$$
                 [p](X)=\sum b_i X^i,\quad
                 V(X)=\sum_{k\ge1} b_{pk}X^k .
$$
Over the coefficient ring modulo $p$ we have $[p](X)=V(X^p)$. Moreover
$$
                  V^{(p)}(X)=W(X)^p\bmod p,\qquad
                         W(X)=\sum_{j\ge1}b_{p^2j}X^j,                    \tag{6}
$$
where the superscript powers coefficients only. Indeed the coefficients $b_{pk}$ for $p\nmid k$ have valuation at least $2/n$. This is the formal group calculation of §2 of the exact norm theorem, independent of the original curve: the rational torsion parameter has weight one in weight $n v$, forcing the coefficient of degree $p$ to have weight two. Factoring through Frobenius in characteristic $p$ and applying the invariant differential to the remaining map modulo the square of the uniformizer gives the asserted bound. Since $2p/n>1$, their $p$-th powers vanish modulo $p$, proving (6).

For a totally ramified Galois extension $L/F$ of degree $p^c$ let $N^{\mathcal F}$ denote formal norm and $N$ ordinary norm of field elements. Suppose every nontrivial intermediate extension $L'/F$ including $L/F$ has
$$
                             v(\operatorname{Tr}_{L'/F}\mathcal O_{L'})
                                          \ge \alpha,\qquad 0<\alpha\le1.
$$
Write $\equiv_\alpha$ for equality modulo elements of valuation at least $\alpha$. Then
$$
                   N^{\mathcal F}(x)\equiv_\alpha
                    \sum_{k\ge1} [X^{p^c k}]\big([p^c](X)\big)\,(N x)^k .
                                                                            \tag{7}
$$
Here the brackets before the multiplication series denote coefficient extraction. To prove this expand the symmetric formal sum in all the conjugates of $x$. An orbit of monomials not fixed by the group gives a trace from the fixed field of its stabilizer, so contributes zero at this precision. The fixed monomials have equal exponents on all variables. Their coefficients are those in (7) modulo $p$, by specializing all variables equal: every other orbit has size divisible by $p$. The series converge on the maximal ideal, so degree-by-degree expansion suffices. The identical orbit argument for a product gives, for any integral series $f$ without constant term,
$$
                            N(f(x))\equiv_\alpha f^{(p^c)}(N x).           \tag{8}
$$

On two successive cyclic degree-$p$ steps of §1, use $\alpha=1/5$ throughout. By (7) at each step, followed by (8) at the lower step, the composite formal norm agrees to this precision with
$$
                        V\big(V^{(p)}(N x)\big)
                                     \equiv_\alpha [p]\big(W(N x)\big),
$$
where $N x$ is the composite ordinary norm. Replacing an input by a congruent one in an integral series or a product of conjugates preserves the stated precision. Formal subtraction of congruent inputs has parameter valuation at least $\alpha$. Thus on these fields, with $D(F)$ the subgroup of formal points of valuation at least $1/5$,
$$
                 N^{\mathcal F}_{C_{k+2}/C_k} B(C_{k+2})
                                          \subset p B(C_k)+D(C_k).       \tag{9}
$$

## 3. Iteration without accumulating an error in the height

For $a\ge1$ the norm from $C_{k+a}$ to $C_k$ on $D(C_{k+a})$ lands in $p^a B(C_k)$. In fact the logarithm is an isometric isomorphism on that ball, and by (5) the logarithm of the norm has valuation at least
$$
                         a+1/5-1/(p-1)-1/e(C_k)>a+1/(p-1)
$$
where $e(C_k)$ is the absolute index. Division by $p^a$ stays in the invertible range. The norm itself is still in the ball of valuation at least $1/5$ by closure under the formal sum, so this proves full divisibility by injectivity of the logarithm on the larger range of valuation $>1/(p-1)$.

Iterate (9) over $2l+1$ steps, starting at the top. The leading term is divisible by $p^l$. After $b$ preceding factors of $p$, $0\le b\le l-1$, the error term is
$$
                         p^b N^{\mathcal F}_{C_{a}/C_0} D(C_{a}),
                                \qquad a=2(l-b-1)+1.
$$
Since $a\ge l-b$, it too is divisible by $p^l$. This proves (1) over the enlarged fields by taking the norm first to $C_{2l+1}$ and using transitivity. Extra steps cause no problem. Finally the intervening $p$-extensions are disjoint from the prime-to-$p$ enlargement over $F_i$ as in §2 of the cyclic-path theorem. Restriction to $F_i'$ of the original norm is therefore the norm after enlargement on the restricted point. Norm back by the unit degree descends the result to $F_i$.

## 4. A single step in the noncyclic tower

Under the extra hypothesis for (2), use instead the tame enlargement of absolute index $n$ in the ramification calculation. It can be made by a degree prime to $p$ over $F_1$: take the compositum with the splitting field of $X^n-p$ and any needed prime-to-$p$ unramified enlargement. The computations of the ramification calculation may be read after further unramified extension since the full principal groups occur already on inertia. Indeed inertia gives the maximal possible relative degree at every level, so the relative extensions are totally ramified before the further enlargement, and unramified base change preserves the breaks. Write $L_i$ for the enlarged fields. Each $L_{i+1}/L_i$ has group $\mathfrak{sl}_2(\mathbf F_p)$ additively and the absolute index at level $i$ is $e_i=n p^{3(i-1)}$.

Denote the transverse jump of the ramification calculation by $j$, put $s_i=p^{3(i-1)}$, and let $b_i$ be the last lower jump over the tame base, with $b_1=0$. The two relative lower jumps for the step out of $L_i$ are
$$
                   c_i=b_i+j s_i,\qquad
                   b_{i+1}=c_i+(n-j)p^2s_i,\qquad
                   b_i=(j+(n-j)p^2)\frac{s_i-1}{p^3-1}.
$$
In particular every degree-$p$ subextension has break at least $c_i$. Thus its different in absolute valuation is at least $(p-1)j/(pn)$, greater than $1/5+1/n$ for sufficiently large $p$ since $j\ge n/3-1$. Every nontrivial subextension contains one of degree $p$. Transitivity and the inverse different give the trace condition of §2 with $\alpha=1/5$.

The full relative different has integer exponent
$$
          (p^3-1)(c_i+1)+(p-1)(b_{i+1}-c_i)
                 = e_{i+1}+p^3-1-j-(n-j)p^2
                 \ge e_{i+1}.
$$
Therefore the relative different over $a$ successive steps has absolute valuation at least $a$. The conclusion of §3 for norms on $D(L_{k+a})$ holds in this tower as well.

Now apply (7) with $c=3$. Modulo $p$ the series on the right as a function of $N x$ is
$$
                 V\circ V^{(p)}\circ V^{(p^2)}
                     =[p]\circ W\circ V^{(p^2)}
$$
by composition of $[p](X)=V(X^p)$ and (6). Hence (9) holds here with **one** step. The same iteration over $l+1$ steps now leaves the error after $b$ factors of $p$ with $a=l-b$ remaining steps. This proves (2), including descent from the enlargement as in §3.

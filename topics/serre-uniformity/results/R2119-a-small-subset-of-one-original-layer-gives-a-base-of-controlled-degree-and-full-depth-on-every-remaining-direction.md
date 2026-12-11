# A small subset of one original layer gives a base of controlled degree and full depth on every remaining direction

Use [the exact local span](R2119-the-exact-local-span-of-one-high-layer-including-ramified-directions-and-anomalous-residue.md) for a fixed original pair $(E,p)$ and $r=17$ or $19$, $A=X_0(r)$. Write $e\in\{1,2,3\}$ for the projective ramification index at $p$. Let $u_0\ge2$ be such that the single-layer equality there and [high-level primitivity](R2119-no-division-loss-at-any-sufficiently-high-auxiliary-level-on-the-same-fixed-elliptic-target.md) hold for every $j\ge u_0$. Put
$$
        D_b= r^{3(b-1)}r(r^2-1),\qquad d_b=(r^2-1)r^{b-2}.
$$
Choose any $b\ge u_0$, and write
$$
        h=2e+\dim_{\mathbf F_p} A(\mathbf Q_{p^2})[p]\le 7,\qquad
        d=\min\left(d_b,\ h+
                   \left\lfloor\log_p\frac{D_b}{2e(1-1/p)}\right\rfloor\right).
                                                                    \tag{1}
$$

**Theorem.** There exist $d$ integer linear combinations $P_1,\ldots,P_d$ of the undivided original level-$b$ centered points, with coefficients in $[0,p-1]$, such that the following holds simultaneously for every $u\ge b,\ n,a\ge1$. Put
$$
       F=L_u(E[a],A[p^n]),\qquad B=F(p^{-n}P_1,\ldots,p^{-n}P_d).
$$
Then $[B:F]=p^{2nd}$ and there is an ordinary quotient
$$
   \mathrm{Cl}(B)/\langle[\mathfrak q]:\mathfrak q\mid p\operatorname{den}J\rangle
       \ \twoheadrightarrow\
           (\mathbf Z/p^n)^{\,2((r+1)(r^{u-1}-r^{u_0-2})-d)} .    \tag{2}
$$
In particular this retains all but $d$ of the level-$b$ sibling directions themselves. The field $B$ need not be normal over $\mathbf Q$. The degree and class quotient statements use this actual field, with no passage to its normal closure. The same chosen combinations work at every position over $p$ and at every depth.

The number in (1) satisfies $d\le7+\lfloor\log_p D_b\rfloor$. Thus if a level meeting the two hypotheses satisfies $D_b\ll p^\alpha(\log p)^C$ with a fixed positive integer $\alpha$, then for large $p$ at most $7+\alpha$ combinations suffice. At $a=1$ the degree over $\mathbf Q$ is at most $D_u p^{(4+2d)n}$. Only $O(1+b/\log p)$ directions from the layer are required.

## 1. Simultaneous generation at all positions

The $\mathbf Z_p$-module of inputs at level $b$ has basis any $r-1$ centered points from each family of $r$ siblings. This uses the single sum relation per family and the independence from the infinite tower theorem. Call this free module $T$; it has rank $d_b$. At every place $v$ of $L_b$ over $p$ take the actual image lattice $N_v$ in the $p$-adic completion of $A(L_{b,v})$. Its quotient $N_v/pN_v$ has dimension exactly $h$. Indeed the explicit span has the full unramified summand and $e-1$ rank-two free lattices with the indicated powers of the uniformizer. The unramified completion has free rank two and its torsion contributes the displayed dimension in (1). The Weil pairing gives the bound one on that dimension. It is essential to reduce the image lattice itself, even when it has large index in the ambient completion.

There are exactly $D_b/(2e)$ such places, by the completion calculation. Take $d$ independent random samples, with replacement, uniformly from $T/pT$. If $d=d_b$ one may simply take the whole basis instead. Otherwise the probability that at a fixed $v$ the images fail to span is at most
$$
                          \frac{p^h-1}{p-1}\,p^{-d},
$$
by counting hyperplanes in the target and using surjectivity onto it. The union bound over all $v$ is strictly less than one since
$$
          \frac{D_b}{2e(1-1/p)}p^{h-1-d}<1
$$
by (1). Hence some samples span at every place. Choose a basis of their span in $T/pT$, then extend that basis to $d$ independent elements. Taking integer representatives as indicated gives the $P_i$, and they extend to a $\mathbf Z_p$-basis of $T$. Nakayama implies that they generate all the $N_v$ simultaneously. By the same local result every sibling class of every other level is in the corresponding $N_v$ under an embedding extending $v$: the local fields no longer grow and the upper inclusion of the span theorem holds for every level. In particular increasing $u$ creates no additional tests on the choice.

## 2. Exact degree and surviving factors

By [the all-torsion Kummer calculation](R2119-infinitely-many-simultaneous-ordinary-class-quotients-for-one-fixed-exceptional-prime-and-one-fixed-elliptic-target.md), over $F$ the translations on the independent centered points of levels $u_0$ through $u$ have full product image at depth $n$. In fact that result proves the lower bound even after auxiliary divisions, and these levels are primitive. Each input contributes an independent copy of $A[p^n]$. The change of basis in §1 acts invertibly modulo $p^n$. Thus adjoining the divisions of the $P_i$ cuts out exactly the first $d$ factors in an adapted basis, giving the asserted degree, and the remaining translations are independent over $B$.

Locally at every place over $p$, generation modulo $p^n$ over the common local field shows that all these remaining divisions split after adjoining the chosen divisions and torsion. At true poles this already follows from the prime-to-$p$ cuspidal reductions. At other primes the divisions are unramified over the original projective fields by good reduction or the prime-to-$p$ multiplicative component order at $r$. These assertions persist over $B$. The remaining extension is abelian of odd order over $B$, so ordinary class field theory gives (2) on summing the sibling dimensions. The bounds following (2) follow from $2e(1-1/p)>1$ and $|\mathrm{GL}_2(\mathbf Z/p^n)|<p^{4n}$.

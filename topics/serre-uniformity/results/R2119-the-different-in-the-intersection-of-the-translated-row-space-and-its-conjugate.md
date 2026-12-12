# The different in the intersection of the translated row space and its conjugate

**Theorem (proved).** For the whole enhanced product $P$ and the original product $P_0$ of [the simultaneous discriminant theorem](R2119-below-the-square-root-discriminant-for-the-entire-enhanced-product.md) over any actual field of class number greater than one,
$$
          P\ll_\varepsilon D^{49/116+\varepsilon},\qquad
       P_0^2\mid N\quad\Longrightarrow\quad
          P_0\ll_\varepsilon D^{49/232+\varepsilon}.
$$
Here $N$ is the gcd of the pole orders, zero for integral $j$. The constants are ineffective.

## 1. A height inequality with the full different

Keep the positive coordinate weights $H_i$ and height convention of [the lattice extension theorem](R2119-extending-the-translated-ideal-rows-on-one-lattice-and-the-projective-minor-height.md). Let $V\subset K^t$ have dimension $s$ and $V+\bar V=K^t$. Write $u=t-s$ and $U=V\cap\bar V$, so $U$ is rational of dimension $s-u$. Then
$$
                D^{u/2}\mathcal H(U)\prod_{i=1}^t H_i
                                  \le\mathcal H(V)^2,               \tag{1}
$$
with height one for dimension zero.

Here is an exterior algebra proof. For a $j$-space its height is the length of a nonzero exterior coordinate vector after weighting the coordinates, divided by the square root of the norm of its content ideal. For the annihilator under the bilinear dot product, use inverse weights. Complementary minors give
$$
          \mathcal H_{H^{-1}}(V^\perp)
                          =\mathcal H_H(V)/\prod H_i .
$$
Put $W=V^\perp$, so $W\cap\bar W=0$ and $U^\perp=W+\bar W$. If $w$ is an exterior vector for $W$ of content $\mathfrak c$, the content of $w\wedge\bar w$ is contained in
$$
                        \mathfrak c\bar{\mathfrak c}
                                      (\sqrt{-D})^u .                \tag{2}
$$
Away from ramification this follows by expansion. At a ramified prime take a local integral basis of the saturation $W\cap\mathcal O_{K,\mathfrak p}^{\,t}$, where local notation can also mean completion. Its wedge has unit content since the saturation is a direct summand over the DVR. In stacking this basis with its conjugate, subtract each original row from the corresponding conjugate. Every new entry is divisible by $\sqrt{-D}$, since in an integral basis $1,\omega$ the difference $\omega-\bar\omega$ generates this ideal, including above two. This holds locally by continuity and the prime is fixed by conjugation. Restoring the exterior scalars proves (2). The exterior length of a wedge of two decomposable vectors is at most the product of their lengths by orthogonal projection. Apply this in inverse weights and take complementary minors again to get (1).

## 2. Comparing both ranks

Suppose a sequence violates the desired exponent by a fixed positive amount. Pass to $P=D^{\theta+o(1)}$ with $\theta>49/116$ and $\theta\le7/16$ by [the two-plane theorem](R2119-two-short-linear-forms-on-the-full-connecting-ideal-and-seven-sixteenths.md). Apply the lattice extension theorem with
$$
                    \beta=36/116,\qquad
                    \delta=\theta-1/4-\beta/2>2/116 .
$$
The rational integral lattice of $U$ has primitive exterior coordinates over $\mathbf Z$, hence unit content over $\mathcal O_K$. Its weighted covolume is precisely $\mathcal H(U)$. Every nonzero vector has weighted length $\ge D^{\beta-o(1)}$ by (3) there. Minkowski's theorem therefore gives
$$
                        \mathcal H(U)\ge D^{\beta(s-u)-o(1)} .
$$
Combine (1) with the two weight product bounds and the upper height bound of the lattice extension theorem. Let its auxiliary loss tend to zero, choosing a subsequence of the finitely many possible integer rank pairs. This yields
$$
 \frac{\beta(s+u)}{u+1}\le 2\theta-(s+u)\delta,\qquad
 \beta(s-u)+\frac{\beta(s+u)}{u+1}+\frac u2
             \le (1+\beta)s-2(s-1)\theta-\frac12 .                 \tag{3}
$$
Here $1\le u\le s$, $s\ge2$. Both right sides decrease strictly with $\theta$ since $s+u=t\ge3$. At $\theta=49/116$ they must consequently give strict inequalities. The first becomes
$$
                         t<\frac{49(u+1)}{u+19}.
$$
For the second, subtract the left side from the right at that endpoint and multiply by $116(u+1)$. The result is
$$
                        (u-1)(18t-40(u+1)).
$$
It must be positive. Thus $u\ge2$ and $t>20(u+1)/9$. For $u\ge4$ the upper bound is smaller than this. For $u=2$ one would need $20/3<t<7$, and for $u=3$ one would need $80/9<t<98/11$. Neither interval contains an integer. This contradiction proves the first estimate, and the second follows by $P=P_0^2$ in the indicated case.

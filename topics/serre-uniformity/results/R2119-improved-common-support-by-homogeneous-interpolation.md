# A stronger common-support exponent by homogeneous interpolation

**Theorem (proved).** In [the common-support theorem for any two rational points](R2119-common-hecke-support-for-every-pair-of-rational-sources-at-every-large-prime.md), replace $1/40$ everywhere by $1/16$. In particular any two such points share at least $p^{1/16-\epsilon}$ geometric systems in characteristic zero for all sufficiently large $p$, and the weighted conclusion over the inertia orders remains valid with this stronger exponent. The geometric estimate below needs only one of $x,y$ to be rational over $\mathbf F_p$.

## 1. Short multiples of a shortest degree

Take the geometric Hom lattice $\Lambda=\operatorname{Hom}(E_x,E_y)$, with $q=\deg$, pairing $B(u,v)=q(u+v)-q(u)-q(v)$, and
$$
         N=\min_{0\ne v\in\Lambda} q(v),\qquad
         F(m)=\tfrac12\#\{v\in\Lambda:q(v)=m\}.
$$
We use lengths for $B$ and volumes in the indicated real spans. As in [the Hom determinant computation](R2119-square-root-many-independent-rational-hecke-traces-at-a-bounded-set.md) the Gram determinant is $p^2$, so $\operatorname{vol}(\Lambda)=p$, and $N\ll\sqrt p$ by Minkowski. In particular $p\nmid N$.

We first show for every $\eta>0$ and $1\le T\le p^{1/8-\eta}$ that
$$
                        \sum_{k\le T} F(Nk)\ll_\eta T^{1+\eta}.      \tag{2}
$$

**Hyperplane covolumes.** For a model over $\mathbf F_p$ let $\pi_x$ be its Frobenius endomorphism. Then the dual lattice is $\Lambda^\#=\Lambda\pi_x^{-1}$ under composition on the right. Indeed away from $p$ the lattice is self-dual and $\pi_x$ acts invertibly. At $p$ use a prime-to-$p$ isogeny to identify the local lattice with the maximal quaternion order $R$ with pairing a unit multiple of the reduced trace pairing with involution. Such an isogeny exists, for example by connectivity of a supersingular isogeny graph in degree prime to $p$. The element $\pi_x$ is a uniformizer of this order. With $\mathfrak P$ its radical one has $\mathfrak P^2=pR$ and $\operatorname{trd}(\mathfrak P)\subseteq p\mathbf Z_p$, since the trace reduces through the residue field. Thus $R\pi_x^{-1}=p^{-1}\mathfrak P$ belongs to the trace dual and has the correct index $p^2$. This proves the formula. The least squared length in the dual is therefore $2N/p$. Any saturated rank-three sublattice $L$ of $\Lambda$ has
$$
                      \operatorname{vol}(L)\ge\sqrt{2pN}.
$$
In fact it is the kernel of pairing with a primitive dual vector, and its covolume is the ambient covolume times the length of that vector.

**Homogeneous determinant.** For $r=4$ take $L=\Lambda$, for $r=3$ take any such saturated sublattice, and write $V=\operatorname{vol}(L)$. Use an integral reduced basis of $L$ with Gram–Schmidt lengths $\lambda_i$. The vectors $v\in L$ counted in (2) have coordinates bounded by
$$
             |v_i|\ll \sqrt{NT}/\lambda_i\ll\sqrt T .
$$
For instance LLL size reduction and adjacent length inequalities give $\lambda_j\gg\lambda_i$ for $j\ge i$ in these fixed dimensions, and $\lambda_1\ge\sqrt{2N}$. The coordinate bounds follow by backwards substitution.

Fix an integer $n$ sufficiently large in terms of $\eta$. Evaluate all $M=\binom{n+r-1}{r-1}$ monomials of degree $n$ at the indicated vectors of $L$. By symmetry every $M$-row determinant is bounded by
$$
                        \ll_n \big((NT)^{1/2} V^{-1/r}\big)^{n M},
$$
since $\prod\lambda_i=V$. On the other hand it is divisible by $N^W$, with
$$
            W=\sum_{a_1+\cdots+a_r=n}\lfloor a_r/2\rfloor
                       \ge nM/(2r)-M .
$$
To check this at a prime dividing $N$, the restriction of $q$ represents a unit in the local lattice. Otherwise the polar pairing would vanish on its reduction, giving a totally isotropic subspace of dimension at least three in a nondegenerate space of dimension four, impossible. This uses saturation, $p\nmid N$ and the ambient Gram determinant. Change basis locally so the coefficient of the last square is a unit, which changes the monomial determinant by a local unit. Replace each factor $X_r^{a_r}$ by
$$
                  X_r^{a_r-2\lfloor a_r/2\rfloor} q^{\lfloor a_r/2\rfloor}.
$$
This triangular column replacement also has determinant a local unit, and the new column is divisible by $N^{\lfloor a_r/2\rfloor}$ locally. The initial archimedean bound used the original reduced basis throughout.

A nonzero determinant would imply
$$
                T\gg_n V^{2/r}N^{-1+1/r-2/n}.
$$
For $r=4$ this is $\gg_n p^{1/8-1/n}$, and for $r=3$ it is $\gg_n p^{1/6-1/n}$ by the hyperplane bound, using $N\ll\sqrt p$ in both cases. Thus for $1/n<\eta$ all the vectors lie on a nonzero rational homogeneous polynomial of degree $n$ in the reduced coordinates. This holds for either rank and uniformly in the sublattice.

**Counting the vectors.** In rank four factor the resulting polynomial over $\mathbf Q$. For each absolutely irreducible factor of degree at least two use D. R. Heath-Brown, [*The density of rational points on curves and surfaces* (2002), Theorem 9](https://arxiv.org/pdf/math/0405392#page=7), giving $O_{n,\eta}(H^{2+\eta})$ primitive representatives of height at most $H$, uniformly in the coefficients. Summing over positive integer multiples in the box of size $O(\sqrt T)$ gives $O_{n,\eta}(T^{1+\eta})$ vectors. For a rationally irreducible factor which is not absolutely irreducible, every rational zero lies on two distinct conjugate components. The intersection has affine dimension at most two and bounded degree, so contributes $O_n(T)$ vectors. Here the elementary bound for a variety of dimension $a$ and bounded degree in a box of side $H$ is $O(H^a)$ in bounded ambient dimension: on each positive-dimensional irreducible component slice by a nonconstant coordinate and induct, using Bézout to bound the total degrees.

For any rational linear factor apply the rank-three determinant above to the saturated lattice cut out by that hyperplane. All vectors in question in this lattice satisfy a nonzero polynomial in three coordinates of size $O(\sqrt T)$, giving $O_n(T)$ vectors by the same elementary bound. This proves (2). We also have $\sum_{m\le2N}F(m)=O(1)$ directly by the reduced-basis box bound.

## 2. Passage to common support

For the estimate at the single prime $s$ in (1) of the cited theorem take $Z=\min(s,p^{1/16})$ and $X=Z^{1-\delta}$. For the simultaneous estimate (4) there take $X=p^{(1-\delta)/16}$. In both cases use the same $\kappa=\delta/20$ as there. Our (2) applies to $T=(8X/t)^2$ for every $1\le t\le8X$, on taking $0<\eta<\min(\kappa/10,\delta/8)$ and $p$ sufficiently large, since $64X^2\le p^{1/8-\eta}$. The other inputs in §§2–4 there are the short box estimate at $2N$ and $F(Nk)\ll k^2$ from the reduced basis, both valid here. The constructions of (3), the ideal replacements, and the simultaneous determinant estimate (5) there therefore apply verbatim. In particular for the simultaneous estimate, the determinant has logarithm at most $(1+2\kappa+o(1))R(1-\delta)\log(p)/16$ with $R\gg_\delta X^{1-2\kappa}/(\log X)^3$. Take $\delta=\epsilon/30$ for the single-prime assertion, and sufficiently small in terms of $\epsilon$ for the simultaneous one. Then $p^{1/16-\epsilon}=o(R)$ in the latter and $(1+2\kappa)(1-\delta)<1$. The claimed estimates follow by exactly the rank and weight inequalities there.

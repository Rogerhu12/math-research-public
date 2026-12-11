# The same main term for each asymmetric CM annihilator on all three original fibers

Use [the simultaneous contact theorem](R2119-simultaneous-full-cm-order-at-all-three-fibers-with-an-absolute-loss-for-arbitrary-original-twists.md), with the same original $J=A/B$, $T=A-1728B$, $R=[p^t]G$ on $C_D$ and very large actual exceptional prime $p$. Assume $p$ splits in $M=\mathbf Q(\omega)$, say $(p)=(\pi\bar\pi)$ in $\mathcal O=\mathbf Z[\omega]$. For $0\le b<a\le t$ put
$$
       I_{a,b}=(\pi^a\bar\pi^b),\qquad
       \Phi_{a,b}=\varphi(p^a)\varphi(p^b).
$$
For $W=A,T,B$ let $W_{a,b}$ be the positive part of $|W|$ on split primes $q\nmid 6pD$ at which the annihilator of $[6]G$ in geometric reduction is $I_{a,b}$ or its conjugate. Use the full prime powers.

**Theorem.** Uniformly in all these data,
$$
                \boxed{\ \log W_{a,b}=
                      12\Phi_{a,b}\widehat h_{C_D}(G)
                            +O((a-b+1)\log p)\ }.                  \tag{1}
$$
The constant is effective and absolute. In particular the logarithms for the three different fibers differ pairwise by $O((a-b+1)\log p)$, regardless of the height of the original point or its division. Every pair of indices contributes three distinct rational primes, each specific to its pair and its fiber. Thus the three asymmetric parts alone require at least $3t(t+1)/2$ distinct rational primes. Each one has $p^{a+b}\mid\# C_D(\mathbf F_q)$, and $q\equiv1\bmod p^b$.

At $A$ the primes satisfy
$$
                          q^3\equiv\chi_K(q)\pmod p,               \tag{2}
$$
where $K$ is the original rotation field. At $B$ the stronger $q\equiv\chi_K(q)\bmod p$ holds. In particular when $b>0$ these two fibers have positive Cartan sign. At $A$ the original good twist has scalar Frobenius modulo $p$ in the positive case. At $T$ the conclusion in (1) does not require any splitting assumption in the Gaussian field.

## 1. Differences along one CM direction

Let $P$ be the image of $G$ on $C_1:y^2=x^3+1$ and $Z=[p^t]P$. Use the same fixed good models, normalized depths $d_w$ and weights $\lambda_w$ as in [the split denominator calculation, (3)–(5)](R2119-split-denominator-mass-and-all-exceptional-primes-when-the-original-mark-has-a-split-divisor.md). For $\eta=1,1-\omega,2$ put
$$
 F_\eta(i,j)=
   \sum_{q\ {\rm split}}\sum_{w\mid q}\lambda_w
                  d_w([\eta\pi^i\bar\pi^j]P)\log q .
$$
For $i\ge j$ one has
$$
 F_\eta(i,j)-F_\eta(j,j)=
     (p^{i+j}-p^{2j})N(\eta)\widehat h(G)
                          +O((i-j+1)\log p).                      \tag{3}
$$
Indeed $[\eta p^j]P$ still has Galois conjugates differing by sixth-root automorphisms, since $\bar\eta/\eta$ is a unit. The proof of (5) there applies directly to this input and $\alpha=\pi^{i-j}$. Its two conjugate endomorphisms have equal depth at nonsplit primes and equal torus distance at the real place. They are coprime, with Bézout coefficients of size $O(p^{(i-j)/2})$, so the nonsplit depths agree with the input and the archimedean difference is $O(1+(i-j)\log p)$. This comparison uses an absolute height error on $C_1$.

Use zero for negative indices. The mixed difference
$$
 \Delta F_\eta=F_\eta(a,b)-F_\eta(a-1,b)
                 -F_\eta(a,b-1)+F_\eta(a-1,b-1)
$$
is therefore $N(\eta)\Phi_{a,b}\widehat h(G)+O((a-b+1)\log p)$. Both first differences compare terms on the same side of the diagonal, including equality when $a=b+1$. Thus no estimate for $F_\eta(j,j)$ itself is needed.

## 2. Recovering all three original contact masses

Consider the contributions in order $B,A,T$ from
$$
                   \Delta F_1,\quad
          \Delta F_{1-\omega}-\Delta F_1,\quad
                   \Delta F_2-\Delta F_1 .                          \tag{4}
$$
At $q\ne p$ split in $M$, a summand of $F_\eta(i,j)$ has positive depth exactly when the reduction of $[\eta]P$ is killed by $\pi^i\bar\pi^j$. When positive that depth equals $d_w([\eta]Z)$, since all remaining degrees are prime to $q$. Hence the mixed difference counts precisely the places where $[\eta]P$ has annihilator $I_{a,b}$. In particular $Z$ reduces into $\ker\eta$ there. For $\eta\ne1$ the terms with $Z$ reducing to zero cancel with $\Delta F_1$, since $\eta$ is invertible on the $p$-part and preserves formal depth. The two remaining nonzero kernels are exactly the two points with $x=0$ and the three points with $y=0$, respectively. Conversely at these contacts $[\eta]P$ and $[6]P$ have the same annihilator in reduction because $6/\eta$ acts invertibly on the $p$-part. The same holds for $\eta=1$ at a pole.

In each case the presence of a point of order divisible by $p$ excludes $q\mid D$ by the sixth-root inertia argument of the simultaneous contact theorem. Thus the conditions can be read on $C_D$ itself. The depths of the three terms of (4) on their supports are respectively
$$
                     v_q(B)/6,\qquad v_q(A)/3,\qquad v_q(T)/2,
$$
using again that $6/\eta$ has degree prime to $q$. Only one of the two orientations selects $I_{a,b}$, with total weight $1/2$. This uses $a>b$ and the Galois behavior of $P$. The contributions away from $p$ are therefore
$$
        \tfrac1{12}\log B_{a,b},\qquad
        \tfrac16\log A_{a,b},\qquad
        \tfrac14\log T_{a,b}.                                     \tag{5}
$$

At $p$ itself, suppose any contributing term has positive depth before differencing. The reduction of $[\eta]P$ has $p$-power order. If this order is nontrivial, the same inertia argument excludes $p\mid D$, so $G$ now reduces over $\mathbf F_p$ on $C_D$. Its multiple $R$ reduces into $\ker\eta$. The identity case would give a pole at the actual exceptional prime, impossible. Otherwise $G$ has order divisible by $2p$ or $3p$, contradicting Hasse for large $p$. Thus $[\eta]P$ is already formal. The formal logarithm is isometric here since the absolute ramification index is bounded. The depths in $F_\eta(i,j)$ are the input depth plus $i$ or $j$ according to the local embedding. The mixed difference costs at most $\log p$ including the edge $b=0$. If there are no positive depths the contribution is zero.

Now the coefficients $N(1),N(1-\omega)-1,N(2)-1$ are $1,2,3$. Combining (3)–(5) proves (1). A uniform positive lower bound for $\widehat h(G)$ follows on $C_1$ in degree at most six as in the split denominator calculation. Since $\Phi_{a,b}\ge (1-1/p)^2p^{a+b}$, positivity holds simultaneously for all the pairs for sufficiently large $p$.

## 3. Frobenius signs

At each counted $q$ the $\mathcal O$-module generated by $[6]G$ in reduction has size $p^{a+b}$, is rational over $\mathbf F_q$ since $q$ splits, and contains $C_D[p^b]$ by the elementary divisors $p^a,p^b$ inside $C_D[p^t]$. This gives the assertions on divisibility and determinant. On $C_D[p]$ Frobenius is diagonal in the two CM directions since $p$ splits, with eigenvalues $1,q$ in some order as the subgroup contains a nonzero fixed vector of order $p$.

At $A$ the same original good twist as in the simultaneous contact theorem is a sextic twist of this reduction. Its eigenvalue ratio modulo $p$ is thus $q$ or $q^{-1}$ times a cube root of unity. Both eigenvalues lie in $\mathbf F_p^\times$. In the nonsplit Cartan the only such elements are scalars. In the other coset the trace vanishes and the ratio is $-1$. Cubing proves (2). The assertion at $B$ is the original Tate sign. No condition forces the displayed global divisibility in the first place.

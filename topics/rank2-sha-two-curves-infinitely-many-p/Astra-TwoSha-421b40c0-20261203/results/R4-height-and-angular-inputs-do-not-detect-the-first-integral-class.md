# R4: Bounded height, angular support and the integral genus obstruction

**Status: proved limitations of specified inputs.** These are explicit points and integral models satisfying the displayed equations; none is a counterexample to the main finiteness problem.

Write $D=\mathbf Q(\sqrt{-959})$, $X=(X_0(32),\infty)$, $H$ for the Hilbert class field of $D$, and $H_q$ for its ring class field of conductor $q$. Take the auxiliary ray and the permitted full genus lifts in the registered integral-order results. Put $C=\operatorname{Gal}(H_q/H)=\langle s\rangle$, $n=q+1$, $N=\sum_{g\in C}g$, $M=X(H_q)$, $K=\ker(N:M\to M)$. Complex conjugation satisfies $csc^{-1}=s^{-1}$. The prescribed point is $Y=Y_q=2(1-c)\sum_a\gamma(a)x_{a,q}$, with $NY=0$ and $cY=-Y$. The relevant integral class is $\alpha_q=Y\bmod(s-1)K$. Its order is independent of the chosen children, and any sufficiently large prime in its support has finite usual primary Tate–Shafarevich group on $E_{137}$ by [the original partial integral order theorem](../../../rank2-sha-infinitely-many-p/results/R1082-partial-integral-order-bounds-the-usual-sha-exponent.md).

The negative conclusions below concern the specified coarse inputs and uniform operator estimates. They do not determine the classes of the prescribed $Y_q$.

## 1. Actual points on the given curve in the given fields

For $v\in C$ put $L_v=v+v^{-1}-2=v^{-1}(v-1)^2$. Fix one generator $s$ and define the actual point $Y^*=L_sY$. Then $NY^*=0$, $cY^*=-Y^*$, and $Y^*\in(s-1)K$. In fact $(1-s^{-1})Y\in K$ and $(s-1)(1-s^{-1})Y=L_sY$.

For **every** generator $u$ choose $1\le b<n$ with $s=u^b$, and put $B=1+u+\cdots+u^{b-1}$. Set
$$
             T_u^*=16us^{-1}B^2Y.
$$
The identity $s-1=(u-1)B$ gives $L_uT_u^*=16Y^*$ in $M$, including all torsion. Also $NT_u^*=0$. The involution $v\mapsto v^{-1}$ on the group ring sends $B$ to $u^{1-b}B=us^{-1}B$, whence it fixes $us^{-1}B^2$. Thus $cT_u^*=-T_u^*$. These are genuine integral second-difference witnesses for every generator simultaneously. There are also first-difference witnesses satisfying the reflected equation. For instance $Z^*=4(1-s^{-1})Y$ has $(s-1)Z^*=4Y^*$, $NZ^*=0$, and $cZ^*=sZ^*$.

On $K\otimes_{\mathbf Z}\mathbf C$ the eigenvalues of $L_s$ are $\chi(s)+\chi(s)^{-1}-2$ for nontrivial characters $\chi$. They are all nonzero. Therefore $(Y^*)_\chi\ne0$ if and only if $Y_\chi\ne0$ for each $\chi$, and a given $g\in C$ fixes $Y^*$ modulo torsion if and only if it fixes $Y$ modulo torsion. In particular the true trivial odd stabilizer proved for all sufficiently large $q$ in [the original full bounded Hall packet theorem](../../../rank2-sha-infinitely-many-p/results/R1082-the-full-bounded-hall-packet-and-the-heights-of-its-integral-laplacian-points.md) is preserved. Galois invariance and the triangle inequality for $\sqrt{\widehat h}$ give $\widehat h(Y^*)\le16\,\widehat h(Y)$. The original full packet has a bounded number of terms, each of height $O(\log q)$: each child is reached from a fixed parent by a cyclic $q$-isogeny, the stable Faltings heights differ by at most $\frac12\log q$, and the height comparison via the fixed finite map $j:X_0(32)\to X(1)$ gives this bound on $X$. Hence $\widehat h(Y^*)=O(\log q)$ also. Applying $L_s^k$ for any fixed $k$ likewise preserves the supports and stabilizers and costs at most $16^k$ in height.

Thus points having exactly the angular support and every rational stabilizer of the actual full packet, in the actual abelian extension with the same height upper bound, can have zero integral class and integral second-difference witnesses for all generators. Recovering $\alpha_q$ needs arithmetic information that distinguishes the prescribed packet from this specific neighboring point.

For an original witness $Z\in K$ satisfying $(s-1)Z=4Y$, the actual unitary action in the Néron–Tate space gives
$$
      4\widehat h(Y)\ \le\ \widehat h(Z)\
          \le 4\csc^2(\pi/n)\widehat h(Y).
$$
Indeed the spectrum of the positive operator $(s-1)^*(s-1)$ on the norm kernel is contained in $[4\sin^2(\pi/n),4]$. This division does not force a witness of height smaller than the source. The additional reflection $s^{-1}c$ fixes $Z$ over a subfield of $H_q$ of degree $h_Dn$ over $\mathbf Q$. Each equality is an equality of points on the fixed genus-one curve. It supplies no bounded-degree sequence on a curve of gonality tending to infinity.

## 2. An integral model with exact first depth and positive minimum

For each $n>2$ let $A=\mathbf Z[C]/\mathbf Z N$, $C=\langle s\rangle$ of order $n$, with the involution $c(s^j)=s^{-j}$. This is torsion-free, $N$ acts by zero and the assigned positive quadratic form is
$$
       h([a])=\sum_{j=0}^{n-1}(a_j-\bar a)^2,\qquad
       \bar a=n^{-1}\sum_j a_j.
$$
It is independent of the chosen coefficient vector and invariant under $C,c$. If $[a]\ne0$ the entries are not all equal. For at least $n-1$ unordered pairs the entries differ by at least one in absolute value (take a nontrivial cut between two successive distinct values). Hence $nh([a])=\sum_{j<k}(a_j-a_k)^2\ge n-1$; equality is attained by a coordinate vector.

Choose $x=s$, $Y=2(1-c)x=2(s-s^{-1})=2(s-1)(1+s^{-1})$, $D_C=\sum_{j=0}^{n-1}j s^j$, $W=D_CY$ and $Z=8(1+s^{-1})$. Because $D_C(s-1)=n-N$, $W=2n(1+s^{-1})=nZ/4$. Thus $NZ=0$, $(s-1)Z=4Y$, $cZ=sZ$, and $Y$ has zero image in $A/(s-1)A$. Direct computation gives $h(Y)=8$ and $h(Z)=64(2-4/n)$. For every odd $p\mid n$, the map $s\mapsto\zeta_p$ takes $Y$ to $2(\zeta_p-1)(1+\zeta_p^{-1})$. Its valuation at $\pi=\zeta_p-1$, normalized by $v_\pi(\pi)=1$, is exactly one, since $2(1+\zeta_p^{-1})\equiv4\bmod\pi$. In particular all primitive order-$p$ angles are nonzero, yet even an absolute height bound and a uniform positive minimum allow zero integral quotient.

## 3. The degree of uniform height saving obtainable from integrality alone

In the prime cyclic layer put $O=\mathbf Z[\zeta_p]$, $\pi=\zeta_p-1$, $e=p-1$. The identity $(p)=(\pi)^e$ holds in $O$. Suppose the only input on a vector $S$ in a torsion-free $O$-module $P$ is $S\in\pi^rP$, $0\le r\le e$. To guarantee $BS/p\in P$ for every such pair $(P,S)$, an integral multiplier $B\in O$ must satisfy $B\in\pi^{e-r}O$. Necessity follows already by taking $P=O$, $S=\pi^r$; sufficiency follows by multiplication. Thus any nonzero such $B$ satisfies
$$
          \prod_{t=1}^{p-1}|B(\zeta_p^t)|
             =|N_{\mathbf Q(\zeta_p)/\mathbf Q}(B)|
             \ge p^{e-r},\qquad
          \max_t |B(\zeta_p^t)| \ge p^{1-r/e}.
$$
Here $B(\zeta_p^t)$ denotes the $t$-th conjugate. With arbitrary positive spectral weights the sharp uniform scalar/operator norm on squared heights for $S\mapsto BS/p$ is $(\max_t|B(\zeta_p^t)|/p)^2$; concentrating weights at a conjugate pair approaches it even on a real Hermitian module. Thus the smallest possible uniform factor is bounded **below** by $p^{-2r/e}$. This is a statement about bounds using only the integer depth and an unspecified height distribution. For a specified point individual spectral weights might provide more information.

[the original near-midpoint height theorem](../../../rank2-sha-infinitely-many-p/results/R1082-a-height-bound-for-independence-in-sha-of-near-midpoint-original-circle-classes.md) has $S$ on the original $E_{137}$ over the degree-$p$ subfield of the conductor-$q$ ring class field of $\mathbf Q(\sqrt{-7})$, with $\widehat h(S)\ll ((q+1)/p)^2\log q\ll p^{66/67}\log p$. A contradiction with the fixed Baker–Silverman positive minimum from this upper bound alone needs $p^{66/67-2r/e}\log p=o(1)$, so asymptotically one needs at least $r/e\ge33/67$, with further room for the logarithm. At $r=1$ the best permitted lower bound on the uniform factor tends to one. Even an ideal selection $q=O(p)$ gives only $O(\log p)$ as this height upper bound. That template would then require $2r\log p/e-\log\log p\to+\infty$. The genuine balanced quadratic Gauss multiplier near $r=e/2$ does not supply a first-layer estimate. The cited near-midpoint independence also concerns $\mathbf Q(\sqrt{-7})$; the integral class in sections 1 and 2 is modeled on the separate circle for $D=-959$. The Gaussian conductor-$q$ angular $L$-values belong to yet another representation in [the original prime-order angular theorem](../../../rank2-sha-infinitely-many-p/results/R1082-infinitely-many-prime-order-angles-of-the-original-137-genus-heegner-point.md).


The published uniform positive minimum is M. Baker and J. H. Silverman, *A lower bound for the canonical height on abelian varieties over abelian extensions*, [Theorem 0.1](https://arxiv.org/pdf/math/0312393). This result concerns the actual elliptic curve over the specified abelian extensions, but the norm bound in section 3 deliberately quantifies over unspecified spectral weights. Stronger information on the original marked vector itself is not excluded.

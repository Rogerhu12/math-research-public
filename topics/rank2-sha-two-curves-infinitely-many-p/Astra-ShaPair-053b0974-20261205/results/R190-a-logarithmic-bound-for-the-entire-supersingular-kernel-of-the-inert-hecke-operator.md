# A logarithmic bound for the entire supersingular kernel of the inert Hecke operator

Let $N=548$, or any fixed fine tame level $\Gamma_1(N)$, $N\ge5$, with $3\nmid N$. For primes $p\nmid 6N$ let $\Sigma$ be the reduced supersingular divisor on $X_1(N)_{\overline{\mathbf F}_p}$. There is a bound uniform in $p$
$$
 \dim_{\overline{\mathbf F}_p}\ker\left(T_3\mid
 H^0(\Sigma,\omega^p)\right)\ll_N {p\over\log p}.                 \tag{1}
$$
It holds for the actual kernel, including vectors on all residual Hecke components. Consequently the same bound holds for tame weight-one forms with at most simple supersingular poles, regular elsewhere, which satisfy $T_3F=0$. Indeed multiplication by the Hasse invariant and restriction to its simple zero divisor identify the polar quotient with a subspace of $H^0(\Sigma,\omega^p)$, compatibly with $T_3$. Its kernel before restriction belongs to the fixed holomorphic weight-one space, of bounded dimension at sufficiently large $p$ by coherent base change. In the R184 first-digit common window the original $T_3$ relation forces precisely this pole bound after exclusion of ordinary poles. In a linear window the number of active primitive Euler prime columns is already $O_N(p/\log p)$. Formula (1) is an ambient bound independent of an Euler expansion and is not by itself an improvement of that count.

**An integral correspondence giving the actual residual weight.** Put $k=\overline{\mathbf F}_p$. For every fine supersingular point $v=(E_v,\eta_v)$ choose its representative and fix any supersingular elliptic curve $E_*$ and nonzero invariant differential $\omega_*$ over $k$. Set
$$
             B_v=\operatorname{Hom}_k(E_v,E_*),\qquad B=\bigoplus_v B_v .
$$
These are free rank-four integral lattices by the supersingular endomorphism algebra and isogeny theorems. Every $E_v$ has an isogeny to $E_*$ of order prime to $p$, for instance by the connected prime-to-$p$ supersingular isogeny graph. Choose no identification of its tangent character with a characteristic-zero cyclotomic lift. Instead use the surjection
$$
 B_v\otimes_{\mathbf Z}k\longrightarrow\omega_v^p,\quad
             u\longmapsto(u^*\omega_*)^{\otimes p}.                  \tag{2}
$$
The formula on integral homomorphisms is additive in characteristic $p$, and extends $k$-linearly. Its image is the full line by a separable isogeny. For an outgoing edge $\phi:E_v\to E_w$ of degree three taking the original marked point to the target mark, use $C_\phi u=u\circ\phi$. The two pullbacks in (2) commute strictly, so the integral endomorphism $A$ with $(Au)_v=\sum_{\phi:v\to w} C_\phi u_w$ maps to the weight-$p$ operator $3T_3$ by (2). Hasse naturality follows from the same prime-to-$p$ pullbacks on the invariant differential and the commutation with Verschiebung. In particular the polar correspondence has the same factor 3, a unit.

The positive real inner product from the quadratic form $\deg u$ on each summand gives $C_\phi$ scale $\sqrt3$. Its adjoint is precomposition by the dual isogeny since their two composites are multiplication by 3. The reverse flag with dual kernel sends $(E_w,\eta_w)$ to $(E_v,3\eta_v)$. Equivalently, in the bipartite graph of outgoing flags and their formal reverses the adjoint is the reverse-edge operation with the source marking recovered by division by 3. Thus $A^*$ is integral for the same actual lattices. Each row and column has four flags counted with multiplicity. The bipartite endomorphism
$$
               {\cal B}=\begin{pmatrix}0&A\\ A^*&0\end{pmatrix}
$$
is integral, real self-adjoint for the displayed metric, and satisfies $\|{\cal B}\|\le4\sqrt3$. The rank of its lattice is $O_N(p)$, by the degree of the Hasse divisor on this fixed curve.

**The archimedean zero eigenspace.** In the normalized adjacency operator $S={\cal B}/\sqrt3$ every edge has orthogonal transport and the opposite edge has its inverse. Outside $O_N(C^j)$ vertices the radius $2j$ ball of the bipartite graph is a tree. To verify the bound, a cycle in the ball gives, after passing to the underlying isogeny graph and suppressing true dual backtracks, a cyclic $3^n$-self-isogeny of some vertex, for $n=O(j)$. One may include all points with $j$-invariants $0,1728$ and their $O(j)$-neighborhood in the exceptional set. Elsewhere a dual backtrack on the unmarked graph has a unique marked reverse flag, since the dual sends the target mark to $3\eta$ and 3 is invertible on the level. Equivalently remove the bounded neighborhoods of the short cycles of the unmarked graph: its marked bipartite graph is a local cover on the remainder. The cyclic isogeny gives a root of the diagonal modular polynomial $\Phi_{3^n}(J,J)$, of degree at most $2\psi(3^n)$, where $\psi(3^n)=4\cdot3^{n-1}$. Its leading coefficient is a unit at every $p>3$: in the Tate expansion of the product of $j(q)-j(\zeta_d^b q^{a/d})$, $ad=3^n$, $\gcd(a,b,d)=1$, the factors of equal pole order only occur when $a=d$, and their leading product is $\Phi_{3^{n/2}}(1)=3$. The other leading factors are roots of unity up to sign. Each root has $O_N(1)$ marked lifts, and a radius $O(j)$ expansion costs $C^j$. This proves the uniform exceptional count.

For a unit vector $e$ in one four-dimensional vertex fiber whose radius $2j$ ball is a tree, use the nonbacktracking polynomials $Q_0=1,\ Q_1=x,\ Q_2=x^2-4,\ Q_n=xQ_{n-1}-3Q_{n-2}$ for $n\ge3$. Their values $Q_n(S)e$, $n\le2j$, are supported on disjoint spheres, with squared norm $N_n=4\cdot3^{n-1}$ for $n>0$ and $N_0=1$. On the zero eigenspace the multiplier at $n=2s>0$ satisfies $Q_{2s}(0)^2/N_{2s}=4/3$. If $P_0$ is orthogonal projection onto that eigenspace, apply Bessel's inequality to $P_0e$ using the normalized vectors $Q_{2s}(S)e/\sqrt{N_{2s}}$. Their inner products have absolute values $|Q_{2s}(0)|\,\|P_0e\|^2/\sqrt{N_{2s}}$, giving $\|P_0e\|^2\le(1+4j/3)^{-1}$. Sum over orthonormal vertex bases. Taking $j=\lfloor c\log p\rfloor$ for a sufficiently small fixed $c>0$ gives
$$
                  \dim_{\mathbf R}\ker{\cal B}\ll_N p/\log p .       \tag{3}
$$

**Reduction at the varying prime.** If $r$ is the rational rank of ${\cal B}$ and its rank modulo $p$ is $r-b$, the Smith form shows that every $r$-minor is divisible by $p^b$. By self-adjointness the lowest nonzero coefficient of its characteristic polynomial is the product, up to sign, of the $r$ nonzero eigenvalues. It is also a signed sum of principal $r$-minors, so
$$
                         p^b\le (4\sqrt3)^r .
$$
Thus $\dim_k\ker({\cal B}\bmod p)\ll_N p/\log p$ by (3). The kernel of $A\bmod p$ has at most this dimension. On the quotient (2) the cokernel of $3T_3$ is a quotient of the cokernel of $A\bmod p$. Each endomorphism is square, so the dimension of its actual kernel equals the dimension of its cokernel. This proves (1) without bounding the generalized zero eigenspace in characteristic $p$. The estimate imposes no value on either of the two original CM marked periods.


**Source for the connectedness used in (2).** David Kohel, *Endomorphism rings of elliptic curves over finite fields*, Chapter 7, Corollaries 77 and 78. [Author's thesis](https://www.i2m.univ-amu.fr/perso/david.kohel/pub/thesis.pdf#page=97).

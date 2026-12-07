# The fixed horizontal coefficient of the second Heegner derivative and its prime-to-p trace

Use the original $E=389\mathrm a1$, $K=\mathbf Q(\sqrt{-7})$, $Y=Y_\ell\in E(K[\ell])$ for inert $\ell$, and the class $g$ of the split norm-two ideal $(\alpha)$, $\alpha=(1+\sqrt{-7})/2$. For every sufficiently large fixed prime $p$, every fixed integer $k\ge1$ and all sufficiently large inert $\ell$ (depending on $p,k$), the actual points
$$
                   Y,gY,\ldots,g^{k-1}Y
\tag{1}
$$
are linearly independent in $E(K[\ell])/pE(K[\ell])$. Thus the **actual** point $\sum_{i=0}^{p-1}\binom i2g^iY$ is $p$-primitive for fixed $p$ and sufficiently large $\ell$. The original second derivative in the degree-$p$ quotient additionally takes the full prime-to-$p$ trace. We keep this operation explicitly below.

## A simultaneous prime-to-p quotient

Set $N_k=389\cdot2^{k-1}$ and $C_k=X_0(N_k)$. For the marked cyclic $2^{k-1}$-chain, let $\varphi_i:C_k\to E$ be the original parametrization on the $i$th curve, $0\le i<k$. For the horizontal CM marking by $(\alpha)^{k-1}$ on the conductor-$\ell$ curve this gives a point $z_\ell$ defined over $K[\ell]$ with $\varphi_i(z_\ell)=g^iY$ (interchanging the two orientations would replace $g$ by $g^{-1}$ everywhere). Let $\Phi:J(C_k)\to E^k$ be induced by these maps and use their polarizations for $\Phi^\vee$. Then $\Phi\Phi^\vee$ has matrix
$$
 D_\varphi I_{2^{k-1}}\big(c_2(|i-j|)\big)_{0\le i,j<k},\quad
 D_\varphi=\deg\varphi,\quad I_1=1,\quad I_{2^e}=3\cdot2^{e-1}\ (e\ge1).
\tag{2}
$$
Indeed forgetting all but the segment from $i$ to $j$ is a map of degree $I_{2^{k-1}}/I_{2^{|i-j|}}$. The cyclic-segment correspondence on the newform gives the remaining factor, as in the [height-correlation calculation](2026-12-07-native-hecke-height-correlations-in-the-389a1-heegner-orbit.md). Here $c_0=1,c_1=-2/3$, and $c_{e+1}=-c_e-c_{e-1}/2$. For $k\ge2$ the Toeplitz determinant is
$$
                  (5/9)(5/12)^{k-2}.
\tag{3}
$$
In the corresponding symmetric form on basis $e_0,\ldots,e_{k-1}$, replace $e_1$ by $e_1-c_1e_0$ and, for $i\ge2$, replace $e_i$ by $e_i+e_{i-1}+e_{i-2}/2$ using the original vectors. The recursion makes these new vectors orthogonal to all earlier original ones, including the immediately previous one by $c_1+1+c_1/2=0$. Their diagonal entries are $1$, $1-c_1^2=5/9$ and $1+c_1+c_2/2=5/12$. The triangular substitution has determinant one. Thus for $p\nmid 2\cdot3\cdot5D_\varphi$ the matrix (2) is invertible over $\mathbf Z_p$, independently of the chain length.

Choose a good fixed rational observation prime $r$ inert in $K$, with $r\ne2,7,389,p$, $p\mid r+1,a_r(E)$; the choices have positive density by the full linear image and quadratic disjointness as in the [global reciprocity calculation](2026-12-07-global-reciprocity-for-the-moving-heegner-division-point-on-389a1.md). Thus $E[p]$ is rational over $\mathbf F_{r^2}$ and the finite Kummer evaluations there surject onto $E[p]$. At this place all the original ring class inputs reduce in $\mathbf F_{r^2}$, since rational Frobenius outside the cyclic subgroup of the generalized dihedral group squares to $1$.

The degree-zero divisors supported on the supersingular points of $C_k(\mathbf F_{r^2})$ generate the $p$-part of $J(C_k)(\mathbf F_{r^2})$, omitting only a fixed finite set of $p$ independent of $k$. To see this apply Ihara's theorem to the full-level modular curve with its standard $\mathbf F_{r^2}$-twist on which all supersingular points are rational. There is no nontrivial geometrically connected unramified abelian cover splitting at all of them. Hence differences of these points generate the group of rational divisor classes of degree zero: a nontrivial quotient would give a geometrically connected unramified abelian class field after declaring one of the rational supersingular points to split. Push to $C_k$ by forgetting level; the twist descends to the usual $X_0(N_k)$ since scalar Frobenius twist preserves a cyclic subgroup. Push after pull is multiplication by the degree of this finite cover. Its prime divisors are among those of $|\mathrm{GL}_2(\mathbf Z/N_k)|$, a fixed set independent of $k$ (only $2,3,5,13,97,389$ can occur). This proves the needed assertion. Applying (2) then shows that the images of the supersingular differences under $\Phi$ generate all of $E(\mathbf F_{r^2})^k/p$. [Ihara, *On modular curves over finite fields*](https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_07.pdf) · [Vatsal, Theorem 4.4 and its discussion](https://personal.math.ubc.ca/~vatsal/research/optimal6.pdf)

At the fixed level $N_k$, the reduction of the full conductor-$\ell$ orbit of $z_\ell$ consists of all cyclic $\ell$-neighbors of the fixed maximal-order CM curve with its $389$-marking and horizontal $2^{k-1}$-marking. This follows since $\ell$ is inert, so the ring class group $\mathbf F_{\ell^2}^\times/\mathbf F_\ell^\times$ acts transitively on the $\ell+1$ subgroups, and carries the prime-to-$\ell$ markings along the isogenies. At $r$ these subgroups reduce bijectively and the source is supersingular. On the finite supersingular set the Brandt operator $T_\ell$ has constant eigenvalue $\ell+1$ and the cuspidal operator norm is at most $2\sqrt\ell$ by Jacquet–Langlands and Deligne. The constant eigenspace for $\Gamma_0(N_k)$ is one-dimensional (the rational norm has trivial class group with local determinants $\mathbf Z_v^\times$). In mass measure proportional to the inverse automorphism orders this gives positive multiplicity of every vertex among these neighbors for large $\ell$. Explicitly the multiplicity at $t$ is $(\ell+1)\mu(t)+O(\sqrt{\ell}\sqrt{\mu(t)/\mu(s)})$ from source $s$. The ratio of the masses of two vertices is bounded absolutely, and the number of vertices is $O(r I_{2^{k-1}})$ with an absolute constant for the fixed tame factor $389$: forget the level and count the cyclic markings over each of $O(r)$ supersingular $j$-values. Hence a sufficient range is $\ell\gg (r\,2^k)^2$.

Suppose an $\mathbf F_p$-linear combination in (1) is zero. Lifting its coefficients to integers, the resulting global point is $p$-divisible, as are all of its ring class conjugates. Each reduces to zero in $E(\mathbf F_{r^2})/p$. Coverage would then annihilate all supersingular differences by this same linear combination, contradicting their simultaneous generation in all $k$ factors unless every coefficient is zero. This proves (1). In particular the marked second point
$$
       \Psi_p(z_\ell)=\sum_{i=0}^{p-1}\binom i2\varphi_i(z_\ell)
$$
is $p$-primitive in the stated range, by its coefficient at $i=2$.

## What happens in the actual projected cycle

If $\ell+1=mp$ with $p\nmid m$ and the image of $g$ generates $G/C_m$, the original degree-$p$ derivative with this generator is exactly
$$
     D_2\big(\operatorname{Tr}_{C_m}Y\big)
              =\operatorname{Tr}_{C_m}\Psi_p(z_\ell).
\tag{4}
$$
The preceding primitivity concerns the point inside the right-hand trace. Independence on the full orbit gives no independence after this trace: for instance the $p$ ordinary translates of the traced point already have sum zero by the Heegner norm relation. The fixed quadratic ramified-seven trace has an independent second-jet comparison, but $m$ here may grow.

There is a positive-density supply of study primes $p$ with a conductor prime for which the actual $2$-ideal has exact order $p$ on the *whole* orbit. Indeed let $u_p=(\alpha^p-\bar\alpha^p)/(\alpha-\bar\alpha)\in\mathbf Z$. For odd $p\ne7$, reduction in $\mathcal O_K/p$ gives $u_p\equiv(-7/p)\bmod p$. Also $u_p$ is odd, by the recurrence $u_{n+2}=u_{n+1}-2u_n$ with $u_0=0,u_1=1$, and $7\nmid u_p$ for $p\ne7$ by reduction to $p\alpha^{p-1}$ at the ramified prime over $7$. Every prime divisor $\ell$ of $u_p$ therefore gives exact order $p$ to $\alpha/\bar\alpha$ modulo $\ell$, in the split or inert norm-one torus, and $\ell\equiv(-7/\ell)\bmod p$. If $|u_p|\equiv-1\bmod p$, some divisor of odd valuation must be inert. This sign condition has relative density $1/2$ within any fixed reduced progression modulo $7$: write $\alpha=\sqrt2e^{i\theta}$, so the sign of $u_p$ is the sign of $\sin(p\theta)$, and $\theta/\pi$ is irrational since $\alpha/\bar\alpha$ is not a root of unity. Vinogradov's equidistribution theorem for irrational rotations along primes, also in a fixed reduced progression, gives the sign density. This argument does not impose $p^2\nmid\ell+1$.

For such a divisor one has $\ell\le |u_p|\le 2^{1+p/2}/\sqrt7$. The sufficient supersingular-coverage bound at level $2^{p-1}$ cannot hold in this Lucas-divisor range for large $p$. Consequently neither the full-cycle primitivity theorem nor the Lucas selection removes the prime-to-$p$ trace in (4) or supplies a nonzero second class for infinitely many $p$.

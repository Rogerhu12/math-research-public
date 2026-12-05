# An auxiliary finite-field first-digit test and its exact density for each packet prime

Fix one original $E=E_d$, $d=137,219$, and a sufficiently large $R57$ packet pair $(p,q)$. Put $K=\mathbf Q(i)$ and write $L=L_q$ for the degree-$p$ ring-class extension of $K$, with $C=\langle s\rangle$ and reflection $c$. Write $y=y'_{d,q}$ for the real, rephased fixed quartic point of the conjugation comparison. Its index in the completed rational norm-kernel lattice is $d_{p,q}$, the same at all coefficient places over $p$. In particular $d_{p,q}=0$ is equivalent to $\Sha(E/\mathbf Q)[p]=0$. The following test uses only reductions of this actual point, its $p$ conjugates and integral elliptic-curve addition.

Let $r\nmid 2dpq$ be a rational prime with $r\equiv3\bmod4$ and $p\mid r+1$. Choose one place of $L$ over $r$ and define
$$
 W_{q,r}=\left[\frac{r+1}{p}\right]\sum_{j=0}^{p-1}[j]\,
                  \operatorname{red}_r(s^j y)\quad\in E[p](\mathbf F_{r^2}).       \tag{1}
$$
The two splitting types of the **study** prime $p$ use this same formula. The checker $r$ can be a different member of the same-$p$ packet, or any prime satisfying the displayed elementary congruences. No analytic input at $r$ is required.

* If $d_{p,q}>0$, (1) is zero for every such $r$.
* If $d_{p,q}=0$, then among rational primes $r\equiv3\bmod4$ with $p\parallel r+1$, (1) is nonzero for a relative natural density $1-1/p$. This base checker set has absolute prime density $1/(2p)$ before the nonzero test.

Consequently even a single nonzero reading proves $\Sha(E/\mathbf Q)[p^\infty]=0$. The density is for unbounded checker primes at fixed $(p,q)$. It gives neither a uniform bound on the first nonzero $r$ nor a positive density of successful $p$.

## The single rational cohomology class behind all the reductions

One may use actual integral representatives with $cy=y$ and $N_Cy=0$. Indeed applying $1+c$ to a representative changes the invariant free class by $2$, and the norm is torsion in the fixed $E(K)$. Clearing this latter group costs a fixed factor prime to sufficiently large $p$. Equivalently carry out the argument directly on the $p$-completion. The torsion of $E(L)$ has order prime to $p$: otherwise the action of the $p$-group $C$ on nonzero $E(L)[p]$ would have a nonzero invariant in $E(K)[p]$. The latter vanishes for these large $p$. Thus these choices only multiply (1) by units or add torsion killed by its $p$-projection.

Let $\Delta=\sum_{j=0}^{p-1}j s^j$ and $I=(s-1)$. The identity $\Delta(s-1)=p-N_C$ gives
$$
       \Delta=p/(s-1)\ \text{ on the norm-zero rational point module}.              \tag{2}
$$
There $p$ has valuation $e=p-1$ and $s-1$ valuation one at every prime over $p$ of $D=K(\zeta_p)$. The torsion-free norm-zero lattice is saturated in the full free point lattice, since it is the kernel of the map to the free norm image. It follows that $\Delta y$ has nonzero image in $E(L)/pE(L)$ precisely when $d_{p,q}=0$. Its image is invariant under $C$, because $(s-1)\Delta y=py$. The $p$-Kummer map and inflation–restriction, with $E[p](L)=0$, yield a unique class $k\in H^1(K,E[p])$ whose restriction is this Kummer class. On point classes modulo $p$, $c\Delta y=-\Delta y$: replacing $j$ by $p-j$ adds $p(N_C-1)y$. Since $c[i]c^{-1}=[-i]$, the class $[i]k$ is invariant under $\operatorname{Gal}(K/\mathbf Q)$. Quadratic descent at odd $p$ gives a unique
$$
                b\in H^1(\mathbf Q,E[p]),\qquad b|_{G_K}=[i]k.                      \tag{3}
$$
In particular $b\ne0$ if and only if $d_{p,q}=0$. No identification of $b$ with a separately normalized Kolyvagin class, and no finite local condition at $q$, is needed for (1).

## Reduction and Frobenius

Each inert checker $r$ splits completely over its Gaussian place in $L/K$: rational Frobenius in the dihedral $\operatorname{Gal}(L/\mathbf Q)$ is a reflection, whose square is the identity. Each residue field in (1) is consequently $\mathbf F_{r^2}$. The elliptic Frobenius has trace zero by Gaussian CM, so $\operatorname{Fr}_r^2=[-r]$ as an endomorphism of the reduction. In particular $E(\mathbf F_{r^2})=E[r+1]$ and the factor $(r+1)/p$ maps onto $E[p]$, including when $p^2\mid r+1$.

Use arithmetic Frobenius and the Kummer convention $g\mapsto gU-U$ for $[p]U=Z$. For $Z=\operatorname{red}_r(\Delta y)$ this gives $\operatorname{Fr}_r^2 U-U=-[(r+1)/p]Z$. The prime-to-$r$ multiplication-by-$p$ torsor on a good elliptic curve extends over the unramified integral base, so this is also the unramified Galois cohomology evaluation. The cocycle $b$ is unramified at these good places, by restriction to the unramified extension $L$ and this same calculation. For a Frobenius lift $g$ at $r$, $g^2|_L=1$ and its action on $E[p]$ is the identity. Thus evaluation of (3) at $g^2$ is independent of the cocycle representative and, using the chosen reduction embedding, satisfies
$$
                             b(g^2)=-[i]W_{q,r}.                         \tag{4}
$$
Changing the place preserves vanishing. For instance, translating by $s$ changes $\Delta y$ by $py$, killed in (1); conjugation reverses the Gaussian factor and the orientation. The right side of (4) lies in the $+1$ eigenspace of $g$ on $E[p]$, so $W_{q,r}$ lies in its $-1$ eigenspace.

## Exact density, retaining the full translation group

Write $F_1=L\,\mathbf Q(E[p])$ and $F_0=F_1\,\mathbf Q(\mu_{p^2})$. These are Galois over $\mathbf Q$. If $b\ne0$, its restriction to $L$ is already nonzero by (2). The degree $[F_1:L]$ is prime to $p$, because $L$ contains $K$ and the Gaussian CM action over $K$ belongs to $(\mathbf Z[i]/p)^\times$. Hence $b|_{G_{F_1}}$ is nonzero by restriction and corestriction. Since $E[p]$ is trivial on $G_{F_1}$, the image of this restriction is an additive subspace. It is stable under $G_\mathbf Q$ by normality and the cocycle formula. The large-good residual $E[p]$ is irreducible over $\mathbf Q$ in both splitting types by R53 and its inert supplement. The image is therefore all of $E[p]$. The extension $F_0/F_1$ has degree at most $p$ since $\mu_p\subset F_1$ by the Weil pairing. A surjective additive image of order $p^2$ cannot factor through this extension. Normality and irreducibility again show that $b(G_{F_0})=E[p]$.

For any cocycle representative of $b$, the finite affine representation $g\mapsto(b(g),g|_{F_0})$ consequently has all $p^2$ possible translations above each element of $\operatorname{Gal}(F_0/\mathbf Q)$. For a checker's base Frobenius $\sigma$, the linear action $\rho(\sigma)$ on $E[p]$ has eigenvalues $+1,-1$, each simple, by $a_r=0$ and $r\equiv-1\bmod p$. As the lift varies, its square's translation ranges through $(1+\rho(\sigma))E[p]$, each value exactly $p$ times. Precisely $p$ of the $p^2$ lifts give zero in (4). This is a conjugacy-invariant condition since $\rho(\sigma)^2=1$. The congruences specifying inert $r$ and $p\parallel r+1$ are recorded in $F_0$. Chebotarev gives the asserted relative natural density in precisely this base set. The absolute density of inert $r$ with $p\parallel r+1$ is $1/(2p)$ by the Chinese remainder theorem for $4$ and $p^2$. If $b=0$, (4) vanishes identically.

For the first original target it suffices to find infinitely many distinct $p$ with any nonzero (1) on either original curve. The present theorem evaluates the supply of $r$ conditional on the same mother's $p$-index. Even when the analytic packet supplies polynomially many small $r$ for one $p$, no uniform estimate here restricts the Chebotarev density to that finite collection.
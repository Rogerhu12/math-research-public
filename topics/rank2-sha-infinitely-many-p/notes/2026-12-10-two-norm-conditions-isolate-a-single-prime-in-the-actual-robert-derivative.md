# Two norm conditions isolate a single prime in the actual Robert derivative

Keep the notations, split nonanomalous prime $p$, $s=91$, and oriented split auxiliary ideals of [the finite-to-singular calculation](2026-12-10-the-finite-to-singular-comparison-for-a-divided-robert-unit-at-a-split-tame-prime.md). At depth $n$ put $M=p^n$. Thus $F_\lambda/K$ is the degree-$M$ subfield of $K(\lambda)$, totally ramified at $\lambda$ and unramified at all the other finite places. The base system is $\mathbf a=t\mathbf k$ on $D_\infty/K$, $\operatorname{aug}\mathbf k=c[v_0]$, where $v_0=\pi/\bar\pi$, $c=-(s^2-1)L/6$ and $d=v_p(c)=v_p(L)$. Here $L=\log_\gamma\operatorname{rec}^{D_\infty}_{\mathfrak p}(\pi)=\log_\gamma\operatorname{rec}^{D_\infty}_{\mathfrak p}(\bar\pi)$. The auxiliary system is $\mathbf a_\lambda=t\mathbf k_\lambda$, and $\kappa_\lambda$ is the descent of the actual derivative $D_\lambda k_{\lambda,0}$ to $K^\times/(K^\times)^M$.

Impose the following simultaneous Frobenius conditions. The action on the two ordinary components of $E[p^{n+1}]$ is $(u,u^{-1})$, for a fixed Teichmüller unit $u\ne1\bmod p$. In $k_\lambda^\times/(k_\lambda^\times)^M$, the class of $\pi$ is zero and that of $\bar\pi$ is primitive. Existence follows from the joint Kummer argument in the finite-to-singular calculation, using $K(E[p^{n+1}])$ as base for the same two radicals. Write $\lambda_0=\psi(\lambda)$ for the CM generator. Its two $p$-adic unit components are in the prescribed Teichmüller residue classes modulo $p^{n+1}$. In particular $\lambda$ splits in $D_n$, and $\operatorname{rec}^{D_n}_{\mathfrak p}(\lambda_0)=1$ since the pro-$p$ local character is trivial on Teichmüller units and kills $1+p^{n+1}\mathbf Z_p$ at that depth. The class of $v_0$ is primitive in the local tame quotient. Choose the generator of $\operatorname{Gal}(F_\lambda/K)$ so its tame character is $(v_0\bmod\lambda)^{(N\lambda-1)/M}$. This sets the discrete logarithm in the finite-to-singular formula equal to $1$ at every chosen prime.

For $n>d$ there is an equality in the original field
$$
         \kappa_\lambda=-c[\lambda_0]\quad\bmod p^{\,n-d}
                       \quad\text{in } K^\times/(K^\times)^{p^{n-d}}.       \tag{1}
$$
In particular the two old $p$-units can be removed before taking an elliptic cup.

Indeed, at depth $n$ write the earlier divisor calculation as
$$
       \kappa_\lambda=-c[\lambda_0]+b[\pi]+b'[\bar\pi].
$$
By construction $\kappa_\lambda$ is represented by the negative norm of an element of $F_\lambda^\times\otimes\mathbf Z_p$. Its local Artin symbol in $F_\lambda/K$ at $\lambda$ is zero. The local Artin symbol of $\lambda_0$ there is also zero: at all other finite places this principal element is a unit in an unramified extension, so the assertion follows from global reciprocity. The symbol of $\pi$ vanishes by its fixed residue, whereas that of $\bar\pi$ generates the order-$M$ tame quotient. This gives $b'=0\bmod M$.

The same class modulo $M$ is a norm from $D_n$. In fact, in $F_\lambda D_n$,
$$
 N_{F_\lambda D_n/D_n} k_{\lambda,n}
          =(1-\mathrm{Fr}_\lambda^{-1})k_n=0
$$
by the divided distribution and splitting in $D_n$. Choose $z_n$ with $k_{\lambda,n}=(\sigma-1)z_n$ by Hilbert 90. Taking its norm to $F_\lambda$ gives a valid choice for solving $(\sigma-1)z=k_{\lambda,0}$. The two norm maps commute and changes of the Hilbert 90 solution downstairs contribute an $M$th power. Consequently $\kappa_\lambda=-N_{D_n/K}N_{F_\lambda D_n/D_n}z_n$ modulo $M$. At $\mathfrak p$ its $D_n$-symbol vanishes. Applying this symbol to the displayed expression for $\kappa_\lambda$ gives $bL=0\bmod M$, since the $\lambda_0$ symbol is zero. Thus $b=0\bmod p^{n-d}$, proving (1). Neither norm argument requires a class number hypothesis on an auxiliary field.

## Two Robert units on the same marked extension

Put $T=T_{\mathfrak p}E$, $W=T^{-1}$, $\bar T=W(1)$ and $S=\{\infty,w:w\mid30p\}$. We use the actual twisted bottom class $e_0=b_0\eta_K$ of [the two full Robert systems](2026-12-10-the-oppositely-twisted-product-of-the-two-specified-robert-systems-and-its-compact-dual.md), retaining any global index $b_0$. There is a second actual auxiliary elliptic class $e_\lambda$ with
$$
 \operatorname{Cor}_{F_\lambda/K}e_\lambda
       =U_\lambda e_0,\qquad
 U_\lambda=1-\psi_p(\mathrm{Fr}_\lambda)^{-1}(N\lambda)^{-1}
                    \in\mathbf Z_p^\times .                           \tag{2}
$$
Here $\psi_p$ is the character on $T$ and Artin symbols are arithmetic. To construct it, use the same marked primitive point $Q$ of conductor $90p^h$ and the same norm from the full old orbit as for $e_0$. At upper conductor $90\lambda p^h$ use the primitive point above it under $[\lambda_0]$, keeping its $\lambda$-part nonzero. Equivalently norm the Robert unit from the corresponding full ray to $F_\lambda K(E[p^h])$, using the old component transported by $[\lambda_0]^{-1}$ on $E[90]$. Tensor its Kummer class with the chosen basis $w_h$ of $W(-1)/p^h$, and corestrict to $F_\lambda$. The values at successive $h$ agree on reduction exactly as for $e_0$. The extension $F_\lambda$ is disjoint from $K(E[p^h])$ because the latter is unramified at $\lambda$. In the norm down to the original conductor the primitive lifts contribute $1-\mathrm{Fr}_\lambda^{-1}$. Explicitly the product over all lifts is the original value by distribution, and the omitted lift with zero $\lambda$-part is the inverse Frobenius translate; the possible global unit is absorbed by invariance of the Robert function. The $\lambda$-mark and the old marks occur with their true multiplicities, since adjoining $\lambda$ to the full old modulus adds a ray kernel of order $N\lambda-1$. In the twisted corestriction the inverse action on the unit moves to the direct action on $w_h$. Its scalar is $\psi_p(\mathrm{Fr}_\lambda)^{-1}(N\lambda)^{-1}$. This proves (2). Its residue is $1-u^{-1}\ne0$.

Write $W_a=W/p^a$ and similarly for the other coefficients. For $a\le n$ the projection formula now gives the actual equality
$$
 \operatorname{Cor}_{F_\lambda/K}
       \big(D_\lambda k_{\lambda,0}\cup(e_\lambda\bmod p^a)\big)
                = U_\lambda\,(\kappa_\lambda\cup e_0)\bmod p^a .        \tag{3}
$$
Both inputs on the left come from Robert units at the same tame extension. The first includes the integral anticyclotomic division before the tame derivative, and the second carries the full old conductor and its elliptic character. The three local complexes of $T_a,W_a,\bar T_a$ at the removed tame prime, including their unramified variants, are acyclic by the chosen $u,u^{-1}$ and $N\lambda\equiv1\bmod M$. The descended value therefore lies in the original $H^2(G_{K,S},\bar T_a)$.

## Precision in strict Selmer separation

Here is a consequence that specifies exactly which possible losses are present in applying (3). Let $X_a=\ker(H^1(G_{K,S},T_a)\to\bigoplus_{w\in S}H^1(K_w,T_a))$. Its members have unique compact lifts under the nonanomalous and old-inertia hypotheses. When $e_0\ne0$, write $e_0=p^h e'$ with $e'$ indivisible in $H^1(G_{K,S},W)$. The latter group is finitely generated and has no $p$-torsion since $H^0(K,W/p)=0$, so this defines a finite $h$. For any $a$ one may arrange the primes at a common depth $n\ge a+d$ so that the linear span of the pairings in (3), as $\lambda$ varies through those primes, contains
$$
                 p^{h+d}\operatorname{Hom}(X_a,\mathbf Z/p^a).       \tag{4}
$$
A unit $U_\lambda$ can be removed from each separate row. If $e_0=0$, (3) vanishes at every conductor.

We give the simultaneous choice. Over $N=G_{K(E[p^\infty])}$, the restrictions of $e'\bmod p$ and of a basis $x_1,\ldots,x_r$ of $X_1$ are independent on their two distinct tame characters $\alpha^{-1},\alpha$, with $\alpha=\psi_p\bmod p$. Independence in each block follows by inflation-restriction and the central element acting nontrivially on its coefficients. As in [the compact separation theorem](2026-12-10-auxiliary-norm-one-prime-units-separate-the-full-ordinary-selmer-group.md), choose cochains $b_i$ with $db_i=-(e'\bmod p)\cup x_i$. The needed $H^2(G_{K,S},\mathbf F_p)=0$ follows from the ray rank two and the global Euler characteristic. The resulting upper triangular representations have simultaneous central coordinate increments equal to the standard vectors on suitable commutators $z_i$ of $N$: lift an isolated first adjacent entry and an isolated second adjacent row, and commute their lifts. Each $z_i$ fixes the two radicals $\pi^{1/M},\bar\pi^{1/M}$, since Kummer on $N$ is abelian, and fixes every abelian ray field over $K$.

Start with a lift $g$ satisfying the CM and two Kummer conditions above. Prescribe $g,gz_i$ in the finite quotient recording those data, the residual triangular representations, and the $p^{n+1}$-ray. Chebotarev gives distinct oriented degree-one primes $\lambda_*,\lambda_i$. Their generator ratios $v_i=\psi(\lambda_i)/\psi(\lambda_*)$ are $1\bmod p^{n+1}$ at both places over $p$ and are units at the old places. For these ratios only the two oriented valuations $+1,-1$ occur; there are no conjugate-prime terms. Precisely, cup the prime unit with $e'$, use its local Kummer primitive at the old and $p$ places and the local primitive of $e'$ at the two auxiliary places. Subtract the coboundary obtained using $b_i$. The compact evaluation is the difference of the two central Frobenius values
$$
 b_i(F)-\psi_p(F)(e'\bmod p)(F)x_i(F)/(\psi_p(F)-1)
$$
at the chosen primes, taken modulo $p$. The denominator is nonzero and the expression changes by the prescribed central increment. This is the two-valuation instance of the explicit relative cup calculation in the compact separation theorem. It gives the identity matrix modulo $p$. At depth $a$ the evaluations with $e'$ annihilate no nonzero member of $X_a[p]$, by coefficient compatibility and $X_a[p]=X_1$ under the natural injection $T_1\hookrightarrow T_a$. The injection and the equality follow from the vanishing of $H^0$ globally and at every old and $p$-place. They therefore annihilate no nonzero member of the finite group $X_a$, which means their span is its entire dual.

By (1) the differences of the normalized rows (3) at $\lambda_i,\lambda_*$ at depth $a$ are exactly the pairings with $-c[v_i]\cup e_0$. This proves (4). All divisions used to identify (4) have taken place in the original coefficient lattice, the scalar (2), or the multiplicative group of the source. In particular no division by $p$ in an elliptic cohomology group has been used. The number of chosen auxiliary primes in this construction depends on the dimension of $X_1$. These evaluations therefore give an integral separation statement but no upper bound on that dimension or on the usual Tate–Shafarevich corank at varying study primes.

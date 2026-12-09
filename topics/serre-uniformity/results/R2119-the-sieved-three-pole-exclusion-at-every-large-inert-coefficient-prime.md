# Every inert coefficient prime at least 251

This strengthens [the sieved three-pole theorem](R2119-a-sieved-three-pole-family-excluding-every-rotation-field-after-prescribed-local-comparisons.md). All notation and the complete three-pole, local-comparison, and global-pairing construction are as in that theorem; only the preliminary choice of coefficient prime and local congruences is replaced below. In particular, for each such $p$ and each subsequently prescribed finite comparison set, there are infinitely many distinct original rational invariants with full mod-$p'$ image at every $p'>37$, although all prescribed local projective mod-$p$ tests agree with the same CM curve. No conclusion about arbitrary rational invariants is added.

For the comparison curve $A:y^2=x^3-30x+56$, the three-pole theorem and its optional conclusion on rational isogenies hold for **every** $p\ge251$ inert in $\mathbf Q(\sqrt{-2})$, with $p$ fixed before the finite comparison set and its precisions. These are exactly the primes $5,7\bmod8$.

Put $M=6272$. In the notation of the parent theorem's equation (1) we first solve

$$
                   T(x)^2(1+z)^2=Mz

$$
over $\mathbf F_p$, with $x$ finite, $T(x)$ finite and nonzero, $T'(x)\ne0$, and $z\notin\{0,1,-1\}$. The discriminant as a quadratic in $z$ is $M(M-4T^2)$. In characteristic $p>37$, the rational function $T$ has degree six. For $u=h^2$,

$$
 T^2=11664\,\frac{u+2}{u(4u+9)^2},\qquad
 \frac{d\log T^2}{du}=-\frac{2(2u+3)^2}{u(u+2)(4u+9)}.

$$
The finite critical value at $u=-3/2$ is $-432$. The extra branch points of $x\mapsto h\mapsto u$ have $u=0,-2,\infty$; their images are zero or infinity. Thus $M/4=1568$ differs from all branch values, since $1568+432=2000$. The function $M(M-4T^2)$ has twelve simple geometric zeros, and all poles have even order. Its square-root cover of $\mathbf P^1_x$ is geometrically connected and its smooth projective normalization has genus five by Riemann–Hurwitz. Hasse–Weil supplies at least $p+1-10\sqrt p$ points. Above the zeros and poles of $T$, the ramification points of the degree-six map $T$, infinity, and the twelve zeros of $M-4T^2$, there are at most $2(12+10+1+12)=70$ points. For $p\ge251$ a point remains. The quadratic in $z$ gives the desired simple solution and $[z]=[M]=[2]$ in residue squareclasses.

Choose $c_2=1$ for $p\equiv5\bmod8$ and $c_2=3$ for $p\equiv7\bmod8$, so $p c_2\equiv1\bmod4$. Set $C_0=2^{c_2}\prod_{v\in S_1,\ v\ {\rm odd}}v^{2e_v}$, with the original choices of the odd $e_v$. As $z/C_0$ is a residue square, Dirichlet gives an auxiliary $v_*>7$ outside all comparison places, $v_*\equiv1\bmod8$ and $v_*^2\equiv z/C_0\bmod p$. Use $C=C_0v_*^2$. With $q\equiv-1\bmod p$, $Z=C^p q^{2p-2}$ reduces to $z$; $T'(x)\ne0$ allows the own-prime solution in $x$ to be lifted for this exact $Z$, and later approximation of $r$ by $-1$ and $\ell$ by 1 retains any prescribed accuracy.

At $v_*$, lift a simple root $x_*$ of $x^2+2$ to $\mathbf Z_{v_*}$. It is a simple zero of $T$. Set $x=x_*+v_*^p a$ with $a$ a local unit. The small root $Z_{v_*}/(1+Z_{v_*})^2=T^2/M$ satisfies $v_*(Z_{v_*})=2p=pv_*(C)$. The residue of $Z_{v_*}/(-C^p q^{2p-2})$ scales by $\bar a^2$. Squaring is bijective on the quotient of residue units by $p$-th powers. Choosing $a$ accordingly makes that unit a local $p$-th power, so the later unit progression for $r$ exists. The other odd comparison places retain their original fourth-power tuning. At two, choose $v_2(x)=(pc_2+7)/4$. Then $v_2(T)=2v_2(x)$ and $v_2(Z_2)=pc_2$. The local unit $Z_2/(-C^p q^{2p-2})$ still has squareclass $-1$, giving $r\equiv7\bmod8$.

These choices preserve the global squareclass of $C$, the orders of all three true poles, and the order in which the sieve and progression conditions are imposed. At either inert congruence class the comparison curve $A$ has good supersingular reduction and full nonsplit Cartan inertia, so that the maximal abelian intersection in (2a) remains $K\mathbf Q(\mu_p)$. The Frobenius choices at $q,r,\ell$, the two-point pairing and the exclusion of the other primes and rotation fields apply as in §§2–6.
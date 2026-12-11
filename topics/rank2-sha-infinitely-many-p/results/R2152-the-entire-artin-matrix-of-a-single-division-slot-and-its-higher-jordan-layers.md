# R2152 — The entire Artin matrix of a single division slot and its higher Jordan layers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md)。以下保留全部证明正文。

# The entire Artin matrix of a single division slot and its higher Jordan layers

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, any split $p>37$ and one prime $\pi$ above it. Write $T,T'$ for the CM summands of $T_pE$ over $K$, with characters $\psi,\psi'$ and identification $T\otimes T'=\mathbf Z_p(1)$ by the Weil pairing, **in this order**. Write $T_m,T'_m$ for reduction modulo $N=p^m$. Put
$$
 F_m=K(E[\pi^m]),\quad F_\infty=\bigcup_m F_m,\qquad
 \operatorname{Gal}(F_\infty/K)=\Delta\times\Gamma
             \xrightarrow[\psi]{\sim}\mu_{p-1}\times(1+p\mathbf Z_p).
$$
Write $\omega=\psi|_\Delta$, take $\psi(\gamma)=\lambda=1+p$ in the pro-$p$ factor and use
$$
 Z=\gamma-\lambda,\qquad A_m=e_\omega(\operatorname{Cl}(F_m)\otimes\mathbf Z_p),
 \qquad X=\varprojlim_m A_m
$$
with norms. Let $S$ consist of places over $2,3,5,p$ and infinity. Two different groups enter
$$
 D_m=\ker\Big(H^1(G_{K,S},T_m)\longrightarrow\bigoplus_{v\in S} H^1(K_v,T_m)\Big),
 \qquad W_m=H^1(G_{K,S},T'_m).
$$
Use Tate-modified cohomology at infinity. The **second group is unrestricted at $p$**. It is essential to allow its full local image. Fix a basis $t$ of $T$, and put $g_m=(p-1)p^{m-1}$. Lengths are over $\mathbf Z_p$.

## Exact image at all wild levels

A class $y\in D_m$ gives a character $Y$ of $A_m/ZA_m$ in $\mathbf Z/N$ by restriction and division by $t$. For $x\in W_m$ pair its restriction with $t\bmod N$ to get a Kummer class $a(x)$ in $F_m^\times/F_m^{\times N}$. Its ideal is an $N$-th power. Let $\kappa_m(x)$ be its class in $\operatorname{Pic}(\mathcal O_{F_m})[N]$ under the Kummer map to the Picard group. This takes the class of the $N$-th root ideal up to the common ideal/line-bundle sign. Use the line-bundle convention. Then
$$
 \begin{split}
 D_m&=\operatorname{Hom}(A_m/ZA_m,\mathbf Z/N),\\
 0\ \longrightarrow\
 (e_\omega(\mathcal O_{F_m}^{\times}/\mathcal O_{F_m}^{\times N}))[Z]
 &\longrightarrow W_m\xrightarrow{\kappa_m} A_m[Z]\longrightarrow0,
 \qquad \ell\ker\kappa_m=m.                                      \tag{1}
 \end{split}
$$
In particular, there is no unknown global-unit correction to surjectivity.

Indeed [the original scalar calculation](../notes/2026-12-10-the-scalar-quotient-of-the-bare-cm-division-class-groups-at-every-level-and-its-original-strict-division-field.md) gives the first assertion. On both the kernel and the cokernel of $Z$ on $A_m$ the scalar $\lambda^{p^{m-1}}-1$ vanishes and has valuation $m$. They therefore have exponent dividing $N$, and they have the same order. Every decomposition group at a finite member of $S$ acts nontrivially modulo $p$ by each character. At $p$ use inertia in the connected slot and nonanomalous Frobenius in the other slot, as in [R1598](R1598-the-odd-smith-positions-of-the-original-division-class-groups.md). At the old places use local torsion vanishing in the scalar calculation. Thus $e_\omega$ kills the permutation module of finite primes over $S$, also modulo $N$. The equivariance of $a(x)$ is exactly $\sigma a(x)=\psi(\sigma)a(x)$ in additive notation for Kummer classes. This kills its valuations modulo $N$ over $S$, and unramifiedness kills all other valuations. In this component inverting $S$ also leaves the class group unchanged.

The field $F_m$ does not contain $\mu_p$, since inertia at the other prime over $p$ acts trivially on $T$ and surjects on the cyclotomic residual character. Consequently $T'_m$ has no $G_{F_m}$-invariants. Inflation-restriction identifies $W_m$ with the $\psi\bmod N$ eigenspace in $H^1(G_{F_m,S},\mu_N)$ using $t$. These are exactly the virtual units with the indicated equivariance, by Kummer theory outside $S$. The kernel in (1) is as stated. On the integral $e_\omega$ unit lattice the operator $\gamma$ has characteristic polynomial $B^{p^{m-1}}-1$ in the variable $B$. Indeed the complex places form one free orbit over $K$ before taking the projector. Dirichlet's theorem removes just the trivial summand of the regular representation, and there is no $p$-torsion in the units. Hence $Z$ is injective there with cokernel of length $m$. Modulo $N$ its kernel still has length $m$ by the elementary divisors. This uses no integral normal basis for units.

Finally the global Euler characteristic gives $\ell W_m=m+\ell H^2(G_{K,S},T'_m)$. Global duality identifies the last group with the dual of $D_m$ since $H^0(K_v,T_m)=0$ for finite $v\in S$. We use [Milne, Arithmetic Duality Theorems, I §§4–5 and II §§2–3](https://math.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf). Thus the image length is exactly $\ell A_m[Z]$. This proves (1) without commuting eigenspaces with a nonexact quotient functor.

## The arithmetic value of each matrix entry

Take
$$
 P_m(y,x)=Y(\kappa_m(x)),\qquad L_\psi=\log_p\langle\psi\rangle/p\in H^1(G_{K,S},\mathbf Z_p).
$$
The dependence on $t$ cancels. Denote the unique compactly supported lift of $y$ by $y_c$, with uniqueness from the same local invariant vanishing. Write $\partial'_m$ for the Bockstein from $0\to T'_m\to T'_{2m}\to T'_m\to0$, the first arrow being multiplication by $N$ on lifts. With trace and Artin map normalized so that a character evaluated at a closed point is its trace against the first Chern class of that point, we have in $\mathbf Z/N$
$$
 P_m(y,x)=
 (p-1)\operatorname{tr}_{K,c}(y_c\cup L_\psi\cup x)
 +g_m\operatorname{tr}_{K,c}(y_c\cup\partial'_m x).                \tag{2}
$$
Read the invariant in units of $1/N$. The lifting obstruction term in this normalization only involves the top digit. It vanishes on every integral lift of $x$.

Work on $\operatorname{Spec}\mathcal O_{F_m}[1/S]$. The Bockstein $\partial_{\mu,m}$ through $\mu_{N^2}$ on $a(x)$ is the Kummer boundary of $\kappa_m(x)$ in degree two. Indeed map the short exact sequence for $\mu_{N^2}\to\mu_N$ to the Kummer sequence of $\mathbf G_m$, by inclusion on the middle and right terms and the identity on $\mu_N$. The trace of $Y_c\cup\partial_{\mu,m}a(x)$ is the stated Artin evaluation. The Chern class of a divisor is the sum of the point Gysin classes with multiplicities, and the projection formula reduces this statement to the trace of the restricted character on a finite residue field. Take $Y_c=\operatorname{res}(y_c)/t$. The comparison of Galois and étale cohomology here is for $p$ inverted, with local complexes at the removed places for compact support.

Over $F_m$ transport the coefficient of the Bockstein back by $t$. On lifting a cocycle for $x$ to $T'_{2m}$ and pairing with $t\bmod N^2$, the first term of its coboundary acquires the factor $\psi(\sigma)$ on the first Galois argument $\sigma$. Subtract the ordinary lifted coboundary and divide by $N$. This gives
$$
 t^{-1}\partial_{\mu,m}a(x)=
 \operatorname{res}(\partial'_m x)+\ell_m\cup\operatorname{res}(x),
 \qquad
 \ell_m(\sigma)=\frac{\psi(\sigma)-1}{p^m}
     \equiv\frac{\log_p\psi(\sigma)}{p^m}\pmod{p^m}
     \quad(\sigma\in G_{F_m,S}).
$$
Here $t^{-1}$ denotes inverse contraction. Transfer on the abelian character $\psi$ raises it to $g_m$, whence $\operatorname{cor}_{F_m/K}\ell_m=(p-1)L_\psi\bmod N$. Projection and trace compatibility prove (2).

For integral strict classes $u,v$ in the $T$ slot put $x=cv$, with $c$ complex conjugation. The values $P_m(u_m,cv_m)$ are reductions of a single integral pairing. Its transpose replaces $L_\psi$ by $L_{\psi'}$. In fact conjugation transports the trace, reversal of three degree-one factors contributes a minus sign, and the alternating Weil pairing contributes the other minus sign. Compact support can be placed on either strict factor by the cup product with supports. The sum and difference thus measure the cyclotomic and anticyclotomic logarithmic variations.

## Exact loss in Artin evaluation, and all the higher layers

Let $b_j(m)=\ell(A_m/Z^j A_m)$ for $j\ge1$, and set $b_0(m)=0$. Write $i_m$ for the length of the image of $W_m\to D_m^\vee$ by $P_m$. Then at every level
$$
 \begin{split}
 i_m&=2b_1(m)-b_2(m),\\
 \ell(A_m[Z]\cap Z^j A_m)&=b_{j+1}(m)-b_j(m).                    \tag{3}
 \end{split}
$$
The latter is the kernel length of $Z$ acting on $Z^j A_m$, equal to its cokernel length. The former now follows by (1), since the character tests exactly the projection to $A_m/ZA_m$. For $m=1$ the loss is precisely the number of elementary divisors of $A_1$ with exponent at least two.

There are fixed finite groups $B_j$ for each $p,j$, and integers $e_1,\ldots,e_n\ge1$ for each $p$, such that for all $m\ge1$
$$
 \begin{split}
 b_j(m)&=m\sum_{a=1}^n\min(j,e_a)
           +\ell B_j[\gamma^{p^{m-1}}-1],\\
 n&=1+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
                                                                    \tag{4}
 \end{split}
$$
Write $h$ for the rank over $\mathbf Q_p$ of the logarithmic form
$$
 (y,x)\longmapsto\operatorname{tr}_{K,c}(y_c\cup L_\psi\cup x),
 \qquad y\in H^1_{\rm str}(K,T),\quad x\in H^1(G_{K,S},T').
$$
Then
$$
 \boxed{\quad h=\#\{a:e_a=1\},\qquad
 1+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]
       =h+\lim_{m\to\infty}\frac{\ell(A_m[Z]\cap ZA_m)}{m}.\quad}       \tag{5}
$$
More precisely, $i_m=mh+2\ell B_1-\ell B_2$ for all sufficiently large $m$.

To verify (4), put $f_m=\gamma^{p^{m-1}}-1$. One has
$$
                         X/f_m X=A_m.                             \tag{6}
$$
Indeed from $F_m$ to $F_k$, $k>m$, the cyclic extension is totally ramified at the unique prime above $\pi$, unramified elsewhere. At the old primes use finite inertia of order prime to $p$ for potentially good reduction. The Hilbert $p$-class field of $F_m$ is disjoint from $F_k$ over $F_m$, so the norm is surjective. Conversely the maximal quotient of the Hilbert $p$-class field group at $F_k$ on which $\operatorname{Gal}(F_k/F_m)$ acts trivially gives a field abelian over $F_m$, since the kernel is central and the quotient cyclic. Its inertia over $\pi$ maps isomorphically onto the latter quotient by total ramification and unramifiedness at the top. Removing that inertia leaves an unramified abelian field over $F_m$ of degree equal to the order of the coinvariants. This proves finite control compatibly with $\Delta$. Inverse limits by compactness give (6).

Compact Nakayama shows $X$ is finitely generated over $\Lambda=\mathbf Z_p[[\Gamma]]$ since $A_1$ is finite. It is torsion by localization at $\gamma-1$ and Nakayama there. Take the elementary exponents $e_a$ at the height-one prime $(Z)$ of $\Lambda$. The finite type $\mathbf Z_p$-module $M_j=X/Z^j X$ has rank $\rho_j=\sum_a\min(j,e_a)$ by localization, as $\Lambda/Z^j$ is free of rank $j$ over $\mathbf Z_p$ and becomes local after inverting $p$. Let $B_j$ be its $\mathbf Z_p$-torsion. On $M_j/B_j$ the endomorphism $f_m$ is injective with determinant $(\lambda^{p^{m-1}}-1)^{\rho_j}$ because $Z$ acts nilpotently. Its cokernel length is $m\rho_j$. On $B_j$ the kernel and cokernel have equal length, ultimately $\ell B_j$ by continuity. This proves the first identity. At $j=1$ the original scalar comparison proves the second.

Finally $D=\varprojlim D_m$ and $W=H^1(G_{K,S},T')$ map after reduction into $D_m,W_m$ with bounded cokernel lengths. For $D$ dualize $A_m/ZA_m=M_1/p^m M_1$ with the reduction maps on characters. Only the finite torsion of $M_1$ contributes to the defect. For $W$ the coefficient exact sequence gives error $H^2(G_{K,S},T')[p^m]$, bounded since the integral cohomology is finitely generated over $\mathbf Z_p$. Inverse limits identify $D$ with the strict integral group by global and local coefficient control. Restricting a finite pairing in either variable to a subgroup of bounded index changes the image length by a bounded amount by duality. On these integral images (2) reduces to the logarithmic pairing times a unit, hence $i_m=mh+O_p(1)$ by Smith form. Equations (3) and (4) prove (5) and the eventual constant.

In particular it suffices to bound both the rank of the rectangular pairing and the linear growth of $A_m[Z]\cap ZA_m$ by one each at infinitely many split primes. Their sum is odd by the original parity theorem, so this would force it to equal one. Surjectivity in (1) alone gives neither bound.

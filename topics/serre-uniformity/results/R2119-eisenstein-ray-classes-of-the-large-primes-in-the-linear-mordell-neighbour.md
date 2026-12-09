# The Eisenstein ray class of every large split divisor of the linear neighbour

Fix the four curves and their distinguished integral generators

$$
 M=M_d:\ y^2=x^3+(3d)^3,\quad x(G)=3dA,\quad
 (d,A)=(19,8),(43,80),(67,440),(163,53360).

$$
Let $B_r^2=\operatorname{den}x([r]G)$ and $B_r=Z^p>1$ for primes $r>3,p>37$ in the [original reconstruction](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md). The rational curve $F_r$ has its actual $p$-torsion isomorphic to that of the fixed CM reference $A_d$, with CM field $k=\mathbf Q(\sqrt{-d})$; $p$ is inert in $k$. Set $K_0=\mathbf Q(\zeta)$, $\mathcal O=\mathbf Z[\zeta]$, $\zeta^2+\zeta+1=0$, $\pi=1+2\zeta$, $\pi^2=-3$. Use

$$
 \delta\equiv r\bmod3,\quad \delta=\pm1,\quad n=|\delta r-1|/6,\quad
 t=\operatorname{ord}(G\bmod p),\quad X=1+(r/p)^2 .

$$
The specialization $t\to\infty$ as $p\to\infty$ follows since $p\mid B_t$; in fact $t\gg_d\sqrt{\log p}$ by the fixed-curve height bound.

There is an effective constant $C_d$. Put $W=\exp(C_d X)$. For every sufficiently large $p$ and **each** prime $\ell>W$ dividing $n$, the following hold. No comparison between $\log p$ and $W$ is required.

* One has $[\ell]G=[(\ell/3)]G$ modulo $p$.
* Suppose $\ell\equiv1\bmod3$. For either generator $\lambda$ of a prime above $\ell$, let $\mu\in\mu_6$ be the unique unit congruent to $\lambda$ modulo $2\pi$. In the geometric special fibre at $p$ one has the **pointwise** equality

$$
                       [\lambda]\bar G=[\mu]\bar G .                    \tag{1}

$$
Furthermore $(\lambda/\mu)-1$ belongs to $(t)$ if $3\nmid t$ or $p\equiv1\bmod3$, and to $(t/\pi)$ otherwise. Thus $\ell$ splits completely in the ray class field of $K_0$ of the indicated modulus, even combined by least common multiple with $(2\pi)$. In all cases $\ell\ge(t/\sqrt3-1)^2$; when the full modulus $(t)$ applies the bound is $\ell\ge(t-1)^2$.
* If $p\equiv1\bmod3$ and $p\mid n$, then

$$
                             r\gg_d p\sqrt{\log p}.                    \tag{2}

$$
In particular, in every fixed bounded-ratio range this coefficient cannot divide the linear neighbour. This includes the distinct-index configurations $r=6ap-1$ in the original branch, with any fixed positive integer $a$. There is no restriction to a fixed $a$ in (2).

The [ordinary signed integer comparison](R2119-the-coefficient-and-the-index-cannot-coincide-in-the-four-original-mordell-sequences.md) already gives the first congruence in its stated size range. The issue for (1) is to determine the **individual prime generator**, including its unit, on the actual Mordell point. The norm congruence by itself controls only the product of the two generators.

## Two norm comparisons with the same support

Take $c^2=(3d)^3$, $c'=9d\sqrt{-d}=\pi c$, with compatible signs in $L=kK_0$. On $M$ use

$$
 w(P)=\frac{y(P)-c}{y(P)+c},\qquad
 V(P)=\frac{y(P)-c'}{y(P)+c'} .

$$
The signed kernel points of $\pi$ are $(0,\pm c)$, the zero and pole of $w$, each of order three. The zeros and poles of $V$ are the two triples of nonkernel three-torsion points with ordinates $\pm c'$; they are simple. Each triple is a fibre of multiplication by $\pi$ over one of the two signed kernel points. Indeed multiplication by $\zeta$ fixes the ordinate, acts transitively on each triple, and acts trivially on the image in $\ker\pi$. The two fibres interchange under negation. Any endomorphism prime to 3 acts on these two triples with the same sign as its residue in $(\mathcal O/\pi)^\times$.

Write $T_2=(-3d,0)$. In this proof take $S=G$ or $G+T_2$. For $b\in\{1,2\}$ and $a=\ell,\lambda,\bar\lambda$ as appropriate, the two relative norms to $k$ are

$$
 R_b(a)=\frac{w([ba]S)}{w([b\bar a]S)},\qquad
 L_b(a)=V([ba]S)\,V([b\bar a]S).

$$
The nonidentity automorphism of $L/k$ flips $c$ and fixes $c'$. Both norms have rational norm one. At the inert prime $p$ of $k$, they are units. If $e=a\bmod\pi\in\{\pm1\}$, then

$$
       R_b(a)\equiv\pm1,\qquad L_b(a)\equiv\pm V([b]S)^{2e}\pmod p.   \tag{3}

$$
All four signs may initially depend on the norm and on $b$.

Here are the local details. Only split rational primes $q$ of $k$ occur in the norm-one divisors. All are away from $2,3,d,p$. If a function at $[ba]S$ or $[b\bar a]S$ has a zero or pole in the good special fibre, then one of those points is three-torsion. Because $a,\bar a\mid n$ in $\mathcal O$ and $b\mid2$, this implies $[6n]\bar S=O$, and hence $[6n]\bar G=O$. The same is true of a zero or pole at $[b]S$. Thus $[r]\bar G=[\delta]\bar G$ and the actual $j_r$ specializes to $j(A_d)$. Away from the fixed exceptional charts the good fibres of $F_r,A_d$ match after at most an unramified quadratic extension. If the ordinary Frobenius $\varpi_q$ of $A_d$ has nonscalar square modulo $p$, the actual local comparison centralizes this square relative to the global $p$-marking, hence belongs to the CM Cartan and gives at most two global conjugate graphs. The [one-graph estimate, §1](R2119-a-divisor-gap-for-the-four-original-mordell-indices-and-the-reduction-order-at-the-coefficient-prime.md), with thickness one, implies $\log q\ll_d X$. At the other primes $\varpi_q/\bar\varpi_q=\pm1\bmod p$. These arguments also follow from the adjacent-denominator test at $[6n]G$.

Choose $W$ to exceed these exceptional small primes and $\#M(\mathbf F_{q^2})$ for each $q$ in that range, using Hasse and a fixed enlargement of $C_d$. The quadratic residue field suffices to define the Eisenstein endomorphisms and both triples. More precisely $[b]S,[ba]S,[b\bar a]S$ all lie there, so only the members of the two triples defined there can occur. Multiplication by $a,\bar a$ is invertible on this finite group and has a unit differential. Both maps preserve the indicated torsion subsets, switching signs only by $e$, and preserve the exact depth at each relevant torsion section. Accordingly the entire small-prime divisor of $R_b(a)$ is that of $R_b(1)^e=1$, and that of $L_b(a)$ equals that of $V([b]S)^{2e}$. Factor the remaining norm-one fractional ideal in $k$, using class number one and $k^\times_{\rm tors}=\{\pm1\}$. Each remaining prime contributes a power of $\varpi_q/\bar\varpi_q=\pm1\bmod p$. This proves (3). This cancellation does not require $a,\bar a$ to generate coprime ideals.

## Locking the ordinates

Normalize the model over $L$ by $x=3dX,\ y=cY$, so $Y^2=X^3+1$. The functions are $w=(Y-1)/(Y+1)$, $V=(Y-\pi)/(Y+\pi)$, and the ordinate of the doubled point is

$$
                        f(Y)=\frac{Y^4+18Y^2-27}{8Y^3}.

$$
This last identity follows by the chord-and-tangent formulas. On the $V$-coordinate doubling induces the rational map $D$ obtained by $Y=\pi(1+z)/(1-z)$, followed by $f$, then $V$. It satisfies $D(z^{-1})=D(z)^{-1}$.

We record a fixed computation for either $S$. Put $z_0=V(S)\in k$. It is finite, nonzero and not a root of unity: the ordinate of $S$ is finite, rational and nonzero, and the only roots of unity of $k$ are the two signs. On the normalized curve at $d$, $G$ reduces to a nonzero two-torsion point since $v_d(1+A^3)=1$. For $S=G+T_2$ it again reduces to a nonzero two-torsion point since $A\not\equiv-1\bmod d$ in each of the four cases. Thus $z_0\equiv-1\bmod\mathfrak d$ and $z_0\ne-1$. The same statements hold of $z_0^{-1}$.

For either $z=z_0,z_0^{-1}$, the only fourth root of unity $\kappa$ with $D(\kappa z)/D(z)\in\mu_4$ is $\kappa=1$. At $z=1$, $D(z)-1$ has a simple zero with $d$-unit leading coefficient; at $-1$ it has a triple zero with $d$-unit leading coefficient. This follows from $f(Y)\sim Y/8$ at infinity and $f(Y)\sim-27/(8Y^3)$ at zero. Thus $D(-z)$ and $D(z)$ both reduce to 1, but their differences from 1 have unequal valuations. Their ratio cannot be a fourth root of unity. Also

$$
                         D(i)=\frac{i-2}{i+2},\qquad D(-i)=D(i)^{-1}.

$$
Indeed $Y=\pi i$ has square 3 and $f(Y)=Y/2$. Neither value reduces to a fourth root of unity at $d$; multiplying by $i+2$ and checking the four possibilities shows that only characteristics 2 or 3 can give an equality (the denominator is a unit at $d$). This rules out $\kappa=\pm i$. There are finitely many fixed differences in this test, so the same assertion holds after reduction at every sufficiently large $p$. Any zero or pole among the fixed functions can equally be excluded in homogeneous coordinates; $S,2S$ are nontorsion.

First apply the product comparison (3) with the **rational integer** $a=\ell$. The reduction of $V([\ell]S)$ agrees with evaluation after reduction: a rational point on $M(\mathbf F_p)$ cannot specialize to one of the six signed points since $c'\notin\mathbf F_p$, and $V(O)=1$. Equation (3) and its double give

$$
 V([\ell]\bar S)=\kappa z_0^e,\qquad D(\kappa z_0^e)/D(z_0^e)\in\mu_4.

$$
The fixed computation proves $[\ell]\bar S=[e\zeta^j]\bar S$ for some $j$, since equal ordinates have abscissae differing by a cube root of unity. Applying this on both $G,G+T_2$ forces the same unit on both: subtract and multiply by 2 to obtain an endomorphism $2(\mu-\mu')$ killing $\bar G$. Distinct units have bounded difference norm while $t\to\infty$. The common unit must act as $\ell$ on $T_2$. The action of $\mathcal O/(2)=\mathbf F_4$ on a nonzero two-torsion point is faithful, hence $e\zeta^j\equiv\ell\bmod2$, i.e. $j=0$. Therefore $\ell\bar G=e\bar G$ and $(\ell,t)=1$. This first step also proves that, when $a=\lambda,\bar\lambda$, the points $[a]\bar S$ have the same growing order as $\bar S$, because $N(a)=\ell$ is prime to that order (for $G+T_2$ use $\ell>3$). Their $w,V$ values and those of their doubles can consequently be taken as ordinary nonzero finite residues. This includes the case $\ell=p$ when $p$ splits in $K_0$.

Set $P=[\lambda]\bar S,\ Q=[\bar\lambda]\bar S$. If $w(P)=-w(Q)$, their normalized ordinates are $Y,1/Y$. The comparison for the double forces $f(Y)=f(1/Y)$ or $f(Y)f(1/Y)=1$. With $U=Y^2\ne1$ (otherwise $P$ has order three), elementary expansion gives respectively

$$
                   27U^2+10U+27=0,\qquad 3U^2+58U+3=0 .

$$
For the first equality the discarded factor is $U-1$, and for the second it is $(U-1)^2$. In characteristic zero all roots $Y$ of these two equations in $Y^2$ lie in an extension unramified at $d$. Indeed $U$ is a unit away from $3$, the quadratic discriminants are $-2^8\,11$ and $2^8\,13$, and adjoining a square root of a local unit is unramified at an odd prime. Adjoining $\pi$ preserves unramifiedness there. None of the roots makes $V$ zero or infinite. Thus the fixed numbers

$$
           \frac{Y-\pi}{Y+\pi}\frac{1/Y-\pi}{1/Y+\pi}

$$
lie in a field unramified at $d$; they cannot equal $\pm z_0^{2e}$, which generate the ramified field $k$. For the last assertion $z_0$ has norm one, and a rational value $z_0^{2e}$ would make it a root of unity. Removing the finitely many prime divisors of norms of these nonzero differences excludes the same equality after reduction. The polynomial lists specialize onto all their roots away from their discriminants. The product comparison $L_1(\lambda)$ contradicts the negative case of the $w$-comparison.

It follows that $w(P)=w(Q)$ and $P=[\zeta^j]Q$. In particular $V(P)=V(Q)$, also after doubling. The two product comparisons in (3) now give $V(P)=\kappa z_0^e$ and $D(\kappa z_0^e)/D(z_0^e)\in\mu_4$. The fixed computation again forces $\kappa=1$, i.e. $P=[\mu]\bar S$ with $\mu=e\zeta^i$. Repeat on $S=G,G+T_2$ just as for the rational multiplier. The same unit works on both and satisfies $\mu\equiv\lambda\bmod2$; already $\mu\equiv e=\lambda\bmod\pi$. The six units map bijectively to $(\mathcal O/2)^\times\times(\mathcal O/\pi)^\times$. This proves (1) and gives the conjugate unit $\bar\mu$ for $\bar\lambda$.

## The modulus and the coefficient prime

The conjugation-stable ideal $I=(\lambda-\mu,\bar\lambda-\bar\mu)$ kills $\bar G$. Such a nonzero integral ideal of the Eisenstein ring is $(h)$ or $(\pi h)$ for a positive integer $h$, by prime factorization. In the first case $t\mid h$. In the second case $[\pi h]\bar G=O$, so $t\mid3h$; if $3\mid t$ this implies $(\pi h)\subseteq(t/\pi)$, and if $3\nmid t$ then $t\mid h$. For $p=1\bmod3$, $(-3/p)=1$ and $(-d/p)=-1$, hence $c^2$ is nonsquare at $p$. Then the only rational point of $\ker\pi$ is the origin, so $[h]\bar G=O$ and $t\mid h$ also in this case. The congruence and its claimed modulus follow. The ideal above $\ell$ has a generator $\lambda/\mu$ congruent to 1 modulo this modulus and $2\pi$. Since $\ell\nmid6t$ and $\ell$ splits in $K_0$, its rational prime splits completely in the corresponding ray field. Finally $|\lambda-\mu|\le\sqrt\ell+1$; the least absolute value of a nonzero element of the principal ideal $(t/\pi)$ is $t/\sqrt3$. This gives the size bound.

Suppose $p\equiv1\bmod3,\ p\mid n,\ p>W$. On the reduction of $M$ at $p$ every Eisenstein endomorphism is defined over $\mathbf F_p$. The curve is ordinary and its geometric endomorphism ring contains the maximal order $\mathcal O$, hence equals it. The actual $p$-power Frobenius morphism is therefore some $[\lambda_p]$ with $N\lambda_p=p$, and $[\lambda_p]\bar G=\bar G$. On the nonzero points of $\ker\pi$ it interchanges the two ordinates since $c^2$ is nonsquare. Thus $\lambda_p\equiv -1\bmod\pi$. By (1), $\bar G=[\mu]\bar G$ with $\mu\equiv-1\bmod\pi$, which is impossible for growing $t$. The other alternative is $p\le W$, i.e. $\log p\ll_d 1+(r/p)^2$; this proves (2).

For fixed $r\le Dp$ the [bounded small part and the two compulsory primes of the neighbours](R2119-two-excluded-cubic-neighbour-primes-and-a-required-prime-factor-of-the-linear-neighbour.md) give $1<n_0=n_{\le W}\le W$ and $u=n/n_0>1$ for large pairs, with $C_d$ in $W$ enlarged as required there. If $t>\sqrt3(\sqrt n+1)$, no prime of $u$ splits in $K_0$, and every prime factor of $u$ is then $-1\bmod t$. Two such factors counted with multiplicity would already have product at least $(t-1)^2>n$. Hence $u$ is a **single inert prime** satisfying $t\mid u+1$. This is an additional restriction on the doubly inert prime-index branch and does not exclude that one remaining prime factor.
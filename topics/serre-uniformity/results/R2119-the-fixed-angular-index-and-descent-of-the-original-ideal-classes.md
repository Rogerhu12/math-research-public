# Descent of the angular unit index and of the base ideal classes

Use the [full torsion-coordinate theorem](R2119-all-exact-order-class-numbers-on-the-actual-torsion-coordinate-field.md). Thus $E/\mathbf Q$ is non-CM, $J=j(E)\in\mathbf Z$, $p$ is a sufficiently large actual nonsplit-normalizer prime, $K$ its imaginary Cartan field of discriminant $-D$ inert at $p$, and
$$
 M=K(x(E[p]\setminus0)),\qquad C=\operatorname{Gal}(M/K)=\mathbf F_{p^2}^\times/\{\pm1\},\qquad N=|C|=(p^2-1)/2.
$$
Write $M_d/K$ for the subextension of degree $d\mid N$, $C_d=\operatorname{Gal}(M_d/K)$, $U_d=\mathcal O_{M_d}^\times/\mu(M_d)$, and $W_d$ for the lattice of norms from $M$ of ratios of nonzero differences of distinct $p$-torsion $x$-coordinates. Let $T_d=U_d/W_d$, of finite order $i_d$, and $i_d^*=\prod_{e\mid d}i_{d/e}^{\mu(e)}$. We use exactly the lattice of that theorem.

Take a rational Weierstrass model with discriminant $\Delta_E$ and define
$$
                         B=\Delta_E^{N/6}/p\in\mathbf Q^\times .
$$
Since $12\mid N$, this is positive. A change of model multiplies it by a $2N$th power. For any $d\mid N$ write $j_d:\operatorname{Cl}(K)\to\operatorname{Cl}(M_d)$ for extension of ideals. Primary groups are denoted by a subscript $\ell$.

**Theorem (proved).**

1. For every prime $\ell\ge5$ and every $d\mid N$ one has
$$
 (T_d^{C_d})_\ell=0,\qquad
 j_d:\operatorname{Cl}(K)_\ell\ \xrightarrow{\ \sim\ }             \operatorname{Cl}(M_d)_\ell^{C_d}.                   \tag{1}
$$
In particular $\ell\nmid i_{\ell^a}$ whenever $\ell^a\mid N$.
2. For $D>4$ the entire group $T_d^{C_d}$ is trivial, with precisely the following exception:
$$
     3\mid d,\qquad v_3(N)=1,\qquad B\in\mathbf Q^{\times3}.         \tag{2}
$$
In (2) it is cyclic of order three. The condition $B\in\mathbf Q^{\times3}$ forces $v_3(N)=1$ and is equivalent, for $v_3(N)=1$, to
$$
                         J^{N/6}p\in\mathbf Q^{\times3}.             \tag{3}
$$
In particular all $2$-power indices $i_{2^a}$ are odd and all $3$-power indices $i_{3^a}$ are prime to three except that $3\mid i_3$ in (2). Also $j_d$ is injective on the $3$-part outside (2).
3. Even without $D>4$, for $d>1$ and $\ell\nmid d$ one has
$$
                            \operatorname{ord}_d(\ell)\mid v_\ell(i_d^*).  \tag{4}
$$
If $d=\ell^a b$ with $a\ge1$, $(b,\ell)=1$ and $b>1$, then $\operatorname{ord}_b(\ell)\mid v_\ell(i_d^*)$. These are restrictions on the actual index factors in the regulator identity.

## 1. A rational divisor and a cocycle

Choose any $v,w\in E[p]\setminus0$ with $v\ne\pm w$ and put
$$
        z=x(v)-x(w),\qquad g_d=N_{M/M_d}z .
$$
At a place above $q\ne p$ use a good model over a finite local extension. Its coordinate difference is a unit by reduction of distinct sections up to sign. On passing back to the rational model the coordinate difference and discriminant scale by the second and twelfth powers of the same factor. At a place above $p$ take the good supersingular model used in the full torsion-coordinate theorem. In the valuation with $v(p)=1$, the formal parameters of the nonzero $p$-torsion points all have valuation $1/(p^2-1)$. Indeed their valuations are the same by irreducibility as proved there, and sum to one by Weierstrass preparation for $[p](T)/T$, with constant coefficient $p$ and reduction of order $p^2-1$. The coordinate difference on the good model has valuation $-2/(p^2-1)$ by formal addition and subtraction. Thus for every rational-prime-normalized valuation over $q$,
$$
            v(z)=\tfrac16 v_q(\Delta_E)-\frac{\mathbf1_{q=p}}N.
$$
In particular $z^N/B$ is an ordinary unit. All conjugates have these same valuations, giving
$$
                       g_d^d/B\in\mathcal O_{M_d}^\times .           \tag{5}
$$
This uses every place over $p$, even when inertia has index three. It also applies at 2 and 3.

Let $\sigma$ generate $C_d$. The cocycle $\gamma\mapsto\gamma(g_d)/g_d$ takes values in $W_d$ after reducing modulo roots of unity, by the definition of $W_d$. Denote its class by $x_d\in H^1(C_d,W_d)$ and its image by $y_d\in H^1(C_d,U_d)$. Both lattices are rational augmentation representations of $C_d$, by Dirichlet's theorem and finite index. Thus their invariants vanish, the group norm on them is zero, and their first cohomology groups have order $d$: the absolute determinant of $\sigma-1$ on the augmentation hyperplane is $d$. Equivalently their cyclic Herbrand quotients are $1/d$. The long exact sequence gives
$$
  T_d^{C_d}=\ker\big(H^1(C_d,W_d)\longrightarrow H^1(C_d,U_d)\big).    \tag{6}
$$
This also rules out any $p$-part of these invariants since $p\nmid d$.

More precisely the group on the left of the arrow in (6) is cyclic of order $d$ and $x_d$ is $-2$ times a generator. To verify this, use §§2–3 of the full torsion-coordinate theorem. The logarithms identify $W_d$ with the sublattice $J_d$ of the integral augmentation kernel $A_d'$ in $\mathbf Z[C_d]$, of $p$-power index. In degree one cohomology the inclusion induces an isomorphism because $p\nmid d$. Under this identification the value of the cocycle at $\sigma$ corresponds to $(\sigma-1)$ applied to the projection of
$$
            [v+w]+[v-w]-2[v]-2[w]
$$
to $\mathbf Z[C_d]$. This vector has augmentation $-2$. The connecting homomorphism from $\mathbf Z$ in the augmentation sequence identifies $H^1(C_d,A_d')$ with $\mathbf Z/d$ and sends this augmentation to the stated class. In the logarithmic formula the group action on embedding coordinates is by permutation, so the group-ring labels themselves are multiplied by $\sigma$. Reversing that permutation convention would only change the choice of generator.

## 2. Exact detection of the class

The maximal abelian subfield of $M/\mathbf Q$ is $K(\mu_p)$. In fact the outer involution acts on $C$ by $a\mapsto a^p$, and the commutator subgroup is $C^{p-1}$ of index $2(p-1)$ in the full group. The field $K(\mu_p)$ is already in $M$ by the determinant and has that degree. In particular
$$
                         \mu(M)=\mu(K)\mu_p .
$$
For this last assertion the part of a cyclotomic subfield of conductor prime to $p$ is in $K$, by taking invariants of inertia at $p$ in $K(\mu_p)$, and $p^2$th roots are excluded by the degree. Put $w_K=|\mu(K)|\in\{2,4,6\}$.

Write $m_d$ for the order of $y_d$. There is a unit $u\in\mathcal O_{M_d}^\times$ such that $g_d^{m_d}/u$ is invariant modulo roots of unity. The resulting cocycle in the roots of unity can be modified by a coboundary to take values in $\mu(K)$ because $p\nmid d$ kills the first cohomology of the $p$-part. After altering $u$ by that root of unity,
$$
                       (g_d^{m_d}/u)^{w_K}\in K^\times.
$$
At a prime $\mathfrak q$ of $K$ use (5) to obtain the necessary divisibilities
$$
         d\mid w_K m_d v_{\mathfrak q}(B)
            = w_K m_d e(\mathfrak q/q)v_q(B).                     \tag{7}
$$
Conversely if $d\mid m v_q(B)$ at every rational prime $q$, the positive rational $B^{m/d}$ exists in $\mathbf Q^\times$, and $g_d^m/B^{m/d}$ is an ordinary unit by (5). This kills $m y_d$.

For $\ell\ge5$ dividing $d$, the integer $v_p(B)=(N/6)v_p(\Delta_E)-1$ is an $\ell$-unit. Equation (7) gives $v_\ell(m_d)=v_\ell(d)$, so (6) has trivial kernel there.

Now take $D>4$, so $w_K=2$. For the $3$-part (7) and the converse give
$$
         v_3(m_d)=v_3(d)-v_3\big(\gcd(d,(v_q(B))_q)\big).
$$
If $9\mid N$ then $v_p(B)\equiv-1\bmod3$, leaving only (2) as an exception to full order. The assertion about $T_d^{C_d}$ at three follows because $-2$ is a $3$-unit. Finally $J=c_4^3/\Delta_E$ proves (3). In particular this exception can occur only when $J=p^a t^3$ with $a\in\{1,2\}$, $t\in\mathbf Z$ and $(N/6)a\equiv-1\bmod3$.

For $4\mid d$, $v_p(B)$ is odd since $12\mid N$, so (7) gives $v_2(m_d)\ge v_2(d)-1\ge1$. As $x_d$ is twice a generator up to sign, the generator itself has image of exact $2$-power order $2^{v_2(d)}$ on the primary part. Hence the kernel in (6) has no $2$-part. When $v_2(d)=1$, use $2d\mid N$ and the equivariant injection $T_d\hookrightarrow T_{2d}$ from §4 of the full torsion-coordinate theorem. Invariants map into invariants, proving the same conclusion. For $d=\ell^a$ a nonzero $\ell$-primary $T_d$ would have nonzero invariants under its $\ell$-group of operators, which proves the prime-power statements.

## 3. Ideal classes

For clarity put $L=M_d$, $G=C_d$ and let $P_L,I_L$ denote principal and fractional ideals. The exact sequence
$$
 0\longrightarrow\ker j_d\longrightarrow H^1(G,\mathcal O_L^\times)
 \longrightarrow\bigoplus_{\mathfrak q}\mathbf Z/e_{\mathfrak q}
 \longrightarrow \operatorname{Cl}(L)^G/j_d\operatorname{Cl}(K)
 \longrightarrow H^1(G,P_L)\longrightarrow0                       \tag{8}
$$
uses $e_{\mathfrak q}=e(L/K,\mathfrak q)$ at finite primes. Indeed $P_L^G/P_K=H^1(G,\mathcal O_L^\times)$ by Hilbert 90, $I_L^G/I_K$ is the displayed direct sum by valuations, and $H^1(G,I_L)=0$ since ideals form a permutation lattice. The map from unit cohomology records the valuations of an invariant principal ideal modulo the ramification indices. Also
$$
 H^1(G,P_L)\hookrightarrow H^2(G,\mathcal O_L^\times)
                         =\mu(K)/N_{L/K}\mathcal O_L^\times .
$$
In this setting the Herbrand quotient of the full units is $1/d$, since the torsion is finite. Thus $|H^1(G,\mathcal O_L^\times)|=d[\mu(K):N_{L/K}\mathcal O_L^\times]$.

For $\ell\nmid d$ the norm and extension identities already prove (1) on class groups, including at $\ell=p$. Suppose $\ell\ge5$ divides $d$. Away from $p$ the inertia orders have prime factors at most three by good reduction after finite extension and the automorphism groups of the special fibres. At $p$ the inertia index is 1 or 3, so the only $\ell$-part of the direct sum in (8) comes from the unique prime of $K$ above $p$ and has order $\ell^{v_\ell(d)}$. The cocycle from $g_d$ in the full units maps to its generator on this primary part, since its valuation there is $e_{\mathfrak p}v_p(B)/d$, an $\ell$-unit. The first cohomology has the same $\ell$-order by the Herbrand calculation. The final term has order prime to $\ell$. This proves both injectivity and the invariant class assertion.

For $D>4$ and $3\mid d$ outside (2), choose any $q$ with $3\nmid v_q(B)$. Such a prime exists by §2. At a prime of $K$ above it $v_{\mathfrak q}(B)$ is still prime to 3. Equation (5) forces $v_3(e_{\mathfrak q})=v_3(d)$, and the class of $(g_d)$ in this summand has that full order. Thus the map out of $H^1$ is injective on the $3$-part. More precisely the cokernel on this primary part in (8) is the direct sum of the other cyclic $3$-parts after deleting this one summand, since the final term has no 3-part.

## 4. Orders away from the fixed characters

For $\ell\nmid d$, the formula of §4 of the full torsion-coordinate theorem identifies $v_\ell(i_d^*)$ with the length of the exact-order-$d$ part of $T_d[\ell^\infty]$ for $C_d$. Every simple $\mathbf F_\ell[C_d]$-factor of that part has dimension $\operatorname{ord}_d(\ell)$, by the Frobenius orbit of a primitive $d$th root. For $d=\ell^a b$ with $b>1$ prime to $\ell$, the same formula computes the difference of lengths of exact-order-$b$ parts for the subgroup of order $b$ at levels $d$ and $d/\ell$. Their simple factors all have dimension $\operatorname{ord}_b(\ell)$. This proves (4) and its second version.

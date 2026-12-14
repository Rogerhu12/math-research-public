# R4503 — One inert sphere and fixed rational functions with disjoint divisors read both original Fermat digits

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-inert-sphere-and-fixed-rational-functions-with-disjoint-divisors-read-both-original-fermat-digits.md)。以下保留全部证明正文。

# One inert sphere and fixed rational functions with disjoint divisors read both original Fermat digits

Use $K=\mathbf Q(\sqrt{-3})$, $q\in\{19,37\}$ and a sufficiently large inert prime $p$. Let $U_{q,p}$ be the original signed first-orbit value and $G=G_{q,p}$ its [integral divided zonal form](../notes/2026-12-14-a-single-integral-weight-twice-the-prime-zonal-theta-series-has-the-full-original-fermat-form-as-its-katz-derivative.md). On the complete Fourier lattice at level $27$ one has
$$
                 T_p^4 G\in p^2 S_{2p}(\Gamma_0(27),\mathbf Z_p).        \tag{1}
$$
Consequently the unit $u_p$ of the [ramified quadratic Hecke block](../notes/2026-12-14-two-primitive-quaternion-norm-shells-read-the-original-fermat-first-digit-through-the-ramified-quadratic-hecke-block.md) satisfies
$$
        u_p\,U_{q,p}/p=a_{p^2}(G)/p
               =-S_{q,p^2}^*(Q_p(Na))\pmod p.                           \tag{2}
$$
Here $Q_p(x)=(x^{p-1}-1)/p\bmod p$ is defined on $(\mathbf Z/p^2)^\times$. We express (2) as a sum on a single norm torus using fixed rational functions. The original two colors have disjoint divisors there away from zero and infinity.

## The old matrix coefficient

Write $\mathcal O=\mathcal O_K+\mathcal O_KJ$ with $J^2=-1$, $\Gamma=\mathcal O^\times=\mu_6\cup\mu_6 J$, and $\delta=\sqrt{-3}$. At $3$ write $\rho$ for the local Jacquet–Langlands representation of $f_0=\eta(3z)^2\eta(9z)^2$. Its [old scalar](../notes/2026-12-14-the-first-unprojected-coefficients-of-the-two-original-fermat-rows-are-the-logarithms-of-two-explicit-independent-rational-numbers.md) is $\phi(x)=\ell(\rho(x)v)$ with $\phi(1)=1$. Both $\ell$ and $v$ are fixed by $\Gamma'=\langle\Gamma,\delta\rangle$. For the toric vector this uses $K_3^\times$ invariance and the positive normalizer sign of $J$ in the nonzero passive period. For the automorphic functional it follows from rational left invariance, with maximal level at all finite places away from $3$.

The space $\rho^{\Gamma'}$ has dimension one. With the compact level away from $3$ maximal, the maximal order's class number one identifies the functions at the variable place with functions on $\mathcal O[1/3]^\times\backslash B_3^\times$ modulo center. Every global unit outside $3$ is in $\Gamma'$: its positive reduced norm is $3^j$, and after division by $\delta^j$ it is integral everywhere of norm one. Occurrences of the fixed $\rho$ with scalar infinity type and all other places spherical therefore count its $\Gamma'$-invariants by reciprocity. By Jacquet–Langlands and the unique weight-two level-$27$ cusp form the multiplicity is one. The dimension is unchanged upon reduction at sufficiently large $p$: $\Gamma'$ has bounded order modulo center and the central character is trivial. Use an integral lattice in this fixed finite representation and clear fixed denominators in $\ell,v$.

For $k\ge1$ the left-unit classes of primitive $h=a_h+b_hJ$ of norm $p^k$ label the sphere of radius $k$ in the local tree. In fact the cyclic kernel in $(\mathbf Z/p^k)^2$ determines the local left ideal, all other local left ideals are maximal, and the resulting integral ideal is principal. Passing to the depth-$j$ ancestor reduces the kernel line modulo $p^j$. Left multiplication by a norm-$p$ class gives all neighbors of a vertex, allowing the parent; rational central powers of $p$ represent the same vertex. For each fixed old $x\in B_3^\times$ define
$$
                          F_x(h)=\phi(x h_3^{-1}).
$$
It is a well-defined function of the vertex. The adjacency operator kills it. Indeed $\sum_{\Gamma\backslash\{Nl=p\}}\rho(l_3^{-1})v$ is fixed by $\Gamma$ by right multiplication on $l$, and by $\delta$ because conjugation by $\delta$ preserves the order and the norm. On the unique fixed line its scalar is the old spherical eigenvalue $a_p(f_0)=0$. Apply $\ell\rho(x h_3^{-1})$ to this identity. This argument is valid for every $x$; fixing the incoming old divisor solely at the root would not suffice.

## Separating the two norm factors

Write the index as $m=p^k n$, $(p,n)=1$, with $k\ge2$ and $3\nmid n$. Every $p$-primitive quaternion $\beta$ of norm $q p^k n$ has a factorization $h g$ with $Nh=p^k$, $Ng=qn$, unique on choosing a representative for the left-unit class of $g$. At $p$ the left ideal of $g$ is maximal, and away from $p$ it is that of $\beta$. This gives existence and uniqueness by principality. The left classes of $\beta$ correspond to independent left classes of $h,g$ after the representatives of $g$ have been chosen. Write $\chi_q(g)$ for the kernel weight $1,-1/2$ on off-axis cubes and noncubes, and zero on the axes or the zero matrix. Since $h$ is invertible at $q$, $\chi_q(hg)=\chi_q(g)$. With left-unit classes the shell weight is $\chi_q(g)\phi(g_3^{-1}h_3^{-1})/3$.

Modulo $p^2$ put $z_h=b_h/a_h$. Primitivity and inertness make both entries units, and $z_h\bar z_h=-1$. This ratio is unchanged by left units: left multiplication by $J$ changes it to $-1/\bar z_h$. It depends only on the depth-two ancestor. To see this choose $j\in(\mathcal O_K/p^2)^\times$ of norm $-1$ and represent $J$ by $x\mapsto j\bar x$. A primitive kernel vector $x$ satisfies $x/\bar x=-j z_h$. The cyclic lines correspond bijectively to the entire norm-$(-1)$ torsor, since the norm-one units are the image of $x\mapsto x/\bar x$, with kernel $(\mathbf Z/p^2)^\times$.

For $g=a_g+b_gJ$ define the fixed Laurent function
$$
             D_g(Z)=(a_g-Z\bar b_g)(\bar a_g+b_g/Z).
$$
At $Z=z_h$ its value is a rational residue unit modulo $p^2$: it equals $N(a_g-z_h\bar b_g)$, and its vanishing modulo $p$ would give $Na_g=-Nb_g\bmod p$, contrary to $p\nmid qn$. Multiplicativity of the norm in $K$ and the first coordinate of the quaternion product give
$$
                Q_p(Na_{hg})=Q_p(Na_h)+Q_p(D_g(z_h))\pmod p.            \tag{3}
$$

The first term contributes zero on every full shell of this kind. Indeed
$\sum_h Q_p(Na_h)\rho(h_3^{-1})v$ belongs modulo $p$ to the unique $\Gamma'$-fixed line. Under right multiplication of $h$ by $J$ its weight changes from $Q_p(Na_h)$ to $Q_p(Nb_h)$, the same residue because $Nb_h\equiv-Na_h\bmod p^2$. All unit rotations preserve the weight. Conjugation by $\delta$ changes only the sign of $b_h$ and preserves it as well. Therefore the full contribution is a scalar times the bare signed mass $S_{q,n}(1)=0$. This proves the cancellation for both colors and for every $n$ above.

For the second term of (3), $D_g(z_h)$ is constant modulo $p^2$ throughout a fixed depth-two cylinder. Sum $F_{g_3^{-1}}$ over all its descendants at distance $d=k-2$ from the depth-two vertex. The two-step forward sum starting at any vertex of positive depth is $-p$ times its value: each of its $p$ forward neighbors has sum on its own children equal to minus the initial value. For an odd number of steps apply this formula to all first children. Thus if $k\ge4$ the whole cylinder contributes zero modulo $p$. We have proved $S^*_{q,p^k n}(Q_p(Na))=0\bmod p$ for every $k\ge4$.

The homogeneous expansion of $G$ used in the two-shell formula gives $a_{p^k n}(G)/p=-S_{q,p^k n}^*(Q_p(Na))\bmod p$ for all $k\ge2$. Only the last monomial survives modulo $p^2$ after the first division by $p$, the nonprimitive terms vanish and the primitive scalar mass is zero. Multiples of $3$ have zero coefficients by construction. Hence the coefficients of $G$ at *all* multiples of $p^4$ are divisible by $p^2$. Since $T_p$ differs on expansions from $U_p$ by $p^{2p-1}V_p$, this proves (1). In particular the whole ordinary projection of this genuine $G$ belongs to $p^2 V$, as $T_p$ acts invertibly there. Equation (2) follows.

## Fixed divisors on the original sphere

In (2) take $n=1$. For each $z\in(\mathcal O_K/p^2)^\times$ of norm $-1$, let $h(z)$ be the unique primitive norm-$p^2$ left class that gives this parameter. Choose any representative and let $c(z)$ be its residue modulo $3\mathcal O_3$. The following list of rational functions over $K$ is fixed independently of $p$. For $c$ in the finite table of unit classes of norm $1\bmod3$, put
$$
       R_{q,c}(Z)=
       \prod_{g\in\Gamma\backslash\{Ng=q\},\ \chi_q(g)\ne0}
                           D_g(Z)^{4\chi_q(g)\phi(g_3^{-1}c^{-1})}.
$$
The old type is trivial on $1+3\mathcal O_3$; at these norm classes its values here are $1$ or $-1/2$. All exponents are integers. Changing the representative of $c(z)$ on the left by $\Gamma$ preserves the scalar. Fix the representatives of $g$ once for both the table and (3). With the actual old weight and full multiplicities one obtains
$$
           -12u_p\,U_{q,p}/p
              =\sum_{\substack{z\in(\mathcal O_K/p^2)^\times\\Nz=-1}}
                    Q_p(R_{q,c(z)}(z))\pmod p.                           \tag{4}
$$
There are precisely $p(p+1)$ labels. The dependence on $p$ in assigning $c(z)$ remains the actual old quaternion transport.

Each $D_g$ has two distinct simple zeros off $0,\infty$, namely $a_g/\bar b_g$ and $-b_g/\bar a_g$. These are interchanged by the right action of $J$. If another off-axis representative shares such a zero, then $g'=gt$ or $g'=gJt$ for $t\in K^\times$, by comparing the two coordinates. In the split realization at $q$ both columns of $g$ are nonzero modulo $q$ because its kernel is off axis. Integrality of $gt$ forces both split components of $t$ integral; the same holds for $gJ$. For $Ng'=q$ the multiplier $t$ is integral at all other primes as well since $g$ is a unit there. Its norm is one, so $t\in\mu_6$. Right multiplication by these units or by $J$ preserves the real cubic weight for both $q$, and preserves the old scalar by the left invariance of $\ell$. Thus all exponents incident to any given zero are nonzero with the same sign. This proves that every incident zero survives as a zero or pole in $R_{q,c}$ for every indicated $c$. For distinct colors at $q,q'$, a common zero would require $Nt=q'/q$ and the integrality at $q$ just proved, an impossibility. All the $19$-functions and all the $37$-functions therefore have disjoint divisor support away from $0,\infty$ across the two groups.

Formula (4) still requires a nonzero finite sum in the residue field to obtain a successful study prime. Disjoint characteristic-zero supports control the two functions before the labeled torus sum.

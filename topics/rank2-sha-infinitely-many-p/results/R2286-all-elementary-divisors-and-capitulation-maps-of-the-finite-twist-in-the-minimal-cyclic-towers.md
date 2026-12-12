# R2286 — All elementary divisors and capitulation maps of the finite twist in the minimal cyclic towers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-all-elementary-divisors-and-capitulation-maps-of-the-finite-twist-in-the-minimal-cyclic-towers.md)。以下保留全部证明正文。

# All elementary divisors and capitulation maps of the finite twist in the minimal cyclic towers

Use $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, $E^-$ the quadratic twist by $F$, and sufficiently large $p$ split in $F$ and $\mathbf Q(\sqrt{-3})$. Write
$$
   T=\Sha(E/\mathbf Q)[p^\infty],\quad
   T/T_{\rm div}=\bigoplus_{i=1}^h(\mathbf Z/p^{a_i})^2,\quad
   1\le a_1\le\cdots\le a_h,\quad s_i=\sum_{j\le i}a_j,\quad
   \delta=\operatorname{corank}T,\quad d=2+\delta+2h .
$$
For any $B\ge1$ take the [simultaneously optimal tridiagonal field](../notes/2026-12-12-simultaneous-optimal-cyclic-point-norms-and-a-permutation-of-all-divisible-directions.md) with group $C_{p^B}^2$. Choose **any** cyclic degree-$p^B$ quotient field over $F$. Let $C_m$ be its degree-$p^m$ subfield over $F$, $L_m=C_m^{\langle c\rangle}$ for a fixed reflection and
$$
                  Z_m=\Sha(E^-/L_m)[p^\infty],\qquad 1\le m\le B .
$$

**Theorem.** All $Z_m$ are finite. Put $u_i(m)=\min(m,s_i)$. There are coordinates in which
$$
              Z_m=(\mathbf Z/p^m)^\delta
                       \oplus\bigoplus_{i=1}^h
                           (\mathbf Z/p^{u_i(m)})^2 .                \tag{1}
$$
For $j>m$, put $b=j-m$, $v_i=u_i(j)-u_i(m)$. In the common coordinates the maps are given by the following multipliers, read in the target groups.

| map | each of the $\delta$ coordinates | first member of pair $i$ | second member of pair $i$ |
|---|---|---|---|
| restriction from $m$ to $j$ | $p^b$ | $p^b$ | $p^{v_i}$ |
| corestriction from $j$ to $m$ | $1$ | $1$ | $p^{b-v_i}$ |

The lengths in (1) are the cyclic minima of the [square index formula](../notes/2026-12-12-a-square-index-formula-and-sharp-growth-for-the-finite-twist-primary-in-every-full-reflection-field.md). The formula here determines the group and its maps, including all truncations of the finite pairs. In particular
$$
   \dim_{\mathbf F_p}\ker(Z_1\to Z_B)=\#\{i:s_i<B\},\qquad
        \dim_{\mathbf F_p} Z_1=\delta+2h.                            \tag{2}
$$
For some tower of this kind exactly half the first-layer dimension dies if and only if the original $T$ is finite. This includes dimension zero. In fact the defect from half is $\delta/2$ for every tower of height $B>s_h$, with $s_0=0$. Only finite groups of the rank-one twist occur in this criterion.

## A single alternating matrix for the tower

Let $\mathcal O=\mathbf Z_p[[t]]$, $z=(\sigma-\sigma^{-1})/2$ for compatible generators, $t=z^2$, and $\nu_m$ the symmetric norm of length $p^m$ in this parameter. We use the [signed presentations](../notes/2026-12-12-both-usual-primary-groups-in-the-reflection-field-of-an-exact-cyclic-splitting.md). The negative sign uses $z\mathcal O/(\nu_m)$ on positive coordinates and $\mathcal O/(t\nu_m)$ on the last coordinate, where the former means $z$ times $\mathcal O/(\nu_m)$. The mixed row divided by $z$ has a unit pivot on the free positive block by the tridiagonal prescription. Take it to be one of the last free pair. A constant change by this pivot kills the other entries of the linear mixed column without changing the constant alternating form. Correct it further by even power series to remove the entire mixed column away from the pivot. Its remaining positive row is divisible by $t$ since the pivot was free, so the pivot pair splits off by subtracting multiples of the last coordinate. The pair with entry $z$ times a unit contributes no torsion. Indeed on the negative part one of its two component maps is surjective and the other has torsion-free cokernel $\mathcal O/(t)$.

The residual quadratic alternating block on the remaining $d-1$ coordinates has rank $d-2$. This follows by splitting the pivot from the nonzero initial Pfaffian vector on the direction. Choose a coordinate deletion with invertible complementary quadratic block modulo $p$. On these coordinates the remaining matrix over $\mathcal O$ is
$$
       \begin{pmatrix} H&x\\-x^{\rm t}&0\end{pmatrix},\qquad
       H=A+tC(t),\qquad A\equiv0\bmod p,\quad C(0)\in\mathrm{GL}_s(\mathbf Z_p),
             \qquad s=d-2 .                                        \tag{3}
$$
It acts on copies of $\mathcal O_m=\mathcal O/(\nu_m)$ after removing the common $z$. The case $s=0$ gives no torsion and all claims then hold with empty modules. Work with one formal lift on the chosen row for all $m$.

The torsion cokernel gives $Z_m$ with its maps. Here are the details concerning this identification. For an integral graph $D$ between free $\mathbf Z_p$-modules the boundary on its finite kernel sends $y\bmod p^a$ to $D\tilde y/p^a\bmod\operatorname{im}D$. It surjects onto the $p^a$-torsion of the cokernel, with kernel the reduction of the integral kernel. In the negative sign the latter consists of points by fullness and the original rank-one result, as in the square index formula. Thus the finite Kummer sequence identifies the boundary target with the corresponding usual torsion. Boundaries commute with trace projection and multiplication by the subgroup sum for restriction by the [simultaneous integral graph](../notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md). After passing to the reflection sign these are the maps for $E^-$, since base change from $L_m$ to $C_m$ carries $L_j$ to $C_j$ with unchanged relative degree. In (3) the maps from higher to lower are projection, and those from lower to higher are multiplication by $\nu_j/\nu_m$. This ratio is an integral series giving the symmetric subgroup sum, and all changes of basis have been made compatibly before specialization.

## A fixed symplectic lattice

Put $S=\mathcal O^s/H\mathcal O^s$ and let $\tau$ be multiplication by $t$ on $S$. This is a free $\mathbf Z_p$-module of rank $s$, with $\tau S\subset pS$. Indeed the equation $w=w_0+Hy$ for constant $w_0$ has unique solution by applying $\partial f=(f-f(0))/t$ and contracting in $y=C^{-1}\partial w-C^{-1}A\partial y$. Reduction modulo $p$ gives the assertion on $\tau$. In particular $\nu_m$ acts on $S$ as $p^m U_m$ with $U_m$ a self-adjoint automorphism on $S$. The constant of $\nu_m$ is $p^m$ and its degree-$a$ coefficient has valuation at least $m-\lfloor\log_p(2a+1)\rfloor$, so every nonconstant term after division acts into $pS$ for $p\ge5$. More precisely both $U_m$ and its inverse preserve any $\tau$-stable **saturated** submodule. For a submodule which is not saturated, preservation needs a separate check given below.

For a Laurent series in $t$ with bounded denominators and coefficients tending to zero $p$-adically towards negative infinity let $\operatorname{res}$ denote its coefficient at $t^{-1}$. The products used below exist by $p$-adic completion of the integral Laurent series ring followed by inverting $p$. Define
$$
                     \langle u,v\rangle=
                              \operatorname{res}(u^{\rm t}H^{-1}v)
                          \quad\text{on } S .                       \tag{4}
$$
Indeed $H^{-1}$ exists in the completed ring by inversion modulo $p$, where $H=t C(t)$. Boundaries change the Laurent series by a power series. This form is alternating and perfect by reduction modulo $p$ on constants, where the residue matrix is $C(0)^{-1}$. Multiplication by $t$ is self-adjoint. Let $V=\mathcal O\cdot[x]\subset S$ denote the **cyclic submodule generated by the class of the column $x$**, and $X$ its saturation. Both are isotropic by self-adjointness and alternation, including after inverting $p$.

We need $U_m V=V$. The characteristic polynomial of $\tau$ on $S$ has degree $s$ and its coefficient in degree $s-i$ is divisible by $p^i$ since $\tau S\subset pS$. Thus $\tau^s V\subset p V$, but a sharper bound is available on $X$. Its rank $l$ is at most $s/2$ by isotropy and $\tau X\subset p X$ by saturation. Its characteristic polynomial gives
$$
               \tau^a V\subseteq p^{\max(0,a-l+1)}V\quad(a\ge0)
$$
for $l>0$, by induction from the degree-$l$ recursion. The same recursion reduces all powers to $1,\ldots,\tau^{l-1}$ with the coefficient of $\tau^i$ divisible by $p^{\max(0,a-i)}$ in the reduction of $\tau^a$. Since $l\le (d-2)/2\le(p-3)/2$ by the [single CM summand bound](../notes/2026-12-12-every-positive-layer-at-exact-bicyclic-depth-with-the-full-restriction-kernel-and-both-point-norms.md), the first $l$ coefficients of $\nu_m/p^m$ are integral. For $a\ge l$ we have $a-l+1>\lfloor\log_p(2a+1)\rfloor$. Thus $U_m$ acts on $V$ integrally, and modulo $p$ on $V$ it is a polynomial in the nilpotent $\tau$ with constant one. This proves equality. The case $l=0$ is automatic.

## The torsion cokernel and its functorial coordinates

Let $S_m=S/p^m S$ and $V_m$ the image of $V$ in $S_m$. We show, with the pairing (4) reduced modulo $p^m$,
$$
                            Z_m\simeq V_m^\perp/V_m .               \tag{5}
$$
First $H$ is invertible over $\mathcal O_m[1/p]$ because $S/\nu_m S=S_m$ is finite. In the target of (3) over $\mathcal O_m$, the rational image consists of $(u,-x^{\rm t}H^{-1}u)$ by alternation, with the inverse now taken modulo $\nu_m$ after inverting $p$. An integral target represents torsion precisely when it lies in this rational image. The torsion cokernel thus identifies by the first component with
$$
    \{[u]\in S_m:x^{\rm t}H^{-1}u\in\mathcal O_m\}/V_m .            \tag{6}
$$
The denominator comes from the last source coordinate. In particular this description commutes with projection and subgroup sums on $u$.

To check integrality, the functional $\lambda_m(w)=\operatorname{res}(w/\nu_m)$ on $\mathcal O_m$ gives a perfect product pairing. It is defined by the Laurent inverse as above. The residue is unchanged by adding $\nu_m$ times a power series. Modulo $p$, $\nu_m$ is $t^{(p^m-1)/2}$ times a unit by the ordinary group norm and change of parameter. Hence $\mathcal O_m$ is finite free by Weierstrass division and the pairing modulo $p$ is perfect by taking the top coefficient after multiplication by a unit. To compare pairings take integral power series lifts $u,v$, and write
$$
              u=\nu_m z_0+H y_0,\qquad z_0,y_0\in\mathcal O[1/p]^s,
$$
using invertibility of $\nu_m$ on $S[1/p]$. The class of $z_0$ there is $p^{-m}U_m^{-1}[u]$. In the Laurent ring $(v^{\rm t}H^{-1}u)/\nu_m$ has integral residue, because $H^{-1}$ and the inverse norm are Laurent-integral before passing to any finite order. Splitting the expression with the displayed identity gives
$$
      \lambda_m(v^{\rm t}y_0)\equiv
             -p^{-m}\langle[v],U_m^{-1}[u]\rangle
                                         \pmod{\mathbf Z_p}.
$$
Inside $\mathcal O_m[1/p]$ one has $y_0=H^{-1}u$. Test with $v$ ranging over every $\mathcal O$-multiple of $x$. Perfection of the product pairing, self-adjointness of $U_m^{-1}$ and $U_m^{-1}V=V$ prove (5).

The formula for corestriction on (5) is reduction. For restriction from $m$ to $j$ the multiplier $\nu_j/\nu_m$ acts on $S$ as $p^{j-m}$ modulo $p^j$. Indeed it is the symmetric norm of length $p^{j-m}$ in the parameter $[p^m]z=(\sigma^{p^m}-\sigma^{-p^m})/2$. The series $([p^m]z)/z$ in $t$ acts into $p^m S$: express it as a symmetric sum of $p^m$ powers with step two, or use the product of $\nu_m$ with the quotient of the corresponding cosines, a unit power series. Thus $([p^m]z)^2$ acts into $p^{2m+1} S$. In the norm of length $p^{j-m}$ at this squared parameter, terms of index $a\ge1$ act into $p^{j-m-\lfloor\log_p(2a+1)\rfloor+(2m+1)a}S\subseteq p^jS$. This proves the assertion on restriction.

## Identifying all the lengths

Choose a Smith basis on $X$ for $V$, and extend it to a symplectic basis of $S$ for (4). This is possible since $X$ is saturated isotropic, by splitting off primitive hyperbolic pairs successively. Write the generators of $V$ as $p^{c_i} e_i$, $1\le i\le l$ in this basis, and append $c_i=\infty$ up to $s/2$. In each pair $e_i,f_i$, (5) gives one coordinate modulo $p^{w_i(m)}$ on $e_i$ and one coordinate in $p^{m-w_i(m)}(\mathbf Z/p^m)$ on $f_i$, where $w_i(m)=\min(c_i,m)$. Identifying the latter by its indicated generator gives the two multipliers of the table, with $w_i$ in place of $u_i$. For infinite $c_i$ both members of the pair have unrestricted growth.

It remains to determine the multiset truncated at $B$. At every $m\le B$ equation (4) of the tridiagonal construction gives the minimal cyclic Pfaffian ideal in the square index formula. Thus
$$
       \sum_{i=1}^{s/2}w_i(m)
                          =\delta m/2+\sum_{i=1}^h\min(m,s_i).
$$
Successive differences starting at zero count the entries of length at least $m$. Since $s/2=\delta/2+h$, this identifies the truncated list exactly as the $h$ partial sums and $\delta/2$ further entries reaching $B$. A permutation of the common basis gives (1) and the table for the whole tower. The formula applies simultaneously to every cyclic quotient, with a separate basis for each tower. Restriction from level one kills the first member of pair $i$ exactly when $s_i<B$ and never kills the second, proving (2).

The finite half-dimension test does not require a uniform choice of $B$ as $p$ varies. The outstanding assertion is that this half is attained for infinitely many different study primes.

# R2109 — The exact lost line and the stable kernel of transfer to the inverse sextic twist

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-lost-line-and-the-stable-kernel-of-transfer-to-the-inverse-sextic-twist.md)。以下保留全部证明正文。

# The exact lost line and the stable kernel of transfer to the inverse sextic twist

Use the actual fields, orientation, ordinary Kummer sequences and conventions of [the angular division fields](../notes/2026-12-11-the-same-global-classes-on-one-fixed-elliptic-curve-in-all-angular-division-fields.md). Thus $E=E_{225}$, $C=E_{1/225}$, $U$ is the strict compact integral lattice of the indicated CM component of $E$ over $K$, and
$$
 t=\operatorname{rank}_{\mathcal O}U=1+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
$$
Let $s_m$ be the map
$$
 U/p^mU\longrightarrow
        \big(e_\omega\Sha(C/L_m)[p^m]_{T_0}\big)^{\gamma=a},
 \qquad a=\vartheta(\gamma),\qquad v_p(a-1)=1 ,
$$
and let $k_m=m$ for split $p$ and $k_m=\lfloor m/2\rfloor$ for inert $p$. All the groups on the right are finite by the cited calculation. We determine the kernel and image of this particular map, without claiming surjectivity onto the full eigenspace.

**Theorem.** There are a basis $u_1,\ldots,u_t$ of $U$ independent of $m$, a nonnegative integer $s$, and nonnegative integers $b_2,\ldots,b_t$ with $\sum_{j\ge2} b_j\le s$, such that for every sufficiently large $m$
$$
 \begin{aligned}
      \ker s_m
          &=p^{m-k_m+s}(\mathcal O/p^m)u_1
                  \oplus\bigoplus_{j=2}^t p^{m-b_j}(\mathcal O/p^m)u_j,\\
      \operatorname{im}s_m
          &\simeq \mathcal O/p^{m-k_m+s}
                  \oplus\bigoplus_{j=2}^t\mathcal O/p^{m-b_j}.
 \end{aligned}                                                        \tag{1}
$$
The first line in $U$ and $s$ come from specializing the primitive universal negative-branch vector at the original non-torsion character. The other constants use a fixed finite quotient of its coordinate ideal. In particular whenever the original primary is infinite there is a **fixed rank at least two direct summand** such that all its primitive vectors have images of order at least $p^{m-O_p(1)}$ at every large $m$, for both splitting types. Even for individual vectors no choice of generic coefficients or field extension is needed.

## 1. One common ambient free module

Put $R=\mathcal O[[T]]$, $X=1+T$, $b=a-1$, $\Phi=X-a$. Use (4) and (5) of [the integral signed Selmer comparison](../notes/2026-12-11-one-residual-selmer-space-in-entire-families-of-finite-tate-shafarevich-groups-of-analytic-ranks-zero-and-one.md), with $w=a$. Write $D=D_{B'}:R^d\to R^d$ for the complex with the negative local line. Its rank-one kernel has a generator $z=(z_i)$ with no common irreducible factor. In particular
$$
    J=(z_1,\ldots,z_d)\subset R,\qquad
    \operatorname{length}_{\mathcal O}R/J<\infty,\qquad
    J(b)=p^s\mathcal O.                                             \tag{2}
$$
For the middle assertion use the two-dimensional regular local ring $R$ and the absence of height-one prime divisors. We allow $J=R$. No common factor $\Phi$ is possible, so $s$ is finite.

The kernel of $D(b)$ is exactly the strict lattice $U$ in these coordinates. Indeed at the original weight the localized global relaxed space over the fraction field is isotropic in the symmetric hyperbolic plane by reciprocity, all other conditions being self-dual. It contains the nonzero localization of a rational nontorsion point, on the original finite line $B$. Thus it is $B$, and its intersection with $B'$ is zero. The integral localization module is torsion-free, so the integral opposite condition is precisely zero localization. We use Shapiro over $K$ here and below. In particular $U$ is saturated in $\mathcal O^d$, and $p^{-s}z(b)$ is primitive in $U$.

Put
$$
  \Omega_m=X^{p^{m-1}}-1,\quad A_m=R/\Omega_m,\quad
  Q_m=\prod_{i\in I_m}\Phi_{p^i}(X),\qquad
  I_m=\begin{cases}
        \{0,\ldots,m-1\}&p\text{ split},\\
        \{0\le i<m:i\text{ odd}\}&p\text{ inert}.
       \end{cases}
$$
Here $\Phi_1(X)=X-1$. These are exactly the negative factors in (5) of the angular division calculation. Each contributes valuation one at $X=a$, so $v_p Q_m(a)=k_m$. We use $Q_m$ as a polynomial in $X$, with evaluation of series in $T$ still denoted by $J(b)$.

In $A_m^d$ we next identify the integral Mordell–Weil lattice $W_m$ of that calculation. To justify this identification integrally, the degree-one kernel is a subgroup of global cohomology by the cited base-change construction. The unramified conditions away from $p$ are exactly the saturated integral finite conditions. One may check them by restriction to inertia: at an old prime the inertia acting on the CM line or the tower is of order prime to $p$, and the higher inertia cohomology in degree one relevant to restriction is torsion-free. At $p$ membership in the negative line is saturated because it is a direct summand of a free $A_m$-module. Thus this entire kernel is saturated in global cohomology over $\mathcal O$. After scalar extension to split the group algebra, at the negative factors it consists of the rational point lines and at every positive factor the *actual* Mordell–Weil space vanishes. At a positive factor we make no assertion about the rank of the opposite condition. The exact statement we need is
$$
    W_m=\{y\in A_m^d: D y=0,\ Q_m y=0\}.                            \tag{3}
$$
The right hand side is saturated and after extending scalars is exactly the sum of the negative point lines. The left hand side is also saturated in global cohomology by the Kummer injection, since the quotient in the integral Kummer sequence is a Tate module and the local integral conditions are saturated. This proves (3). At a positive factor we simply discard the entire opposite fiber by $Q_m y=0$.

By the coefficient convention of (4) in the signed Selmer comparison the group ring acts on the point values by $X=\gamma$. A vector $u\in U/p^m$ restricts in the negative-line complex modulo $p^m$ to
$$
       N_a u\in (A_m/p^m)^d,\qquad
       N_a=\sum_{j=0}^{p^{m-1}-1} a^{-j}X^j .                         \tag{4}
$$
Indeed $a^{p^{m-1}}\equiv1\bmod p^m$, and the coefficient map sending $1$ to $N_a$ intertwines $X=a$ and multiplication by $X$. Under group-ring Shapiro the identity coefficient is the original restricted cocycle. This proves (4), including its scale, by the functoriality of derived coefficient change of the free complex. At $p$ this class is zero locally by its construction. Moreover the degree-one finite-coefficient group still injects into global cohomology: unramified local degree zero gives all invariants and at $p$ there are none by the residual local calculation and successive extensions. Hence the kernel of the map to the true Tate–Shafarevich group is given by the exact criterion
$$
             u\in\ker s_m \quad\Longleftrightarrow\quad
                   N_a u\in W_m\bmod p^m A_m^d .                     \tag{5}
$$
In (5) we used that the $\omega$-component has no $p$-torsion points, as in the angular division calculation. Equivalently both sides test equality with an integral point class in actual finite global cohomology.

## 2. The integral dual of the point lattice

Pair $A_m^d$ with itself by the coefficient of $X^0$ in the dot product, using the representatives in $1,X,\ldots,X^{p^{m-1}-1}$. This perfect $\mathcal O$-pairing has $X$ self-adjoint. By (3) the restriction to $W_m$ gives a surjection onto $W_m^\vee=\operatorname{Hom}_{\mathcal O}(W_m,\mathcal O)$. Its kernel is exactly
$$
   \left\{f\in A_m^d : \sum_i f_i z_i=0\bmod Q_m\right\}.
$$
To see this over the fraction field the coefficient of $X^0$ is the normalized sum over the roots. At each negative root the point line is spanned by $z$ evaluated at that root, since a common zero would force a common height-one divisor. The claimed test follows by splitting the group algebra. It descends integrally since $R/Q_m$ is torsion-free over $\mathcal O$. This proves the integral presentation
$$
        W_m^\vee \simeq (J+(Q_m))/(Q_m),\qquad
            f\longmapsto \sum_i f_i z_i\bmod Q_m .                  \tag{6}
$$
In particular the calculation includes the possible failure of a free cyclic integral group-ring model.

Let
$$
 V=\{f\in\mathcal O^d:f\cdot U=0\},\qquad
 H=J/\Phi J,\qquad
 H_0=H/\langle f\cdot z:f\in V\rangle_{\mathcal O}.
$$
Evaluation at $T=b$ gives a surjection $H\to p^s\mathcal O$. Its kernel $D_0$ has length $s$. Indeed tensor the inclusion $J\subset R$ and quotient sequence with $R/\Phi$ to obtain
$$
      D_0\simeq (R/J)[\Phi],\qquad
      \operatorname{length}_{\mathcal O} (R/J)[\Phi]
            =\operatorname{length}_{\mathcal O}(R/J)/\Phi
            =s.
$$
Since $z(b)\in U$, the indicated relations giving $H_0$ are in $D_0$. Hence $H_0$ is an extension of $p^s\mathcal O$ by a finite group $D_1$ of length at most $s$. There is a surjection from the fixed free dual $U^\vee=\mathcal O^d/V$ onto $H_0$ by $f\mapsto f\cdot z$, because the $z_i$ generate $J$ and $R/\Phi=\mathcal O$.

For all large $m$, $Q_m\in J$ since each of its $k_m$ factors lies in $(p,T)$ and $J$ has finite colength. In particular (6) modulo $\Phi$ is then $H/\mathcal O[Q_m]$, where $[Q_m]$ denotes the single class of the polynomial. For such $m$, inside $U/p^m=\operatorname{Hom}_{\mathcal O}(U^\vee,\mathcal O/p^m)$, we have
$$
       \ker s_m =
            \operatorname{Hom}_{\mathcal O}
              \big(H_0/\mathcal O[Q_m],\mathcal O/p^m\big).           \tag{7}
$$
Here is an explicit verification of the subgroup in (7). The vector $N_a u$ in (4) induces the functional $f\mapsto f(a)\cdot u$ on $A_m^d$, where $f(a)$ means evaluation in $X$, taken modulo $p^m$. Its coefficient pairing thus factors through $X=a$. Since $W_m$ is a primitive sublattice, (5) holds exactly when this functional factors through $W_m^\vee$. Among functionals on $W_m^\vee/\Phi W_m^\vee$, the requirement that the corresponding vector belong to $U/p^m$ amounts to vanishing on the images of $V$, since $U$ is saturated. Inserting (6) gives precisely (7).

## 3. A single basis for every sufficiently large level

Choose a splitting $H_0=\mathcal O h\oplus D_1$ with $h$ mapping to $p^s$. The torsion projection of $[Q_m]$ is eventually zero in this **fixed** splitting. Indeed $(p,T)^c\subset J$ for some fixed $c$, so that
$$
         Q_m\in(p,T)^{k_m-c}J
                  \quad\Longrightarrow\quad [Q_m]\in p^{k_m-c}H_0
$$
for $k_m\ge c$, since $b\in p\mathcal O$. The image of $[Q_m]$ under evaluation has valuation $k_m$. It follows that $\mathcal O[Q_m]=p^{k_m-s}\mathcal O h$ for all sufficiently large $m$.

Lift $h$ to $U^\vee$, then choose a basis of the kernel of the composite $U^\vee\to H_0\to\mathcal O h$ putting its surjection onto $D_1$ in Smith form with elementary lengths $b_2,\ldots,b_t$, padded with zeros. This gives a basis of $U^\vee$ with dual basis $u_1,\ldots,u_t$ of $U$. In particular $u_1=p^{-s}z(b)$. Formula (7) now gives (1), with
$$
       \operatorname{length}\ker s_m=k_m-s+\operatorname{length}D_1.
$$
The image order of any primitive vector in $\langle u_2,\ldots,u_t\rangle$ is at least $p^{m-s}$ at all these levels. The first line has image of exact order $p^s$ at split primes and $p^{\lceil m/2\rceil+s}$ at inert primes. In the direct limit under multiplication by $p$ on $U/p^m$, corresponding to restriction on the true groups, the kernel is the divisible line on $u_1$ together with a finite group of length $\operatorname{length}D_1$. In both cases $k_m\to\infty$, which is what makes the whole first line disappear in this direct limit even in the inert case.

Thus the rank left in the divisible image of this particular transfer is exactly the original primary corank. Formula (1) describes its direction and its finite-level exponents. No estimate showing that this remaining rank vanishes at infinitely many primes is used in its proof.

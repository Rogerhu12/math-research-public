# Integral differences of unstabilized Heegner points and traces in the original rational Mordell–Weil group

Use the curves, the thirteen fixed fields for each curve, the common positive-density set of good ordinary primes, and the notation of [the finite-layer Heegner point theorem](2026-12-09-finite-layer-heegner-points-and-the-usual-primary-groups-of-two-fixed-rank-two-curves.md). In that theorem the ordinary root occurs in the point being tested. Here both the points being tested and their first primitives are genuine algebraic points. Their trace residues can be read in $E(\mathbf Q)/p^n$, a group of rank two over $\mathbf Z/p^n$ for these primes.

Fix one of the thirteen fields $F$, write $\Gamma_n=\langle\gamma\rangle=\operatorname{Gal}(F_n/F)$, $t=\gamma-1$, $N_n=\sum_{a=0}^{p^n-1}\gamma^a$, and let $M_n=E(F_n)/E(F_n)_{\rm tors}$. With the same path of modular CM points in ring class fields as before, set
$$
               Y_n=\operatorname{Tr}_{H_{n+1}/F_n}P_{n+1}\in E(F_n).
$$
For every $n\ge1$ there exists $Q_n\in E(F_n)$ such that $Y_n=tQ_n$ in $M_n$. Given any such choice, the image of the actual rational-field trace $\operatorname{Tr}_{F_n/F}Q_n$ modulo $p^n E(F)$ lies in the copy of $E(\mathbf Q)/p^n$. Its exact order is
$$
                 p^{\max(0,n-d_F)}                                      \tag{1}
$$
when the base derivative $W_0$ of the cited theorem is nonzero and has $p$-divisibility $d_F$. It is zero at every level when $W_0=0$. Thus usual primary finiteness is equivalent to one nonzero trace residue among the thirteen towers and their finite levels, for either fixed rank-two curve.

## Exact divisibility in the cohomology lattice

Write $\kappa$ for the integral system of stabilized Heegner points in Iwasawa cohomology, and $k=k_F$ for its augmentation valuation in the rational localized ordinary Selmer module. We will use
$$
              \kappa=t^k U\quad\text{in }H^1_{\rm Iw}(F,T_pE)
                                                                        \tag{2}
$$
with $U$ integral. Indeed the global cohomology is $t$-torsion free, and its specialization modulo $t$ injects into $H^1(F,T_pE)$, which is $p$-torsion free. Vanishing in the specialization localized at $(t)$ therefore implies integral vanishing. Repetition proves (2) without multiplying the original points or $\kappa$ by a denominator. The local saturation at $(t)$ proved in the finite-layer theorem ensures that this is the same $k$ in the ambient global module. In particular $W=\kappa/t$ is unambiguously integral. The finite-level components here use corestriction.

For every finite number field $L$, the inverse limit of the Kummer exact sequences gives
$$
 0\longrightarrow E(L)\otimes\mathbf Z_p\longrightarrow H^1(L,T_pE)
   \longrightarrow T_p H^1(L,E)\longrightarrow0 .
$$
The right hand side is torsion free. In fact an element killed by $p$ has each component equal to $p$ times a component already killed by $p$. At level $F_n$ the image $\overline U_n$ of (2) in this right hand side satisfies $t^k\overline U_n=0$, as $\kappa_n$ comes from a point. The finite group algebra of $\Gamma_n$ in characteristic zero is semisimple and $\gamma$ has finite order. Its generalized $1$-eigenspace equals its ordinary $1$-eigenspace on every cyclic subrepresentation. Thus $t\overline U_n=0$ integrally. We have proved that $tU$ is a norm-compatible system of genuine $p$-adically completed Mordell–Weil points. In particular, if $k\ge2$, $\kappa$ belongs to $t^{k-1}$ times the inverse limit of those point groups.

If $k=1$ the previous theorem forces $s=\dim V_p\Sha(E/\mathbf Q)=0$, since $2k\ge2+s$. Also the negative twist has finite Sha, hence $V_p\Sha(E/F)=0$. The base $W_0$ belongs rationally to the usual Selmer group by local saturation and specialization, so its image in $T_p H^1(F,E)$ vanishes. At every $n$, $t\overline W_n=0$ as above, whence
$$
 p^n\overline W_n=N_n\overline W_n
                  =\operatorname{res}_{F_n/F}\overline W_0=0.
$$
Thus $W_n$ itself is geometric at each level. This argument uses no assertion about $\Sha(E/F_n)$ being finite. We conclude in both cases that $\kappa$ is an integral first difference of a system of completed Mordell–Weil points.

## Returning to the ordinary integer lattice

The stabilized formula in the finite-layer theorem is
$$
       \alpha^{n+1} Z_n=Y_n-\alpha^{-1}Y_{n-1}\quad(n\ge1),          \tag{3}
$$
where the second point is restricted from $F_{n-1}$. Indeed the common prime-to-$p$ part of each of the ring class groups maps isomorphically to that at the preceding level. At the bottom the trace of the conductor-one Heegner point is torsion: by the explicit specialization (4.3) of Castella–Grossi–Lee–Skinner, its Kummer class times $(1-\alpha^{-1})^2$ is a nonzero scalar multiple of $\kappa_0=0$. The conductor-$p$ trace $Y_0$ is then torsion by the same norm relation (equivalently by (3) at the bottom with the full class-group trace of the conductor-one point). All the $Y_n$ have torsion trace to $F$ by (3) and norm compatibility.

We have proved $Z_n\in t(M_n\otimes\mathbf Z_p)$, so induction in (3) gives the same inclusion for $Y_n$. For each prime $l\ne p$, the norm-zero submodule of $M_n\otimes\mathbf Z_l$ is a direct summand, and $t$ is invertible there. For instance $tD_n=p^n-N_n$ and $p^n$ is a unit. Thus $Y_n\in t(M_n\otimes\mathbf Z_l)$ for every $l$. The finitely generated abelian quotient $M_n/tM_n$ detects zero in its completions at all primes. This proves $Y_n\in tM_n$ in the original integer lattice. In precisely the same way, whenever $k\ge2$, we have the stronger integral assertion
$$
                            Y_n\in t^{k-1}M_n.                         \tag{4}
$$
This uses (2) and the geometric system $tU$ before applying (3).

Choose any actual $Q_n$ representing a first primitive in this lattice. The ambiguity of $Q_n$ in $M_n$ is an invariant. Invariants of $M_n$ agree with the image of $E(F)$ modulo torsion after tensoring with $\mathbf Z_p$: the $H^1$ of the finite prime-to-$p$ torsion subgroup under the $p$-group $\Gamma_n$ vanishes, and $E(F_n)[p]=0$. Consequently the trace of the ambiguity belongs to $p^n E(F)$ modulo prime-to-$p$ torsion, and its image modulo $p^n$ is zero. We have, in the indicated finite Kummer quotient,
$$
        D_nY_n=(p^n-N_n)Q_n\equiv-\operatorname{Tr}_{F_n/F}Q_n.
$$

For a restricted point $A$ from level $n-1$, grouping the $p$ lifts of each exponent gives $D_n A\equiv pD_{n-1}A\bmod p^n$. The extra coefficient is $p^n(p-1)/2$ since $p$ is odd. Put $D_0=0$. The identity $-D_n Z_n=\operatorname{res} W_0\bmod p^n$ proved in the finite-layer theorem and (3) therefore give the exact scalar in the base $H^1(F,E[p^n])$:
$$
 \kappa_{\rm Kum}(\operatorname{Tr}_{F_n/F}Q_n)
      =c_n W_0 \pmod {p^n},\qquad
 c_n=\alpha^{n+1}\sum_{j=0}^{n-1}(p/\alpha^2)^j\in\mathbf Z_p^\times. \tag{5}
$$
Indeed $c_1=\alpha^2$ and $c_n=\alpha^{n+1}+p\alpha^{-1}c_{n-1}$. Restriction on the base cohomology with coefficients in $E[p^n]$ is injective. This proves independence of choices and (1).

If $W_0\ne0$ then $k=1$, $s=0$, and the control formula gives $\sum e_j=\sum j e_j=2$, hence $e_1=2$. Thus the first height pairs the negative twist with a nonzero row on rational points. Its radical, containing $W_0$, lies in the positive eigenspace. This proves that (5) belongs to the positive part even integrally, since $E(F)[p]=0$. The positive part of $E(F)/p^n$ is the actual copy from $E(\mathbf Q)/p^n$ by restriction and trace, since $p$ is odd. This establishes the rank-two target asserted above.

## Bounds permitting a variable auxiliary field

Let $F$ now be any imaginary quadratic field of odd discriminant other than $-3$, with all primes dividing $Np$ split and $p\nmid h_F$. Retain the original fixed curve and study prime. Let $u=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E^F/\mathbf Q)$, where $E^F$ denotes the quadratic twist. On this tower ordinary control and Burungale–Castella–Skinner give $2k=\sum j e_j\ge 1+s+u$. This bound does not require finiteness of the twist's primary group. For $1\le j<p$ put $B_{n,j}=\sum_{a=0}^{p^n-1}\binom aj\gamma^a$ and $B_{n,0}=N_n$. Modulo $p^n$ the binomial finite-difference identity is $t B_{n,j}=-\gamma B_{n,j-1}$; the boundary coefficient $\binom{p^n}{j}$ is a multiple of $p^n$. Hence $t^{j+1}B_{n,j}=0$ modulo $p^n$. If an ordinary point $B_{n,j} Z_n$ survives modulo $p^n$, (2) implies
$$
                            s\le 2j-1-u.                              \tag{6}
$$
In particular, a first-derivative witness from **any** such field forces finiteness since $s$ is even by the thirteen-field theorem. For any of the original fields whose height row is nonzero, the stronger bound $k\ge 1+s$ instead gives $s\le j-1$, so a second-derivative witness there also suffices. These flexible one-sided tests allow the auxiliary field to depend on $p$. The converse in (1) of the finite-layer theorem still uses a fixed finite collection. No assertion here supplies witnesses at infinitely many primes.

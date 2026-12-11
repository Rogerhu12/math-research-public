# R1935 — An ordinary-only trace on an open Galois subgroup and the multiplicity trace class

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-an-ordinary-only-trace-on-an-open-galois-subgroup-and-the-multiplicity-trace-class.md)。以下保留全部证明正文。

# An ordinary-only trace on an open Galois subgroup and the multiplicity trace class

Keep the fixed $p,q$, the ring $A$, the old level $N=24300$ and the hypotheses of [the fixed Galois trace test](../notes/2026-12-11-a-fixed-galois-trace-test-from-all-ordinary-and-supersingular-points.md). We remove the reflection requirement by choosing the old operator on a slightly higher fixed level. The trace will use ordinary points only. We also pass to a single Weil pairing component.

Put
$$
                       M=24N=2^5 3^6 5^2,\qquad
                       V=E[p]\otimes_{\mathbf F_p} k,\qquad
                  \Gamma=G_{\mathbf Q(E[p],\mu_M)} .
$$
Use the **untwisted** full $M$ level modular curve with all Weil pairings, with the marking of order $N$ on its first basis vector. Fix any nonzero linear form $l$ of $E[p]$ and work over its field of definition. On this curve use the deformation (3) of the fixed Galois test with $l$ replacing $l_+$. The old basis change $u_D:e\mapsto eD$ for an invertible diagonal matrix $D$ preserves this marking and the whole construction. It acts canonically on the deformed sheaf and its cohomology, since it changes neither the $q$ lines nor their quotient markings. Denote the compactly supported first cohomology by $\mathcal H_{\epsilon,l}$. This is a projective $A[\epsilon]/\epsilon^2$ module, by the same geometric argument as there.

For $v\in(\mathbf Z/M)^\times$ call a diagonal $D=\operatorname{diag}(a,b)$ with $ab=v$ admissible here if
$$
          v_2(a-b)\le3,\quad v_2(a+b)\le3,\quad
                  v_3(a-b)\le1,\quad v_5(a-b)=0 .                    \tag{1}
$$
These conditions are well defined modulo $M$. Such a matrix exists for every $v$. Indeed at two take $a=1$ or $3$ so that $a^2$ avoids both $v$ and $-v$ modulo $16$. At three take $a=1$ or $2$ to avoid $v$ modulo nine with $a^2$, and at five use the same two choices modulo five. Then $b=v/a$.

**Theorem.** If $\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\ge3$, then for every $\gamma$ fixing $l$ and every admissible $D$ for $\chi_M(\gamma)$ one has
$$
     [\epsilon]\operatorname{tr}
           \left(u_{D^{-1}}^*\gamma^{-1}\mid
                                     \mathcal H_{\epsilon,l}\right)=0
                                                        \quad\text{in }A.    \tag{2}
$$
The same holds on each single component for the old Weil pairing. In particular for $\gamma\in\Gamma$ we can take **one fixed $D$** for determinant one, independently of $\gamma$, and use both coordinates of $V$ together. This gives a full $V$-valued first-order trace identity on an open subgroup. We derive below a vanishing criterion in Galois cohomology on isolated isotypic components. A violation of any of the necessary conditions proves that the usual $p$ primary is zero.

## 1. Why the old matrix enforces maximal splitting

As in Section 5 of the fixed Galois test we first use good primes $w$ with a choice of arithmetic Frobenius having the prescribed action in the finite groups involved. In particular $w\bmod M=\det D$. The old operator on the trace corresponds to the twist over the residue field whose rational points satisfy
$$
                              \pi e=eD .                             \tag{3}
$$
Indeed the arithmetic descent on points is Frobenius followed by $u_{D^{-1}}$. Pullback for geometric Frobenius on cohomology inserts $u_{D^{-1}}^*$ as in (2). This twist over the finite field is available for every such $D$, since the automorphism has finite order. At the old level we retain the full basis, so the point specifies the rational model and the equality (3).

Write $r=\operatorname{tr}\pi$. Then $r\equiv a+b\bmod M$, so $r\ne0$ by (1). For $w$ large the Hasse bound gives $w\nmid r$. All points in (3) are ordinary. Let $\mathcal O$ be the actual endomorphism order and $K$ its fraction field. Fix $s\mid N$, put $e_s=v_s(N)$, $j=v_s(a-b)$ and take integral local lifts of $a,b$. The precision at $s$ in (3) is at least $j+e_s$. Thus on the Tate lattice
$$
                              Z_s=\frac{\pi-b}{a-b}
$$
is integral and is $\operatorname{diag}(1,0)$ modulo $s^{e_s}$. Its characteristic polynomial has two simple roots modulo $s$, including when $s=2$. It therefore generates the split maximal local order in $K_s$. Moreover it belongs to $\mathcal O_s$: the integral centralizer on the Tate lattice equals the completed endomorphism ring, by the Tate theorem over the finite field since the endomorphisms are ordinary and commute with Frobenius. Hence $K$ is split at every old prime, $\mathcal O$ is maximal there and the marking selects a split summand. This argument includes congruences in which the two eigenvalues of $\pi$ itself are equal at small old precision.

For the terms in a nonsplit $q$ class, $q$ is inert and $\mathcal O$ maximal at $q$. The order is also maximal at $w$ since $r^2-4w$ is a unit there. At a fixed trace and order the ordinary CM orbit argument of the fixed Galois test now applies, with this saturated marking. In particular the ideal of $\pi$ is principal in that order. Every basis satisfying (3) gives the same marked summand since $Z_s$ acts as the first projector modulo $s^{e_s}$. The number of allowed bases is constant on the full orbit by transport through ideal isogenies of degree prime to $Mqw$. No assumption that $w$ splits completely after adding $q$ to the conductor is used.

## 2. The trace and the individual components

Apply the finite-ring trace formula exactly as in (4)–(6) of the fixed Galois test. The closed points here are those of (3). For an invariant $q$ line the value of $l$ on its Kummer difference depends only on the rational quotient point: changing a division point changes the difference by $(\gamma-1)V$, killed by $l$. This is sufficient for the dual-edge cancellation of the principal terms. In particular there is no need for the target curve $E$ to be supersingular at $w$. The full old bases still transport under the dual-edge permutation because the $q$ isogeny is prime to $M$.

For all remaining nonsplit terms apply the exact Kummer identity (7) of the fixed Galois test on the complete ordinary orbits from Section 1. Its left side is killed by $l$ since $\gamma$ fixes $l$. This proves vanishing for every nonsplit torus element of norm $w\bmod q$. The perfect pairing on complementary determinant degrees gives zero in $A$ itself. Chebotarev in the common finite normal closure now proves (2) for all the asserted Galois elements.

The product in (2) preserves each old Weil pairing component because $\det D=\chi_M(\gamma)$. The diagonal changes $\operatorname{diag}(1,u)$ for $u\in(\mathbf Z/M)^\times$ permute those components transitively and commute with both operations. Their component traces are equal. There are $\varphi(M)$ components, a unit modulo $p$ since $p>11$. This proves the single-component version.

Over $\Gamma$ one may use the cocycle of all division-point differences before applying $l$. Use the commutative square-zero ring
$$
                       A_V=A\oplus(A\otimes_k V)
$$
with product of any two elements of the second summand zero. Formula (3) of the fixed Galois test then works with the angular map applied in each vector coordinate. The cohomology is again projective and specializes to that for each $l$ by change of coefficients, since only one cohomology degree occurs. Applying (2) to both coordinates proves the vector assertion. In particular for any fixed $D$ of determinant one as in (1) and any one component, the degree-one part of the trace of $u_{D^{-1}}^*\gamma$ vanishes for **all** $\gamma\in\Gamma$.

## 3. A necessary inner derivation on an isolated isotypic summand

Pass to any residue field of $A$ and extend the coefficient field to an algebraic closure, still denoted $k$. Use a single old pairing component. Let $W$ be the undeformed cohomology there and $\sigma$ its representation of $\Gamma$. Put $D'=u_{D^{-1}}^*$ on that space. Choose a trivialization of the square-zero lift of $W$ making $D'$ constant. This is possible since its order is prime to $p$: take lifts of a basis in each eigenspace using the character projections. In such bases write the deformed action as
$$
                        \sigma(\gamma)+\delta(\gamma),
                \qquad \delta(\gamma)\in\operatorname{End}_k W\otimes V .
$$
On $k[\Gamma]$ this gives the derivation law
$$
                   \delta(xy)=\delta(x)\sigma(y)+\sigma(x)\delta(y),
          \qquad \operatorname{Tr}_W(D'\delta(x))=0.                 \tag{4}
$$
The last equality follows by linearity from (2). Both maps commute with $D'$.

Suppose $W$ has a direct isotypic summand $S\otimes P$ with $S$ absolutely simple, $\Gamma$ trivial on the multiplicity space $P$, and with **no** composition factor $S$ in the complement $W'$. There is no semisimplicity assumption on $W'$. The two summands are preserved by $D'$ and its first block is $1\otimes d_P$. Write
$$
                   \Delta(x)=\operatorname{Tr}_{P}
                    \big((1\otimes d_P)\,\delta(x)_{S\otimes P,S\otimes P}\big)
                                          \in\operatorname{End}_k S\otimes V .
$$
Then the vanishing hypothesis forces
$$
             \boxed{\quad
                      \Delta(x)=B\sigma_S(x)-\sigma_S(x)B
                  \quad\text{for some } B\in\operatorname{End}_k S\otimes V .
                     \quad}                                        \tag{5}
$$

Indeed the image of the group algebra on $W$ contains the projector onto this summand. The kernel on $W'$ must act nontrivially on $S$: otherwise $S$ would be a simple module for the image algebra on $W'$, whose faithful module $W'$ contains each of its simple modules as a composition factor. The latter follows by applying a primitive idempotent above each simple factor of the semisimple quotient. The image of that kernel on $S$ is then the entire matrix algebra by simplicity and the density theorem. Choose $e\in k[\Gamma]$ acting by the desired projector. For $x$ in the kernel on $S$, $\sigma(exe)=0$ everywhere and the first diagonal block of $\delta(exe)$ equals that of $\delta(x)$ by (4). Apply (4) to $exey$ with $y$ acting arbitrarily on $S$ and by zero on $W'$. One gets $\operatorname{Tr}_S(\Delta(x)\sigma_S(y))=0$, hence $\Delta(x)=0$. Thus $\Delta$ factors through $\operatorname{End}_k S$, and it is a derivation there by the first equation of (4). Derivations of a full matrix algebra into its regular bimodule are inner, coordinate by coordinate in $V$. This proves (5).

Equivalently $\gamma\mapsto\Delta(\gamma)\sigma_S(\gamma)^{-1}$ has zero class in $H^1(\Gamma,\operatorname{End} S\otimes V)$. Changing the trivialization alters the displayed derivation by an inner one. For multiplicity one the factor $d_P$ is a nonzero scalar, so this condition tests the actual self-extension component. Neither the existence of a suitable summand with nonzero class nor the nonvanishing of the full arithmetic trace is asserted here.

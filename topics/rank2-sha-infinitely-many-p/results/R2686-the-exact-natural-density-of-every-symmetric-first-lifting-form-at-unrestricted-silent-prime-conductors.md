# R2686 — The exact natural density of every symmetric first lifting form at unrestricted silent prime conductors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-natural-density-of-every-symmetric-first-lifting-form-at-unrestricted-silent-prime-conductors.md)。以下保留全部证明正文。

# The exact natural density of every symmetric first lifting form at unrestricted silent prime conductors

Use the fixed elliptic curve $E/\mathbb Q$ of R2 of conductor $389$. Let $p\ge5$ be sufficiently large, $V=E[p]$, $S=\operatorname{Sel}_p(E/\mathbb Q)$ and $s=\dim S$. Fix $n\ge1$. For a good prime $q\equiv1\bmod p^n$, call $q$ silent if $\operatorname{Fr}_q-1$ is invertible on $V$. Let $L_i\subset\mathbb Q(\mu_q)$ be the degree-$p^i$ subfield, $A_i$ its adjacent faithful trace kernel, $C_i$ its full trace kernel, and $\pi_i=\zeta_{p^i}-1$, as in R2678 and R2682.

Orient a silent $q$ by a place over $q$ of $\mathbb Q(\mu_p)$, using a fixed primitive $\zeta_p$ to read its $p$th power residue character. Write $B_q$ for the first lifting pairing in this normalization, choosing either consistent reciprocity sign. For every silent $q$ outside a finite set, the usual $\pi_i$-Selmer group is $S$ and the $\pi_i^2$ lifting image is $\operatorname{rad} B_q$, simultaneously for every $i\le n$. Among **all** the oriented silent primes in the progression, $B_q$ is exactly uniform on the space of symmetric bilinear forms on $S$. This is natural prime density with $p,n$ fixed. No splitting at $p$, at $389$, or at auxiliary test primes is imposed.

Put $P_0=1$ and
$$
                P_j=\prod_{b=1}^{\lceil j/2\rceil}(1-p^{-(2b-1)}).
$$
The following consequences are independent of orientation and are statements about rational primes.

1. Conditional on silence, the density of $\dim\operatorname{rad}B_q=k$ is
   $$
      {s\brack k}_p\,
      p^{(s-k)(s-k+1)/2-s(s+1)/2}P_{s-k} .
      \tag{1}
   $$
   Thus the exact relative density among $q\equiv1\bmod p^n$ of **silence together with** the simultaneous elementary faithful group and stable point conclusions of R2678 is
   $$
                        \left(1-\frac p{p^2-1}\right)P_s .
      \tag{2}
   $$
   At these primes every $\Sha(A_i)[p^\infty]\simeq\mathbb F_p^s$ with $\pi_i$ acting by zero, and $E(L_i)=E(\mathbb Q)$. The factor in (2) tends to one as $p\to\infty$, uniformly in the unknown $s$ and the prescribed $n$, as a statement about the successive natural densities. No uniform error term in the conductor cutoff is asserted.
2. The entire conclusions of R2682 on the usual groups in $L_i$ and on $\Sha(C_i)[p^\infty]\simeq(\mathbb Z/p^i)^s$ hold on the same set. Put $R=\operatorname{rank}E(\mathbb Q)$, $d=\operatorname{corank}\Sha(E/\mathbb Q)[p^\infty]_{\rm div}$ and $f=s-R-d$. Let $M\subset Z\subset S$ be the point Kummer space and the image of the full inverse-limit $p$-Selmer group modulo $p$. They have dimensions $R$ and $R+d$. Conditional on silence, the exact density for $B_q$ to be nondegenerate on $M$, on $Z$ and on $S$ is
   $$
                                 P_R P_d P_f .                       \tag{3}
   $$
   In the actual symmetric augmentation-kernel pairing of R2682, the point and inverse-limit summands are then unimodular at **every** level. There is an orthogonal decomposition of $\Sha(C_i)[p^\infty]$ into free $\mathbb Z/p^i$-summands of ranks $R,d,f$. The first is the original point Kummer subgroup. Together the first two form the full image of the original inverse-limit Selmer group. The cyclic action fixes both pointwise, and the decompositions are compatible under the adjacent traces.

The first step at one silent prime and prescribed splitting was proved in R2678. Here the unramified twist at the residue characteristic, the full silent Frobenius set, and equality of natural densities enter the argument. The proof uses no conjecture about finiteness of the original group.

## Old places without imposed splitting

Let $\Sigma=\{p,389,\infty\}$. Every $x\in S$ has a cocycle representative on $G_{\mathbb Q,\Sigma}$, the Galois group unramified outside $\Sigma$. Indeed outside it inertia acts trivially on $V$ and the unramified local condition makes the cocycle itself zero on inertia. Choose representatives linearly in $x$. The global cup $e(x\cup t)$, with the alternating Weil pairing $e$, is a coboundary already on this restricted Galois group. It is locally zero at $\Sigma$ by isotropy. By restricted Poitou–Tate its possible local-global kernel in $H^2(G_{\mathbb Q,\Sigma},\mu_p)$ is dual to the kernel of localization of $H^1(G_{\mathbb Q,\Sigma},\mathbb F_p)$ at $\Sigma$. Such a character would be everywhere unramified and hence trivial by the class number of $\mathbb Q$. We can therefore take bilinear continuous governing cochains on $G_{\mathbb Q,\Sigma}$ satisfying
$$
     df_{x,t}=e(x\cup t),\qquad
     f_{x,t}(h)-f_{t,x}(h)=-e(x(h),t(h)).
      \tag{4}
$$
The second normalization is obtained exactly as in R2678. We will adjust the symmetric entries by global Kummer cocycles, still on $G_{\mathbb Q,\Sigma}$.

At the bad prime $v=389$, $H^0(\mathbb Q_v,V)$ and its dual counterpart vanish for large $p$. For example by Tate uniformization for the multiplicative curve, away from divisors of the valuation of the Tate parameter the inertia invariants are a line on which Frobenius acts as $v$ times the split/nonsplit sign. Exclude the finite divisors of $v^2-1$. This also follows from the finiteness of the torsion prime to the residue characteristic in $E(\mathbb Q_v)$ and the self-duality of $V$. The local Euler characteristic now gives vanishing in every cohomological degree up to two. The same holds for any successive extension of copies of $V$. No condition on the unramified local character is necessary.

At $p$ all $L_i/\mathbb Q$ are unramified. Over $\mathbb Z_p$ the faithful trace twist is a good abelian scheme, split after the unramified base change. Its $\pi_i$-kernel is the original finite flat $E[p]$. Indeed the Tate lattice of the permutation twist is the free cyclotomic lattice and its reduction at $\pi_i$ has trivial twisting action. Equivalently, on the finite flat group schemes one can perform the lattice calculation after the unramified splitting extension and descend the residual group with its trivial twisting action. At level two the finite flat group scheme is the unramified twist of $E[p]^2$ with action
$$
                  h(u,v)=(hu,hv+\chi(h)hu),
      \tag{5}
$$
where $\chi$ is the additive exponent of the primitive character modulo $p$; the reduction of $\zeta_{p^i}^{a}$ is $1+a\pi_i\bmod\pi_i^2$. This calculation is valid on group schemes, since over the unramified splitting ring the lattice quotient by $\pi_i^2$ is free of rank two over $\mathbb F_p$, and the changes of basis are integral on the $p$-torsion. For either level the image of flat $H^1(\mathbb Z_p,-)$ is the Kummer condition: the Kummer sequence of good abelian schemes has $H^1(\mathbb Z_p,\mathcal A_i)=0$ by smoothness and Lang's theorem. In particular the residual condition is the usual finite condition even for supersingular $p$.

Locally write $\chi=a\,u_v$, with $u_v$ the additive unramified character taking Frobenius to one. For each $x$ choose a finite lift $(x,y_{v,x})$ of its local cocycle for $a=1$, linearly in $x$. Such a lift exists because on Kummer point quotients the local level-two to level-one map is the surjective reduction modulo $\pi_i$. To apply this reasoning to $u_v$ itself one can take an unramified cyclic extension of local degree $p$ at $p$ and its faithful trace twist; the two-step group scheme is exactly (5) with $a=1$. Changing a lifted local coboundary allows the projection to be the chosen cocycle. For any $a$ a finite lift is $(x,a y_{v,x})$: for $a\ne0$ the change in the second coordinate is an isomorphism of the unramified finite flat twists, and for $a=0$ use the constant summand. At $389$ the same choices work using vanishing of local cohomology, or taking the lift of a coboundary. Outside $\Sigma,q$ both levels have the unramified Kummer condition, and a local unramified lift exists. At a silent $q$, invariants and dual invariants of $V$ vanish, so its local cohomology is zero and likewise for every higher $\pi_i$-power level by devissage.

## Removal of all old local terms

Choose a Frobenius representative at $q$ on which all $x$ vanish; the construction below shows how to normalize a representative for **any** silent Frobenius. On its decomposition group the old cocycles then vanish literally, and the finite local lift may be taken to be zero. As in R2678, the global equation $dy=-\chi\cup x$ has a solution by local solvability and $\Sha^2(\mathbb Q,V)=0$. Poitou–Tate writes the obstruction for the chosen $x$ to have a usual level-two lift as pairing against all $t\in S$ by
$$
  \sum_v \operatorname{inv}_v\left(\chi\cup f_{x,t}-e(y_{v,x}^{\chi}\cup t)\right).
      \tag{6}
$$
The varying local lift is denoted by $y_{v,x}^{\chi}$. This follows by subtracting the global two-cocycle $e(y\cup t)-\chi\cup f_{x,t}$ from the local defect sum. The tests use the bottom usual local conditions because the inverse image of each level-two Kummer subgroup under the bottom injection is exactly the level-one Kummer subgroup. All terms outside $\Sigma,q$ are unramified and hence vanish. At the finite old places the summand in (6) is $a$ times a fixed bilinear form $J_v(x,t)$, using the choices for $u_v$ above.

Each $J_v$ is symmetric. To see the sign explicitly, put
$$
 e_2((u,v),(w,z))=e(v,w)-e(u,z).
$$
This is a symmetric equivariant pairing for (5) with values in $\mu_p$. At $p$ it is a morphism of finite flat group schemes after tensoring the two arguments as flat sheaves, as is seen after the unramified splitting base change and by descent. Thus the local cup of two finite lifts using $e_2$ is zero in the local Brauer group, since it comes from $H^2_{\rm fl}(\mathbb Z_p,\mu_p)=0$. At $389$ both lift classes are zero. For a direct cochain verification, set $y_x=y_{v,x}$, $y_t=y_{v,t}$ for $u=u_v$. Use $dy_t=-u\cup t$ and (4). The difference of the two local expressions
$$
      (u\cup f_{x,t}-e(y_x\cup t))-
      (u\cup f_{t,x}-e(y_t\cup x))
$$
is $-e_2((x,y_x)\cup(t,y_t))$ plus the coboundary of the one-cochain $h\mapsto e(x(h),y_t(h))$. This follows by expanding (5); in particular the action in the second coordinate contributes the term $u(g)e(x(g),g t(h))$. Taking invariants gives the claimed symmetry.

For an unramified $u_v$ the local functional on $H^1(\mathbb Q_v,\mu_p)$ given by cup with $u_v$ and the invariant map is a nonzero constant times the valuation modulo $p$, by local reciprocity. This holds at $v=p$ as well. For each symmetric basis entry add to $f_{x,t}$ a Kummer cocycle for a rational number
$$
                         p^{m_p(x,t)}389^{m_{389}(x,t)}
$$
with the two exponents chosen modulo $p$ so that the contribution $J_v$ is canceled at the respective places. These two conditions are independent by their valuations. Take the same cocycle on the transpose entry and extend bilinearly. The correction still factors through $G_{\mathbb Q,\Sigma}$, and preserves (4). With these once-for-all cochains only the place $q$ contributes to (6).

To fix the normalization, identify the residue copy of $\mu_p$ at the chosen place by $\zeta_p$. Read the additive character on units modulo $q$ by $a^{(q-1)/p}=\zeta_p^{\,\chi(a)}$ in the residue field, with the chosen cyclotomic reciprocity convention. At $q$, $f_{x,t}$ is an unramified cocycle. The local invariant of its cup with the tame character is, up to one fixed sign, the $\zeta_p$-coordinate of its value on arithmetic Frobenius. Indeed a unit representing its unramified Kummer class has $p$th power residue symbol equal to that very value, and its cyclotomic reciprocity action on inertia uses the same residue character, up to inversion. Therefore the normalized matrix is
$$
                     B_q(x,t)=\pm\log_{\zeta_p} f_{x,t}(\gamma)
      \tag{7}
$$
for the normalized Frobenius $\gamma$. Formula (4) makes (7) symmetric. All depths use the same exponent character with compatible generators, and replacing it by any nonzero multiple rescales the form.

## Counting normalized Frobenius elements

Let $K=\mathbb Q(V)$, $K_n=K\mathbb Q(\mu_{p^n})$, and let $\Gamma$ be a finite Galois quotient containing $K_n$ and all of the cocycles and the corrected cochains in (4). Such a quotient exists by continuity and finiteness of the targets. The restriction of the joint evaluation $x(h)$ to $G_{K_n}$ fills $\operatorname{Hom}(S,V)$. As in R2678 this follows first over $K$ by absolute irreducibility, the matrix algebra of the residual representation, and the vanishing of inflated classes by $-I$. The cyclotomic extension from $K$ to $K_n$ cannot reduce the image: its Galois group has trivial conjugation by a lift of $-I$ whereas the joint evaluation module has minus action. Here $\operatorname{Gal}(K_n/\mathbb Q(\mu_{p^n}))=\mathrm{SL}_2(\mathbb F_p)$, since the maximal abelian subextension of $K/\mathbb Q$ is the determinant field $\mathbb Q(\mu_p)$ for large $p$.

Fix $g\in\mathrm{SL}_2(\mathbb F_p)$ with $1-g$ invertible. In the fiber above $g$ over $\mathbb Q(\mu_{p^n})$, conjugation by an element $h$ of $G_{K_n}$ having joint row $Y$ changes any joint row $X$ to $X+(1-g)Y$. Thus conjugation moves each row fiber bijectively onto the zero-row fiber. In particular every silent prime in the progression has a normalized representative, with the chosen cyclotomic orientation kept fixed.

On the zero-row fiber, (7) is uniform over all symmetric matrices. For $h_1,h_2\in G_{K_n}$ the commutator has zero row, fixes all displayed coefficient fields and changes $f_{x,t}$ by
$$
           -e(x(h_1),t(h_2))+e(x(h_2),t(h_1)).
$$
This is the commutator computation from (4). Prescribing the two rows on distinct basis vectors gives each elementary symmetric off-diagonal matrix. Prescribing them on a single basis vector gives each diagonal value via $-2e(v,w)$. Left multiplication by products of these commutators bijects any matrix fiber in the zero-row set onto any other: their coefficients act trivially, their rows vanish, and their $f$ values add. This proves exact uniform counts, independently of the possibly nontrivial abelian portions of the governing cochains.

For completeness, if two normalized representatives are conjugate by $h$, then $x(h)=0$ for every $x$ since their rows vanish and $1-hgh^{-1}$ is invertible. Formula (4), the vanishing rows and determinant one of the two Frobenius representatives show that their matrices differ by multiplication by $\det(h)$, the action of $h$ on $\mu_p$. Thus the matrix is well defined after choosing the oriented cyclotomic place. The natural density statement follows by Chebotarev over $\mathbb Q(\mu_{p^n})$; its primes of residue degree greater than one over $\mathbb Q$ have density zero. Giving an orientation in $\mathbb Q(\mu_p)$ instead counts each with the same further multiplicity. For rational primes, events invariant under scalar change have the same relative counts.

In $\mathrm{SL}_2(\mathbb F_p)$ precisely $p^2$ elements have eigenvalue one. For example write such a matrix $I+N$ with $N^2=0$. Besides zero there is one choice of kernel line for $N$, which must also be its image, and then $p-1$ nonzero maps from the quotient onto that line. The fraction of silent elements is consequently $1-p/(p^2-1)$. A uniform symmetric matrix on a $j$-space is invertible with probability $P_j$. One direct count uses row and column operations by congruence. Write a symmetric matrix in a first coordinate and its complement. If the first diagonal entry is nonzero, the Schur complement is uniform of size $j-1$. If that entry is zero but its off-diagonal row is nonzero, choose a basis on the complement in which the row is $(1,0,\dots,0)$; the first two coordinates make a nondegenerate plane, and eliminating it leaves a uniform symmetric matrix of size $j-2$. Otherwise the first basis vector is in the radical. This gives
$$
        P_j=(1-p^{-1})P_{j-1}
              +p^{-1}(1-p^{-(j-1)})P_{j-2}
           \quad(j\ge2),\qquad P_1=1-p^{-1}.
$$
The stated product satisfies the recursion. A matrix with given $k$-dimensional radical is precisely the pullback of a nondegenerate symmetric form on the quotient, giving (1) by counting subspaces. In particular $1-P_s\le\sum_{b\ge1}p^{-(2b-1)}=p/(p^2-1)$. This gives the uniform limiting assertion for (2).

## The actual usual groups, the point flag and the integral pairings

For a silent prime with nondegenerate form, the argument of R2678, (1)–(2), gives the entire $\pi_i^\infty$-Selmer group and $\Sha(A_i)[p^\infty]$, free of dimension $s$ over the residue field with zero $\pi_i$ action. Hence the ranks of $E(L_i)$ do not grow. The abelian torsion of the fixed non-CM curve is finite by open adelic image; outside the finitely many primes ramified in its field of definition, the totally ramified conductor-$q$ field has no intersection with that torsion field. Therefore its torsion-free point group is exactly the original one. Conversely, if points are stable and the faithful $p$-primary group is of this elementary type with $\pi_i$ acting by zero, the lifting image (already at $i=1$) is zero. This gives equality for the compound event in (2).

We verify that R2682 applies without old splitting. At $p$ all the integral trace sequences are sequences of good abelian schemes with connected kernel, split over an unramified extension; smoothness, Lang and Hensel give local point surjectivity. This includes the adjacent trace on full kernels. The residual identification for $(g-1):C_i\to C_i$ is the global diagonal $E[p^i]$ as finite flat group scheme over $\mathbb Z_p$. Indeed it is the diagonal subgroup after passage to the unramified splitting ring and the permutation twist fixes it pointwise on the coordinate factor. Its Kummer condition is the ordinary local $p^i$-condition by flat cohomology. At $389$, inertia invariants of $V$ have Frobenius eigenvalue different from one also after any unramified extension of $p$-power degree, since that eigenvalue modulo $p$ lies in $\mathbb F_p^\times$. Thus local $E$-points have trivial $p$-completion in all those fields. For the trace kernels also the local $p$-torsion vanishes: the tensor product of $V$ with the residual permutation or trace lattice has a filtration with pieces $V$, since the twisting group is a $p$-group in characteristic $p$. This gives zero invariants and local cohomology, and hence trivial local $p$-completions. At the silent $q$, $\operatorname{Fr}_q-1$ is invertible on every $E[p^i]$, sufficient for the same locally trivial completions as in R2682. All other finite places are unramified and good. These are all local norm and isogeny calculations used there. Hence all its full-group and transfer conclusions follow.

We give details identifying the pairing on the point flag. At $i=1$, $A_1=C_1$ and its entire elementary $\Sha[p^\infty]$ identifies with $S$ by the residual Kummer map and (2) of R2678. Under the skew integral isomorphism $u_1=g-g^{-1}:C_1^\vee\to C_1$, the symmetric Cassels–Tate pairing in R2682 identifies, up to a unit, with (6). Indeed the exact isogeny sequence for $\pi_1^2$ induces on the two prime-element Selmer groups the pullback of the classical Cassels–Tate pairing. In its local lift formula the differences of one global lift and local Kummer lifts are paired with the second residual cocycle by the isogeny Weil pairing, which is exactly (6) before subtraction of the global two-cocycle. This is the isogeny construction of Morgan–Smith, §6.1. On the dual side $(g-1)^\vee$ corresponds to $g^{-1}-1$, a unit multiple of $g-1$, and $u_1$ is an integral isomorphism from the dual variety. Its identification of the residual $V$ with its Cartier dual changes the standard Weil pairing by a scalar in $\mathbb F_p^\times$ by absolute irreducibility. This proves the claimed equivalence of restrictions, including for point classes.

For $i>1$ identify the $p^{-i}\mathbb Z_p/\mathbb Z_p$ values of the pairing with $\mathbb Z/p^i$. By R2682 (8) the induced form modulo $p$ on $H_i/pH_i$ is the pairing on $H_1$. For the first two submodules let $M_i$ be the image of $E(\mathbb Q)/p^i$ and let $Z_i$ be the image of the full inverse-limit Selmer group in $H_i[g-1]=\operatorname{Sel}_{p^i}(E/\mathbb Q)$. They are free of ranks $R$ and $R+d$, and reduction gives precisely $M$ and $Z$ because the traces on the fixed diagonal torsion are multiplication by $p$. The freeness and injectivity follow, for example, from the maximal divisible subgroup of the infinite discrete Selmer group and the absence of global $p$-torsion. Both free submodules are primitive in the containing module, since over $\mathbb Z/p^i$ an injective map from a free module is split. If the restrictions to $M,Z,S$ are nondegenerate, their lifts to all three terms over $\mathbb Z/p^i$ are unimodular by reduction. Orthogonal projection yields the decomposition
$$
                 H_i=M_i\ \perp\ (Z_i\cap M_i^\perp)\ \perp\ Z_i^\perp .
$$
Compatibility follows from the unimodular reduction identities, since these orthogonal summands then reduce surjectively. The first two are pointwise fixed by (2) of R2682. This gives the asserted Tate and rational point versions on the same actual fields.

Finally, block a uniform symmetric matrix along the fixed flag $M\subset Z\subset S$. Conditional on its first restriction being nondegenerate, the complement obtained by the Schur operation has independent uniform symmetric entries. Apply the same argument to $Z/M$ and then to $S/Z$. This proves (3) even if some dimensions are zero. It also shows that the original extra divisible directions, if present, can occur inside a unimodular fixed summand in this one-prime family. The density in (2) concerns faithful trace kernels and point stability. It does not give an upper bound for the unknown original $d$ across study primes.

Primary references: J. S. Milne, [*Arithmetic Duality Theorems*](https://www.jmilne.org/math/Books/ADTnot.pdf), I §§4–7, for restricted Poitou–Tate, local reciprocity and flat local Kummer conditions; A. Morgan and A. Smith, [*The Cassels–Tate pairing for finite Galois modules*](https://arxiv.org/abs/2103.08530), §6.1, for the isogeny pairing. For general twist-family statistics see A. Smith, [*The distribution of $\ell^\infty$-Selmer groups in degree $\ell$ twist families I*](https://arxiv.org/abs/2207.05674). Here the ordering is by one prime conductor, with an arbitrary prescribed cyclic depth and a fixed labeled bottom Selmer group.

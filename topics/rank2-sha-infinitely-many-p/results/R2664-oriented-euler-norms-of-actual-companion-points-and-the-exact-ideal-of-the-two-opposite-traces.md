# R2664 — Oriented Euler norms of actual companion points and the exact ideal of the two opposite traces

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-oriented-euler-norms-of-actual-companion-points-and-the-exact-ideal-of-the-two-opposite-traces.md)。以下保留全部证明正文。

# Oriented Euler norms of actual companion points and the exact ideal of the two opposite traces

Let $A,B,C$ be the CM curves $y^2=x^3+a$ with $a=225,2025,25$, respectively, over $K=\mathbf Q(\sqrt{-3})$. Use the old maps, full old sums and normalizations of [the two-source ring class system](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md). Let $p$ be sufficiently large for its fixed exclusions. At every prime $q$ of a finite set of good split rational conductors $S$, assume
$$
             6p\mid q-1,\qquad p\nmid\#B(\mathbf F_q)\#C(\mathbf F_q).       \tag{1}
$$
In particular this permits the original curve $A$ to have full residual torsion at $q$. Write $G_S=\prod_{q\in S}G_q$, $m_q=|G_q|=p^{v_p(q-1)}$, for the ring class $p$-group over $K$ of the indicated squarefree conductor times the old conductor. Denote the field by $L_S$. Put $\mathcal R=\mathcal O_K\otimes\mathbf Z_p$, and let $O$ be one completed coefficient component.

Independently for each $q$, mark one of its places in $K$. Let $\rho_q$ be the Frobenius there on the other group factors, lifted with trivial $q$-coordinate. Put $f_q=\psi_A(\mathfrak q)$, $g_q=\bar f_q$, and let $\delta_q$ be the cubic scalar with $f_{C,q}=\bar\delta_q f_q$ and $f_{B,q}=\delta_q f_q$. Thus $f_q g_q=q$. Reversing the marking conjugates the coefficients and inverts $\rho_q$.

**Theorem.** There exist explicitly modified points $V_S,V'_S$ on $B(L_S)$ with denominators prime to $p$, up to the fixed old normalization, such that $V_\emptyset=0$, $V'_\emptyset=Q=(-9,36)$ and
$$
 \begin{split}
 \operatorname{Tr}_q V_S&=(1-f_q\rho_q)V_{S-\{q\}},\\
 \operatorname{Tr}_q V'_S&=(1-f_{C,q}\rho_q)V'_{S-\{q\}}.                \tag{2}
 \end{split}
$$
Here the group-ring factors act on actual points of the lower field. The exchanged point freely generates $B(L_S)\otimes\mathbf Z_p$ over $\mathcal R[G_S]$. Its point quotient $\Xi_S$ defined by $V_S=\Xi_S V'_S$ satisfies
$$
       (\Xi_S\Xi_S^\dagger)=(Z_{A,S}^{-})                                \tag{3}
$$
on every component with the marked coefficient extension of [the integral Robert comparison, §2](../notes/2026-12-11-the-exact-usual-primary-in-the-first-split-coefficient-of-the-actual-companion-quotient.md). Here $Z_{A,S}^{-}$ is the genuine angular Robert array with both conductor factors deleted, and $\dagger$ conjugates CM coefficients and inverts group elements. Thus a separate Euler direction can be selected at every conductor on the point side while recovering both marked Euler deletions in the product. Equations (2) and (3) also hold on compatible group quotients by projection of the point coordinates and trace of the points.

## Actual lower-point corrections

For $D=C,A$ let $U^D_S$ denote the raw point on $B$ from the indicated source. Dropping a coordinate from its field multiplies the lower raw point by
$$
                   H_D=f_D+g_D-t_D-t_D^{-1},\qquad
                   t_C=\delta\rho,\quad t_A=\bar\delta\rho .              \tag{4}
$$
We suppress $q$ on the right. These are the two horizontal-branch formulas of the ring class system; their proof uses the split isogeny graph before imposing the previous residual conditions. The proof there of counterpart point freeness extends under (1). The local residual $H^1$ for $B$ and $C$ over $K$ vanishes at both places above each new prime by (1), determinant $q=1\bmod p$ and local duality. The same old local conditions therefore give invariant Selmer groups $(\mathcal R/p)Q$ and zero, respectively. The base norm multiplier of $U^A_S$ is $\prod_q(a_q(A)-\delta_q-\bar\delta_q)$, a unit. Indeed if a factor vanishes modulo a place over $p$, the two residual roots $f_q,g_q$ are $\delta_q,\bar\delta_q$. In one ordering $B$ then has residual eigenvalue one and in the other $C$ does. This includes $\delta_q=1$. The two independent norm vectors of $U^A_S,\sqrt{-3}U^A_S$ give two full regular residual copies; dual Nakayama bounds the dimension of the entire residual module by its invariant dimension times $|G_S|$. Kummer and absence of residual torsion give
$$
 B(L_S)\otimes\mathbf Z_p=\mathcal R[G_S]U^A_S
 \quad\text{freely},\qquad \Sha(B/L_S)[p^\infty]=0.
$$
The same invariant test gives $\operatorname{Sel}_p(C/L_S)=0$. No invertibility of $H_C$ has been used.

For each $D$, form the point
$$
 \widehat U^D_S=
    \sum_{J\subseteq S}(-1)^{|J|}
       \left(\prod_{q\in J}\frac{q-1}{m_q}\,t_{D,q}\right)
                  \operatorname{inc}_{S-J}^S U^D_{S-J}.                  \tag{5}
$$
The inclusion is the actual inclusion of lower-field points. On an included point each group operator acts by its restriction to the smaller field. All the coefficients $(q-1)/m_q$ are integers. In the trace dropping $q$, pair the term indexed by $J$ not containing $q$ with the term indexed by $J\cup\{q\}$. The first trace multiplies by $H_{D,q}$ on that lower point by (4); the second multiplies by $m_q$ since the point is already downstairs. All other translations commute and restrict to the same operators in both terms. Therefore
$$
              \operatorname{Tr}_q\widehat U^D_S
                  =(H_{D,q}-(q-1)t_{D,q})\widehat U^D_{S-\{q\}}.         \tag{6}
$$

The corrected multiplier factors over the two actual Frobenius roots,
$$
 H_D-(q-1)t_D=-t_D^{-1}(1-f_D t_D)(1-g_D t_D).
$$
For source $C$, it is $c_{C,q}(1-f_q\rho_q)$, and for source $A$ it is $c_{A,q}(1-f_{C,q}\rho_q)$, with
$$
 c_{C,q}=-(\delta_q\rho_q)^{-1}(1-\bar\delta_q g_q\rho_q),
 \qquad
 c_{A,q}=-(\bar\delta_q\rho_q)^{-1}(1-\bar\delta_q g_q\rho_q).
$$
The common factor has unit augmentation at both coefficient places by (1), since $\bar\delta_q g_q$ is the conjugate $B$ root. Thus both $c$'s are units in the entire group ring. They are also invertible over $K[G_S]$: the complex absolute value of the root is $\sqrt q$, whereas the group labels have finite order. The inverse has coefficients integral at the places over $p$ by the unit assertion. Hence
$$
 V_S=\left(\prod_{q\in S}c_{C,q}^{-1}\right)\widehat U^C_S,\qquad
 V'_S=\left(\prod_{q\in S}c_{A,q}^{-1}\right)\widehat U^A_S
$$
are genuine points with the stated denominators. Lifts with trivial own coordinate ensure that the other units project compatibly with forgetting $q$. This proves (2). The norm to the base of $V'_S$ is $\prod_{q\in S}(1-f_{C,q})Q$, a unit times $Q$. In the raw free point module an element with this base norm has unit coefficient: its augmentation is a unit, and every group ring component is local. Thus $V'_S$ freely generates as asserted. Restricting the coordinate tame groups to smaller $p$-power quotients by tracing both points, or projecting to any further joint quotient, preserves the group-ring coefficients in (2) on taking the corresponding relative traces.

## All missing-character branches

Consider first a character nontrivial at every $q$. All proper lower-level points in (5) project to zero. The quotient of the two inverse normalization products changes the raw point quotient on this character by $\prod_q c_{A,q}/c_{C,q}=\prod_q\delta_q^{-1}$, which has absolute value one. The primitive two-source height formula therefore gives
$$
        |\Xi_S(\chi)|^2
            =D_0\,L(\psi_A\chi,1)/L(\psi_C\chi,1).
$$
Its comparison at a primitive character uses the old maps, identical ramified local integrals, and nonzero exchanged point on that character. Those ingredients in the two-source formula use the split conductor and the free exchanged module, furnished here by (1). At the empty set the original numerator and marked central value both vanish.

When $q$ is missing from the character, (2) for the quotient gives exactly the factor
$$
                       \frac{1-f_q\rho_q}{1-f_{C,q}\rho_q}.
$$
The denominator is a group-ring unit by (1). Its product with its $\dagger$-conjugate agrees with $E_A/E_C$, where
$$
              E_D=(1-f_D\rho_q/q)(1-g_D\rho_q^{-1}/q).
$$
Indeed $(1-f_D\rho_q)(1-g_D\rho_q^{-1})=q E_D$ identically since $f_Dg_D=q$. The same successive computation applies to arbitrarily many missing letters, including letters at which $E_A$ is a nonunit. Multiplication by the raw $C$ array clears its unit denominator: its augmentation is a fixed algebraic central-value unit times the unit Euler deletions at $S$. The remaining period normalization, Betti translates, smoothing factors and study factors are the units of the integral Robert comparison, with fixed choices throughout; only the conductor factors displayed above vary by missing letters. Fourier inversion at every character proves (3). This construction supplies a pair of actual point coordinates for the norm expression including exceptional $A$ places, without dividing by $E_A$.

## The ideal of both opposite traces

Fix all markings at an old set $T$ and put $G=G_T$ or any of its quotients. Add a fresh $q$ satisfying (1). Use both markings there while leaving all old markings fixed. In $O[G]$, the two actual projections of the new quotients generate precisely
$$
                     (1-f_q\rho_q,\ q-1)\,(\Xi_T).                  \tag{7}
$$
The two denominators from $C$ are units, and the two numerators are $1-f_q\rho_q$ and $1-g_q\rho_q^{-1}$. Their relation
$$
   (1-f_q\rho_q)+f_q\rho_q(1-g_q\rho_q^{-1})=1-q
$$
gives (7), since $f_q\rho_q$ is a $p$-adic unit. On the actual points $V_T$ the same coefficient ideal occurs already before dividing by the exchanged generator. For a set $M$ of missing new letters all of its $2^{|M|}$ independently oriented projections have joint ideal
$$
                 (\Xi_T)\prod_{q\in M}(1-f_q\rho_q,\ q-1).          \tag{8}
$$
This follows from (2) by projection of the Frobenius labels to $G$ and distributivity of ideal multiplication. The empty numerator at $T=\emptyset$ is allowed.

The cost of one factor in (7) can be read exactly on the old group. For $e=\operatorname{ord}_G(\rho_q)$,
$$
 \frac{O[G]}{(1-f_q\rho_q,\ q-1)}
    \simeq\left(O/(q-1,f_q^e-1)\right)^{[G:\langle\rho_q\rangle]}
          \quad\text{as }O\text{-modules}.                           \tag{9}
$$
Translate a coefficient basis of the cyclic subgroup algebra by coset representatives. In each block the new relation evaluates the cyclic variable at $f_q^{-1}$, and the only remaining relations on $O$ are $q-1$ and $f_q^e-1$. This proves (9), without a condition that the old field split at $q$. At a full residual $A$ prime with $\rho_q=1$ the exact extra scalar ideal is $(1-f_q,q-1)$ at the prescribed coefficient place. At a general old Frobenius it imposes a single specified eigenvalue modulo this explicit prime-power cost. Equations (7) and (8) also exhibit the remaining global restriction: each oriented trace on the old common target still contains the old point quotient. The prescribed Frobenius directions alone do not establish nonzero first coefficients at infinitely many study primes.

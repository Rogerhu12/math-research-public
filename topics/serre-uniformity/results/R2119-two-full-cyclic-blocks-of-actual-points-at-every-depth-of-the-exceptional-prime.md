# Two full cyclic blocks of actual points at every depth of the exceptional prime

Let $(E,p)$ be an actual non-CM exceptional pair for sufficiently large $p$ and assume that $E$ has good reduction at $p$ up to a quadratic twist. Use the twist with good reduction throughout. Take an auxiliary prime $r>p$ of good reduction with full mod-$r$ image,
$$
                  r\not\equiv\pm1\bmod p,\qquad v_p(r^{p-1}-1)=1.
$$
Use the integral summands $W_j$ of [the last-edge saturation theorem](R2119-a-saturated-actual-eisenstein-submodule-at-every-deep-line-conductor.md), including $W_1$ the augmentation kernel. Write $J_r$ for the Jacobian of the normalized product $X_{\rm ns}^+(p)\times_{X(1)}X_0(r)$, and $\mathfrak m$ for the fundamental Eisenstein component as in [the rank-two model theorem](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md). Put
$$
        H_{m+1,N}=\mathbf Q(\mathbf P E[p^{m+1}],\mathbf P E[r^N]),
        \qquad d_m=(p-1)p^{m-1}.
$$

**Theorem.** For all $m,N\ge1$, the module
$$
       \big((J_r(H_{m+1,N})/{\rm tors})\otimes\mathbf Z_p\big)_{\mathfrak m}
$$
contains a $p$-saturated lattice of rank at least
$$
                 2d_m\sum_{j=1}^N\operatorname{rank}W_j
                   =2d_m\big((r+1)r^{N-1}-1\big).
$$
The lattice is generated using actual cyclic $p^m$ quotients followed by the indicated $r$-paths, their conjugates and integral linear combinations in the completed component. The reduction is detected by localization of full Kummer classes at the places above $p$. For each $W_j/p$ it contains two cyclic blocks of length $d_m$ under a generator of the wild projective inertia. No assumption on the global congruence kernels of the exceptional representation is made.

This is a simultaneous assertion for the indicated $j$ at **one** $m$. We do not add the lower bounds for different $m$.

## 1. The local projective tower

The good reduction is supersingular. Here we give the tower details that are needed beyond [the first cyclic derivative](R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth.md). Over $\mathbf Q_p$ the local action on $T_p E$ normalizes an integral unramified quadratic torus, with inertia acting in that torus. To recall the proof, use $V=H^1_{\rm et}(E_{\overline{\mathbf Q}_p},\mathbf Q_p)$ and the unramified quadratic character $\eta$. Crystalline comparison for good reduction identifies $D_{\rm cris}(V)$ with a two-dimensional filtered Frobenius module with $\varphi^2=-p$, since $a_p=0$, and one filtration line. Twisting by $\eta$ replaces $\varphi$ by $-\varphi$. For a generator $v$ of the filtration line, $v,\varphi v$ form a basis. The diagonal operator with entries $1,-1$ in this basis identifies the filtered modules. By full faithfulness this gives the self-twist, also on the dual representation. Here we use the crystalline comparison theorem and full faithfulness of $D_{\rm cris}$ on crystalline representations, as in Brinon–Conrad, [CMI Summer School notes on $p$-adic Hodge theory](https://math.stanford.edu/~conrad/papers/notes), §9 for the latter.

Scale the intertwiner on $T_p E$ to a primitive integral matrix. Modulo $p$ inertia acts irreducibly by the two fundamental characters of niveau two: equivalently the nonzero formal $p$-torsion parameters have order $1/(p^2-1)$ and their leading residues realize scalar multiplication by $\mathbf F_{p^2}^\times$. Thus the intertwiner is invertible, and its residue lies in the nonsplit Cartan and is nonscalar since Frobenius anticommutes with it. It generates an unramified quadratic order, proving the assertion.

In fact inertia surjects onto the units of this order modulo every $p^i$. A primitive $p^i$-torsion parameter has order
$$
                         1/\big((p^2-1)p^{2(i-1)}\big)
$$
by iteration of the supersingular multiplication series: the first unit coefficient is in degree $p^2$ and all lower ones are divisible by $p$. Its inertia orbit therefore has at least that denominator in size, the order of the entire unit group. Projectively the inertia group is cyclic of order $e_i=(p+1)p^{i-1}$, acting regularly on cyclic subgroups of order $p^i$.

Use a sufficiently large finite unramified base $K_0$ containing $\mathbf Q_{p^2}$, and put $K_i=K_0(\mathbf P E[p^i])$. We may arrange that these fields are totally ramified over $K_0$ through the finite levels under consideration, that $K_1$ contains $p^{1/(p+1)}$, and that $K_0$ contains the local $r^N$ data. Indeed the only extra projective action outside inertia is an unramified reflection. Write
$$
        S_i=(p^i-1)/(p-1),\qquad B_i=(p+1)S_i.
$$
Then $K_{i+1}/K_i$ has unique break $B_i$. To see this, local reciprocity over the unramified base maps the principal units onto the wild cyclic group, and $U_j=U_1^{p^{j-1}}$ for $j\ge1$ by the logarithm. Thus the positive upper jumps over $K_0$ are $1,\ldots,i$ by the conductor theorem of local class field theory. Conversion to lower numbering gives last break $(p+1)(1+p+\cdots+p^{i-1})$. Lower numbering passes to subgroups.

## 2. Actual points and the last wild trace

Choose a cyclic $p^m$-subgroup and denote the successive quotients by $E_i$ for $0\le i\le m$. The point of $E_m$ with a nonsplit-normalizer marking on $E_m[p]$ and with any specified $r$-line is defined over $H_{m+1,N}$ if the $r$-line is transported from $E$. Indeed the preimage of $E_m[p]$ is contained in $E[p^{m+1}]$ and a scalar acts as a scalar after quotient. Transport the marking also through the initial $r$-paths and use differences of sibling last edges of length $j$ for $1\le j\le N$. Projecting to the completed factor gives points denoted $A(w)$ for $w\in W_j$.

The $r$-group $G_N$ acts independently of the full projective $p^{m+1}$ field. The latter is solvable (normalizer followed by a $p$-group), and the only possible nontrivial solvable quotient of $G_N$ is the determinant square class, ramified at $r$, where $E$ is good. This is the same disjointness argument as for the first cyclic derivative. Thus the maps from $W_j$ are equivariant, and the $W_j/p$ are pairwise inequivalent absolutely irreducible modules, of dimension greater than one, for this prime-to-$p$ group.

Let $\tau$ generate the wild projective inertia group of order $p^m$ at a chosen $p$-place, $\sigma=\tau^{p^{m-1}}$. They fix the $r$-data. The element $\sigma$ acts by a nontrivial translation on $E_m[p]$ projectively: it fixes the reverse line, and permutes regularly the $p$ outward continuations since inertia acts regularly on the full paths. Consequently
$$
                         \sum_{i=0}^{p-1}\sigma^i A(w)=0.         \tag{1}
$$
This follows exactly from the unipotent trace in §3 of the first cyclic derivative. In the geometrically full $p$-level cover the corresponding pushforwards sum to zero on the fundamental cuspidal type, which has no invariants under this order-$p$ subgroup. This is an identity of homomorphisms on the degree-zero divisors after projection, integral because the homomorphism lattice injects after rationalization.

At the chosen place the multiplicative projection of the full Kummer class of $A(w)$ is the restriction from $K_m$ of the modular-unit class $\beta(w)$ on the unmarked $r$-edges of $E_m$. For each $j$ there is a $w$ for which a representative satisfies
$$
                            v_{K_m}(\beta(w)-1)=1.               \tag{2}
$$
Here and below valuations with field subscripts are integer-normalized. Indeed the Hasse parameter of $E_i$ has absolute valuation $1/e_i$ for $i\ge1$. The first quotient is treated in §1 of the first cyclic derivative. Inductively if the parameter has valuation $a=1/e_i$, the reverse line has the higher torsion valuation and the noncanonical lines have parameter valuation $a/(p(p-1))$ by the Newton polygon. The next quotient has derivative valuation $a/p$ and the dual has derivative valuation $1-a/p$. Composing in the order giving multiplication on the new target shows that its degree-$p$ coefficient has valuation $a/p$, since the dual reduces to an inseparable isogeny of degree $p$ and its lower coefficients are divisible by its derivative. Its kernel is precisely the new reverse line with higher valuation. This proves the induction. Prime-to-$p$ paths preserve the Hasse order. The logarithmic moment argument of §2 of the first cyclic derivative supplies a pair of allowed last edges with unit logarithmic differential. Hensel expansion at the unramified center gives (2) after removing the Teichmüller factor.

## 3. The additive break at arbitrary depth

Work at that place and put $K=K_m,\ L=K_{m+1},\ B=B_m,\ S=S_m,\ \Delta=\sigma-1$. Write
$$
     \mathcal A\xrightarrow{q}\mathcal B\xrightarrow{h}\mathcal A,
            \qquad hq=[p],\qquad \ker q=C=\mathbf F_p,\quad
                                    \ker h=\mu_p
$$
for the height-two formal factor and its isogenies on the generic fiber. The full residual module is denoted by $M$. As in §4 of the first cyclic derivative, the localized completion of the points is computed by this formal factor. The derivative orders of $q,h$ over $L$ are $(p-1)p^m,2p^m$. We freely use the elementary break formula of [the maximal-break calculation](R2119-a-maximal-break-additive-character-from-a-wild-cyclic-derivative.md), §1: if the kernel parameters have order $a$ over a field rationalizing the kernel and the image has order $k<pa$ prime to $p$, the preimage extension has break $pa-k$.

To compute multiplicative breaks first adjoin $\mu_p$, a tame extension of index $d_0=(p-1)/2$ at every level. In this paragraph divide breaks over the enlarged fields by $d_0$. For (2) the break over $K$ in this convention is
$$
             p e_m/(p-1)-1=B+2/(p-1).
$$
The break over $L$ is consequently $B+2p/(p-1)$ by the inverse Herbrand function for the step of break $B$. In particular the restriction is nonzero.

Represent the formal point $A=A(w)$ modulo $h\mathcal B(\mathfrak m_L)$ by $A_0$ with order $k$ prime to $p$ below $2p^{m+1}/(p-1)$. Indeed below this threshold any leading term at an order divisible by $p$ can be removed by the degree-$p$ term of $h$, using perfection of the residue field. Above it, the linear term permits inversion by Hensel; the threshold is nonintegral. These assertions use that the coefficients of degrees one through $p-1$ are divisible by the derivative. Thus the reduction process terminates, and the nonzero restriction excludes the invertible range. Comparing the break for $h$ with the preceding computation gives
$$
         k=2p^{m+1}/(p-1)-B-2p/(p-1)=p^m-1.
$$
This argument allows earlier terms of the **actual** point at orders divisible by $p$.

The difference $\Delta A_0$ has order $k+B=2pS$ by the break and $p\nmid k$. It has trivial $h$-Kummer projection since $\beta$ descends. Hence $\Delta A_0=hY_0$ with $Y_0$ of order $2S$ by the initial terms of $h$. Writing $A=A_0+hT$, we have
$$
                   \Delta A=hY,\qquad Y=Y_0+\Delta T,\qquad
                   v_L(Y)=2S
$$
because $v_L(\Delta T)\ge B+1>2S$. In particular the normalization did not change this leading order.

Successive orders on applying $\Delta$ to $Y$ are $2S+iB$ for $0\le i\le p-3$. Indeed the inputs are congruent to $2+i\bmod p$ and the increase is exactly $B$ whenever the input order is prime to $p$. Thus the class
$$
                   \Delta^{p-2}\kappa_p(A)
$$
is the image of the additive $q$-Kummer character of $\Delta^{p-3}Y$. Its break over $L$ is
$$
                    p^{m+1}-2S-(p-3)B=B+p .                    \tag{3}
$$
Here $\mu_p(L)$ is trivial, so the additive lift in $H^1(L,C)$ is unique. Any descent to $K$ has break $B+1$ by Herbrand, the maximum possible since $B+1=\lfloor p e_m/(p-1)\rfloor$.

Such a descent exists for all the $A(w)$ under consideration. Over the global field $H_{m+1,N}$ the class $\Delta^{p-2}\kappa_p(A(w))$ is invariant under $\sigma$ by (1) and has zero multiplicative projection. There are no global $p$-th roots of unity other than one by the local ramification indices. Its unique additive lift descends equivariantly on $W_j/p$ to the fixed field of $\langle\sigma\rangle$, by inflation-restriction: the two outer cohomology terms for this cyclic group carry trivial $G_N$ action. The chosen $\sigma$ belongs to the decomposition group. Localizing and extending the unramified base therefore gives the desired character $\delta_m$ of $K_m$.

## 4. Corestriction does not erase the leading character

We claim that $\operatorname{cor}_{K_m/K_1}\delta_m$ has break **exactly $p+2$**. Here is a proof including the unit filtration issue. Write $U_j(D)=1+\mathfrak m_D^j$ and use its image in $D^\times/D^{\times p}$ when taking graded quotients. Under inclusion the top unit piece at depth $p+2$ of $K_1$ maps isomorphically onto that at $B_m+1$ of $K_m$.

In fact for a representative of exact depth $p+2$ on the first field the Kummer break after adjoining $\mu_p$ is
$$
              d_0\big(p(p+1)/(p-1)-(p+2)\big)=1.
$$
It remains one over $K_m(\mu_p)$ since every wild jump of the intervening tower is larger; the assertion is immediate at $m=1$. In $K_m$ any such restricted unit can be raised to maximal representative depth by removing leading terms at $p$-divisible depths below $p e_m/(p-1)$, by taking off $p$-th powers. Above the threshold all units are $p$-th powers by the logarithm, and equality with the threshold is impossible. The break formula then places the class at exactly $p e_m/(p-1)-1/d_0=B_m+1$. Both top pieces have the full dimension of the common residue field over $\mathbf F_p$ since the depths are prime to $p$ and lie strictly below the threshold. This proves the isomorphism. Local reciprocity identifies corestriction of additive characters with evaluation on the included units, proving the claim.

Let $s=p^{m-1}$ and now use $\tau$ acting on the local full Kummer classes over $K_{m+1}$. In characteristic $p$,
$$
  (\tau-1)^{d_m-1}
          =(1+\tau+\cdots+\tau^{s-1})(\sigma-1)^{p-2}.
$$
The right side applied to $\kappa_p(A(w))$ is the additive image of the restriction of $\operatorname{cor}_{K_m/K_1}\delta_m$. This restriction remains nonzero. The only degree-$p$ subextension of $K_{m+1}/K_1$ has break $p+1$, whereas the character just found has break $p+2$. More precisely the top graded piece of characters over $K_1$ injects into the restricted characters modulo restrictions of lower ones. The inclusion into full Kummer cohomology is injective on additive characters since $\mu_p(K_{m+1})$ is trivial.

## 5. Two blocks and saturation

The tame order-$(p+1)$ subgroup $I$ of projective inertia commutes with $\tau$ and acts trivially on the $r$-data. On the depth-$p+2$ unit piece of $K_1$ its action is through the $(p+2)$-nd power of a primitive tame character of order $p+1$, hence through that same primitive character. Its dual is a sum of copies of one absolutely split pair of inverse characters, an irreducible two-dimensional representation over $\mathbf F_p$, since $p=-1\bmod(p+1)$. The additive coefficient line $C$ is rational. Consequently the local image of the top operator $(\tau-1)^{d_m-1}$ and its $I$-translates has dimension at least two, by the preceding paragraph. This uses a quotient of the restricted additive characters, so lower conductor contributions do not affect the conclusion.

Globally take the span of all $I$- and $\tau$-translates of the projected sibling classes in the product of local Kummer cohomology over the $p$-places, using the unramified enlargements and their conjugates if needed. The action of the local decomposition group on the factor at the chosen place is the one just used: one may take lifts fixing the unramified base, and the subgroup fixing the coefficient field of the cohomology acts by inner automorphisms on cohomology. The span for $W_j$ is isotypic for $W_j/p$ and the operators $I,\tau$ commute with $G_N$. The top operator has nonzero image in the two-dimensional tame type, by the chosen place. Thus on the multiplicity space its rank is at least two. On the other hand $(\tau-1)^{d_m}=(\sigma-1)^{p-1}$ is zero on the span by (1). This forces at least two blocks of length $d_m$. Distinct $W_j/p$ do not interfere.

There is no torsion contribution of any of these $G_N$-types. Indeed the localized $p$-torsion is a submodule of the two-dimensional $M$ and cannot contain any $W_j/p$, and the same follows for all $p$-power torsion by filtration. Lifting independent generators from the resulting reduction to the completed free Mordell–Weil module gives a saturated lattice by elementary divisors. More explicitly take two top-independent generators in each multiplicity space with their $W_j/p$ copies and all powers $(\tau-1)^i$ for $0\le i<d_m$. Independence after localization implies independence modulo $p$ globally and gives the asserted rank.

All the points here are over fields involving the exceptional prime itself. Such growth alone does not give an upper bound for that prime.

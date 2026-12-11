# R2046 — A single linear elliptic ray test with no auxiliary exclusion at either CM type

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-single-linear-elliptic-ray-test-with-no-auxiliary-exclusion-at-either-cm-type.md)。以下保留全部证明正文。

# A single linear elliptic ray test with no auxiliary exclusion at either CM type

Use $A,B,C$ with coefficients $225,2025,25$, $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$. Keep the actual old maps, paths, Frobenius conventions and the signed $c(p)$ of [the adelic coefficient](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md). At each good split auxiliary $s$ prime to $30$, take a prime $\mathfrak s\mid s$, a generator of the order-$(s-1)$ local ring class group, and the corresponding integral representatives $0\le\ell_s(x)<s-1$ of the Artin logarithm on $\mathbf F_s^\times$. Use exactly the values $f_A$ of [the split theta logarithm](../notes/2026-12-11-a-single-split-ray-logarithm-with-its-exact-sign-at-every-auxiliary-depth.md) and put
$$
             J_s=\sum_{x\ne0}\ell_s(x) f_A(x),\qquad
                      \alpha=\psi_A(\mathfrak s),\qquad
                       \delta=\omega({\rm Fr}_{\mathfrak s}).
$$
The sum uses one copy of the degree-$360$ theta row pulled back from the original section of degree $90$. For any sufficiently large $p$, inert or split, and $m=p^h\mid s-1$, suppose $c(p)=0\bmod m$. We prove
$$
 \boxed{\begin{split}
    &J_s=0\bmod p^{\lceil h/3\rceil}\qquad\text{for every such }s,\\
    &J_s=0\bmod m\qquad
       \text{if }p\nmid\#B(\mathbf F_s)\#C(\mathbf F_s)
                  \ \text{or }\ \alpha=\delta,\bar\delta\bmod m.
 \end{split}}                                                     \tag{1}
$$
In the last alternative equality to either indicated root suffices. All congruences hold at every coefficient place above $p$. Thus at depth one the test has **no** additional restriction on $s$, including when all three curves have anomalous reduction.

The last section gives an all-depth denominator criterion, using the same algebraic numbers $J_s/(s-1)$ before any study prime is chosen.

## 1. A second split prime and the two-letter point identity

Put $\mathsf R=\mathbf Z/m$. Take a second split prime $t$, with a chosen $\mathfrak t$, such that
$$
 p^b\mid t-1,\quad b\ge 2h+2,\quad
 \psi_A(\mathfrak t)\equiv-1\bmod m,\quad
 \omega({\rm Fr}_{\mathfrak t})=1,\quad
               u=\ell_t({\rm Fr}_{\mathfrak s})\not\equiv0\bmod p. \tag{2}
$$
Here $\ell_t$ on Frobenius denotes the exponent on the $t$-group. Additional conditions and existence are given in Section 3. Use cyclic quotients of exact orders $m,p^b$ at $s,t$ respectively. When taking point sums or theta group ring elements, project from the full auxiliary factors by summing the kernel in each factor. Use letters $x,y$ for the two group generators minus one.

Write $U,U'$ for the two actual $B$ sums with sources $C,A$ respectively, over the product of the indicated layers, and $U_v,U'_v$ for the sums for $v=s,t$ separately. As in [the split system](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md) these use the old sum divided by six and the exchanged normalization giving $U'_\emptyset=Q$. Write $\mathcal U,\mathcal U'$ for the point arrays
$$
        \mathcal U=\sum_{g} g^{-1}U\,[g],\qquad
        \mathcal U'=\sum_{g} g^{-1}U'\,[g].
$$
At a character this notation gives the inverse-weighted point of the split system. Let $\mathcal M_D$, $D=A,C$, denote the two-letter theta arrays. We specify them to retain the projection factors. At both split places take the translated vector $\phi_i$, $i\in\mathbf F_v^\times$, of Section 1 of the split theta logarithm. Use the simultaneous theta evaluation at one as coefficient of the pair of local Artin images $([i]_s,[j]_t)$. All common row scales are as there. The Weyl lifts may be chosen divisible by the opposite auxiliary in each displacement, with the usual old congruences; the alternating cross phase is then one. The same division-function argument gives algebraicity and integrality at $p$. For one letter denote the two arrays by $\mathcal M_D^v$. Common constant rescalings of the nonzero labels in a local polarization can be made throughout. They amount to common group translates. In particular $[x]\mathcal M_A^s=J_s\bmod m$, since its augmentation is zero. The square brackets on a monomial mean coefficient extraction.

Forgetting $s$ on the arrays gives, with $\rho$ the image of arithmetic ${\rm Fr}_{\mathfrak s}$ in the $t$-group,
$$
 \begin{split}
  \mathcal U(0,y)&=(a_s(C)-\delta\rho-\bar\delta\rho^{-1})\mathcal U_t,\\
  \mathcal U'(0,y)&=(a_s(A)-\bar\delta\rho-\delta\rho^{-1})\mathcal U'_t,\\
  \mathcal M_D(0,y)&=(\psi_D(\mathfrak s)\rho-1)\mathcal M_D^t .
 \end{split}                                                       \tag{3}
$$
Both $\mathcal U_t,\mathcal U'_t$ are viewed in the larger point group. The first two formulas are the separate norms of the split system, by subtracting the two horizontal branches. They require no Selmer control. For the third, evaluate on every $t$-character. The sums over its units are eigenvectors for the compact split torus, including for the trivial character. The rational torus shift by a generator of $\mathfrak s$ divided by its conjugate acts on that unit shell by this eigencharacter. Exactly as in (3) and (5) of the split theta logarithm, summing the whole translated vacuum and removing its center gives $\psi_D(\mathfrak s)\rho-1$. This argument uses only the unit action at $t$, so also includes the imprimitive sum there. The formulas forgetting $t$ are the same with the two places interchanged. A common reindexing in a remaining set of labels changes both single-letter arrays by the same group translate and is understood consistently in (3).

Put $a_0=2\lambda\bar\xi$, and $k$ the signed rational constant of [the common orientation](../notes/2026-12-11-one-orientation-for-all-inert-primes-by-interpolating-in-two-different-wild-towers.md). We claim
$$
  \boxed{\quad
          [xy^j]\big(\mathcal M_C\mathcal U
                -a_0 k\delta\,\mathcal M_A\mathcal U'\big)
                      =0\bmod m,\qquad 0\le j\le2 .\quad}          \tag{4}
$$
This is a point identity. No freeness over a group ring for either anomalous auxiliary will be needed. Extraction modulo $m$ is well defined at these small degrees because the order relations have coefficients divisible by $m$ there.

## 2. Keeping the sign through arbitrarily small unramified factors

Denote the difference of arrays in (4) by $\mathcal D$. We first show its value is zero at every pair of characters $\chi,\tau$ of the two cyclic groups with $\chi\ne1$ and ${\rm ord}(\tau)=p^j$, $h<j\le b$.

Retain the fixed inert marker $q,\eta_0$ of the split theta logarithm, with both point and theta readings nonzero and primitive at all sufficiently large $p$. This time $\eta_0({\rm Fr}_{\mathfrak s})$ can be one. Inserting this extra factor first with $t$, the point and theta readings at $\eta_0\tau$ are units in the following precise sense: the point sums have a unit coordinate in their torsion-free point module at the chosen coefficient place and the theta sums are scalar units. Indeed $\tau$ reduces to one and (3) applied to $t$ gives the separate norm multipliers. With $\psi_A(\mathfrak t)\equiv-1,\ \delta_t=1$ these are nonzero because $\eta_0({\rm Fr}_{\mathfrak t})$ has odd order. Primitivity of points is preserved under restriction, by absence of ring class $p$-torsion and Kummer restriction. The signed point ratio at $\eta_0\tau$ is $a_0 k$ times the theta ratio by Section 4 of the split point derivative, specifically its sign comparison at the retained marker, valid here at $t$.

Now insert $s$. Put
$$
       z=\eta_0({\rm Fr}_{\mathfrak s})\tau({\rm Fr}_{\mathfrak s}),
                    \qquad e_i=p^{i-1}(p-1).
$$
In the valuation $v(p)=1$ the second factor differs from one by valuation $1/e_j$, by (2). The character $\chi$ differs from the trivial one coefficientwise by elements of valuation at least $1/e_h$. Hence at the chosen place the enlarged point sums differ from the earlier ones multiplied by the following factors by terms of valuation at least $1/e_h$:
$$
     B_1=a_s(C)-\delta z-\bar\delta z^{-1},\qquad
     B_2=a_s(A)-\bar\delta z-\delta z^{-1}.
$$
For the theta sums the factors are $A_1=\alpha z-1,\ A_2=\bar\delta\alpha z-1$, with the same error bound, by (3). These estimates use integral point coordinates in the enlarged field and the integral two- and three-place theta evaluations. To include the $q$ vector in (3), use its eigencharacter at the compact torus as in the one-split calculation.

Each $A_i$ has valuation at most $1/e_j$. Indeed the fixed field generated by $K$ and the values of $\eta_0$ is unramified at $p$, so a unit in it congruent to one differs from one by valuation at least one. The same estimate applies to $\delta\alpha-z$. Since $s\equiv1\bmod p$, one has
$$
       B_1\equiv\frac{(\alpha z-1)(\bar\delta\alpha-\delta z)}{\alpha z},
       \qquad
       B_2\equiv\frac{(\bar\delta\alpha z-1)(\delta\alpha-z)}{\alpha z}
                                                          \pmod p .
$$
Thus both $B_i$ have valuation at most $2/e_j<1/e_h$. In particular both mixed points and both mixed theta sums are nonzero. Moreover $B_1/B_2$ divided by $\delta A_1/A_2$ is one in the residue field, since after removing the indicated nonzero factors the errors have strictly positive valuation. The same is true for the corresponding actual ratios before and after insertion of $s$, by comparison in a unit coordinate of the earlier proportional point sums.

We give the scope of the character argument here. For all three letters the mixed-line proof of Sections 3–4 of the split theta logarithm works with the two split letters fixed. The relevant compositum is abelian over $K$, acted on by inversion under conjugation, and both split path degrees are one modulo three. For the independent rank-one test one chooses a large inert detecting prime $-1$ modulo six times the order of this finite compositum over $K$; the independent Kummer prescription and the two new inert descents in [the mixed line](../notes/2026-12-11-the-single-companion-line-on-mixed-wild-layers-and-its-interpolation-in-each-prime.md) apply with these fixed prime-to-detector kernels. In particular faithfulness of the product character on the whole group is unnecessary: one uses its eigenspace, or first norms to its fixed kernel field. The component vanishing is unchanged and the local height factor is $v/(v-1)^2$ at each $v=s,t$; the other letter is unramified there and the unit-shell calculation is unchanged. The split Yang vectors on their nontrivial character sums likewise have separate unit-shell integrals. For the conjugation calculation on both axes, moving the two rational torus elements leaves a common unit rescaling at the other split axis, since each element is a unit there. Each such rescaling gives the same character scalar in both slots. The two Fourier comparisons therefore multiply, giving phase $\delta_s\delta_t=\delta$ in the signed real ratio. This gives the squared equality, and the unit comparison in the preceding paragraph makes its sign positive at $\eta_0$, since $p$ is odd.

Apply continuation in the $q$-variable as in Section 4 of [the unrestricted point derivative](../notes/2026-12-11-a-single-poincare-fiber-at-every-split-auxiliary-including-partially-anomalous-places.md). The theta pullback now uses $[st]$, still invertible on the formal $q$-disk, and the two disjoint split layers are both unramified at $q$. A point evaluation nonzero at $\eta_0$ exists by the estimate above. The cross-multiplied signed identities for all evaluations continue to the trivial $q$-character, whether or not the exchanged point is zero there. This proves $\mathcal D(\chi,\tau)=0$ as asserted.

For the descent to (4), multiply $\mathcal D$ by $x$ to remove the missing trivial $s$-character. At any of the indicated $\tau$ this product now vanishes on **all** $s$-characters. Regard it as a polynomial in $y$ of degree less than $p^b$ with coefficients in the group ring in $x$ tensored with the torsion-free point module. It is divisible integrally by the monic polynomial
$$
              \prod_{i=h+1}^b\Phi_{p^i}(1+y)
                      =\sum_{a=0}^{p^{b-h}-1}(1+y)^{a p^h}.
$$
Indeed division by a monic polynomial and ordinary character separation in characteristic zero give zero remainder. The first three coefficients on the right vanish modulo $m$: the constant is $p^{b-h}$, and the terms of positive degree one and two have the factor $p^h$ in every summand. Thus $[x^2y^j]x\mathcal D=0\bmod m$ for $0\le j\le2$. These are the coefficients in (4). The multiplication by $x$ avoids dividing by the order of the first cyclic group.

## 3. Choosing the second prime

We first record the consequence of (4) at $j=0$. Write $M'=a_s(A)-\delta-\bar\delta$. By the hypothesis on $c(p)$, the actual derivatives $D_v W_{B,v}$ vanish modulo $m$ for $v=s,t$, by the adelic coefficient. The two original norms are zero. Thus
$$
   [1]\mathcal U=[x]\mathcal U=[y]\mathcal U=0\bmod m,
                  \qquad [1]\mathcal U'=M' M'_t Q,
                  \qquad M'_t=a_t(A)-2\equiv-4\bmod m .          \tag{5}
$$
Here $[1]$ is the constant coefficient and (3) applies in either variable. The coefficient of $x$ of $\mathcal M_A$ is $(\psi_A(\mathfrak t)-1)J_s\equiv-2J_s$, and its constant coefficient vanishes. The point $Q$ remains primitive by Kummer restriction. It follows that
$$
                              M'J_s=0\bmod m .                   \tag{6}
$$
If $\alpha\equiv\delta\bmod m$ and $\delta\ne1$, then $[1]\mathcal M_C=0\bmod m$, $M'\equiv0\bmod m$, and
$$
      [y]\mathcal U'=(\delta-\bar\delta)u M'_t Q\bmod m
$$
by (3). Equation (4) at $j=1$ now gives $J_s=0\bmod m$ by (5). The other cases with $M'$ a unit also follow from (6).

It remains to treat
$$
                         \alpha\equiv\bar\delta\bmod m ,          \tag{7}
$$
including the double root when $\delta=1$. In this case $M'\equiv0$ and $M=a_s(C)-\delta-\bar\delta\equiv0\bmod m$, and the class of $D=\bar\delta-\delta\bar\alpha$ is zero. Here we choose $t$ more carefully in order to prove
$$
                              [xy]\mathcal U=0\bmod m .          \tag{8}
$$

Choose one inert detector $r\equiv-1\bmod120m$ with $L_1=L_{r,h}(P_1)$ a unit as in the adelic coefficient. Write $V=A[m]$. Take the original $A$-target mixed class given by $D_r$ with the $s$-line, as in (6) of the split point derivative. Use Shapiro with inverse group action on coefficients and project to $\mathsf R[x]/x^2$. Its augmentation is zero by the hypothesis on $c(p)$. Its first coefficient is a class $Y_r\in H^1(K,V)$, uniquely defined since $H^0(K,V)=0$, by subtracting a coboundary to make the constant cocycle zero. It belongs to the ordinary Selmer group. Indeed the $r$-singular coordinate is zero by $D_sW_{B,s}=0\bmod m$. At $s$ the calculation (7)–(9) of the unrestricted point derivative gives zero local first coefficient since one can take $P_0=0$ and the residual common division is zero. In detail the adjustment of the constant cocycle uses the torsion element $H_*$ there, which has zero reduction by (8) there and hence is zero. The unramified and flat conditions elsewhere follow by taking the coefficient on the kernel of augmentation in the unramified or flat complexes. For the flat assertion, the class has zero projection over the valuation ring by injectivity into the generic fiber. A flat preimage of the class therefore exists. Different preimages over the field differ by classes from $H^0(V)$, and all these sections extend by properness. The identical argument applies to unramified cohomology with unramified coefficients.

For $w=1,\lambda$ put $Y=wP_1$ and $W_Y=G_Y[m]$ in the Poincaré extension of the split point derivative. Lift $Y_r$ to a class $\widehat Y_{r,w}\in H^1(K,W_Y)$ finite flat at all good finite places and zero at the fixed bad places. For existence the boundary in $H^2(K,\mu_m)$ is the negative cup with the Kummer class of $Y$, by (4) of that result. All local invariants vanish by isotropy of local Kummer images. The boundary is therefore zero by the Brauer local-global theorem. At each good place a compact local lifting class exists: lift a local point representing $Y_r$ to the extension by Hilbert 90 and adjust by a torus element to an integral lift using the integral extension over the valuation ring. At a bad place use the zero class, since the cohomology of $V$ vanishes there. A global lift differs locally from these choices by torus Kummer classes. At almost all places one can use differences of valuation zero by unramifiedness. More precisely both classes there are unramified and the exact sequence of unramified cohomology gives an unramified difference in $\mu_m$. Correct the remaining valuations by one element of $K^\times$, possible by class number one. The remaining unit differences are finite flat at the good places and zero at the bad ones by the fixed exclusions. This proves existence and in particular unramifiedness at $s$.

We select $t$ satisfying (2) such that
$$
                   {\rm loc}_{\mathfrak t}\widehat Y_{r,w}
                 ={\rm loc}_{\bar{\mathfrak t}}\widehat Y_{r,w}=0
                                      \qquad(w=1,\lambda).        \tag{9}
$$
Take the finite Galois fields cutting out the modules and cocycles of these two lifts and their conjugates. Include $A[m]$, $\mu_{p^b}$ and the old cubic field. All are unramified at $s$. Prescribe an element acting by $-1$ on $A[m]$ and trivially on the cubic field. Such a choice follows by CM with a principal generator trivial modulo the fixed old conductors and $-1$ modulo $m$. Its action on $\mu_m$ is trivial by determinant. Raise any lift to a sufficiently large $p$-power to make its order prime to $p$ in the entire finite group. This retains the two prescribed actions and kills the action on $\mu_{p^b}$. In particular each cocycle restricts cohomologically to zero on this cyclic subgroup by averaging. This gives (9) for primes realizing the element since the classes at the selected primes are unramified.

To impose the last condition in (2), write $\mathfrak s=(\pi)$ and adjoin a $p$-th root of $\pi/\bar\pi$. This has degree $p$ and is totally ramified above $\mathfrak s$ over the preceding field since the valuation is one. We can choose a lift acting nontrivially on that root, because it fixes $\mu_p$. By Chebotarev choose a degree-one $\mathfrak t$ of $K$ realizing the selected element, avoiding all previously fixed primes. Nontriviality on the root says that the ratio of the two components of $\pi$ at $t$ is not a $p$-th power. The principal ideal description of the ring class group then gives $u\ne0\bmod p$, independently of the generator convention. This proves the required prime selection. Outside case (7), the same choice without the two lifting fields suffices for (2).

## 4. The mixed Shapiro calculation at the first auxiliary

Let $Z_{s,t}$ denote the point of $[xy]\mathcal U$, thus the actual $D_sD_t W_{B,st}$ modulo $m$. Indeed the two inversions in the array each negate the exponent. It descends to $zQ$ for $z\in\mathcal O/m$. For this, the separate norms with the other derivative applied are zero modulo $m$ since $D_sW_{B,s}$ and $D_tW_{B,t}$ are zero. Hence the point class descends by absence of ring class $p$-torsion. At a prime over one auxiliary, the lower derivative at the other is $m$ times a point in its own field. The usual singular computation with the norm subtracted then gives zero even at an anomalous place. Explicitly, for the original $B$ point, writing the lower derivative as $mZ$, the singular coordinate is the reduction of
$$
             -(s-1)\bar\delta\,{\rm Fr}_s^{-1} Z+
                   (a_s(C)-\delta{\rm Fr}_s
                                 -\bar\delta{\rm Fr}_s^{-1}) Z=0
$$
on the reduced $B$ group, by the Frobenius relation for the $C$-to-$B$ map. The analogous equality holds at $t$. This is the same étale-quotient calculation as for the $A$-point with the two cubic factors interchanged. The usual conditions elsewhere and the fixed $B$ Selmer calculation now give $zQ$.

Add the $t$-line to the mixed $A$-system for $Y_r$. With the same $D_r$ descent take Shapiro into the coefficient ring $\mathsf R[x,y]/(x^2,y^2)$, with the inverse group action in both letters. Its projection at $x=0$ vanishes in cohomology. Indeed it equals
$$
       (a_s(C)-\bar\delta \rho-\delta\rho^{-1}) X_{r,t}(y)
$$
with $X_{r,t}$ the analogous one-letter class over $t$. The first factor has zero constant by (7), and the second has zero augmentation by $c(p)=0\bmod m$. The coefficient of $x$ is therefore a well-defined class
$$
                   X_*\in H^1(K,V\otimes\mathsf R[y]/y^2)
$$
since the invariants of this coefficient module vanish. Its augmentation is $M_tY_r$, $M_t=a_t(C)-2$, by the projection forgetting $t$ and the zero augmentation of the system defining $Y_r$. At $r$ both letters split completely. The constant singular coordinate vanishes, and the coefficient of $y$ in the singular coordinate is $J\,a_r(zQ)=\bar z J b_r$, by the same reduction at $r$ as in the split point derivative, with two exponent reversals.

We check the local class of $X_*$ at $s$; this matters in the double-root case. Work with the fields and notation of Section 2 of the unrestricted point derivative with the added $t$-factor retained. Thus the lower field $F$ includes the $t$-layer and $H_{90r}$, and is unramified at $s$. Use translates by the inverse powers of the $t$ generator, and choose their lifts with trivial $s$-component. Write $P^{(0)},P^{(1)}$ for the constant and first $y$ sums of the lower points, so $P^{(0)}$ is the $t$-norm and $P^{(1)}$ is minus the $t$-derivative modulo $m$. The former is zero modulo $m$ in $A(F)$, since the inert class at the bottom is zero. The latter is invariant modulo $m$ under the whole lower group: its $t$-difference is zero by that norm, and the $D_r$ descent gives the other invariance. It follows that for either $P=P^{(0)},P^{(1)}$
$$
              (a_s(C)-\bar\delta\rho-\delta\rho^{-1})P
                                           \in m A(F),
$$
where now $\rho$ acts on the full lower field. Here we used $M=0\bmod m$.

We detail why the global adjustment to set the $x$-constant cocycle to zero has zero restriction at $s$. In the two-index version of (7) of the unrestricted point derivative, choose all the $s$-lifts in inertia, with the same $t$-representatives in each row. For a fixed $t$-index the divisions $H_{i,j}$ of the upper points are obtained by the inverse inertial $s$-lifts from $H_{0,j}$. All have the same reduction in that row. For a decomposition element $g$ the division corrections in (7) likewise have the same reduction across $i$, since $g$ increments the $t$-index independently of $i$ and the correction divisions are unique in the abelian field. Thus the projection to the two $x$ coefficients vanishes as a local cocycle before adjustment, since both $\sum_i 1$ and $\sum_i i$ vanish modulo $m$.

For each of the two $y$-sums subtract from the sum of the upper divisions its lower-field division of the displayed norm. This gives a torsion element correcting the $x$-constant cocycle. Indeed the two torsion elements together give the coboundary with the inverse $t$-action, by uniqueness of the correction divisions in the field, exactly as in (7) there. To compute either reduction choose $mH=P$ and put
$$
          x_P=(\rho-1)H-V_+,\qquad
                   mV_\pm=(\rho^{\pm1}-1)P,\quad V_\pm\in A(F),
$$
using a Frobenius lift at the chosen place in the first formula. The lower-field norm division is
$$
                   (M/m)P-\bar\delta V_+-\delta V_-.
$$
On reduction $V_+=({\rm Fr}_s-1)H-x_P$ and $V_-=({\rm Fr}_s^{-1}-1)H+\alpha^{-1}x_P$, by uniqueness and $V_-=-\rho^{-1}V_+$. The reduction of the sum of the upper divisions is $((s-1)/m)\delta{\rm Fr}_s^{-1} P$ by the split étale quotient, as in (6) of the unrestricted derivative. Subtraction and the Frobenius identity on $A$ cancel the $H$ terms and leave
$$
                      -(\bar\delta-\delta\alpha^{-1})x_P=0
                                                    \quad\text{in }V .
$$
The last equality uses (7). Here $\alpha^{-1}$ on $V$ is $\bar\alpha\bmod m$ since $m\mid s-1$. By injectivity of reduction on $V$ both corrections are zero locally. The same argument after conjugation applies to the other place. In particular the class $X_*$ is unramified at both places, and the computation did not assume absence of local elliptic torsion there.

## 5. Reciprocity and the two low coefficients

Apply the simultaneous lift obstruction (5) of the split point derivative, in the $t$-direction $y$, to $X_*$ and $M_t\widehat Y_{r,w}$ over $Y=wP_1$. Their projections agree. At $t$ the obstruction vanishes by (9) and the local vanishing of $H^0(V),H^1(V)$ from (2), which also kills $H^1$ of the $y$-twist. At $s$ both classes are unramified by Sections 3–4 and the twist is unramified. The fiber product is unramified there: lift the pair in unramified cohomology first and note that every element of $H^0(V)$ is also unramified. At the study places the same argument applies in flat cohomology, since the two-letter Shapiro class is finite flat by unramified descent at $p$, and taking its $x$ coefficient preserves the flat condition by the kernel argument of Section 3. All remaining invariants away from $r$ vanish as in the split point derivative. At $r$, (4) of that calculation gives the negative of the singular-first pairing of $\bar z Jb_r$ with $w\,a_r(P_1)$, hence
$$
                         -{\rm coeff}_\lambda(wz)L_1 .
$$
By reciprocity this vanishes for $w=1,\lambda$, and $L_1$ is a unit. Thus $z=0$, proving (8). This use of an actual global lift of $Y_r$ permits the argument without identifying $Y_r$ with a Mordell–Weil class.

Continue under (7). If $\delta\ne1$, equation (4) at $j=1$ gives
$$
         0=a_0 k\delta (-2J_s)\,
                           (\delta-\bar\delta)u M'_t Q\bmod m .
$$
Indeed (5), (8) kill the left product, $[1]\mathcal U'=0$, and $[y]\mathcal M_A=0$ since the single $t$-reading is zero by (3) of the split point derivative and the hypothesis on $c(p)$. This proves the required vanishing.

If $\delta=1$, then $\alpha\equiv1\bmod m$. In the projection at $x=0$ we have $\rho=(1+y)^u$ and
$$
             2-\rho-\rho^{-1}\equiv-u^2y^2\bmod (m,y^3).
$$
This is the multiplier of both point systems in (3) at this precision. Consequently $[y^2]\mathcal U=0$, $[y]\mathcal U'=0$ and $[y^2]\mathcal U'=-u^2 M'_t Q$. Also $\mathcal M_A(0,y)$ is zero through order two because its multiplier $\alpha\rho-1$ has zero constant and the $t$ array $\mathcal M_A^t$ has both constant and first coefficient zero. The constant of $\mathcal M_C$ is zero. In $[xy^2]\mathcal M_C\mathcal U$ the terms involving positive degrees of $\mathcal M_C$ vanish by (5), (8) and the just proved $[y^2]\mathcal U=0$. Thus (4) gives
$$
                         0=a_0 k(-2J_s)(-u^2 M'_t)Q\bmod m .
$$
This again forces $J_s=0\bmod m$. In particular the second Euler zero does not require a second global lift of the $t$-direction.

For the remaining intermediate anomaly cases put
$$
    a=\max\{i\le h:\ \alpha\equiv\delta\ \text{or}\
                         \alpha\equiv\bar\delta\bmod p^i\}.
$$
One can test either coefficient place in the split case because the set of the two roots is stable under inversion and conjugation, and $s\equiv1\bmod m$. The depth-$a$ assertion just proved gives $J_s=0\bmod p^a$ if $a>0$. Modulo $m$,
$$
                  M'=(\alpha-\delta)(\alpha-\bar\delta)/\alpha .
$$
If $a<h$, (6) therefore gives in addition divisibility by $p^{\max(0,h-2a)}$, improved to $p^{h-a}$ when the roots are distinct. Taking the larger lower bound yields (1).

## 6. One fixed sequence of algebraic numbers

For clarity about the all-depth implication write $v_p(s-1)=h_s$ and let
$$
           b_p(s)=\max_{\mathfrak P\mid p}
                  \max\{0,-v_{\mathfrak P}(J_s/(s-1))\},
                       \qquad v_{\mathfrak P}(p)=1 .
$$
At sufficiently large $p\ne s$ the $f_A$ are integral there. For a fixed $p$ with $c(p)=0$, (1) gives $J_s=0\bmod p^{\lceil h_s/3\rceil}$ for every $s$, including anomalous $s$. In particular the numbers
$$
                            \frac{J_s^3}{s-1}
$$
are integral over $p$ for every $s\ne p$. Conversely if $c(p)\ne0$, take arbitrarily large $h$ and the active marked primes with unit determinant in the split theta logarithm. They satisfy $h_s\ge h$ and $v_{\mathfrak P}(J_s)=v_p c(p)$ as soon as $h>v_p c(p)$. We obtain the exact alternative
$$
  \boxed{\begin{array}{ll}
     \Sha(A/\mathbf Q)[p^\infty]\ \text{infinite}
       &\Longrightarrow\quad J_s^3/(s-1)\ \text{integral over }p
                                            \text{ for every }s\ne p,\\
     \Sha(A/\mathbf Q)[p^\infty]\ \text{finite}
       &\Longrightarrow\quad J_s^3/(s-1)\ \text{has unbounded }
                                  p\text{-denominators as }s\ne p
                                  \text{ varies}.
    \end{array}}                                                   \tag{11}
$$
Here the finite and infinite cases for $c(p)$ use (3) of the adelic coefficient. Equivalently the excesses $3b_p(s)-2h_s$ are nonpositive in the first case and unbounded above in the second. This criterion requires one fixed sequence on all split primes, with the old logarithm representatives chosen before $p$. At squarefree exterior factors the first power $J_s$ itself gives the full congruence in (1). The argument supplies no lower bound forcing nonintegrality at infinitely many different study primes.

# The first angular coefficient at a fixed study prime up to one scalar

**Hecke orientation correction (2026-12-06):** This text uses the corrected positive-coset cycle and polarized quotient. See [the correction and dependency diagram](R118-supplement-positive-coset-and-dual-cm-axes.md); the original angular table is unchanged.

Let $p$ be a sufficiently large **split** study prime and use the fixed original $137$ Brandt vector, its plus auxiliary progression, and its full old marking. There is a scalar $c_p\in\mathbf F_p$, allowed to vanish, with the following property. For every good plus auxiliary $Q\equiv1\bmod p$ outside the fixed markings and the chosen division prime, one has
$$
             j_Q(\mathcal B_{\mathrm{Im},Q})
              = c_p\,\eta(v_Q)\,j_Q(Z_Q).                            \tag{1}
$$
Here $v_Q$ is the chosen place over $Q$, $\eta$ is the original quadratic old character, $Z_Q$ is the corrected original Miller value, and $j_Q(a)$ is the exponent of $a^{(Q-1)/p}$ in a primitive $p$-th root. Raising the left side to the fourth power rescales $c_p$ by four. The choices of a fixed old normalization and the common global Artin orientation are included in $c_p$. This includes the primes with $p\mid\#E(\mathbf F_Q)$, where both sides are zero. There is a positive density of geometrically effective $Q$ for each $p$. The proof determines an obstruction common to the whole family. It does not prove $c_p\ne0$ for any unbounded set of study primes, or give its proposed numerical calibration.

## A single division prime and the ordinary obstruction

Use the covariant positive-norm correspondence on actual CM divisors. The gradient of the literal outgoing function is a covariant $\bar\Pi$-cycle and its Weil-dual quotient is $V_\Pi$, as one checks on the original $T_5^{\rm fun}=4i$ row. After the prescribed old $\eta$-twist write $V=\rho\tau_{137}$ for the $E_{137}$ axis and $U=\bar\rho$ for the rank-zero axis; $V^\vee(1)=\bar\rho\tau_{137}$. Subscripts on the two Gaussian idempotents below are labels, with $e_-$ on this specified $V$ and $\iota$ its actual scalar for $[i]$. The old outgoing array is retained throughout.

Fix a division prime $\ell$ satisfying the R118/R121/R125 conditions, with nonzero ordinary residual finite localization $\lambda_\ell$ on this original $E=E_{137}$ axis $V$. Such a prime can be chosen with the indicated old conditions by R125. Use one choice once for this $p$. Let $S=S(V)$ and $D=\dim S$; its conjugate dual is $S(V^c)$. Let $z_\ell$ be the conductor-one projected class, including the prescribed full old trace and degree correction. Its $E_1$ component vanishes. The class belongs to $S$ and has zero localization at $\ell$: the unramified coefficient lies on the mixed line $L_\nu$, whose projections to both axes are nonzero, and the rank-zero factor contributes zero. The singular coefficient of the conductor-one class vanishes by the untwisted central value as in R121. If $D\ge3$, R121 proves $z_\ell=0$.

For a plus auxiliary $Q$ with $Q\equiv1\bmod p$, and elliptic Frobenius $C_Q$ of determinant one without a fixed vector on $E[p],E_1[p]$, use the true cyclic anticyclotomic conductor-$Q$ ray packet and $t=\gamma-1$. The ray character $\vartheta=\vartheta_Q$ can be nontrivial at the fixed old places and at the two places above the study prime. Only its inertia at $Q$ is nontrivial. No splitting conditions on additional radicals are imposed.

Let $H_Q(x,z)$ denote the true ordinary first-order lifting obstruction with first class $x\in S$ and second class $y=z^c\in S(V^c)$. We recall its local form to track contributions from every place. For $d f=B(x\cup y)$ and usual local lifts $x+tU_w$, $dU_w=-\vartheta\cup x$, it is the sum of local invariants of $\vartheta\cup f-B(U_w\cup y)$, as proved by finite Poitou–Tate and Brauer reciprocity in R127. The required local lifts exist for the unrestricted ray. At a split study place the usual condition is all on the connected axis and zero on the étale axis; the latter has no residual invariants by nonanomaly. Hence $H^2$ on the connected axis vanishes and a connected class lifts to the truncated unramified twist; on the étale side use the zero class. The same description holds under Shapiro at finite unramified $p$-power layers. The other good unramified local conditions lift by Frobenius cokernels, and the fixed bad places have zero residual elliptic local cohomology for large $p$. At $Q$ both residual axes and their duals have no fixed vector, hence their local cohomology vanishes in degrees zero through two. The conjugate dual lifts use the inverse twist. The usual local conditions on these two modules have zero cup product over $\mathbf F_p[t]/t^2$: at a study place the two conditions are all and zero, at other unramified good places their cup is unramified, and at the stated vanishing places the assertion is immediate.

Here $H_Q$ is alternating, including at places where the unramified component of $\vartheta$ is nonzero. For two chosen residual classes use $y=z^c$, a local lift $x+tU$, and write $y+tV$ for the conjugate of the permitted lift of $z$ at the conjugate place. Thus $dV=\vartheta\cup y$. If $d f_{xz}=B(x\cup y)$, the cochain $l(g)=f_{xz}(g)+f_{zx}(cgc^{-1})+B(x(g),y(g))$ is a global one-cocycle: the differential of the final term is the negative of the two interchanged cup products. On transporting the term for $H_Q(z,x)$ from the conjugate place, the signs of $\vartheta$ and of $\mu_p$ both reverse. Subtract the local term for the global two-cocycle $\vartheta\cup l$ from the resulting sum. In symmetric scalar coordinates for $B$ the remaining cochain is
$$
 -\vartheta\cup B(x(g),y(g))-U\cup y+V\cup x
     =-[(x+tU)\cup(y+tV)]_t-d[g\mapsto B(x(g),V(g))].
$$
This follows by multiplying the two opposite twists: in the $t$-coefficient the second action contributes $-\vartheta(g)B(x(g),g y(h))$. The lifted local cup has class zero by the above usual perpendicularity. Summing and applying global reciprocity to $\vartheta\cup l$ proves alternation.

Normalize $\gamma$ by $j_Q(\gamma)=1$, using reduction of the same primitive $\zeta_p$ at the chosen place. The unit Artin map at this place sends $u$ under $\vartheta_Q$ to $j_Q(\bar u)$ up to the one fixed sign of local versus global Artin. An unramified cocycle $h$ with $h(g)=\zeta_p^a$ is represented by a Kummer unit $u$ with $j_Q(\bar u)=a$. It follows that $\operatorname{inv}_{v_Q}(\vartheta_Q\cup h)=\pm a$, in additive $p$-torsion coordinates, with the same sign for every $Q$. This makes the normalization compatible with the original angular augmentation coefficient.

Write $b_1(Q)=[t]b(x_Q)$ for the first singular coefficient of the actual projected CM packet at $\ell$. Its reduction $x_0=x_Q\bmod t$ is $L_Q z_\ell$ by the norm relation, where on this Frobenius class
$$
          L_Q=T_Q-A_Q-B_Q=-\eta(v_Q)N_Q,\qquad N_Q=\#E(\mathbf F_Q)\bmod p=\det(1-C_Q)\ne0.
$$
In the original normalization $A_Q=B_Q=\eta(v_Q)^{\pm1}=\eta(v_Q)$ because the plus old character is $+1$; the two induced roots give $T_Q=\eta(v_Q)\operatorname{tr}(C_Q)$, and $\det(C_Q)=1$. On the plus progression the old quadratic twist at $Q$ is trivial, so the reference and original elliptic Cartans agree.

For each $y\in S$, the same Poitou–Tate calculation as R127 yields
$$
              H_Q(L_Q z_\ell,y)= k_\ell\, b_1(Q)\,\lambda_\ell(y),
              \qquad k_\ell\in\mathbf F_p^\times.                   \tag{2}
$$
For clarity, the geometric class modulo $t^2$ itself is a global lift of $x_0$. It satisfies the usual conditions at every place except possibly $\ell$, with the modified structure there. Since $\Gamma$ splits at $\ell$ and $x_0$ localizes to zero, its discrepancy from the zero usual lift at $\ell$ is a class over $t\mathbf F_p$. The only part pairing with the unramified $y^c$ is the singular coordinate $b_1(Q)$ on $L_\nu$. This line has nonzero $V$-coordinate, and the finite dual value is $\lambda_\ell(y)$ times a fixed generator, by the conjugate local Frobenius transport in R125. This gives (2) with a fixed nonzero factor. For example take the R126 neat-at-three old level and a division prime on its deeper admissible progression. Its old torus class number is $h=4$: the indices at $2,3,137$ are $1,4,2$, and the global units have image of order two. Above a fixed old sheet the split off-axis sphere has $Q-1$ sites, whereas the coarse class sum has $(Q-1)/2$ sites, including its two lifts per $\mu_4$-angle. Thus the unaveraged fine first moment is $2h=8$ times the coarse first moment. Averaging the old sheets by $h^{-1}$ gives factor two instead. The prime-to-$p$ part at $Q$ is summed in full in either case. The prime over $\ell$ splits in the odd anticyclotomic packet; the fixed old field contributes at most a fixed residue-degree normalization. Angular translation contributes nothing to the first moment since the coarse augmentation is zero. The generator at $\ell$, the chosen quotient $q_\nu$, and its evaluation on the true line $L_\nu$ are also fixed. The termwise R118/R125 identification of the angular row means that $b_1(Q)$ is the first moment of the original $137$ Brandt row in the same $j_Q$ coordinates, up to the same fixed old factors. On the plus progression its real first moment vanishes and its imaginary first moment is $j_Q(\mathcal B_{\mathrm{Im},Q})$; the chosen split Gaussian embedding sends $i$ to a fixed nonzero element of $\mathbf F_p$.

If $D=2$, the residual projections $P_-,P'_-$ of the two original points form a basis of $S$. The kernel of $\lambda_\ell\ne0$ on $S$ is one-dimensional, so there is a fixed scalar $a_{p,\ell}$, possibly zero, such that
$$
     z_\ell=a_{p,\ell}\bigl(\lambda_\ell(P_-)\,P'_-
                             -\lambda_\ell(P'_-)\,P_-\bigr).
$$
Alternation in (2), tested at any $y$ with $\lambda_\ell(y)\ne0$, gives $b_1(Q)$ as a fixed scalar times $L_Q H_Q(P_-,P'_-)$. If $D\ge3$, (2) and $z_\ell=0$ give $b_1(Q)=0$ for every such $Q$. The remaining case $D<2$ is excluded by the rational rank. This argument uses no nondegeneracy of the full ordinary Bockstein and a single choice of division prime.

## Evaluating the two marked rows on the original generalized Jacobian

Use the true three-block matrix for $M[p]$, with exactly the R116 torus orientation:
$$
       g\longmapsto
       \begin{pmatrix}\det C_g&r_g&z_g\\0&C_g&s_g\\0&0&1\end{pmatrix}.
$$
The column $s$ represents the original marking $P$ and $y(g)=r_g C_g^{-1}$ represents the dual marking $2[i]P'$ with its fixed Weil identification. The original corrected lift $v\in J(K)$ supplies the Kummer cocycle $(z,s)$ with values in $J[p]$. In particular $dz=-y\cup s$. For the full obstruction with $s$ in the first slot and $y$ in the second, take
$$
                      f(g)=z_g-y(g)s_g,\qquad df=s\cup y .
$$
The evaluation in $y(g)s_g$ is at the same group element.

At a place $w\nmid Q$ where $\vartheta_w\ne0$ the character is unramified. We claim that its local obstruction term for this specific $f$ has invariant zero. The corrected point $v$ lies in the integral connected group extending the Poincaré $\mathbf G_m$-extension at this place, up to multiplying by a fixed integer prime to the large $p$. Here one uses the original marked lift, including its correction: at every good place the valuation of the tautological section is the intersection of $[P]-[O]$ with $[iP']-[-iP']$. The only noncancelling collisions of $P$ are at the Gaussian primes dividing $113,16433$; multiplication by the prescribed $\bar\Gamma/\Gamma$ cancels them, as computed in the R116 tame-height supplement. At $5,17$ only one of the two indicated affine coordinates has a pole. At the places over $137$ the marked sections have nonsingular reduction in the connected component and the $x$-difference is a unit; the Poincaré extension of the connected Néron model gives the integral lift there too. Any fixed elliptic component can be killed by one fixed integer prime to $p$. The dyadic place is harmless even without checking this condition: the unramified ray value of $1+i$ is the angle $i$, killed in the $p$-quotient, so $\vartheta_w=0$.

Norm from the unramified degree-$p$ extension is onto the integral points of this smooth connected commutative model. On its special fibre this follows from Lang's theorem : the unramified restriction of scalars has geometrically connected norm kernel, and hence has trivial first finite-field cohomology. On successive congruence quotients the norm is the surjective residue-field trace on the Lie algebra. Completeness and smoothness lift all digits. This includes the places of residue characteristic $p$. Thus the actual local Kummer of $v$, after dividing out any prime-to-$p$ multiplier, has a Shapiro lift from that unramified extension. Augmentation is the norm, and projection of its induced regular-module Kummer class onto the first-order quotient gives a lift $(z+tZ,s+tU)$. It may be represented with the prescribed residual cocycle by adjusting a coboundary. The elliptic projection $s+tU$ is a permitted usual local lift. In particular one is lifting the entire marked point, not choosing unrelated local primitives.

In these coordinates the cocycle equations give
$$
  d\bigl(g\longmapsto y(g)U(g)-Z(g)\bigr)=\vartheta\cup f-U\cup y .
$$
Indeed $dZ(g,h)=-(y\cup U)(g,h)-(\vartheta\cup z)(g,h)
-\vartheta(g)y(g)(g s(h))$; the same last term occurs in $d[y(g)U(g)]$, together with $-y\cup U-U\cup y-\vartheta\cup[y(g)s(g)]$. Thus the actual contribution at $w$ is zero. At a place where $\vartheta_w=0$ use the constant lift. This accounts for all places away from $Q$.

At each of the two $Q$-places let $C=C_g$ denote arithmetic Frobenius. Since $1-C$ is invertible and $\det C=1$, the local coboundary of the first slot is given by $a_s=(C-1)^{-1}s$. Its corrected unramified value for this ordering is
$$
      f(g)-y(g)a_s
       =z+r(1-C)^{-1}s
       =\frac{\det(1-C)z+r\operatorname{adj}(1-C)s}{\det(1-C)}.
$$
The numerator is precisely the R116 Frobenius cofactor of the original $Z_Q$. At the conjugate place its raw value is the same: the centre of this rational generalized Jacobian is the norm-one torus, so $c$ acts on its $p$-torsion by the product of the cyclotomic and quadratic signs, namely $+1$. One may choose a $c$-stable splitting since $2$ is invertible. When the second local invariant is transported to the first place, inversion of the ray character and the cyclotomic sign on the $K$-identified $\mu_p$ again cancel. The full obstruction on the two actual marked classes is therefore $\pm2j_Q(Z_Q)/N_Q$, with one fixed sign for the chosen Artin convention.

For the projection to one Gaussian axis, choose $e_+\!=ce_-$ and let $\iota$ be the scalar of $[i]$ on $e_-$; on $e_+$ it is $-\iota$. In the two coordinates $P$ has entries $(x_1,y_1)$ and $2[i]P'$ has entries $(2\iota x_2,-2\iota y_2)$. With $P$ first and the functional associated with $2[i]P'$ second, pairing them by the Weil form produces the sum of the two opposite-axis terms, each with the same coefficient $2\iota$ in the $B$-normalization, up to the common fixed sign of identifying the dual marking. Interchanging the two axes by $c$ preserves their total local obstruction, since the two sign reversals in the local invariant cancel. Hence the full value is $\pm4\iota H_Q(P_-,P'_-)$, a fixed unit times the primitive one-axis obstruction. Combining with (2) and $L_Q=-\eta(v_Q)N_Q$, the two actual factors $N_Q$ cancel, proving (1).

## The remaining Cartan and the genuine first derivative

Suppose now $Q\equiv1\bmod p$ on the same plus progression and $p\mid\#E(\mathbf F_Q)$. The split Gaussian Cartan has determinant one, so if it has a fixed vector both diagonal entries are one. Thus $C=I$ on both original residual axes at the two $Q$-places, and $E(\mathbf F_Q)[p]$ has rank two. The exponent of $E(\mathbf F_Q)$ divides $\#E(\mathbf F_Q)/p$. That multiple of $\bar v$ lies in the torus, so $Z_Q=[\#E(\mathbf F_Q)]\bar v$ is a $p$-th power.

The corresponding vanishing on the Brandt side uses the actual split-prime descent, rather than division by the nonunit $N_Q$. At $Q$, $A=B=\eta(v_Q)$ and $T_Q=2\eta(v_Q)$ on the residual single quotient. Thus $T_Q-A-B=0$ there. In the cyclic $n=p^a$ ray part use the full companion $p'$-trace and $D_\Gamma=\sum_{j=0}^{n-1} j\gamma^j$. The cocycle construction of R121 (7) for the projected Kummer of $D_\Gamma P_Q$ uses its exact norm relation and the preceding residual vanishing. Its wraparound term is killed by $p\mid n$ and by the residual action of $T_Q-A-B$; it does not require the two horizontal signs to be distinct. At either place over $Q$, the local inertia expression before specializing any old sign, R121 (8), is the projection of
$$
        A\bigl(1-Q(B/A)F'^{-1}\bigr)(F'-1)u ,
$$
where $pu=P_0$ is the conductor-one division and $F'$ is the local twisted Frobenius. The second factor gives the residual unramified Kummer value after projection. Here $B/A=1$, $Q=1$ in $\mathbf F_p$, and $F'=1$ on the residual quotient. Thus the first factor kills that residual value at either place. The descended class is unramified, hence usual at the good $Q$-places. At the other places different from $\ell$ it is usual by the unramified norm descent of R121. At $\ell$ the ray splits completely, and its singular evaluation is the true first angular moment: $j$ in $D_\Gamma$ is precisely the first augmentation coefficient, and the companion prime-to-$p$ trace and the old sheets are those already counted above. The descended class therefore belongs to the residual mixed group of R125. Because $\lambda_\ell\ne0$ and the rank-zero ordinary factor vanishes, that group has identically zero singular row. The original first angular moment is consequently zero. This proves (1) on the singular Cartan fibre as well.

On geometrically effective $Q$ in this family $j_Q(Z_Q)\ne0$. For each fixed $p$, one nonzero original first moment at such a $Q$ therefore implies nonvanishing on every effective $Q$ of the indicated plus progression. The positive-density existence of these geometric primes is unconditional by R112. For $Q\equiv1\bmod p$ any plus prime with $Z_Q$ a non-$p$-th power already satisfies $N_Q\ne0\bmod p$ by R116. Identifying $c_p$ as a nonzero scalar for infinitely many $p$ remains an arithmetic requirement about the undivided original vector.

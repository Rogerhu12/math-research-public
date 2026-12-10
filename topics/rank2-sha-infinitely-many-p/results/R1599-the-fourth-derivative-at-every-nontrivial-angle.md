# R1599 — The fourth derivative at every nontrivial angle

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-fourth-cyclotomic-derivative-with-the-original-elliptic-curve-in-every-nontrivial-angular-component.md)。以下保留全部证明正文。

# The fourth cyclotomic derivative with the original elliptic curve in every nontrivial angular component

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $\psi$ its arithmetic CM character. In this result the fixed original automorphic representation is $\pi=\mathrm{AI}(\psi)$ itself. Use one auxiliary inert conductor $q$ of the [prime-89 division-field theorem](../notes/2026-12-10-the-prime-89-division-field-and-both-signs-of-all-its-tame-ring-class-characters.md) with the prescribed nonzero Mordell–Weil row different from the strict row. Let $D/K$ be one of its ring class subextensions with cyclic group $G$ of order $89^j>1$. This field and $\pi$ are fixed independently of the subsequent study prime $p$. For every nontrivial $\theta\in\widehat G$ the form $f_\theta=\mathrm{AI}(\psi\theta)$ has a simple central zero. Both $\theta^2$ and $\theta^{-2}$ are again nontrivial and have the same conductor.

For $\theta\in\widehat G$ consider the genuine tensor motive with Tate realization
$$
            V_\theta\otimes V_{\theta^{-1}}\otimes V_1(-1).
$$
The Tate twist places its center at $s=1$. At every nontrivial angle its primitive complex $L$-function has **exact order four**; at the trivial angle it has **exact order six**. Its four-factor cyclotomic $p$-adic realization, at every allowed ordinary or inert $p$, has orders $r_p+2$ and $3r_p$, respectively, where $r_p$ is the cyclotomic order of $E$ for the marked refinement. In particular its fourth derivative at **any one nontrivial angle** is nonzero precisely when the original cyclotomic second derivative is nonzero, a sufficient condition for finiteness of the usual $\Sha(E/\mathbf Q)[p^\infty]$. Here the target occurs already in the nontrivial angles; it is no longer confined to the augmentation of a product of two weight-two factors.

## Primitive complex factors and their exact orders

Using the tensor decomposition of the [three actual CM factors](../notes/2026-12-10-the-original-elliptic-motive-in-the-three-weight-two-factors-and-the-projection-of-the-diagonal-cycle.md) with the third form now equal to $E$ gives
$$
       V_\theta\otimes V_{\theta^{-1}}\otimes V_1(-1)
           = V_1\oplus \operatorname{Ind}(\psi^3/N)
                     \oplus V_{\theta^2}\oplus V_{\theta^{-2}}.        \tag{1}
$$
Indeed the four inducing characters obtained by choosing the marked or conjugate lines before dividing by $N=\psi\psi^c$ are $\psi$, $\psi^3/N$, $\psi\theta^2$ and $\psi\theta^{-2}$. The last two need not be the same form. At the trivial angle (1) contains three actual copies of $V_1$. Formula (1) is a decomposition of the Galois representation and hence of primitive local factors, including at $q$ and the original bad primes.

In this choice there is **no finite twist left** on the higher factor. In the effective weight-four normalization put $H(z)=\eta(3z)^8=\mathrm{AI}(\psi^3)$ as in the same source. Then $L(H,2)>0$ by its positive Mellin integral on the imaginary axis. If $D_\theta(s)$ denotes the $L$-function in (1), it is explicitly
$$
             D_\theta(s)=L(E,s)L(H,s+1)
                           L(f_{\theta^2},s)L(f_{\theta^{-2}},s).
$$
The original $L(E,s)$ has exact order two, by the [strict central second-derivative calculation](R1544-analytic-rank-two-and-the-second-radial-period-of-the-original-fourier-kernel.md). Consequently,
$$
 \frac{D_\theta^{(4)}(1)}{4!}
   =\frac{L''(E,1)}2\,L(H,2)L'(f_{\theta^2},1)L'(f_{\theta^{-2}},1)
                \ne0\quad(\theta\ne1),\qquad
 \frac{D_1^{(6)}(1)}{6!}
   =\left(\frac{L''(E,1)}2\right)^3L(H,2)\ne0.                      \tag{2}
$$

## Marked cyclotomic functions, including the weight-four factor

Fix $p>5$ prime to $89$ and the fixed conductor, and a topological generator $\gamma$ of the cyclotomic $\mathbf Z_p$-extension. Set $1+T=\gamma^{s-1}$. Write $A(T)$ for the weight-two cyclotomic function of $E$, with its ordinary unit root at split $p$ or either marked half-slope root at inert $p$. Use $B_\theta(T)$ for the corresponding weight-two function of $f_\theta$, always using $B_1=A$ when the systems coincide. Write $C(T)$ for the cyclotomic function of $H$ with central point its critical integer $2$, evaluated on $x\mapsto x\langle x\rangle^{s-1}$ on $\mathbf Z_p^\times$. The factor $x$ identifies the correct Teichmüller component as well as its analytic weight; evaluation of the weight-four function on the even central branch for weight two would use a different critical value. In split reduction use the ordinary root for $H$; in inert reduction one may use either of its roots of slope $3/2<3$. These distributions exist by the individual finite-slope modular-symbol interpolation theorem for slope strictly less than $k-1$ (see [Pollack, §§2–3](https://rpollack9974.github.io/web/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf)). The product below uses these specified individual distributions and the primitive periods. The derivatives in formulas involving $T$ are in this common coordinate.

If $\alpha_H$ is the selected root and $\beta_H=p^3/\alpha_H$, the value $C(0)$ is the nonzero algebraic critical value $L(H,2)$ in the marked period units times the two central Euler factors
$$
      (1-p/\alpha_H)(1-\beta_H/p^2)=(1-p/\alpha_H)^2\ne0.             \tag{3}
$$
The critical-value normalization includes the conventional archimedean power of $2\pi i$ and the period on the branch for $2$. Nonvanishing follows from $|\alpha_H|_{\mathbf C}=p^{3/2}$ and the positive complex value. At an inert prime $\alpha_H^2=-p^3$; at an ordinary prime the CM root is the cube of the original unit-root CM value on the marked prime.

For every $\theta\ne1$, $B_{\theta^2}$ and $B_{\theta^{-2}}$ have exact order one at $T=0$. At a good ordinary prime this follows by applying the [ordinary Heegner-height independence argument](../notes/2026-12-10-independent-ordinary-heights-on-the-original-mordell-weil-plane-and-on-each-rank-one-heegner-packet.md) to each exact-order component of $\operatorname{Res}_{D^+/\mathbf Q}E$. Its only rank input is the analytic rank one of that component, which holds for all the single-conductor characters here. At an inert prime it follows from the two conjugate refinements and [Burungale–Kobayashi–Ota, Theorem A.6](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/padic-lfunctions-and-rational-points-on-cm-elliptic-curves-at-inert-primes/7F847A218FE1F6DBB390CC0279089C34) as in [the bounded comparison](../notes/2026-12-10-two-bounded-cyclotomic-factors-and-the-heegner-logarithm-product-at-every-inert-study-prime.md). Both signs of the half-slope root give the same order. The rational simple component and its rational non-torsion generator ensure nonvanishing of every marked differential in that argument.

Write
$$
       \mathscr D_\theta(T)=A(T)C(T)B_{\theta^2}(T)B_{\theta^{-2}}(T).
                                                                    \tag{4}
$$
This is the cyclotomic product attached to the four specified primitive factors of (1). In the ordinary case boundedness gives uniqueness from matching the four-factor interpolation with the product period. At an inert prime no uniqueness from finite characters of the whole product is required or asserted. Write $r_p=\operatorname{ord}_T A(T)$. It is finite by cyclotomic nonvanishing and interpolation, even by the root-number functional equation, and at least two since $L(E,1)=0$ and the original sign is positive. Then
$$
   \operatorname{ord}_T\mathscr D_\theta=r_p+2\quad(\theta\ne1),
       \qquad\operatorname{ord}_T\mathscr D_1=3r_p.
$$
More precisely, for every nontrivial character,
$$
      [T^4]\mathscr D_\theta
              =[T^2]A\ C(0)\ [T]B_{\theta^2}\ [T]B_{\theta^{-2}}.     \tag{5}
$$
All three factors shown multiplying the target in (5) are individually nonzero at **the same study prime**. The following quotient cancels all three copies of the original unknown without presupposing $r_p=2$:
$$
            \frac{\mathscr D_\theta(T)^3}{\mathscr D_1(T)}
                      =C(T)^2 \big(B_{\theta^2}(T)B_{\theta^{-2}}(T)\big)^3 .
                                                                    \tag{6}
$$
It extends analytically at zero with exact order six at every such $p$.

If $[T^4]\mathscr D_\theta\ne0$ for one nontrivial angle, (5) yields $r_p=2$. The cyclotomic CM main conjecture and bottom Selmer control then bound the usual Selmer corank by two: in the ordinary case use Rubin's ordinary CM main conjecture and the good ordinary control theorem with nonexceptional unit root; in the inert case apply [Pollack–Rubin, Theorem 7.3 and Lemma 8.3](https://arxiv.org/pdf/math/0509604) to both signed functions and take their smaller order as in [the signed inversion formula, (7)](../notes/2026-12-10-integral-recovery-of-both-cyclotomic-signs-and-the-formal-reductions-of-the-fixed-heegner-points.md). Since the two rational points already give corank two, the usual $p$-primary group is finite. All nontrivial angles have nonzero fourth coefficient in this case. Equation (2) computes the complex fourth coefficients unconditionally; it gives no identity between a complex coefficient and its marked $p$-adic counterpart. The assertion that (5) is nonzero at infinitely many study primes remains open.


## 补证：A split auxiliary conductor and independent leading factors

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-split-conductor-in-the-cubic-cm-factor-and-independent-leading-coefficients-after-removing-the-original-elliptic-factor.md)。以下保留全部证明正文。

# A split conductor in the cubic CM factor and independent leading coefficients after removing the original elliptic factor

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $\ell=89$. Write $\psi$ for the character of $E/K$, $N=\psi\psi^c$ and $f_z=\mathrm{AI}_K^{\mathbf Q}(\psi z)$ for an anticyclotomic ring class character $z$. Put $H=\eta(3z)^8=\mathrm{AI}(\psi^3)$, where the argument of the eta function is the upper-half-plane variable. The primitive central point of this weight-four form is $2$. The original curve occurs as a multiplicity-one factor of the triple of weight-two forms used below. One of the two rank-one factors is fixed throughout arbitrarily large coefficient orbits. This permits a linear independence conclusion for the individual factors multiplying the unknown second derivative of $E$.

Fix one inert conductor $q_0$ in the set $\mathcal Q_-$ of [the prime-89 division-field theorem](../notes/2026-12-10-the-prime-89-division-field-and-both-signs-of-all-its-tame-ring-class-characters.md) and a character $b$ of order $\ell^s>1$ at $q_0$. For each $B>s$ there are split primes $t$ at which **every** ring class character $\xi$ of conductor $t$ and order $\ell^e$ with $s<e\le B$ is admissible. They have the following properties. Write $a_j=\xi^j/b$ for units $j$ modulo $\ell^e$ satisfying $j\equiv1\bmod\ell^s$.
$$
 L(\psi^3\xi^{2j},2)\ne0,\qquad
 \operatorname{ord}_{s'=1}L(f_{a_j^2},s')
 =\operatorname{ord}_{s'=1}L(f_{b^2},s')=1.                  \tag{1}
$$
Here and below $s'$ denotes the analytic weight variable. The triple with entries $f_{a_j},f_b,f_{\xi^j}$ has the four primitive factors
$$
 E,\qquad H_j=\mathrm{AI}(\psi^3\xi^{2j})\ \text{shifted by one},\qquad
 f_{a_j^2},\qquad f_{b^2}.                                    \tag{2}
$$
Thus its complex order at $1$ is exactly four. For every good ordinary study prime the products of the three nonoriginal factors have second Taylor coefficients linearly independent over $\overline{\mathbf Q}$ as $j$ varies. At a good inert study prime the same statement holds for the **square roots** of the corresponding specified combinations of primitive refinements. In particular, after restoring the original cyclotomic factor, at the fourth Taylor coefficient either all these entries vanish, or in the ordinary case they are algebraically linearly independent. In the inert case the analogous alternative applies to their square roots. The alternative is determined by the actual order of the original $p$-adic $L$-function.

## A split conductor with a nonzero weight-four period in high order

The untwisted primitive central value $L(H,2)$ is positive by the Mellin integral of $\eta(3iy)^8$. We give the full integral quaternionic vector to keep track of primitivity at $89$. Write $\delta^2=-3$, and set
$$
    \mathcal B=K+j_0K,\quad j_0^2=-1,\quad j_0x=\bar xj_0,\qquad
    R=\mathcal O_K+j_0\mathcal O_K .
$$
The trace discriminant of the displayed order on the two copies of $\mathcal O_K$ has absolute value $9$. At $3$ the quadratic ramified extension $K_3$ does not have $-1$ as a norm, since its unit norms have square residue. Thus $\mathcal B$ has discriminant three and $R$ is maximal. Its norm is $Nx+Ny$. The covering radius of the triangular Eisenstein lattice is $1/\sqrt3$, so approximation in the two coordinates gives a right Euclidean algorithm with norm remainder ratio at most $2/3$. This proves class number one for $R$. The units are exactly $\mu_6$ and $j_0\mu_6$.

Use the full maximal level away from $3$ and $1+\delta R_3$ at $3$, with trivial center everywhere. Here $\delta R_3$ is the division-algebra maximal ideal and the residue algebra is $\mathbf F_9$ with $j_0^2=-1$. At infinity the weight-four type is the rational adjoint action on the three-dimensional trace-zero space. The full algebraic automorphic-form space at this level consists of the functions on $\mathbf F_9^\times/\mathbf F_3^\times=C_4$ with that value space and the left covariance of the global units. Indeed this is obtained from the single maximal ideal class by retaining its $3$-level fiber. The units $\mu_6$ have trivial image in $C_4$ and force each value onto the $K$-torus invariant line $\mathbf Q\delta$. The image of $j_0$ has order two in $C_4$, and its adjoint action sends $\delta$ to $-\delta$. Thus in cyclic order the four values have the exact form $(x,y,-x,-y)\delta$. Right translates of this space at $3$ have the same $1+\delta R_3$ kernel, normal in $\mathcal B_3^\times$. By [Martin, §2.2, definition of the local conductor](https://kimballmartin.github.io/papers/basis-prob.pdf#page=8), all transfers have conductor exponent at most two there. No automorphic character has the three-dimensional archimedean type; Jacquet–Langlands therefore gives only weight-four cusp forms of trivial character and level dividing $9$. The classical dimension is one (genus zero, four cusps, no elliptic points for $\Gamma_0(9)$). Its member is $\eta(3z)^8$. The entire two-dimensional space described above consequently belongs to the same rational Hecke eigensystem.

Take the vector with values $(1,0,-1,0)\delta$ in that order, and use the rational archimedean functional extracting the $\delta$ coefficient in the decomposition into the torus-fixed line and its invariant complement $j_0K$. At the finite primes the vector is invariant under the compact units of the embedded torus: at $3$ their reduction belongs to $\mathbf F_3^\times$. Since the toric quotient at conductor one has one ideal class, its probability-normalized toric period is its value $P_0=1$ at the identity. There is no unknown period denominator in this normalization. All evaluations at the moving primes $t\ne\ell$ used below are $\ell$-integral. Explicitly take a neighbor representative with components one elsewhere. Returning its maximal-order ideal to the principal class uses a generator of norm $t$ and its inverse (or a rational scalar multiple, irrelevant to the adjoint action). Both act integrally on the trace-zero quaternion lattice at $\ell\nmid 6t$. The remaining level representatives at $3$ have identity $\ell$ component. The functional extracting the $\delta$ coefficient maps the trace-zero lattice into $\mathbf Z_\ell$ since $2\delta$ is an $\ell$-unit. This proves the integral bound at every prime away from $6t$ and permits $C=0$.

Choose split primes $t\equiv1\bmod\ell^B$ with the scalar $u=\psi_\ell(\mathrm{Fr}_{\mathfrak t})\bmod\ell$ of norm one in $\mathbf F_{\ell^2}^\times$ satisfying $u^3\ne1$. Such primes exist in a positive-density set. At inert $\ell$, inertia on $E[\ell]$ over $K$ is the full $\mathbf F_{\ell^2}^\times$. The abelianization over $\mathbf Q$ of its normalizer field is $K(\mu_\ell)$, as in the prime-89 theorem. Hence the cyclotomic congruence to higher $\ell$-power precision is compatible with any norm-one $u$; the two choices of $\mathfrak t$ give $u,u^{-1}$. These primes avoid all fixed conductors and $q_0$.

In the split $t$-tree the $t+1$ neighbors of the original vertex consist of two axial vertices and a single compact-torus orbit of $t-1$ other vertices. The two axial translations each give $P_0$: they are full torus translations and the period has trivial character. More explicitly the adelic torus at conductor one is generated by the rational torus and compact units modulo the center, by class number one. In the weight-zero evaluation both act trivially on the base value. The unitary double-coset sum at $t$ has eigenvalue $a_t(H)/t$. Indeed its unnormalized adjacency eigenvalue is $t^{1/2}$ times the sum of the two unitary Satake parameters, whose normalization from the weight-four Frobenius roots divides by $t^{3/2}$. It follows that the **sum with all $t-1$ multiplicities** on the nonaxial orbit is
$$
                       \big(a_t(H)/t-2\big)P_0.                     \tag{3}
$$
The bracket is an $\ell$-unit since its reduction is $u^3+u^{-3}-2$. The point description of these one-step split distribution relations is also given in [Cornut–Vatsal, §6](https://webusers.imj-prg.fr/~christophe.cornut/papers/part1.pdf).

The nonaxial orbit is indexed locally by $\mathbf F_t^\times$; division by the global-unit image of order three gives $\operatorname{Pic}(\mathcal O_t)$. The evaluations are constant on those triples by the torus-weight-zero choice and the compact unit invariance away from $t$. At an off-axis representative the compact torus stabilizer imposes exactly equality of its two unit coordinates modulo $t$. This identifies the local parametrization with the global conductor-$t$ toric period. Thus the Fourier sum with any character of this ring class group equals a nonzero scalar times the corresponding period of the translated test vector, independently of any special-value algebraicity assertion. Push the full sum to the cyclic quotient of order $\ell^B$, summing all entries over each fiber. The resulting table takes values in $\mathbf Z_\ell\cap\mathbf Q$, and its sum is an $\ell$-unit by (3). For every $\ell$-power character, its weighted sum reduces modulo the prime above $\ell$ to this same unit, since all its roots of unity reduce to one. Thus every character of the cyclic quotient, and every unit power of each, has nonzero period. The forward direction of [Waldspurger's period formula, Cai–Shu–Tian, §1.2 and Theorem 1.8](https://arxiv.org/pdf/1408.1733) applied to the nonzero period gives
$$
             L(\psi^3\xi^{2j},2)L(\psi^3\xi^{-2j},2)\ne0
$$
for every unit $j$. This proves the first assertion of (1). It uses the full orbit at the split prime and includes its axial subtraction before passing to a quotient.

## The weight-two factors at the same conductor

Take any $s<e\le B$ as above. For any character $a=\xi^j/b$ above, the cyclic extension cut out by $a^2$ has degree $\ell^e$ and is ramified at $q_0,t$. Its conductor has exponent one at those primes. Its inertia at $q_0$ has order $\ell^s$. The final degree-$\ell$ step in the cyclic extension is therefore totally ramified at the places over $q_0$; unramified characters at this inert prime take trivial Frobenius by odd-order anticyclotomicity. At each of the two primes over $t$ the residual local space $H^1(K_{\mathfrak t},E[\ell])$ vanishes. In fact $u\ne1$, its norm is one, and both invariants and Tate-dual invariants vanish; use the prime-to-$\ell$ local Euler characteristic. The same holds at the conjugate place. At the original bad primes and at $\ell$ splitting in the odd ring class extension holds by conjugation, and the good unramified places keep the original finite condition.

For the faithful cyclic twist, use its top trace-kernel abelian variety, with coefficient uniformizer $\varpi=1-\zeta_{\ell^e}$ and residual module $E[\ell]$. One can verify the local transverse condition even when the inertia exponent $s$ is smaller than $e$, directly on the character lattice $T=\mathcal O_{K,\ell}[\zeta_{\ell^e}](\psi_\ell a^2)$ at $v\mid q_0$. Set $d=\ell^{e-s}$, and put $V=T[1/\ell]$, $W=V/T$. A generator of tame inertia acts by a primitive $\ell^s$-th root $\zeta$ with $v_\varpi(\zeta-1)=d$. A Frobenius lift from the rational uniformizer has character $-q_0$: the anticyclotomic character has odd order and is trivial on rational uniformizers at inert places. We have $v_\varpi(q_0+1)=\varphi(\ell^e)v_\ell(q_0+1)>d$. In particular $H^0(K_v,W)=\varpi^{-d}T/T$, while $H^1(K_v,V)=0$ by invariants, duality and the Euler characteristic. The discrete finite condition at this prime is zero, being the image from the rational finite condition. Its pullback to $W[\varpi]$ is the image of $H^0(K_v,W)/\varpi$ by the connecting map for multiplication by $\varpi$. This is the local finite Kummer condition on the residual lattice (also given by Mazur–Rubin's cyclic twist comparison). On a generator its cocycle, in the identification $W[\varpi]\simeq T/\varpi T$, has inertia value $(\zeta-1)/\varpi^d\bmod\varpi$, a unit, and Frobenius value $(-q_0-1)/\varpi^d\bmod\varpi$, which is zero. The original local line is unramified. This proves the required zero intersection with its full normalization at the partially ramified prime.

The prime-89 theorem computes the untwisted residual Selmer as the two-dimensional $\mathbf F_{\ell^2}$-space of the original points. Its localization fills the original finite line at $q_0$, and its kernel there localizes injectively at $\ell$ by the choice $q_0\in\mathcal Q_-$. Self-duality of the old finite condition and global reciprocity force the relaxed global image at $q_0$ into the old finite line. The zero intersection just proved leaves exactly that kernel as the twisted residual Selmer, since there is no local cohomology at $t$. In particular the strict residual Selmer at $\ell$ vanishes. The same holds rationally for every faithful character via the finite-to-discrete control in the prime-89 theorem; the residual invariants at $\ell$ vanish. This computation also applies with $a$ in place of $a^2$.

The sign is negative. At $q_0$ a nontrivial odd tame torus character changes the root number by $-1$ as in the one-conductor proof. At split $t$ the two additional local factors have product one: after unitary normalization the two local characters, identified over $\mathbf Q_t$, are mutually inverse. Their epsilon product for the common conductor-zero additive character is their value at $-1$, which is one since the finite twists have odd order. At all old ramified places the twist is locally trivial. The strict rational Selmer vanishing at the good nonordinary prime $\ell$, sign minus, and the characteristic-zero CM main conjecture and nonordinary $p$-adic Gross–Zagier theorem now give a simple central zero by the rational specialization argument in the [prime-89 theorem, final Selmer section](../notes/2026-12-10-the-prime-89-division-field-and-both-signs-of-all-its-tame-ring-class-characters.md). The other rank-one factor $f_{b^2}$ follows directly from that theorem. This proves (1).

## The original coefficient and its independent multipliers

The marked inducing-line tensor rule gives
$$
 V_{a_j}\otimes V_b\otimes V_{\xi^j}(-1)
  =V_E\oplus\operatorname{Ind}_K^{\mathbf Q}(\psi^3\xi^{2j}/N)
       \oplus V_{a_j^2}\oplus V_{b^2}.
$$
The original factor uses $a_jb=\xi^j$ and the conjugate line of the third weight-two motive. The polarization correspondence giving this projection on the actual powers of the CM elliptic curve is the one in [the original-motive theorem](../notes/2026-12-10-the-original-elliptic-motive-in-the-three-weight-two-factors-and-the-projection-of-the-diagonal-cycle.md). The remaining two weight-two characters are both ramified, and the weight-four factor has different infinity type. Thus $V_E$ occurs only once. The primitive complex product has leading fourth derivative
$$
      12 L''(E,1)L(H_j,2)L'(f_{a_j^2},1)L'(f_{b^2},1)\ne0.
$$
Use the certified original second derivative and (1).

At a good study prime $p$ outside the levels and a fixed finite set, fix $T=\gamma^{s'-1}-1$. Let $A$ be one primitive cyclotomic refinement of $E$, using the unit root in the ordinary case. Write $r_p=\operatorname{ord}_T A$, finite and even, with $r_p\ge2$. Use $C_j$ for the individual noncritical-slope refinement of $H_j$ on the central branch $x\langle x\rangle^{s'-1}$. Its value $C_j(0)$ is nonzero and algebraic for fixed modular-symbol periods, with multiplier $(1-p/\alpha_{H_j})^2$. In the ordinary case use the unit root of $H_j$. In the inert case use the same root of $X^2+p^3$ for all $j$. Goodness, the odd anticyclotomic characters and CM give $a_p(H_j)=0$ there.

At ordinary $p$ take $B_h=L_{p,\mathrm{ord}}(h)$ for each of the two rank-one factors. At inert $p$ use the explicit combination of its two genuine refinements
$$
 B_h=\frac{(1-\alpha^{-1})^{-2}L_{p,\alpha}(h)
          -(1+\alpha^{-1})^{-2}L_{p,-\alpha}(h)}{-2\alpha},
             \qquad \alpha^2=-p.
$$
Then $B_h$ has order exactly one in both cases. In the ordinary case this is the actual cyclotomic Gross–Zagier height; in the inert case its first coefficient is a nonzero algebraic multiple of the square of the eigen-logarithm, divided by the common crystalline and coordinate factors. Define
$$
      \mathscr P_j=A C_j B_{f_{a_j^2}}B_{f_{b^2}},\qquad
      Z_j=[T^2](\mathscr P_j/A)=C_j(0) [T]B_{f_{a_j^2}}[T]B_{f_{b^2}} .
$$
Thus at inert $p$ the expression is a specified linear combination of four products of individual cyclotomic refinements. Its use does not require uniqueness for an interpolation problem of growth exceeding one.

The varying $f_{a_j^2}$ are embeddings of the same rational modular factor, with Hecke field $M_e=(K(\mu_{\ell^e}))^+$. Indeed $j=1\bmod\ell^s$ fixes $b^2$; the coefficient-field computation for $\operatorname{Ind}(\psi a^2)$ uses only the exact order and CM infinity type as in the [original ordinary comparison, (4)](../notes/2026-12-10-the-cyclotomic-second-derivatives-of-the-fixed-rankin-product-at-the-ordinary-study-primes.md). Distinct such $j$ give distinct embeddings. Coherent modular-symbol periods can be chosen over the Hecke field. The [normal-basis theorem, ordinary coefficient embeddings and inert crystalline period sections](../notes/2026-12-10-normal-bases-from-the-coefficient-conjugates-of-one-fixed-rankin-second-derivative.md) applies to any such rank-one orbit in the reflection-fixed restriction of scalars of $E$. Its proof uses the rank-one rational generator over the Hecke field and the joint height or eigen-logarithm independence of all its conjugate forms. At ordinary $p$ it gives algebraic linear independence of all $[T]B_{f_{a_j^2}}$; at inert $p$ it gives this independence for their square roots. Multiplication by the nonzero fixed factor at $b^2$, and by the individual nonzero algebraic values $C_j(0)$ (or their square roots), preserves the corresponding independence for $Z_j$.

In particular every $\mathscr P_j$ has order exactly $r_p+2$ and
$$
 [T^{r_p+2}]\mathscr P_j=([T^{r_p}]A) Z_j,\qquad
 [T^4]\mathscr P_j=([T^2]A)Z_j .
$$
These formulas give linearly independent leading entries over $\overline{\mathbf Q}$ at arbitrarily many embeddings in the ordinary case, and linearly independent square roots in the inert case. At degree four the assertion is conditional on the common scalar being nonzero. At the first nonzero degree it is unconditional. For example every nonzero combination $\sum_j c_j\mathscr P_j$ with algebraic constants $c_j$ has exact order $r_p+2$ at ordinary primes. At inert primes the assertion about algebraic linear combinations concerns the square roots of the leading entries. The split-conductor trace supplies the missing nonvanishing of every cubic-CM critical factor on the chosen large orbit. The value of the common coefficient $[T^2]A$ at infinitely many primes remains undetermined.
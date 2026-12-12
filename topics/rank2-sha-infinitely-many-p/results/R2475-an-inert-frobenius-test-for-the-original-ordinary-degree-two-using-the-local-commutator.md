# R2475 — An inert Frobenius test for the original ordinary degree two using the local commutator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-inert-frobenius-test-for-the-original-ordinary-degree-two-using-the-local-commutator.md)。以下保留全部证明正文。

# An inert Frobenius test for the original ordinary degree two using the local commutator

Keep the fields, markings and large strong split study primes $r$ of [the joint inert witnesses](../notes/2026-12-12-inert-auxiliaries-prescribe-the-original-ordinary-angular-row-and-detect-the-complete-cubic-derivatives.md). In particular $F/\mathbf Q$ is fixed and Galois, $r$ splits completely in $F$, and $E_1:y^2=x^3+1$. Let $F_1/F$ be the tame CM orbit field cut out by the mod-$r$ ratio of the connected and étale Tate characters, and fix a place at the original prime $\alpha\mid r$. Put $\rho=\bar\alpha$, $e=r-1$, and $L=(F_1)_\alpha$. Thus $L/\mathbf Q_r$ is totally tamely ramified of degree $e$. Use the additive valuation $v_L(r)=e$.

For $b\in I=\{b\in(\mathbf Z/e)^\times:b\equiv1\bmod6\}$, let
$$
           U_b=e_b\sum_i d_i(v_b) f_i(P_{\zeta_r})
$$
be the **undivided** actual $\alpha$-primary angular point at the compatible coefficient embedding. At $b=1$ this is exactly the marked original differential for $A:y^2=x^3+225$. Put $k_b$ equal to the local $\alpha$-division depth of $U_b$ in the $\alpha$-primary point completion over $L$, using $\infty$ for zero. Use the genuine reflected rows $cU_b$ under a fixed complex conjugation $c$, with its identification of the two Tate coordinates.

**Theorem.** At every precision $r^j$ there is a finite condition on the Frobenius of inert rational auxiliaries, expressible using the commutator subgroup of one finite decomposition group and its conjugate. With the place labels retained, the image of their $\ell^2$-Frobenius readings for $(U_b)_{b\in I}$ is exactly
$$
                  \prod_{b\in I} r^{k_b}(\mathbf Z/r^j).
                                                                  \tag{1}
$$
The reflected reading always equals its positive reading. All these angular readings can be prescribed while every old rational finite row of $\operatorname{Sel}_r(A/\mathbf Q)$ and the rank-one companion point of $B:y^2=x^3+2025$ are zero. One may also prescribe $\ell\equiv-1\bmod 120r^a$ for any $a\ge1$. On oriented degree-one primes of the field specified below, conditionally on its indicated quadratic inertness, the angular readings are uniform on (1).

In particular the original physical Iwasawa degree satisfies
$$
 \lambda_r=2\quad\Longleftrightarrow\quad
 \text{some such inert auxiliary has nonzero $U_1$ reading modulo $r^2$.}
                                                                  \tag{2}
$$
In the affirmative case its reading is $r$ times a unit and the conditional proportion with nonzero reading is $1-1/r$. In the other case every reading is zero modulo $r^2$. For (2) one needs only the original row and its conjugates, and the finite Galois field for the test with $a=1$ has degree $O_F(r^{C_F})$. The definition of the conditioning field uses finite Galois and decomposition groups and does not use a computed ordinary central derivative.

## The local logarithm lattice

Write $\Psi_\alpha,\Psi_\rho$ for the Tate characters of $E_1$ at $r$. At the marked ordinary place $\Psi_\rho$ is unramified. Its residual Frobenius value differs from one for large $r$: $E_1$ has rational three-torsion, while the Hasse bound would give $\#E_1(\mathbf F_r)=r$ if $r$ divided this order. Over $L$ one has $\bar\Psi_\alpha=\bar\Psi_\rho$ by the defining ratio character, and $L$ has residue degree one. Thus $\bar\Psi_\alpha$ remains nontrivial there. The étale $\rho$ point completion over $L$ is zero since $\#E_1(\mathbf F_r)$ is prime to $r$ and $\rho$ acts invertibly on the formal group. The connected $\alpha$ completion is the formal point group.

In its integral formal coordinate $t$, the logarithm gives a valuation-preserving isomorphism onto $\mathfrak m_L$. Here is the boundary calculation at $v_L(t)=1$. In the $r$-series all coefficients below degree $r$ are divisible by $r$ and the degree-$r$ coefficient is a unit by ordinarity. Divide $[r](\pi u)$ by $\pi^{e+1}$ for a uniformizer $\pi$ of $L$. Its reduction on the residue field is $a u+b u^r$, $a,b\ne0$. Cancellation at a nonzero residue would lift by Hensel's lemma to a nonzero formal $r$-torsion point over $L$, since the reduced derivative is $a$. The preceding residual-character calculation excludes this. Hence $v_L([r]t)=e+v_L(t)$ also at $v_L(t)=1$. At larger valuations the linear term is strictly smallest. Iterating into the logarithm's isometry disk gives the isometry on the whole formal group. Counting its residue filtration quotients, or successive approximation, gives surjectivity onto $\mathfrak m_L$.

If $b_0$ is the representative of $b$ between one and $e$, the exponent-$b$ eigenlattice of $\mathfrak m_L$ has minimum valuation $b_0$ and all its nonzero valuations are $b_0+e\mathbf Z_{\ge0}$. The tame cotangent character is the positive character of $\Delta$: on inertia $\Psi_\alpha/\Psi_\rho$ reduces to the cyclotomic character. After unramified extension $L$ has the same tame degree-$e$ field as $\mathbf Q_r(\mu_r)$, with the same inertia action on the cotangent. Equivalently apply the integral tame idempotent to $\pi^{b_0}$; it preserves its first nonzero graded term. On later filtration quotients the same character recurs exactly every $e$ steps. Multiplication by $\alpha$ raises valuation by $e$ on the logarithm. Consequently
$$
               v_L(\log U_b)=b_0+e k_b                            \tag{3}
$$
for nonzero local rows. The [exact Abel valuation](../notes/2026-12-11-the-shifted-ordinary-quotient-as-abel-logarithms-of-one-actual-family-of-cm-divisors-on-a-fixed-jacobian.md) and the [ordinary degree test](../notes/2026-12-12-the-native-wild-period-paired-with-its-inverse-and-a-fixed-weight-test-for-ordinary-degree-two.md) give $v_L(\log U_1)=e+1$ for $\lambda_r=2$ and at least $2e+1$ otherwise. The unit $1/e$ in the idempotent does not affect the valuation. Thus $k_1\ge1$ always, with $k_1=1$ exactly in the first case.

## Which local subgroup reads the entire depth

Choose a local embedding and let $J$ be the closed commutator of $G_L$. Embed it in the global absolute group by the chosen place. It lies in $G_{F^{\rm ab}}$, since $G_L$ maps to $G_F$. Its image fixes all the torsion under consideration, so each Kummer function is an additive homomorphism there.

For a local point class primitive modulo $\alpha$ the Kummer homomorphism is nonzero on $J$. Indeed restriction on $H^1(L,E_1[\alpha])$ to $J$ is injective: its inflation kernel is the first cohomology of an abelian group having an element acting on the coefficient line by a scalar different from one. That cohomology is zero by the central scalar identity. The primitive Kummer map itself is injective by the local Kummer sequence. The integral image on $J$ of a locally primitive point is consequently $\mathbf Z_r$, by closedness. Dividing locally by $\alpha^{k_b}$ in the completed formal group proves that the image for $U_b$ on $J$ is exactly $r^{k_b}\mathbf Z_r$. Its conjugate $cU_b$ has zero image there: it is on the étale line and its local point completion over $L$ is zero.

These separate images form the full product, including when some are zero. Inertia in $G_{\mathbf Q_r}$ normalizes $G_L$ and $J$. It contains lifts with $(\Psi_\alpha,\Psi_\rho)=(\omega(a),1)$ for each Teichmüller unit $\omega(a)$, since $\Psi_\alpha$ restricts to the full cyclotomic character and $\Psi_\rho$ is unramified. Its action on the $b$-th Kummer output under conjugation of inputs is $\omega(a)^{1-b}$, by the angular eigenpoint formula. These characters of the cyclic tame subgroup are pairwise distinct. The corresponding integral idempotents preserve the closed joint image. This proves the product. It also separates every angular coordinate from the old rational finite evaluations: at this place the old $\rho$ coordinates vanish, and all the possibly nonzero old $\alpha$ coordinates have exponent one. No $b\in I$ is zero modulo $e$. The same statement applies to the old Kummer classes on $B$ after the fixed isomorphism over $F$. Thus the product (1) can be obtained with zero old readings.

For an element $ch$ with $h\in J$, its square has reading $\phi_b(h)+\phi_b(chc)$ where $\phi_b$ is the Kummer function of $U_b$ on $G_{F^{\rm ab}}$. The second summand is the reflected function on $h$ and is zero. Both readings on the square are therefore the first summand, under the stated identification. This is where restricting the allowed Frobenius gives the *local* depth of the undivided original point. Without this restriction an arbitrary nonzero reading could measure a smaller global division depth.

## A finite field for the prime test

Choose a finite Galois extension $D/\mathbf Q$ containing $F_1$, $\mu_{120r^a}$, the finite torsion and sufficient division fields of the finite list of points or cocycles, including their conjugates, at precision $r^j$. Put $D_0=D\cap F^{\rm ab}$; the field can be chosen so that $\operatorname{Gal}(D/D_0)$ is abelian. Indeed first include all fields of definition and torsion in a finite abelian extension of $F$ stable under the required conjugations; over it the division-point and cocycle extensions have translation Galois groups. Finite-level representatives of completed points modulo $r^j$ suffice.

Let $S_\alpha$ be the commutator subgroup of the decomposition group of $D/F_1$ at the selected place. It is the image of $J$, hence lies in $\operatorname{Gal}(D/D_0)$. Form
$$
    N=S_\alpha\,(cS_\alpha c),\qquad
    D_-=D^N,\qquad D_+=D^{\langle N,c\rangle}.
$$
Then $D_-/D_+$ is quadratic since $N$ fixes $K$ and $c$ does not. Take degree-one primes of $D_+$ unramified in $D$ and inert in $D_-$. They impose the desired finite condition. Their Frobenius elements in $\operatorname{Gal}(D/D_+)$ belong to $cN$. Every $n\in N$ is $s(ctc)$ with $s,t\in S_\alpha$. Its readings on $(cn)^2$ equal the sum of the readings on $(cs)^2$ and $(ct)^2$, because the groups in $N$ act by translations. Thus $cN$ gives the same angular and joint images as $cS_\alpha$. The readings are constant on conjugacy in this subgroup: conjugation by $N$ preserves translations and conjugation by $c$ exchanges the two summands on each square. Uniform measure on $cN$ carries to uniform measure on the angular image by the homomorphism just described. Chebotarev proves the conditional claim, and removal of primes of absolute degree larger than one does not change it. Taking normal closure over $\mathbf Q$ also gives positive-density sets of underlying rational primes for each admissible prescription. Since $cN$ acts by $c$ on the old field, the orbit field and $\mu_{120r^a}$, the evaluations are at the indicated degree-two local Frobenius and the rational auxiliaries have the required congruence. This proves (1) and (2).

For the degree bound in the original test it suffices to keep $j=2$, $a=1$, the single original row and its Galois conjugates. The abelian base $F(E_1[r^2])$ contains $F_1$, the required cyclotomic field after the old enlargement, and the torsion. Its degree over $F$ is at most $r^4$ by the split Cartan. In $E_1(F_1)/r^2$ with the two primary factors separated, all $G_F$ conjugates of the original projected point are scalar multiples, by its $\Delta$ character. Over $\mathbf Q$ there are therefore at most $[F:\mathbf Q]$ such cyclic submodules needed to account for its conjugates, also on the reflected line. The division field of each over the torsion base has translation degree at most $r^2$ on its single Tate line. One can equivalently make this construction using the projected finite Kummer cocycles; changing a representative modulo $r^2$ by a divisible point or torsion translation does not enlarge their restricted kernels. Taking the compositum gives the asserted polynomial degree bound. This argument does not bound the frequency, as $r$ varies, with which the finite decomposition commutator has nonzero original reading.

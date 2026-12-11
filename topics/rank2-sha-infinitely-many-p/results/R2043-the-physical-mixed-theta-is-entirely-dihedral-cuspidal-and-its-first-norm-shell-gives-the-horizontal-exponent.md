# R2043 — The physical mixed theta is entirely dihedral cuspidal and its first norm shell gives the horizontal exponent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-physical-mixed-theta-is-entirely-dihedral-cuspidal-and-its-first-norm-shell-gives-the-horizontal-exponent.md)。以下保留全部证明正文。

# The physical mixed theta is entirely dihedral cuspidal and its first norm shell gives the horizontal exponent

Let $C=a_{225}$ and $S$ be the two genuine unaries in [the mixed weight-one numerator](../notes/2026-12-11-the-original-divided-inert-coefficient-in-a-mixed-weight-one-theta-series-with-a-fixed-algebraic-numerator.md). Write $\mathcal U=H^0(E_1,\mathcal O(90[O]))$ in its reduced frame, $d=90$, $\Lambda=\omega_0\mathcal O_K$ and use the compact Hermitian inner product linear in its first argument. Put
$$
 h(a)=\langle T_{\omega_0a/d}C,S\rangle,\qquad
 A_m=\sum_{\substack{a\in\mathcal O_K\\Na=m}}h(a),\qquad
 \Psi(\tau)=\sum_{m\ge0}A_m e^{2\pi i m\tau}.
$$
Then $\Psi$ is entirely a sum of dihedral cuspidal weight-one forms and their old degeneracies. In particular $A_0=\langle C,S\rangle=0$. Put $m_0=\min\{m>0:A_m\ne0\}$, which exists. For the actual algebraic germ $f_0$ and sequence $j_k$ in the mixed weight-one formula its exact Puiseux order at $x=1$ is
$$
                         \mu=\frac{m_0}{3d}=\frac{m_0}{270}.             \tag{1}
$$
This gives the exponent in the asymptotic for all the original coefficients; the test for its leading norm shell is a finite sum of the original magnetic matrix coefficients. We also give the unramified inert $U_p$ action on the entire Fourier series.

## The full finite torus on the 90-dimensional space

Use the normalized old unary isometries $W(a)$ of [the oriented split trace](../notes/2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md). Their conjugation on magnetic displacements acts by the norm-one quotient of $a$ and $\bar a$; reversing the parametrization throughout has no effect on the orbit counts. We include the integral scalar isometry $-1$. Every local norm-one residue class at $2,3,5$ is realized independently in their action. At $2$ modulo $4$, the unit quotients $a/\bar a$ comprise all six norm-one units: there are twelve units, and the fixed units under conjugation are the two rational units. At $5$ this is finite-field Hilbert 90. At $3$ modulo $9=\delta^4$ up to a unit, $\delta=\sqrt{-3}$, there are $54$ units; the norm image has order three (the residue norm is a square modulo three and rational squares already give the three classes modulo nine). The six conjugation-fixed units are rational, so the unit quotients have order nine. These are exactly the norm-one units reducing to $1\bmod\delta$. Multiplication by $-1$ gives the other nine. Its actions at $2,5$ may be compensated independently by unit quotients. The Chinese remainder theorem then chooses $a$ in the required old classes. When a prime generator is needed for the physical $W(a)$, the prime ideal theorem in that fixed ray and class number one give such a degree-one split generator. Thus none of the local orbit counts below assumes a missing ramified old sign. The eigenvalues of the original $C$ and the reference $R=a_{22500}/a_{22500}(0)$ for these normalized lifts were established by the [complete oriented old transform](../notes/2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md) and its marked coefficient-$144$ specialization. Both sections are even under geometric $-1$.

The $d^2$ magnetic translations indexed up to scalar by $\mathcal O_K/d$ form a basis of $\operatorname{End}(\mathcal U)$, by finite Heisenberg orthogonality. The full action modulo $2d$ transports the Weyl lift with its sign at $2$. Conjugations belonging to two old norm-one scalars commute on this algebra because the multiplications commute modulo $2d$. Hence their unitary lifts commute up to a scalar. They have $C$ as a common nonzero eigenvector, so this scalar commutator equals one. Denote their abelian action by $T$, allowing scalar lifts. It follows from the Weyl basis that
$$
     \dim \operatorname{End}_T(\mathcal U)\le
                       \#\bigl(T\backslash(\mathcal O_K/d)\bigr).
$$
In fact a monomial action supplies at most one invariant per orbit, whether or not the stabilizer acts trivially on the chosen Weyl lift. This inequality therefore also treats the dyadic signs.

At $2$ and $5$ the number of orbits modulo these respective primes is $2$ and $5$: there is the origin and a transitive norm-one action on each nonzero norm fiber in the quadratic residue field. At $3$, on $\mathcal O_K/\delta^4$, the five shells of valuations $0,1,2,3,\infty$ have respectively $3,3,1,1,1$ orbits. The units have size $54$ and the norm-one group has size $18$. Its images modulo $\delta^3,\delta^2,\delta$ have sizes $6,6,2$. For the first of these images the kernel consists of the three elements $1+\delta^3 t$; reducing instead modulo $\delta^2$ has the same kernel, since the norm of $1+\delta^2 t$ modulo $\delta^4$ forces $t=0\bmod\delta$. The last image contains both signs. Dividing the sizes $18,6,2$ of the nonzero shells after removing the indicated power of $\delta$ gives the other orbit counts. Independence of the three places gives at most $2\cdot9\cdot5=90$ dimensions for the commutant. Since commuting unitary operators on a space of dimension $90$ have commutant of dimension $\sum m_\xi^2\ge90$, with $m_\xi$ their joint multiplicities, every occurring character space has dimension one. In particular the character of $C$ has exactly the line $\mathbf C C$.

## The actual contracted reference has no component on this line

Let $e\in\mathcal U$ represent evaluation at the origin, and write $\iota_1(z)=z\otimes e$, $\iota_2(z)=e\otimes z$. On the tensor square let $P$ be the sum of the rank-one operators $z\mapsto\langle z,F_s\rangle F_s$ over all original $F_s=\rho(s^{-1})(C\otimes R)$ in the norm-one sphere. Each $W(a)\otimes1$ normalizes the indexing special-unitary group by $\operatorname{diag}(a/\bar a,1)$, and acts by a unit scalar on $C\otimes R$. The analogous statement holds for $1\otimes W(a)$ and for the integral scalar rotations. These conjugations are the same Heisenberg intertwiners as in the [moving split sphere](../notes/2026-12-11-the-moving-split-sphere-theta-eigenvector-and-the-actual-hurwitz-quotient-for-the-marked-cm-projection.md); a projective scalar on a transported $F_s$ cancels in its rank-one operator. Consequently $P$ commutes with both single-coordinate torus actions. The two positive unary operators $K_i=\iota_i^*P\iota_i$ each commute with their unary $T$. The definition of the marked axis sum gives exactly
$$
                            S=(K_1+K_2)e .
$$
Indeed $\langle e\otimes e,F_s\rangle=\overline{F_s(0,0)}$ and the two adjoints evaluate respectively the second and first coordinate at zero. Since $C(0)=0$, $e$ is orthogonal to the unique $C$ line. Therefore $S$ is orthogonal to that line. This uses both actual axis restrictions and all the $F_s$.

## The non-Eisenstein old characters and the inert operator

Decompose $S$ into its $T$-characters. Each nonzero summand differs from the character of $C$. The corresponding magnetic matrix coefficient $h_\xi(a)$ transforms under the old norm-one action by the ratio of these characters, or its inverse according to the displacement convention. This ratio is nontrivial. It is trivial on the geometric scalar $-1$, since $C,S$ are even. Thus it is nontrivial on the subgroup of unit quotients $a/\bar a$; as shown above this subgroup together with geometric $-1$ generates the full action up to common scalars.

Separate a norm lattice sum into the finitely many strata $\mathfrak d=(a,180)$, choose a generator for each $\mathfrak d$, and expand the resulting function on the remaining old unit classes by their finite multiplicative characters. The nontrivial ratio above restricts which Fourier characters may occur on each stratum: any surviving character $\chi$ is nontrivial on a unit quotient $a/\bar a$. This statement also holds on strata with nonunit original elements. Indeed if the quotient acts trivially on the entire stratum, the nontrivial transformation law forces its weight to vanish; otherwise orthogonality on its unit group gives the indicated restriction. Summing over the six generators of each ideal retains only characters trivial on the global units. Each resulting theta series is induced from a finite Hecke character with $\chi\ne\chi^c$, since equality with its conjugate would force $\chi(a/\bar a)=1$ throughout. Such a binary theta series is cuspidal by the classical dihedral theta-series theorem. Dilating by $N\mathfrak d$ and omitting the finite old Euler factors gives old forms in the same cuspidal packets. This proves the full cuspidality assertion. Alternatively the zero coset in the finite theta transformation at each cusp is invariant under the local norm-one torus: lift the old residues to local norm-one units and act on the full discriminant module of the sublattice $180\mathcal O_K$. This commutes with the norm-phase and the finite Fourier transform. The nontrivial torus component therefore has zero constant term at every cusp.

For a good inert prime $p$ there is an exact identity on Fourier series, writing $\Psi_h$ for the sum with a general old residue weight:
$$
       U_p\Psi_h=V_p\Psi_{h_p},\qquad U_p^2\Psi_h=\Psi_{h_p},
                     \qquad h_p(a)=h(pa).
$$
An element of norm divisible by $p$ is divisible by $p$ in $\mathcal O_K$, producing precisely the index and weight on the right. This also gives the correct constant at index zero. In particular $U_p^{2e}$ is the identity on these old series for any $e$ with $p^e=1\bmod180$. The resulting two unit-root stabilizations of each new constituent agree with its degree-two unramified Artin polynomial at an inert place; the claim here concerns the fixed Fourier form.

## The cusp reached from the physical CM point

Choose a generator with $\arg\omega_0=\pi/6$, possible since $g_3(\Lambda)=-4$. Changing it by a sixth root only relabels the full magnetic norm shells. With the notation of the mixed weight-one construction let $M=6d$, $\tau_0=i\sqrt3/M$ and $\epsilon=(-1-i\sqrt3)/2$. For $z=(\tau-\tau_0)/(\tau+\tau_0)$ the function $(1-z)^{-1}\Psi(\tau)$ is unchanged on replacing $z$ by $\epsilon z$, as its Taylor coefficients are supported on multiples of six. Direct fractional linear substitution gives the identity
$$
 \Psi\left(\frac1M-\frac4{M^2(\tau+1/M)}\right)
       =\frac{1-\epsilon}{2\tau_0}(\tau+1/M)\Psi(\tau).               \tag{2}
$$
It first holds at the CM center, then throughout the upper half-plane by holomorphic continuation. It transports the entire Fourier expansion and fixes the scalar without choosing an independent cusp eigenphase.

On the real branch $x=-4v^3/27\uparrow1$, let $v_*$ be its limiting negative value. In the family $y^2=x_E^3+vx_E+1$ the two conjugate roots collide at a positive double root while the negative root remains simple. Complex conjugation exchanges the original cycles up to sign: $I_2(0)=-\bar I_1(0)$ for the chosen generator. The cycle around the conjugate pair is primitive and anti-invariant, hence up to sign has period $I_1+I_2$. Its limit is nonzero and finite, being $2\pi i$ times a nonzero residue of the nodal differential. The real period diverges logarithmically, as also follows directly by integration near the double root. Thus $\sigma(v)=I_2/I_1$ tends to $-1$. The nodal parameter $q_*=\exp(-2\pi i/(\sigma+1))$ is a cusp parameter for the full modular invariant. Since $j=1728x/(x-1)=q_*^{-1}+O(1)$, it has a simple zero at $x=1$.

Now $\tau=(\sigma+1/2)/(3d)$, so $\tau+1/M=(\sigma+1)/(3d)$. The exponential of $2\pi i$ times the argument on the left of (2) is exactly $e^{2\pi i/M} q_*^{1/(3d)}$ on the continued branch. The multiplier $I_1(v)(\tau+1/M)=(I_1+I_2)/(3d)$ has the nonzero finite limit just computed. It follows from the definition $v^6 f_0=\omega_0\Psi(\tau)/I_1(v)$ that its first Puiseux term is a nonzero constant times
$$
                         e^{2\pi i m_0/M} A_{m_0}\,q_*^{m_0/(3d)} .
$$
This proves (1). The exact exponent is positive because of the cusp selection, and some finite $m_0$ exists by nonvanishing of the mixed theta proved in the preceding paper. Its value fixes the decay exponent of the original coefficients $j_k$, including the additional inverse logarithm in the positive integral resonance case. This identifies the horizontal first shell, while the simultaneous reduction of $j_{(p-5)/3}$ at the varying inert prime still requires an arithmetic nonvanishing argument.

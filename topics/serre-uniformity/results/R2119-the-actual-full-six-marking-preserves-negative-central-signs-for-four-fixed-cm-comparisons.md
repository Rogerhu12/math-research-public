# The actual full-six marking preserves the negative central signs for the four fixed CM comparisons

## Statement and scope

Let $d\in\{19,43,67,163\}$, let $K=\mathbf Q(\sqrt{-d})$, and let $A/\mathbf Q$ be a rational elliptic curve with complex multiplication by $\mathcal O_K$, with a model of discriminant $-d^3$. Let $p>37$ be inert in $K$, and put $N=6p$. A simultaneous quadratic twist of the two curves in a congruence does not change the associated prescribed-module curve, so fixing this model loses none of the exact comparisons in [the rational-cube reduction](R2119-the-rational-cube-gap-and-four-fixed-cm-comparisons.md).

For $r\in(\mathbf Z/N\mathbf Z)^\times$, let $X_A^r(N)$ be the smooth proper curve parametrizing isomorphisms $A[N]\simeq E[N]$ of multiplier $r$, and let $J_A^r(N)$ be its Jacobian.

**Proposition.** Every irreducible self-dual factor, up to the weight-one Tate normalization, in the automorphic decomposition of $H^1(J_A^r(N))$ has root number $-1$. Its central value vanishes. In particular the additional actual two- and three-level markings do not produce a quotient whose rational rank zero can be certified by a nonzero central value through the linear Jacobian/Rankin method.

The assertion concerns central values. It does not assert an unconditional formula for Mordell--Weil ranks, and it does not exclude rational points on $X_A^r(N)$. The four changing-$p$ comparisons remain open in the repository's original scope. This is a route audit, not a new bound for an exceptional prime.

The prime-level negative-sign statement is already in Studnia's work. The point checked here is the full $6p$ module, including lower-conductor constituents at 2 and 3, the simultaneous reflection, and the possibility that a CM automorphic representation could make a tensor factor split further.

## 1. The actual joint Cartan module

All three primes $q=2,3,p$ are inert in $K$, and $A$ has good supersingular reduction at them. Indeed $d\equiv19\bmod24$. Choose an $\mathcal O_K/N$-basis of $A[N]$; this module is free of rank one. Write

$$
 C=\prod_{q\mid N}C_q,\qquad C_q=(\mathcal O_K/q)^\times
       \simeq\mathbf F_{q^2}^{\times}.

$$
For each $q$, the restriction to inertia at $q$, viewed over the unramified quadratic field $K_q$, is the reduction of the Lubin--Tate character of the good CM formal group, up to an unramified character. It therefore surjects onto $C_q$. On $A[\ell]$ for $\ell\mid N,\ell\ne q$, the same inertia is trivial by good reduction. Thus

$$
                    \rho_{A,N}(G_K)=C.                       \tag{1}

$$
This uses the actual independent inertias; no linear-disjointness assumption about unrelated division fields is made. The argument includes $q=2,3$.

An exterior complex conjugation acts on $C$ by the nontrivial automorphism of $K$. At $q$ this is $z\mapsto z^q$. Its square is one. Multiplying a semilinear representative by a Cartan element changes no representation-theoretic conclusion below: an order-two representative is Cartan-conjugate to field conjugation by finite-field Hilbert 90. Consequently the actual image is

$$
                         C\rtimes\langle c\rangle .          \tag{2}

$$
The same single $c$ acts at all three primes.

Write $\lambda_N:G_K\to C$ for the CM character. The determinant of its two-dimensional induced representation is the mod-$N$ cyclotomic character $\omega_N$. If $\epsilon_K$ is the quadratic character of $K$, the determinant formula for induction gives the exact transfer identity

$$
                 \lambda_N\circ\operatorname{Ver}
                    =\epsilon_K\,\omega_N.                  \tag{3}

$$
Here transfer is from the abelianization of $G_{\mathbf Q}$ to that of $G_K$, and the right side is a scalar in $(\mathbf Z/N)^\times$. One can check (3) directly on the two cosets: on $G_K$, transfer multiplies a character by its conjugate; outside $G_K$, the determinant of the off-diagonal induced matrix is the negative of its square.

Identity (3) is needed at uniformizers as well as units. At an inert good prime, the familiar scalar $\operatorname{Frob}_q^2=-q$ contributes a minus sign at the other level factors. Discarding those unramified phases would give an incorrect toric matching.

## 2. Cohomology and one fixed reciprocity convention

Use arithmetic Artin reciprocity, sending a local uniformizer to arithmetic Frobenius. A Dirichlet character $\alpha:(\mathbf Z/N)^\times\to\mathbf C^\times$ will be written $\widetilde\alpha$ when regarded as an adelic Hecke character via $\alpha\circ\omega_N$. Thus its local unit character at a prime dividing $N$ is $\alpha_q^{-1}$. We keep this inverse explicit.

Put

$$
 \mathcal K(N)_q=
 \begin{cases}
   \ker(\mathrm{GL}_2(\mathbf Z_q)\to\mathrm{GL}_2(\mathbf F_q)),&q\mid N,\\
   \mathrm{GL}_2(\mathbf Z_q),&q\nmid N.
 \end{cases}

$$
The full-level Eichler--Shimura decomposition, with oldforms retained, uses weight-two cuspidal representations $\pi$, unramified outside $N$, with

$$
                  U_\pi=\pi_f^{\mathcal K(N)}\ne0.

$$
Let $\omega_\pi$ be their central Hecke character, and let
$\zeta=\omega_\pi|_{\widehat{\mathbf Z}^{\,\times}}$, viewed as a finite character modulo $N$. Then
$\omega_\pi=\widetilde\zeta^{-1}$ and $\zeta(-1)=1$.
The local factors of $U_\pi$ include unramified principal series and all lower-conductor constituents at 2 and 3.

With these right-translation automorphic conventions, the prescribed-module cohomology factors are obtained from

$$
                         V_\pi\otimes U_\pi\circ\rho_{A,N}. \tag{4}

$$
Here $V_\pi$ is the arithmetic Galois representation having the same unramified Euler factors as $\pi$, before unitary normalization. This formula is also commonly written
$V_f\otimes R_f^\vee\circ\rho_{A,N}$. In that notation the geometric finite type $R_f$ has central character the classical nebentypus, whereas $U_\pi=R_f^\vee$ has its inverse on local units. Equivalently the finite factor is $R_f\circ(\omega_N^{-1}\rho_{A,N})$. On each finite $\mathrm{GL}_2$-type, contragredience is conjugate to $g\mapsto(\det g)^{-1}g$. These equalities fix the inverse convention; they are not choices of a new CM character.

For completeness this construction is made before selecting a Weil-pairing multiplier. The union of all multiplier components has commuting finite-level and prime-to-$N$ Hecke actions. Eichler--Shimura and multiplicity one identify the two-dimensional Hecke multiplicity space of a newform $f$ with $V_f$, whose unramified characteristic polynomial is
$X^2-a_\ell(f)X+\ell\epsilon_f(\ell)$.
The finite part is the tensor product of the local principal-congruence invariant spaces, with their full multiplicities; its unit central character is $\epsilon_f^{-1}$. Chinese remaindering the full-level structure introduces no additional Galois character. Twisting the level structure by the dual of the prescribed torsion module gives (4), or its equivalent geometric-type form just displayed. Projection to one multiplier is a direct-summand operation.

This is the construction in Studnia, *Congruences modulo 23*, Proposition 1.5.3; his dissertation §§3.4--3.6 treats the geometric finite type, dual and connected components. For squarefree $N$ the same construction tensorizes the local full-level spaces over $q\mid N$. The arbitrary-$N$ moduli and twisting construction is in *Compactified moduli spaces*, §4. In particular no assertion about newforms of maximal conductor is substituted for the full spaces.

Let $\theta=\prod\theta_q$ occur in $U_\pi|_C$, so its scalar restriction is $\zeta$. Form the actual Galois character

$$
                            \xi=\theta\circ\lambda_N

$$
and its Hecke character $\eta=\xi\circ\operatorname{rec}_K$. Identity (3) gives the exact central restriction

$$
                 \eta|_{\mathbf A_{\mathbf Q}^\times}
                      =\widetilde\zeta=\omega_\pi^{-1}.    \tag{5}

$$
Indeed the transfer contributes $\epsilon_K\omega_N$, and $\theta$ on scalars is $\zeta$, which kills $-1$. Equation (5) includes uniformizers and the unramified phases from the other level factors. On $\mathcal O_{K_q}^\times$, for $q\mid N$, the CM character under arithmetic reciprocity is $u\mapsto u^{-1}$, up to an unramified factor. Hence

$$
                            \eta_q^{-1}|_{\mathcal O_{K_q}^\times}
                                  =\theta_q.               \tag{6}

$$
The central relation and (6) will be used together; neither is inferred merely from a squared-character identity. They also imply self-duality after the weight-one normalization. Explicitly, with $\nu=\zeta\circ\omega_N$,
$\xi\xi^c=\nu|_{G_K}$;
the determinant nebentypus of $V_\pi$ is $\nu^{-1}$, so
$V_\pi^\vee(1)\simeq V_\pi\otimes\nu$, whereas
$(\operatorname{Ind}\xi)^\vee\simeq(\operatorname{Ind}\xi)\otimes\nu^{-1}$.
The two twists cancel. In the invariant case the same cancellation is incorporated into the trivial-central-character representation of §4.

## 3. Noninvariant characters: the local toric spaces

Suppose first $\xi\ne\xi^c$. By (1), this is equivalent to $\theta\ne\theta^c$. The corresponding term in (4) is

$$
                  V_\pi\otimes
                    \operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\xi.
                                                               \tag{7}

$$

At $q\mid N$, a $\theta_q$-line in $U_{\pi,q}$ is, by (6), an $\eta_q^{-1}$-line for $\mathcal O_{K_q}^\times$. Since $K_q/\mathbf Q_q$ is unramified,

$$
                 K_q^\times=\mathbf Q_q^\times
                              \mathcal O_{K_q}^\times.

$$
Its central action agrees with $\eta_q^{-1}$ by (5). Consequently

$$
                       \operatorname{Hom}_{K_q^\times}
                                  (\pi_q,\eta_q^{-1})\ne0. \tag{8}

$$
A unitary inner product converts the eigenvector into an equivariant functional. The uniformizer value is already fixed by (5); no local extension is chosen afresh.

At $q\nmid N$, $\pi_q$ is an unramified principal series. If $K_q$ is a field, its torus acts transitively on the projective line and the stabilizer is the center. Restricting the induced model to this torus gives every character with the correct central restriction, including ramified characters. Thus (8) holds. For a split torus the same conclusion is the principal-series case of the local toric criterion. This also handles primes dividing $d$; the modular representation is unramified there, although the CM character need not be.

At infinity, $\pi_\infty$ is a discrete series of weight two, whereas $\eta_\infty$ is finite and therefore trivial on $\mathbf C^\times$. There is no zero-weight vector in that discrete series. The split real toric Hom is zero and its quaternionic counterpart is nonzero.

The Tunnell--Saito local criterion now gives split matching at every finite place and division matching only at infinity. Its formula is

$$
 \epsilon(1/2,\pi_v,\eta_v)
       =\eta_v(-1)\epsilon_{K,v}(-1)\,
          \epsilon(B_v).

$$
On multiplying over all places, the first two character products are one. There is precisely one division sign, so

$$
                             W((7))=-1.                    \tag{9}

$$
This argument works for all local finite types and lower conductors. In particular it does not replace the actual cubic two-level character by an unramified character.

The criterion, including principal-series, special and archimedean cases, is stated in Cai--Shu--Tian, *Explicit Gross--Zagier and Waldspurger formulae*, §3A, Lemma 3.1 and the immediately preceding paragraph.

## 4. Invariant characters: the actual reflection extension

Suppose $\theta=\theta^c$. Independent Cartans in (1) imply

$$
                 \theta_q=\alpha_q\circ N_{\mathbf F_{q^2}/\mathbf F_q}

$$
for each $q$. Put $\alpha=\prod\alpha_q$. Then $\zeta=\alpha^2$. Set
$\pi'=\pi\otimes\widetilde\alpha$; it has trivial central character. Its finite invariant space is $U_\pi\otimes\alpha^{-1}(\det)$, because the local unit character of $\widetilde\alpha$ is $\alpha^{-1}$. The relevant Cartan character is now trivial.

Let $\lambda_q\in\{1,-1\}$ be the eigenvalue of field conjugation on its Cartan-invariant line. The single exterior complex conjugation in (2) selects the extension

$$
             \epsilon_K^e,\qquad
                  (-1)^e=\prod_{q\mid N}\lambda_q.          \tag{10}

$$
The corresponding actual factor in (4) is

$$
                               V_{\pi'}\otimes\epsilon_K^e.
                                                               \tag{11}

$$
Indeed the unnormalized finite Galois character is
$\alpha(\det\rho_{A,N})\epsilon_K^e
 =\alpha(\omega_N)\epsilon_K^e$.
Tensoring $V_\pi$ by it is precisely the automorphic twist
$\pi\otimes\widetilde\alpha\epsilon_K^e$. This is (11), with no independently selectable sign at 2, 3 or $p$.

We verify

$$
                   \lambda_q=\epsilon_q(\pi'),\qquad
                           a_q(\pi')\ \hbox{even}.         \tag{12}

$$
Here $a_q$ is the conductor exponent. The possible generic representations with principal-congruence invariants are exhausted by the following cases.

* Unramified principal series: its finite invariant space is the permutation representation on $\mathbf P^1(\mathbf F_q)$. The Cartan is transitive, so the invariant line is constant and $\lambda_q=1=\epsilon_q(\pi')$, with $a_q=0$.
* Principal series with ramified unit characters $\kappa,\kappa^{-1}$: in the induced model, the Cartan acts transitively on the projective line. Field conjugation is upper triangular in a basis $1,t_0$, with eigenvalues $1,-1$ for odd $q$. Evaluating the invariant vector at the identity gives $\lambda_q=\kappa(-1)$. The product of the two one-dimensional epsilon factors is the same, and $a_q=2$. This also covers equal quadratic unit characters in an irreducible principal series.
* An unramified twist of Steinberg has no Cartan-invariant line: its finite type is the permutation representation minus constants. It contributes no term to (11).
* Steinberg twisted by a ramified quadratic character $\kappa$: the relevant Cartan character in the untwisted Steinberg space is the quadratic norm character. Reflection fixes its Fourier line in the regular action on the projective line, and twisting adds $\kappa(-1)$. Thus $\lambda_q=\kappa(-1)=\epsilon_q(\pi')$, and $a_q=2$.
* Depth-zero supercuspidal: let $\vartheta:\mathbf F_{q^2}^\times\to\mathbf C^\times$ be its regular character, trivial on $\mathbf F_q^\times$. Choose a nonzero $t_0$ of trace zero. Then

$$
                       \lambda_q=-\vartheta(t_0)
                                  =\epsilon_q(\pi'),\quad a_q=2. \tag{13}

$$
For odd $q$, average the finite cuspidal character on the reflection coset. Half the elements have split eigenvalues and trace zero in the representation; the other half have eigenvalues $a t_0,-a t_0$ and character $-2\vartheta(t_0)$. Averaging gives the first equality. The finite-field Gauss sum is $q\vartheta(t_0)$: split its sum into the trace-zero line and the nonzero trace fibres, and use triviality on $\mathbf F_q^\times$. The unramified quadratic induction, with uniformizer value $-1$ forced by trivial central character, gives the second equality.

At $q=2$ the last case is the sign representation of
$\mathrm{GL}_2(\mathbf F_2)\simeq S_3$. Its reflection is a transposition, so $\lambda_2=-1$; the same Gauss-sum argument uses $t_0=1$ and gives $\epsilon_2=-1$. At $q=3$, the trivial-central-character finite cuspidal type has order-four parameter; $t_0$ has order four and $\vartheta(t_0)=-1$, giving $\lambda_3=\epsilon_3=+1$. These are the actual small types, not a limiting argument for large primes.

The principal, Steinberg and cuspidal normalizer decompositions also appear explicitly in Studnia's dissertation, Lemmas B.3.4--B.3.5 and Proposition B.3.8. The calculation above retains the lower-conductor types.

Thus the conductor $M_{\pi'}$ is a square, supported on $N$. It is coprime to $d$. The elementary root-number formula for a coprime quadratic twist gives

$$
 W(\pi'\otimes\epsilon_K)
       =\epsilon_K(-M_{\pi'})W(\pi')=-W(\pi').

$$
Since the archimedean root number of a weight-two form is $-1$,

$$
 W(\pi')=-\prod_{q\mid N}\epsilon_q(\pi').

$$
Combining this with (10)--(12) proves $W((11))=-1$. This settles both extensions with their actual selected sign; the other formal extension cannot be substituted.

## 5. No hidden CM splitting supplies a positive factor

For non-CM $\pi$, (7) is irreducible: the connected algebraic monodromy of $V_\pi$ contains $\mathrm{SL}_2$, while the Artin factor is finite. It remains to check CM forms rather than infer irreducibility from the displayed degree four.

Suppose $\pi=\operatorname{AI}_{L/\mathbf Q}\varphi$ has CM by an imaginary quadratic field $L$. Its conductor is supported on $N$, so $\operatorname{disc}(L)$ is supported there. We have $L\ne K$, since $d\nmid N$. By the induction criterion, a further splitting of (7) could occur only if

$$
                       \xi^c/\xi=\epsilon_L|_{G_K}.      \tag{14}

$$
One sees this by restricting to $G_{KL}$. The infinity types of $\varphi$ and its conjugate prevent invariance under an element not fixing $L$; the remaining nontrivial stabilizer is exactly (14).

Choose a prime $q\mid\operatorname{disc}(L)$. A local representation with $\mathcal K(q)$-invariants is depth zero. It is tame, so $q\ne2$: a ramified quadratic extension of $\mathbf Q_2$ would give a wild quadratic self-twist in the local parameter. At odd $q$, $L_q/\mathbf Q_q$ is ramified, whereas $K_q/\mathbf Q_q$ is unramified.

The global CM form has the local self-twist
$\pi_q\simeq\pi_q\otimes\epsilon_{L,q}$.
A special representation cannot have a nontrivial quadratic self-twist. The remaining depth-zero possibilities are principal series and supercuspidal.

In the principal-series case its two inducing characters must be
$\kappa,\kappa\epsilon_{L,q}$. This includes both conductor exponent one and conductor exponent two; the latter can have both inducing characters ramified. Its central character at $-1$ is nevertheless always
$\kappa(-1)^2\epsilon_{L,q}(-1)=(-1/q)$.
On the other hand (14) forces the finite Cartan character $\theta_q$ to satisfy
$\theta_q^{\,q-1}$ equal to the nontrivial quadratic norm character. Writing its exponent modulo $q^2-1$ gives

$$
                       \theta_q(-1)=(-1)^{(q+1)/2}
                                      =-(-1/q).

$$
This contradicts the central-character equality for an occurring finite type.

In the supercuspidal case the conductor exponent is two. Let $\vartheta$ be the regular parameter of the finite cuspidal type $U_{\pi,q}$. Its ramified quadratic self-twist gives

$$
                  \vartheta^q/\vartheta=\epsilon_{L,q}|_{K_q}.

$$
Together with (14), this says that $\theta_q/\vartheta$ factors through the norm. Its restriction to scalars is trivial, so this norm character is either trivial or the quadratic norm character. Therefore

$$
                         \theta_q\in\{\vartheta,\vartheta^q\}.

$$
These are exactly the two characters omitted from the restriction of the finite cuspidal type to the nonsplit Cartan. This is again impossible.

Higher conductor and wild cases have no $\mathcal K(q)$-invariants. Thus (14) never occurs in the actual cohomology factors. Every noninvariant term considered in §3 remains irreducible. The invariant terms were already treated individually in §4. This completes the proposition.

## Consequences for the original task

The original comparison $E[6p]\simeq A_d[6p]$ genuinely gives a rational point on one of these curves. The proposition says that merely adding its already prescribed 2- and 3-markings does not make the positive central-value method applicable. For example the standard two-level representation has, over $K$, a nontrivial cubic character at 2. It cannot be replaced by an unramified local character to introduce a definite quaternionic prime at 2.

Neither a central derivative nor the associated Mordell--Weil rank is bounded here. No non-CM rational point is removed. Any subsequent consumer must prove an additional nonlinear relation, an appropriate derivative/height constraint, or an independently justified map to a different object on the same original input.

## Primary references

* É. Studnia, *Congruences modulo 23 to $y^2=x^3-23$ are trivial*, arXiv:2507.20801, Proposition 1.5.3, §§2.2 and 2.6: https://arxiv.org/pdf/2507.20801 .
* É. Studnia, *L-functions and rational points for Galois twists of modular curves*, dissertation, 2024, §§3.4--3.6, §§5.3--5.4, Appendix B.3: https://webusers.imj-prg.fr/~elie.studnia/These.pdf .
* É. Studnia, *Compactified moduli spaces and Hecke correspondences for elliptic curves with a prescribed $N$-torsion scheme*, arXiv:2504.06855v2, §4: https://arxiv.org/pdf/2504.06855 .
* L. Cai, J. Shu and Y. Tian, *Explicit Gross--Zagier and Waldspurger formulae*, Algebra & Number Theory 8 (2014), 2523--2572, §3A: https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf .

# R4175 — One fixed rational linear functional reads both moving Fermat digits via the holomorphic line of a weight-three CM motive

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-fixed-rational-linear-functional-reads-both-moving-fermat-digits-via-the-holomorphic-line-of-a-weight-three-cm-motive.md)。以下保留全部证明正文。

# One fixed rational linear functional reads both moving Fermat digits via the holomorphic line of a weight-three CM motive

Let $\mathcal V=L(3C)/(D^2-b)L(C)$ be the [fixed twelve-dimensional space on $X_0(27)$](../notes/2026-12-14-one-fixed-second-order-differential-equation-reduces-both-fermat-first-digits-to-twelve-coordinates-and-computes-their-common-denominator.md), with the invariant differential of $f_0=\theta(D_K)$, its derivation $D$, and $H=A/f_0^{(p-1)/2}$ in characteristic $p$. Here $D_K$ is the Hecke character of the conductor-$27$ elliptic curve. Write $[R]$ for reduction in that quotient, also for a function with cusp poles of order at most $(p+1)/2$ after the pole reduction proved there. On the quotient put $\tau_p([R])=\sum_{H(P)=0}R(P)/(DH(P))^3$.

There is a single $\mathbf Q$-linear functional $\lambda:\mathcal V\to\mathbf Q$ with $\lambda([1])=1$, described below by fixed characteristic-zero modular correspondences. For all sufficiently large inert $p$, on the *entire* reduced space,
$$
               \tau_p([1])\ne0,\qquad
               \tau_p(x)=\tau_p([1])\,\bar\lambda(x).                   \tag{1}
$$
In particular the [two true moving inputs](../notes/2026-12-14-a-fixed-weight-two-supersingular-pairing-and-a-unit-inverse-square-trace-for-the-original-fermat-first-digits.md) satisfy
$$
       \bar\lambda([DH])\ne0,\qquad
       \frac{U_{q,p}}p=
           -\frac{\bar\lambda([R_{q,p}])}{\bar\lambda([DH])}
                           \quad (q=19,37)                              \tag{2}
$$
in $\mathbf F_p$. Formula (1) removes the variation of the *direction* of the supersingular trace, including on classes depending on the study prime. The two numerator vectors in (2) continue to vary.

## The fixed correspondence to level twelve

On the upper half plane set $e(z)=\eta(3z)\eta(9z)$, so $e^2=f_0$. For instance the eta-quotient test gives the normalized cusp form of weight two and level $27$ for $e^2$, whose cusp space is one-dimensional. A weak form $e^3R$ on $\Gamma_0(27)$ has a fixed sign multiplier and has no constant term at any cusp: $e$ has order one-half in the local modular frame and $R$ has integral Laurent powers. The meromorphic poles allowed here are at cusps only. Bol differentiation gives the exact characteristic-zero identity
$$
                \partial_z^2 g=e^3(D^2-b)(e g),
                \qquad \partial_z=(2\pi i)^{-1}d/dz .
$$
It follows directly from $D=e^{-2}\partial_z$ and $b=D^2e/e$.

Make the substitution $z\mapsto2z$. The weight-one form $e(2z)=\eta(6z)\eta(18z)$ has level $108$ and character $\chi=\chi_{-3}$. On this common cover the weight-three form $e(2z)^3$ equals $t(3z)$ for
$$
                        t(z)=\eta(2z)^3\eta(6z)^3 .
$$
The latter is the normalized weight-three CM newform of level $12$, character $\chi$, primitive conductor at $2$. This is also in the [classification of CM eta quotients, Table 1](https://www.wcupa.edu/sciences-mathematics/mathematics/jMcLaughlin/documents/Huber_Liu_McLaughlin_Ye_Yuan_Zhang_CM_eta_quotients_r2.pdf). Its CM character on ideals prime to $2$ can be written as the square of a generator chosen to be $1\bmod2$; the remaining sign disappears. The conductor is $(2)$ because the square is nontrivial on the cubic units, and the associated level is $3N(2)=12$.

Let $\mathcal D$ be parabolic de Rham cohomology in weight three, level $12$ and character $\chi$. We use its description as weak cusp forms modulo Bol derivatives of weak weight-minus-one forms, with coefficients in characteristic zero. This description, its period comparison, and the vanishing-constant-term condition are given by [Kazalicki and Scholl, Theorem 5.1](https://arxiv.org/abs/1301.5876). Pullbacks and finite traces of modular correspondences respect it, either by the period realization or by the weight-minus-one Bol formula. Use the level-$108$ degeneracy $z\mapsto3z$ down to level $12$, and take the normalized weight-three trace adjoint to this pullback. Fix its scalar to send $t(3z)$ to $t$. Thus
$$
 \mathcal A:\mathcal V\longrightarrow\mathcal D,\qquad
 R\longmapsto \operatorname{Tr}_{3}\big(R(2z)e(2z)^3\big),
                            \qquad \mathcal A([1])=t .
$$
All these maps are defined over $\mathbf Q$. They can equally be made on sufficiently fine full levels followed by the rational diamond-character projector. Constant terms stay zero on further covers and under the trace.

## Descent of the finite pairing

For two weight-three functions $F,G$ on a supersingular set use the pairing
$$
                 B_3(F,G)=\sum_x\frac{F(x)G(x)^p}
                                      {\kappa(x)^3|\operatorname{Aut}(x)|},
       \qquad \kappa=\mathrm{KS}^{-1}d A\big|_{\rm ss}.
$$
With compatible Hodge frames, a degree-$l$ isogeny multiplies the numerical value of $\kappa$ by $l$. Consequently a finite trace is adjoint to the corresponding pullback with the common degree normalization. This follows summand by summand by using the dual isogeny and its reversed differential; integer degrees have the same scalar after $p$th power. The formula applies to cusp-polar forms, which are regular on the entire supersingular set. A determinant-one rational quasi-isogeny induces adjoint inverse. For example realizing it by an isogeny of degree $a^2$ and rescaling by $a$ cancels the degree because $a^{p+1}=a^2\bmod p$. The same calculation for the classical good Hecke operator gives its adjoint with the inverse diamond; on the real quadratic character $\chi$ this multiplies its eigenvalues by $\chi(l)$.

Pull first to level $108$ along $z\mapsto2z$, and use the pointwise identity on the source curve
$$
                  \frac{R}{(DH)^3}
                          =\frac{(R e^3)(e^3)^p}{\kappa^3}
                              \quad\text{on the supersingular set}.
$$
It follows from $\kappa=f_0^{(p+1)/2} DH$ there. The two sign factors cancel. The trace down by the other degeneracy gives, with one common nonzero scalar independent of $R$,
$$
                \tau_p([R]) \ \doteq\ B_3(\mathcal A([R]),t)_{12}.       \tag{3}
$$
The scalar is due only to the fixed cover degrees, stack and pullback conventions. It is a unit at all sufficiently large $p$.

For (3) with fixed de Rham classes it is necessary to justify replacing a weak representative by a Bol derivative. This can be done before any reduction of a characteristic-zero characteristic polynomial. Pull such an exact representative at level $12$ back to the common level, where the test is $e(2z)^3$. Write the derivative there as $e(2z)^3\mathscr L'(e(2z)g)$ with the pulled-back invariant derivation and potential, absorbing the fixed scale from $z\mapsto2z$. The residue calculation of the fixed differential equation applies at every supersingular point on this cover. The contribution at the cusps vanishes for all sufficiently large $p$: the weak primitive is fixed, the pulled-back differential has fixed orders there and the pulled-back $H^3$ has poles of order growing linearly in $p$ at every cusp. There are no further poles. The branch locus of the fixed good-level degeneracies is contained in cusps and possible stack stabilizers; on a common fine-level modular stack away from the cusps the maps are étale. The same verification works after taking the finite level and character traces. Thus the right side of (3) respects any prescribed *finite* set of fixed rational cohomology relations for all sufficiently large $p$. Choose a basis of $\mathcal D$ and representatives for it, and use this statement for its finitely many Hecke and normalizer relations below. The resulting linear equalities are valid simultaneously, hence on all residue-field combinations of the basis. No unbounded-pole reduction on the level-$12$ space is being assumed.

## Isolating one characteristic-zero de Rham line

By characteristic-zero Eichler–Shimura theory and newform multiplicity one, the good-Hecke isotypic part $\mathcal D[t]$ is two-dimensional. Indeed $t$ has exact level $12$, so has no degeneracy multiplicities there. A fixed rational Hecke projector $P_t$ separates its good eigencharacters from all others on the finite-dimensional characteristic-zero module. This can be obtained by the Chinese remainder theorem in the semisimple good Hecke algebra; all denominators are hence fixed. The adjoint of this projector also fixes $t$ for the pairing in (3): $\chi(l)a_l(t)=a_l(t)$ for good $l$, by the CM vanishing at inert primes, and $t$ has rational coefficients. Thus for all sufficiently large inert $p$, (3) only reads $P_t\mathcal A([R])$.

Distinguish the two de Rham directions with a fixed correspondence at $3$. Pass to a common finite cover on which $u:z\mapsto z+1/3$ acts with order three. One may intersect the three translates of a sufficiently small finite-index congruence group containing translation by one and its $u$-conjugates, or take the corresponding finite correspondences with a common refinement. After pullback, apply $u-u^{-1}$ and trace back, with the normalized trace adjoint to pullback. Insert the character projector on returning and $P_t$ on both ends, and call the result $J$ on $\mathcal D[t]$. The order-three translation is Petersson unitary and is an isometry for the finite pairing with its inverse as adjoint. On this isotypic component $J$ is therefore skew-adjoint for the test in (3). More explicitly the adjoints of the outer $P_t$ fix $t$ and the same is true after applying $J$ to its line.

On holomorphic $t$, the eigenvalue of $J$ is $b_0\sqrt{-3}$ for a fixed positive rational $b_0$, using $\sqrt{-3}=\zeta_3-\zeta_3^{-1}$ and the stated translation direction. In fact the only coefficients with $(n,3)=1$ have $n=1\bmod3$. Therefore
$$
                (u-u^{-1})t=\sqrt{-3}\, t^{[3]},\qquad
                t^{[3]}=\left(1-\frac{1+u+u^2}{3}\right)t .
$$
The last operator is an orthogonal projection on the cover. Its image is nonzero by $a_1(t)=1$, hence its compressed Petersson coefficient on $t$ is positive. Its trace back followed by $P_t$ is rational since the symmetric average is invariant under $\zeta_3\mapsto\zeta_3^{-1}$. On the antiholomorphic summand the eigenvalue is the conjugate $-b_0\sqrt{-3}$ by the Betti comparison and the real-matrix correspondences. These two eigenvalues give the two distinct eigenspaces of $J$ over $K$. Its positive labeled line is the holomorphic de Rham line spanned by $t$.

Set $P_+=(1+J/(b_0\sqrt{-3}))/2$ on this component. It descends to $\mathbf Q$: the difference of the two additive translates changes sign under the coefficient conjugation of $\zeta_3$, as one sees on Fourier expansions on the common refinement, and so does $\sqrt{-3}$. Equivalently this follows from the action on the two corresponding level structures and pullback and trace. Define the functional by
$$
                       P_+P_t\mathcal A(x)=\lambda(x)t.                \tag{4}
$$
At an inert $p$ the finite pairing in (3) satisfies
$$
      B_3(JF,t)=-B_3(F,Jt)
           =(-b_0\sqrt{-3})^p B_3(F,t)
           = b_0\sqrt{-3}\,B_3(F,t).
$$
These equalities on representative classes use precisely the fixed finite collection of Bol relations justified above. They kill the negative de Rham eigenspace and imply (1) up to the possible zero common scalar. Since $\mathcal A([1])=t$, that scalar is $\tau_p([1])$. The previous fixed-equation result gives $\tau_p([DH])=\sum (DH)^{-2}\ne0$ at every sufficiently large inert $p$, and $[DH]$ lies in the same reduced twelve-dimensional space. Thus the scalar is nonzero and (1)–(2) follow.

One can also check the residual weights in (3) directly on the level-$12$ supersingular divisor. The restriction sequence for cusp forms of weight three has kernel the space of weight $4-p$ cusp forms multiplied by the Hasse invariant. The possible contribution from the cokernel is dual, by Kodaira–Spencer and Serre duality, to modular forms of weight $p-2$ and the inverse character. Tate factors in the good Hecke action are powers of the determinant. The target residual representation of $t$ is the induction of the square of the fundamental character of niveau two at $p$; on norm-one tame inertia its two exponents are $2,-2$ modulo $p+1$. For weight $p-2$ in the Fontaine–Laffaille range, the ordinary inertia characters restrict trivially there; in the irreducible niveau-two case the two restricted exponents are $p-3,3-p$, i.e. $-4,4$. Twisting by determinant, dualizing, and changing the unramified character do not alter this comparison. The Eisenstein systems also have trivial restriction there. Thus none of these cokernel systems is the target at a sufficiently large inert prime. This checks the target weight in the supersingular restriction sequence independently of the nonzero denominator in (2).

## An independent quotient calculation

There is also a direct proof of the fixed direction on $\mathcal V$ using the [order-eighteen normalizer quotient and its explicit potential](../notes/2026-12-14-a-single-hypergeometric-convolution-of-the-unprojected-norm-correspondences-reads-both-original-fermat-first-digits.md). In that notation $G=\langle z\mapsto z+1/3,W_{27}\rangle$ preserves the trace exactly: $H$ and $\omega$ transform by the same character $c$ on the two generators, so $DH$ is fixed. Over characteristic zero and all sufficiently large primes, $L(3C)^G$ is spanned by $1,J$. Equivariance with the twist $c^{-2}$ shows that the invariant part of $\mathscr L L(C)$ is the image of the $c^2$-part of $L(C)$. This part is spanned by $1/X_1$: on the translation quotient it has the allowed simple poles at $X_1=0$, and any element of the same character divided by $1/X_1$ is an invariant function with no pole except possibly at the zero of $1/X_1$. There its pole order is at most two, strictly below the ramification index six. Thus the ratio is constant. The displayed recurrence in the linked proof starts with $a^2\mathscr L(1/X_1)=2+9J$. Averaging by $G$ is exact away from $2,3$ and gives $\mathcal V^G$ one-dimensional with normalized values $1,-2/9$ on $1,J$. The average is rational since the generator $s$ is conjugated to $s^{-1}$ and $W_{27}$ is rational. The direct trace recurrence for all degrees up to $(p+1)/6$, with the nonzero value on $DH$, ensures $\tau_p(1)\ne0$ independently. Hence this rational average gives (1) on the full moving vector space. It equals (4) over $\mathbf Q$ since the two rational maps have equal reductions for infinitely many primes.

The calculation identifies the linear functional on the actual reduced inputs before taking its residue at any study prime. It does not bound the vanishing of its numerator on those varying inputs.

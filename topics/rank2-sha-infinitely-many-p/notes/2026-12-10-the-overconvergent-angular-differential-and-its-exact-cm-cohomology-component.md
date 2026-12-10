# The overconvergent angular differential and its exact CM cohomology component

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and let $C,B$ be the original coefficient-$225$ section and its unit frame. Retain the complete old table $w_c(\alpha,\beta)$ modulo $180$ of [the split divisor series](2026-12-10-a-fixed-split-prime-divisor-series-and-holomorphic-theta-coefficients-for-the-original-first-derivative.md). We give a strict-neighborhood realization of the differential whose local logarithmic coefficients occur in [the fixed Jacobian comparison](2026-12-10-removing-the-complete-cm-euler-factor-with-a-single-fixed-jacobian-logarithm.md). The set of study primes and the precise finite trace needed for its undepleted input are specified below.

## The separate old coordinates and their weight-one forms

For $\mathfrak l$ above $2,3,5$ let $m_{\mathfrak l}=v_{\mathfrak l}(180)$ and split the sum over $\alpha\ne0$ according to $\min(v_{\mathfrak l}(\alpha),m_{\mathfrak l})$ at each such place. Choose the corresponding generator $d_1$ from the products of $2,\delta,5$ and write $\alpha=d_1 u$. At each place with value less than $m_{\mathfrak l}$, $u$ is a unit and has a residue modulo $\mathfrak l^{m_{\mathfrak l}-v_{\mathfrak l}(d_1)}$. At a saturated place $u$ is unrestricted and has no residual index there. Do this separately for $\beta=d_2v$. The physical table restricts to a function of these two finite unit groups. Its finite character expansion costs fixed denominators only. The independent rotations by $\mu_6$ in the two original coordinates imply that every character with nonzero coefficient is trivial on the global units separately in its own slot. Since $h_K=1$, passing to ideal sums now gives the factor $6$ in each variable. All $d_i/\bar d_i$ are signs, so their logarithms are zero. In particular no additive angular constant is created by a saturated stratum.

Use the following unary series, initially at primitive conductor and then with the omissions of the given stratum:
$$
 G_\chi=\sum_{(\mathfrak a,p)=1}\chi(\mathfrak a)q^{N\mathfrak a},
 \qquad
 A_\chi=\sum_{(\mathfrak a,p)=1}\chi(\mathfrak a)
               \log_p(u/\bar u)q^{N\mathfrak a},\qquad \mathfrak a=(u).
$$
Primitive ramified factors are extended by zero. For another required old omission at a place where $\chi$ is unramified, apply $1-\chi(\mathfrak l)V_{N\mathfrak l}$ to each series: multiplying a generator by $2$, $\delta$ or $5$ contributes zero to its angular logarithm. Fixed dilations by $Nd_i$ must then still be applied. $G_\chi$ is the $p$-depletion of the ordinary classical weight-one theta expansion in the sense of deleting all $p$-multiple coefficients. If the theta series has a constant, $1-V_pU_p$ also deletes it. This construction on the canonical subgroup has a common strict neighborhood for each finite set of inputs.

If $\chi=\chi^c$, then $A_\chi=0$ coefficient by coefficient by pairing conjugate ideals; the omitted old primes are themselves stable under conjugation. $G_\chi$ can be Eisenstein in this case. Conversely for a non-self-conjugate character there are split prime ideals prime to all the omitted factors with $\chi(\mathfrak l)\ne\chi(\bar{\mathfrak l})$, by the prime ideal theorem in ray classes. The coefficient at their norm is nonzero: the marked $\mathfrak l$-generator divided by its conjugate is a $p$-adic unit of infinite order, hence its logarithm is nonzero. Thus the vanishing in the reducible case is exact even with these fixed omissions.

For non-self-conjugate $\chi$, set $\nu=\chi/\chi^c$. We use the unary result proved in [the half-slope Hamilton comparison, sections on weight differentiation and real multiplication, equations (4)–(7)](2026-12-09-the-supersingular-hamilton-derivative-in-the-half-slope-projection-of-products-of-weight-one-forms.md). Only its conclusion for a single ideal character and its old Euler factors is used. When $\nu$ has order greater than two, the two $p$-regular weight-one refinements at a good inert $p$ are étale in weight. The derivative at zero of $H(s)-\nabla_{1-s}^{s}H(-s)$ for the averaged depleted branches is a fixed-weight-one overconvergent cusp form. In the locally analytic Gauss–Manin construction the lower nilpotent operator kills the second summand at a dense set of integers by Bol's formula. Its vanishing throughout the disk puts that summand in the overconvergent weight sheaf. The averaged diagonal deformation formula has a nonzero coefficient of $\log_p(u/\bar u)$ by the independence of the two marked unit logarithms. Therefore this derivative, after a nonzero scalar factor, is precisely $A_\chi$. The argument works after a finite local coefficient extension. See [Graham–Pilloni–Rodrigues Jacinto, Theorem 2.3.2 and §6.3](https://arxiv.org/abs/2311.14438) and [Darmon–Lauder–Rotger, §2.2 and Theorem 2.3](https://arxiv.org/abs/1903.02818).

When $\nu$ has order two let $F_\chi$ be the real quadratic subfield of the projective biquadratic field. Require $p$ to split in $F_\chi$. The eigencurve there is smooth and its weight map is ramified, yielding a nonzero vertical tangent. On inertia the determinant-fixed cocycle is nonzero and strictly triangular in the real inducing basis; both off-diagonal projective character lines have nonzero component, since a single such line consists of invertible matrices away from zero. Averaging the two quadratic-twisted refinements leaves the nonzero $K$-diagonal anti-invariant character, which is a multiple of $\log_p(u/\bar u)$. This gives $A_\chi$ as a fixed-weight-one overconvergent cusp form also in this case. For the unramified character at the old ramified prime $3$, the opposite inertia eigenspaces give the two genuine primitive factors under twisting. The determinant gives the sum of their logarithmic parameter derivatives; in the weight family it cancels the derivative of $\log_p(3^j)$ at $3^j$, and in the vertical family the sum is zero. This restores all $3$-powers in the primitive ideal sum. The inert old places and the separately imposed omissions are as above. See [Bellaïche–Dimitrov, Theorem 1.1](https://people.brandeis.edu/~jbellaic/preprint/wt1-eigencurve-duke-final.pdf) and [Darmon–Lauder–Rotger, Theorem 1 and §2](https://people.maths.ox.ac.uk/lauder/papers/DLR3.pdf).

Take the compositum $F_{\rm re}$ of these real fields over the characters occurring in the physical table, with empty compositum $\mathbf Q$. Each is unramified outside $2,3,5$, so $F_{\rm re}\subset\mathbf Q(\sqrt2,\sqrt3,\sqrt5)$. In the remainder take good primes inert in $K$ and split in $F_{\rm re}$, excluding a fixed finite set. The set has density $1/(2[F_{\rm re}:\mathbf Q])\ge1/16$ among all rational primes and contains the good progression $p\equiv-1\bmod120$ outside the exclusions. With $g_p=(1+p\delta)/(1-p\delta)$ the entire $2\log_p(g_p)S_c$ is now the finite linear combination with the original Fourier weights of
$$
 A_\chi(q^{Nd_1})G_\psi(q^{Nd_2})
       +G_\chi(q^{Nd_1})A_\psi(q^{Nd_2}).                           \tag{1}
$$
Every term contains an angular cusp form or is zero, including terms whose other factor is Eisenstein. This proves $S_c\in S_2^\dagger(\Gamma_1(N))$ for a common fixed tame level $N$ supported on $2,3,5$. For a fixed $p$, all factors and all $c$ live on a common strict neighborhood after shrinking it. The table, dilations and tame level are fixed as $p$ varies. The conclusion does not require a uniform overconvergence radius in $p$.

## The proper CM class and an exact traced differential

Let $f_c$ be the actual fixed form (2) of the Jacobian comparison, with $\kappa_p=-24D(p+1)/(p\delta)$ and $F'(0)$ the native first derivative. On a Banach stage for the finitely many forms in (1) and $f_c$, $U=U_p$ is completely continuous. Equation (4) of the Jacobian comparison gives a bounded orbit of every individual Fourier coefficient of $(U/p)^L(S_c-\kappa_p F'(0)f_c)$. On the slope-at-least-one summand the powers of $U/p$ are bounded in Banach norm: in the finite slope-one space the Jordan formula uses bounded binomial coefficients, and the compact remainder above slope one has strictly smaller spectral radius. Subtracting this part on a finite list of coefficients separating the finite-dimensional slope-below-one space gives bounded powers on that space as well. Its inverse powers tend to zero. Therefore
$$
             \mathcal P_{<1}S_c=\kappa_p F'(0)f_c.                   \tag{2}
$$
Indeed $f_c$ is entirely of slope $1/2$ by the two conjugate $p$-roots of its $K$-CM packets, including old multiplicities. This proof uses the exact finite-depth bounds, so an additional slope in $(1/2,1)$ cannot survive.

At the cusps the differential of (1) has no residues. For the remaining annular ends use the residue sequence for the ordinary wide open of the tame modular curve. Between proper de Rham cohomology and the annular residue space, the latter has crystalline Frobenius equal to $p$ times a permutation (after resolving fields of definition), by local degree $p$ on each punctured residue disk. The relation $U=p\Phi_{\rm crys}^{-1}$ with its finite diamond factor makes the action on this residue quotient invertible with bounded inverse powers. By (2), $U^L S_c$ tends to zero in norm. Residue equivariance now gives zero at each end. Thus $[S_c\,dq/q]$ is a class in proper parabolic cohomology. In characteristic zero this proper space has a fixed rational Hecke projector $e_{\rm CM}$ for all the tame $K$-CM systems: the semisimple unramified Hecke action on Betti cohomology separates the finitely many cuspidal systems, and this subset is stable under Galois. One may choose a single rational polynomial $E_{\rm CM}$ in finitely many good tame Hecke operators realizing the projector on proper cohomology. Omit their primes among the study primes. We use that polynomial, without asserting idempotence on the whole infinite-dimensional space of forms.

The crystalline slopes on proper $H^1$ lie in $[0,1]$, and on its $K$-CM part all slopes at these inert $p$ are $1/2$. Therefore (2) and compatibility of the quotient map with $U$ give the exact equality
$$
 e_{\rm CM}[S_c\,dq/q]=\kappa_p F'(0)[f_c\,dq/q].                  \tag{3}
$$
Coleman's quotient by $\partial M_0^\dagger$ now gives an overconvergent weight-zero primitive of $(E_{\rm CM}S_c-\kappa_p F'(0)f_c)dq/q$ on the ordinary wide open, including its supersingular annular ends. This conclusion specifies the primitive on a strict neighborhood and does not assert extension across the centers of all supersingular disks. See [Coleman, Theorem 5.4 and §6](https://wstein.org/people/coleman/papers/classical_and_overconvergent_forms.pdf) and [Darmon–Rotger, §2, diagrams (10)–(11)](https://web.mat.upc.edu/victor.rotger/docs/DR1.pdf).

There is a direct statement about the undepleted multiplicative coefficients. Write $\Phi$ now for the coefficient Frobenius followed by $q\mapsto q^p$, as in (5)–(6) of the Jacobian comparison. With its fixed global basis and its $\mathcal Z=\sum_c e_c\partial^{-1} f_c$, the exact norm extraction at every index divisible by $p$ gives
$$
 U\partial(1-(\Phi/p)^2)H_p=2\log_p(g_p)\sum_c e_c U S_c .         \tag{4}
$$
In particular the traced differential with expansion
$$
 E_{\rm CM}U\partial\{(1-(\Phi/p)^2)H_p-\beta_p\mathcal Z\}\,dq/q,
           \qquad \beta_p=2\log_p(g_p)\kappa_p F'(0),
$$
is exact in overconvergent de Rham cohomology. It is represented by a derivative of an overconvergent function since its summands are overconvergent and have zero class and zero residues. For the fully Euler-corrected expression $(1-(\Phi/p)^2)(H_p-\gamma_p\mathcal Z)$, the traced differential is identical: the difference before the trace is $\beta_p\mathcal Z^{[p]}/(p+1)$, and $U\partial\mathcal Z^{[p]}=0$. Thus one true $U$-trace suffices to identify the geometric primitive of the fixed multiplicative inputs. No overconvergence of the untraced $H_p$ was assumed.

Finally at $c=1$ the fixed form $f_1$ is nonzero. A fixed de Rham covector $\eta$ with nonzero cup against $[f_1\,dq/q]$ exists by duality. Formula (3) gives
$$
 \kappa_p F'(0)=
 \frac{\langle[S_1\,dq/q],e_{\rm CM}^{*}\eta\rangle}
      {\langle[f_1\,dq/q],\eta\rangle}.                              \tag{5}
$$
This is an equality of proper cohomology pairings on the stated inert set. The numerator still uses the full original logarithmic differential. Computing it as a nonzero regulator of fixed algebraic data, or proving its nonvanishing at infinitely many of these primes, remains open.

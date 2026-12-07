# Cubic CM Selmer classes and two Gauss–Manin rows on the original elliptic-curve characters

Use the two fixed curves and their complete Kato functions in [R1260](../results/R1260-two-fixed-reciprocal-cm-units-and-the-entire-normal-local-digit.md). Throughout $p$ is a sufficiently large good inert prime, $K=\mathbf Q(\sqrt{-7})$, $F=K_p$, $q=p^2$, $M=q-1$, and $\rho,\bar\rho$ are the two labelled CM characters with product $\chi_{\mathrm{cyc}}$. All functions include the entire original tame divisor. Write $s=\dim_{\mathbf F_p}\mathrm{Sel}_p(E/\mathbf Q)$, $G=D\log\Phi=\sum_m f_m z^m$ in its native invariant logarithm, and let $\mathcal D$ denote the weight-raising Gauss–Manin operator using the CM complementary de Rham line continued horizontally in the divided-power deformation at this point. Tensor powers of the invariant differential are suppressed in scalar expressions, and integral unit frames are used.

## The row for a fixed higher-weight motive

For a fixed integer $h\ge1$, put $V_h=F(\rho^{h+1}\bar\rho^{-h})$, with its usual character lattice and Bloch–Kato local conditions. Write $r_h=\dim_F H_f^1(K,V_h)$. Then
$$
 v_p(f_{(h+1)(p-1)})\ \ge\ r_h.                                   \tag{1}
$$
In particular $f_{2p-2,+}\in p\mathcal O_F$ and $f_{2p-2,-}\in p^2\mathcal O_F$ for all sufficiently large inert $p$.

Here are the integral local details for (1). The dual $V_h^*(1)$ has character $\rho^{-h}\bar\rho^{h+1}$. Its residual tame character is $\omega^N$ where $N=(h+1)p-h$. The ordinary Kummer unit in $H^1(F,V_h/p)$ means the Kummer image with the dual twist removed; it belongs to the $\omega^N$ component after passage to the first division field. The finite-condition calculation uses [Calegari–Emerton–Gee–Mavrides, §§3.3–3.5, particularly Corollary 3.3.3 and Theorem 3.5.3](https://math.uchicago.edu/~emerton/pdffiles/explicitBDJ.pdf). Apply their calculation to the **dual** character, taking the positive labelled index $i$ with weight $h+1$, the other index with magnitude $h$, and the singleton $J=\{i\}$. No exceptional pattern of weights occurs for $p>2h+3$. The corresponding exponent in (3.6.3) is
$$
 \xi_i=p^2(h+1)-ph=pN.
$$
The two Artin–Hasse unit exponents for this tame character are $N$ and $N'=(p-h)p+h$, the two rotations of the base-$p$ digits $h,p-h$; both are prime to $p$, and $N<N'<M$. Their residue computation (3.5.4) tests $n'p^a=\xi_i$. Only $n'=N,a=1$ occurs, and the embedding matches: after the physical Frobenius the digit with exponent $N$ is transported to the positive index. Equivalently no digit is $p$, so $\mu(J)=J$, and the basis row for that index is the dual of the AH unit with exponent $N$. Their scalar $\lambda_{\sigma_i,\mu^{-1}}$ selects the nonzero unramified component. If necessary pass to a prime-to-$p$ unramified extension to trivialize it and replace their $(q-1)$st root of $-p$ by the LT root $\pi$, $\pi^M=p$; the ratio is an unramified Teichmüller unit (an extension of degree two suffices for the sign). This rescales the corresponding AH leading component by a nonzero scalar. Restriction and corestriction preserve this line. The reduction of the integral finite subspace for the given fixed crystalline lift is in the crystalline-extension line computed there. It is exactly this line since the rational finite subspace has dimension one by the de Rham dimension formula, its integral lattice is saturated, and the residual character is nontrivial.

For clarity, the measured row on an arbitrary local Iwasawa unit is $[Y^{N-1}]D\log\mathrm{Col}(u)$. This factors through the first-layer Kummer class modulo $p$. Evaluate at $\pi$; as $N<M$, the truncated ring $\mathcal O_{F(\pi)}/(\pi^{N+1})$ is the equal-characteristic truncated polynomial algebra $k[Y]/(Y^{N+1})$, with residue coefficients and $Y=\pi$. Prime-to-$p$ scalar extensions do not change this calculation. The ghost $[Y^{N-1}](d\log u/dY)$ is additive and kills $p$th powers. The LT differential satisfies $\ell'\equiv1\bmod p$ (differentiate $\ell(Y^q-pY)=-p\ell(Y)$), so this is the same invariant derivative. On the AH basis the high element has no term of this degree, and the low element gives $N$ times its nonzero coefficient in the indicated residue embedding. The exterior coefficient projection to $\omega^N$ selects precisely this embedding; the other has character $\omega^{pN}$. Evaluation of the Tate basis twist at this first layer changes no residual character since it becomes trivial there. Thus our row is a scalar multiple of the reduction of the finite **dual** cohomology line acting by local reciprocity. Integral local Tate duality annihilates the reduction of the finite lattice for $V_h$.

Apply the [characterwise maximal-minors presentation of R1262](../results/R1262-the-entire-selmer-determinant-and-both-integral-native-coefficient-windows.md) with the fixed twist $V_h$, equivalently by twisting the universal unit with $\rho^h\bar\rho^{-(h+1)}$. The old finite signs are unchanged since the two exponents sum to $-1$ on the quadratic finite character. The same order-prime-to-$p$ nontrivial inertia at every old bad prime gives the usual unramified conditions. The local $H^0,H^2$ vanish residually since neither character in the dual pair is trivial. The integral row just computed specializes the wild group-ring action by the ratio of $\rho^N$ and the residual-unit twist character $\rho^{-h}\bar\rho^{h+1}$, which reduces to augmentation. Its residual kernel on the global complex contains the reduction of the saturated $r_h$-dimensional usual Selmer lattice (residual $H^0=0$ gives injection). Unit-pivot elimination gives divisibility by $p^{r_h}$. The row is integral in $z$ because $N-1<q-1$ and the strict LT logarithm is $Y+O(Y^q)$. As in R1262 the finite smoothing multiplier on this same angular coefficient is $\pm(25+5^N)/2$, a unit for sufficiently large $p$, and the change of compatible generator is a unit. This proves (1).

We verify the rank input used for the cubic character. The two character components are interchanged by conjugation; Shapiro identifies the $F$-dimension over $K$ with the usual rational Bloch–Kato rank of the self-dual central induction of the weight-four CM newform. For the specialized global two-term matrix append a rational row given by the local dual exponential (its kernel is the finite line, by crystalline duality and the absence of a Frobenius eigenvalue one). There is just one place above $p$ and no missing singular local condition elsewhere: old ramified inertia has no invariants, and at the remaining primes the matrix uses unramified conditions. By [Tsuji, *Explicit reciprocity law and formal moduli for Lubin–Tate formal groups*, J. reine angew. Math. 569 (2004), 103–173](https://doi.org/10.1515/crll.2004.022), see also [the author's account, Theorems 1.4 and 4.1 and p. 8](https://swc-math.github.io/dls/DLSTsuji1.pdf), the original global elliptic-unit zeta class under this row is proportional to the complete primitive central $L(\psi^{2h+1},h+1)$. One uses $(k,j)=(h+1,h)$ and the conjugate embedding. The difference $k-j=1$ avoids the exceptional weight-two proviso. Tsuji's global special-value formula already descends the positive finite-level dual exponential; it is not an assertion that a raw trace at level zero has no Euler factor. The finite sign, smoothing and primitive conductor are those of the same character twist. When the central value vanishes, the determinant vanishes over $F$, hence the augmented matrix has a nonzero kernel. That kernel is the rational finite Selmer space. This argument proves positive dimension without an equality of analytic and algebraic ranks.

For $h=1$ both central values vanish by [the fixed exact contact-order certificate](../results/R1261-exact-normal-orders-and-the-original-third-and-fourth-transverse-units.md). The respective root numbers are $-$ and $+$. To deduce the asserted lower bound of two for the second curve, apply [Johansson–Newton, Theorem 1.2.3](https://research.chalmers.se/publication/512471/file/512471_Fulltext.pdf) to the central weight-four modular representation over $\mathbf Q$. The character is trivial, $p$ is good and the local automorphic component there is unramified principal series. Their extra finite place away from $p$ can be taken to be $7$. In fact the local character $\mu$ of the ramified extension $K_7$ induces an irreducible Weil representation: $\mu^c(\sqrt{-7})/\mu(\sqrt{-7})=\mu(-1)=-1$ by its nontrivial quadratic residue character of conductor $(\sqrt{-7})$ and the odd exponent $3$. Unramified absolute-value twists and the rational quadratic twists by $\pm506$ preserve this ratio. Thus the local representation at $7$ is supercuspidal. All hypotheses of that published parity theorem apply, and the nonzero Selmer rank of the negative curve's cubic motive is even. This establishes the claimed $p^2$ divisibility.


## Two Gauss–Manin rows on the original elliptic curves

For $1\le l<p$, put $m=l(p-1)$. At the same good inert primes the original elliptic-curve Selmer dimension controls
$$
 v_p\!\left(m!\mathcal D^{\,j} f_m\right)\ \ge\ s,
 \qquad j=l-1,\ l .                                               \tag{2}
$$
Here the normalized invariant differential has been used to turn the final tensor into a scalar. This inequality concerns all the old marks transported as tame torsion in the one-dimensional deformation. In particular $\partial_a f_{p-1}\in p^s\mathcal O_F$ in the actual quartic coordinate.

We describe the functional on **every** element of the local Iwasawa module. [Tsuji, author's account pp. 4–5, Proposition 2.2](https://swc-math.github.io/dls/DLSTsuji1.pdf), gives the canonical integral norm-preserving lift of any Coleman unit to the universal deformation at this supersingular curve. This is an isomorphism on the entire group of norm-compatible units. For $p$ unramified in $K$ the CM decomposition of $H^1_{\rm dR}$ on the fixed curve is integral. On the divided-power completion of the deformation extend its complement by horizontal transport, project the Gauss–Manin connection along this line and use the Kodaira–Spencer isomorphism. This is Tsuji's integral operator $\mathcal D:\omega^n\to\omega^{n+2}$, as on p. 4 of the same source. Its first $j<p$ jets at the fixed point can equally be evaluated in ordinary Taylor coordinates, since all divided-power factorials through this order are units. Work on a fine tame cover if necessary and descend the resulting values.

Let $\widetilde U$ be the universal lift. Its relative invariant derivative $g=D\log\widetilde U$ is integral. Write $g_0$ for its value at the zero section as a relative weight-one form, and put $A_m=(D^m g)|_O$, a relative integral form of weight $m+1$. All three operations, including restriction to the zero section, commute with the smooth tame marking. The calculation is additive on input units and extends to their external $\mathcal O_F$-linear combinations. The two scalar rows are $\mathcal D^j A_m$ on this universal lift, evaluated at the original CM point. They are bounded integral linear maps of the local Iwasawa module; for each $m,j$ they use only finite jets of the continuous integral Coleman map and of its norm-compatible lift (the inverse of the specialization isomorphism of complete unit groups). Equivalently the map between compact integral unit groups is a continuous bijective homomorphism and its inverse is continuous.

For clarity about the character, multiplication by a number $\alpha\in\mathcal O_K$ prime to $p$ acts on the completion at the fixed CM curve by its étale isogeny correspondence, hence acts on the universal lift by uniqueness. One can choose $\alpha\equiv1$ at the fixed old conductor. The differential and the complementary de Rham line at this point are the $\alpha$ and $\bar\alpha$ eigenspaces; their horizontal transports remain equivariant. Directional differentiation on the deformation contributes the scalar $\alpha/\bar\alpha$ to this action. For example, in a flat two-dimensional frame with CM fiber $\omega,\eta$, compare the Hodge line $\omega+x\eta$ with its pullback from $\omega+x'\eta$. Its pullback is $\alpha\omega+\bar\alpha x'\eta$, so $dx'/dx=\alpha/\bar\alpha$ at the fixed point. For repeated differentiation use the covariant operator: both the projected connection and the Kodaira–Spencer map commute with the isogeny, with the determinant $N(\alpha)$ on the polarization. Thus on a physical row with $n$ invariant fiber derivatives and $j$ horizontal derivatives the exact scalar is $\alpha^{n+2j}/N(\alpha)^j=\alpha^{n+j}\bar\alpha^{-j}$. This also agrees with the $(k,j)=(n+j,j)$ twist of Tsuji's Theorem 4.1. The CRT makes these $\alpha$ dense in $\mathcal O_F^\times$, giving the claimed continuous action for the whole local division group. No separate high-weight Euler factor is inverted in this argument. With $n=m+1$ its tame exponent is $n-j(p-1)=1+(l-j)(p-1)$. Hence $j=l$ selects precisely the original $\omega$ row, and $j=l-1$ the original conjugate $\omega^p$ row. Their wild twists reduce to the respective native augmentation.

For a single physical unit, on the full special-fiber deformation in characteristic $p$, the relative invariant derivation satisfies $D^p=H D$ in a frame, where $H$ is the Hasse invariant. The logarithmic derivative identity $D^{p-1}(D\log U)=D^p U/U-(D\log U)^p$ follows from the iterated Leibniz rule (equivalently the characteristic-$p$ identity $(D+g)^p=D^p+g^p+D^{p-1}g$ for multiplication by $g$). The invariant derivation kills $H$ on every elliptic fiber. Applying $D^{p-1}$ repeatedly gives on the entire zero section
$$
 \bar A_m=H^l g_0-H^{l-1}g_0^p.                                  \tag{3}
$$
These are sections of the same weight, with $H$ in weight $p-1$. At the supersingular center $H=0$. By the Leibniz rule and $\mathcal D(g_0^p)=0$ in characteristic $p$, the $(l-1)$st derivative of (3) there is
$$
 -(l-1)!(\mathcal D H)^{l-1}g_0^p .
$$
The $l$th derivative there is $l!(\mathcal D H)^l g_0$ plus a scalar multiple of $g_0^p$. With external coefficients the physical powers are taken before extending linearly. The functional $g_0^p$ at the fixed point has tame type $\omega^p$, so it vanishes on the $\omega$ projector. On the $\omega^p$ projector it is precisely physical Frobenius *after* applying the ordinary $g_0$ functional to the external-conjugate class. The local finite Kummer condition is annihilated by these residual rows, using the integral $g_0$ reciprocity and its external conjugate from R1262. The local source is the entire characterwise module, not only elliptic units. Appending the rows to the two original global matrices proves (2) by the residual Selmer determinant.

Finally the concrete input is the original signed $\Phi$ in the actual smooth family. In fact at every fiber the divisor shows that the product of all $p$-translates is its pullback under $[-p]$, with the Frobenius permutation of the prime-to-$p$ marks; the identity also holds after $5$-smoothing. The scalar normalization is fixed by its value at $O$: all nonzero odd-order kernel points cancel in opposite pairs and $\Phi(O)=1$. It is the universal lift by uniqueness. Multiplication by the rational integer $5$ gives the smoothing factor $\pm(25+5^{m+1})/2$, since the normal factor $5/\bar5$ is one. This is a unit outside the fixed small exceptions. Thus $A_m=m! f_m$ for the unsmoothed full family up to precisely the invertible factors already removed. For $l=1$ the size of $\mathcal D f_{p-1}$ together with that of $f_{p-1}$ from R1262 gives the assertion about $\partial_a f_{p-1}$; the Kodaira–Spencer coefficient and the frame correction are integral units or integral scalars at every sufficiently large prime.

## The scalar correction in the complementary square

In the common quartic model let $w=2p-1$, $a_0=21d$, $b=112d^2$, $\Delta=a_0^2-4b$, $\kappa=5/(14d)$. In this paragraph $w$ denotes the weight, and write $y^2=1+at^2+bt^4$ for the quartic equation. In the frame $\omega=dt/y$ let $P(a)$ be the coefficient of $\omega$ in the projected derivative $\nabla_{\partial_a}\omega$, and $\mathcal D(f\omega^w)=h(a)(\partial_a+wP)f\,\omega^{w+2}$. All coefficients and first derivatives used here are integral, with $h(a_0)$ a unit after the fixed finite exceptions. By the original period formula $P(a_0)=\kappa$. Indeed the two quasiperiods have the same holomorphic coefficient $A_C=9d/4$, and the period calculation in [the full normal derivative](2026-12-07-the-entire-high-quartic-coefficient-as-one-normal-derivative.md) gives the projected coefficient $(2x_B+2A_C)/\Delta$. The horizontal linear functional on de Rham cohomology annihilating the flat complementary line evaluates $\omega$ to a nonzero local period $\Omega$ and satisfies $\Omega'/\Omega=P$. Direct differentiation gives
$$
 4((a^2-4b)\partial_a^2+2a\partial_a+1/4)(dt/y)
       =d\{t(1-bt^4)/y^3\}.
$$
Hence $P'(a_0)=-(2a_0\kappa+1/4)/\Delta-\kappa^2=201/(98d^2)$. The same identity can be used over the complex numbers or in the unramified divided-power neighborhood.

It follows by applying the covariant operator twice, now retaining its lower-weight terms, that
$$
 (\partial_a+w\kappa)^2f_{2p-2}
 \equiv -wP'(a_0)\, f_{2p-2}\pmod {p^{s-1}}.                     \tag{4}
$$
Here $\kappa$ is held constant in the operator on the left. In fact the difference between the left plus $wP'f$ and $h^{-2}\mathcal D^2 f$ is $-(2P+h'/h)h^{-1}\mathcal D f$ at the fixed point, and (2) for $l=2$ bounds both covariant terms since $v_p((2p-2)!)=1$. Substituting in equation (3) of [the full complementary square](2026-12-07-the-complementary-inert-coefficient-and-its-complete-characteristic-zero-normal-square.md), the complete $\nabla^2\log\phi$ summand after division by $2p$ on a bad prime equals
$$
 -\frac{P'(a_0)}2\cdot\frac{f_{2p-2}^{\,\sigma}}p\pmod p.        \tag{5}
$$
Indeed $s\ge4$ on the positive bad row and $s\ge5$ on the negative one, $v_p(\lambda)\ge-1$, $\partial_a f_{p-1},f_{p-1}\in p^s$, and $f_0=0$. Formula (1) kills (5) on the negative row. It remains one identified lower coefficient on the positive row. The other summands of the full square, its polynomial ends and the two original elliptic-curve Selmer tests remain in force; no horizontal prime nonvanishing follows from (1)–(5).

## The entire proper square reduces to the same two fixed scalars in both windows

Here $d(z)=\kappa z+\lambda z^p$ denotes the velocity field of the complementary-square note, and $d=506$ remains the curve parameter when it occurs as an integer. Write $H_0=1/y=(1+at^2+bt^4)^{-1/2}$ to avoid confusing this reciprocal function with the Hasse invariant. All computations in this section before the last reduction are in characteristic zero. In particular double derivatives of the moving old marks are included. Set
$$
 A(t)=\frac{P_t(t)}{2P(t)},\quad
 B(t)=\frac{t^2}{P(t)}-\frac{2a}{\Delta},\quad
 C(t)=-\frac{t(1-bt^4)}{4\Delta P(t)},\qquad P(t)=1+at^2+bt^4 .
$$
Here $\Delta=a^2-4b$ when differentiating the family. Let $u_i=t_i(a)$ be each complete Frobenius-conjugate old mark, with signed multiplicity $m_i$ and velocity $v_i=u_i'$. Since $I(u_i(a),a)$ is a flat rational combination of periods, it satisfies the homogeneous Picard–Fuchs equation already proved. Applying the chain rule to the incomplete integral and using its exact differential above gives
$$
 v_i'=A(u_i)v_i^2+B(u_i)v_i+C(u_i).
$$
For the moving variable under $\nabla=\partial_a|_z+d(z)\partial_z$, $v=\nabla t=(d-I_a)/H_0$ satisfies instead
$$
 \nabla v=A(t)v^2+B(t)v+C(t)+
    (d'd+2ad/\Delta+z/(4\Delta))/H_0.
$$
Indeed $\nabla^2 z=d'd$, whereas each flat period satisfies the homogeneous equation. Also
$\partial_t v=d'- (\partial_a H_0)/H_0+A(t)v$.
Insert these three identities in (2) of the complementary-square note. Because $\partial_z\log H_0=-A/H_0$, the terms quadratic in $v-v_i$ combine with $A(t)(v_i^2-v^2)$. The sole remaining coefficient multiplying $\sum_i m_i(v-v_i)/(t-u_i)=\nabla F$ becomes $2d'+2a/\Delta$. For each fixed branch $P(r)=0$ define
$$
 L_r=\frac12\sum_i m_i\frac{(v_i-r')^2}{u_i-r},
 \qquad r'=-\frac{r^2}{P_t(r)} .
$$
The full characteristic-zero equality is
$$
 U_z=\nabla^2F+(2d'+2a/\Delta)\nabla F
       -(d'd+2ad/\Delta+z/(4\Delta))F_z+
          \sum_{P(r)=0}\frac{L_r}{t-r}.                           \tag{6}
$$
In detail the remaining sum is the signed divided difference of $A(u_i)v_i^2+B(u_i)v_i+C(u_i)$ and $A(t)v_i^2+B(t)v_i+C(t)$. The residues of $A,B,C$ at $r$ are respectively $1/2,-r',(r')^2/2$, using $(a+2br^2)^2=\Delta$. The linear polynomial part of $C$ has constant divided difference, whose signed sum is zero. This proves (6) including its regular part. The four numbers $L_r$ belong to a fixed algebraic number field and only the fixed permutation of the old marks depends on the Frobenius ray.

The Kodaira–Spencer coefficient of the preceding section satisfies $h'/h=2a/\Delta$. Indeed the coefficient of $da$ in $\mathrm{KS}(\omega^2)$ is proportional to the Wronskian of two linearly independent periods of $\omega$, by the de Rham pairing of $\omega$ and $\nabla\omega$. The proportionality constant is fixed by the flat alternating pairing. The homogeneous Picard–Fuchs equation gives Wronskian derivative $-2a/\Delta$ times the Wronskian; the coefficient $h$ is its reciprocal up to a constant. Let $w\in\{2p-1,3p-2\}$ and $v_0=w-p+1$. Directly extracting $z^w$ from the three terms involving $F$ in (6) now gives
$$
 \frac{h^{-2}}{w}\mathcal D^2 f^\sigma_{w-1}
  +\frac{2\lambda(w+1)}{v_0h}\mathcal D f^\sigma_{w-p}
  +(w+1)\lambda^2 f^\sigma_{w-2p+1},                              \tag{7}
$$
with all values at the same CM fiber. To check the coefficient, the coefficient of $z^w$ in $\nabla F$ is $(\partial_a+w\kappa)f^\sigma_{w-1}/w+\lambda f^\sigma_{w-p}$. In the double derivative, allow the raising operator $\lambda z^p\partial_z$ zero, one or two times. Its zero-occurrence contribution after adding the other two terms of (6) is
$$
 ((\partial_a+w\kappa)^2+(2\kappa+2a/\Delta)(\partial_a+w\kappa)+wP')f^\sigma_{w-1}/w.
$$
It is exactly the first summand of (7), by $h'/h=2a/\Delta$. For one occurrence the two first-order coefficients add to $2\lambda(w+1)(\partial_a+v_0\kappa)f^\sigma_{v_0-1}/v_0$. For two occurrences the coefficient of $\lambda^2 f^\sigma_{w-2p+1}$ is $v_0+p=w+1$. This establishes the whole equality.

For $w=2p-1$, (2) for $l=2,j=2$ bounds the first term by $p^{s-1}$; the second uses $\mathcal D f_{p-1}\in p^s$ and $(w+1)/v_0=2$. The last term is zero since $f_0=0$. After division by $w+1=2p$ all three vanish modulo $p$ for $s\ge3$. For $w=3p-2$, (2) for $l=3,j=2$ gives $p^{s-2}$ on the first term, which is integral since $(3p-3)!$ has valuation two for large $p$. The second uses $\mathcal D f_{2p-2}\in p^{s-1}$, and the last uses $f_{p-1}\in p^s$. Since $v_p(\lambda)\ge-1$ and $3p-1$ is a unit, the three again vanish modulo $p$ after division for $s\ge3$.

Pairing opposite old marks gives $L_{-r}=L_r$: both the signed multiplicity and the denominator reverse under negation and the numerator is a square. Let $A_0,B_0$ be the two unique fixed algebraic scalars with $2L_r=A_0+B_0r^2$ at the four roots, using the two distinct $r^2$. The choice of the fixed Frobenius permutation on the original tame field is understood; there are only finitely many such pairs. One has the exact rational identity
$$
 \partial_z\{H_0(t)(A_0+B_0t^2)\}
   =2B_0t-A(t)(A_0+B_0t^2)=-\sum_{P(r)=0}\frac{L_r}{t-r}.
$$
The residues match and the polynomial term at infinity cancels. Consequently the complete proper part of **both** windows is given solely by the negative of these two fixed reciprocal-differential coefficients.

To include the polynomial ends, restore the notation $D=\partial_a\mathscr H$ at the supersingular point, a unit. Let $\mathsf A_\pm,\mathsf B_\pm$ be the constant and quadratic coefficients of the polynomial part of $W_{2,\pm}$, exactly as in the complementary-square note. On the simultaneous reciprocal ray they are $\mathsf A_\pm=-c^{-p}[t^{3p-1}]J_\mp T^2$ and $\mathsf B_\pm=-c^p[t^{p-1}]J_\mp T^2=-c^p f_{\mp,p-3}$ modulo $p$. For $s\ge3$ and when the original first-window lower terms vanish, (1) of the preceding note and its first-window counterpart give the full system
$$
 \begin{pmatrix}
 D^2 f_{p-1+2M}\\ D^2 f_{3M}
 \end{pmatrix}
 \equiv
 \begin{pmatrix}
 [z^{2p}]H_0&[z^{2p}]t^2H_0\\
 [z^{3p-1}]H_0 &[z^{3p-1}]t^2H_0
 \end{pmatrix}
 \begin{pmatrix} D^2\mathsf A_\pm-A_0\\D^2\mathsf B_\pm-B_0\end{pmatrix}
 \pmod p.                                                        \tag{8}
$$
All functions in the matrix are evaluated at $t=t(z)$. In particular the hypotheses hold and both left entries are zero if the original usual primary group is infinite. The full scalar $D$, both polynomial ends and the indicated powers of $p$ in (6)–(7) have been retained. The R1262 bounds suffice for the vanishing of the lower terms in this bad case. The two rows of the matrix involve only the fixed elliptic quartic and the prime index.

One row has a finite-Frobenius expression. For any fixed or residue-field input $A,B$, put $c_r=(A+B r^2)/P_t(r)$. Then
$$
 [z^{3p-1}] H_0(t(z))(A+Bt(z)^2)
 =-\sum_r c_r\left((r^p)^{-3}+\tfrac a2(r^p)^{-1}\right)
 \quad\text{in characteristic }p.                               \tag{9}
$$
Indeed the underlying differential is $(A+Bt^2)dt/P(t)=\sum c_r\,dt/(t-r)$. Cartier replaces each residue $c_r$ by its $p$th root. In an integral strict coordinate agreeing with $z$ through the required degrees, the indicated coefficient is the $p$th power of the coefficient of degree two of this Cartier image. Since $t(z)=z+(a/6)z^3+O(z^5)$, the degree-two coefficient of $(dt/dz)/(t-r)$ is $-r^{-3}-(a/2)r^{-1}$. This proves (9). The first row of (8), its determinant, and the horizontal nonvanishing of any original Selmer test do not follow from this last Cartier computation.


## Evaluation of the two polynomial ends

In fact both end coefficients in (8) agree identically with the fixed pair on the simultaneous reciprocal ray. This evaluation uses all the marks of each divisor. We give a direct proof to determine whether (8) supplies an additional horizontal congruence.

First, $W_2(0)=f_{p-3}$ in the residue field: by coefficient extraction it is $[t^{p-1}]JT^2=[t^{p-3}]J(I(t)/t)^2$, and the last equals $[t^{p-3}]J(I(t)/t)^{-(p-2)}$ by Frobenius to this order. The proper part of $W_2$ at zero is $-Z/D^2$, where
$$
 Z=\sum_i m_i v_i^2/u_i.
$$
Here and below in the fixed sums $u_i,v_i$ have **already** been permuted by the fixed Frobenius on the tame coefficient field. Thus
$$
 D^2\mathsf A=Z+D^2 f_{p-3}.                                      \tag{10}
$$

On the elliptic quartic $C$ use $x=(1+y)/(2t^2)+a/12$ and $y_C=(\partial_z x)/2$, where $y^2=P(t)$. Thus the short Weierstrass expansions begin $x=z^{-2}+O(z^2)$ and $y_C=-z^{-3}+O(z)$. In characteristic $p$ choose the unique odd rational function $S$ with only pole $O$ and principal part $Y^{-p}$ in the strict LT coordinate. Existence is the genus-one principal-parts criterion (the residue against the invariant differential $dY$ is zero), and oddness fixes the additive constant. Then $DS=k$ is constant, since its derivative has no pole, and $k\ne0$: otherwise $S$ would be a $p$th power whose root has a single simple pole. Consequently
$$
 S=Y^{-p}+kY+O(Y^p).
$$
For any fixed prime-to-$p$ torsion point $Q\ne O$ one has $S(Q)=a_Q^p$, where $a_Q$ is its algebraic completed Weierstrass zeta value. Here the equality is after good reduction and concerns this same normalization. Indeed, for fixed $Q$, compare $S(P+Q)-S(P)-S(Q)$ with $((y_C(P)-y_C(Q))/(x(P)-x(Q)))^p$. At $P=O,-Q$ their principal parts coincide. Translation has the same strict parameter centered at each pole; the simple poles of the slope have coefficients $-1,+1$, and Frobenius removes all other negative terms. The constant term at the origin is zero on both sides. This proves the equality of rational functions and hence the $p$th-power Weierstrass zeta addition formula for $S$. On a fixed torsion subgroup the difference $S(Q)-a_Q^p$ is additive, hence zero. To see this directly even at the omitted inverse pair, use oddness, use the tangent slope for doubling, and sum the addition formula for successive multiples of each point; the order is prime to $p$. For the points of order two both values are zero.

The established [four-branch primitive](2026-12-07-the-entire-high-quartic-coefficient-as-one-normal-derivative.md) gives $2k=\Delta D$. For an independent coefficient check, $S=\partial_z^{p-2}x$ since its leading coefficient is $(-1)^{p-2}(p-1)!=1$ and all other negative Laurent terms vanish. Thus $k=\partial_z^{p-1}x=-[t^{p-1}]xH_0$ at the origin, the last equality being the Cartier residue of $x\,dt/y$ (the pole of $x$ is of order two and $z=Y+O(Y^q)$). For an elementary scalar verification put $N=(p-1)/2$, $c^2=b$, and write $P_n$ for the Legendre polynomial. The even coefficient $h_{2n}=[t^{2n}]H_0=c^nP_n(-a/(2c))$. Now $h_{p-1}=0$ at this point and its $a$-derivative is $D$. The standard Legendre recurrence and derivative identity give $(N+1)P_{N+1}(x)=(x^2-1)P_N'(x)$ at a root of $P_N$. Thus $h_{p+1}=-\Delta D/(2(N+1))=-\Delta D$, and $[t^{p-1}]xH_0=h_{p+1}/2$, proving $2k=\Delta D$. This is also the one-pole scalar $c_p$ of the four-branch primitive: its value on each tame point is $a_Q^p$, and the four-branch identity for $T/y^p$ gives $T/y^p=S(2P-B)/(\Delta D)$, where $B=(0,-1)$. Both functions have poles of order at most $p$ on the four preimages of $B$. This last equality also follows directly by matching their principal parts, as in the cited proof; differentiating yields $2k=\Delta D$.

The unique odd Faber function with sole principal part $Y^{-(p-2)}$ is exactly
$$
 F_{p-2}=\frac{S^3-3Sx^p-2y_C^p}{3k^2}.
$$
Indeed the powers $Y^{-3p}$ and all terms linear in $S-Y^{-p}$ cancel, leaving the sole negative term $3k^2 Y^{2-p}$; $x=Y^{-2}+O(Y^2)$ and $y_C=-Y^{-3}+O(Y)$ to the required orders. Oddness removes the constant. The global residue theorem on $C$ applied to $F_{p-2}\,d\log\Phi$ therefore gives
$$
 D^2 f_{p-3}=-\frac4{3\Delta^2}
   \sum_{P\ \mathrm{in\ the\ original\ signed\ divisor}}
           m_P\bigl(a_P^3-3a_P x(P)-2y_C(P)\bigr)^p .              \tag{11}
$$
In particular this value is a reduction of a fixed algebraic number on each fixed Frobenius ray. The expression inside the power is six times the quadratic coefficient of the completed Kronecker function at the indicated torsion point; it cannot simply be replaced by the second normal derivative of the central mass.

To compare with $A_0$, work in characteristic zero on one Frobenius-conjugate old fiber. Its two points on $C$ are $P,P'=B-P$, with common coordinate $u$ and opposite square roots $y,-y$. Both multiplicities are $m_i$. With $A_*=a_{2P-B}$ one has $v_i=-y A_*/\Delta$ by the original flat-mark formula. Indeed $dt/dz=y$ and the fixed-normalized period derivative gives $I_a-\partial_a z=A_*/\Delta$ at the marked point. Put $x_B=-a/6$. A direct differentiation gives $y_C(P)=-(x(P)-x_B)/u$. The Weierstrass addition formula for $a$ now gives
$$
 a_P+a_{P'}=1/u,\qquad
 a_P-a_{P'}=A_*+(u^{-1}+au/2)/y .
$$
One can obtain the first equality by adding $-P$ and $B$; the second uses the slope $(y_C(P)+y_C(P'))/(x(P)-x(P'))$ when adding $P,-P'$. Thus, writing $S_3(P)=a_P^3-3a_Px(P)-2y_C(P)$, ordinary expansion yields
$$
 S_3(P)+S_3(P')
   =\frac3{4u}\left(A_*^2-\frac{u(a+2bu^2)A_*}{y}
                         +\frac{u^2\Delta}{4y^2}\right).           \tag{12}
$$
Here $x(P)+x(P')=u^{-2}+a/6$, $x(P)-x(P')=y/u^2$, and $(a+2bu^2)^2-4bP(u)=\Delta$.

To compute $A_0$ directly from (6), put $x_0=r^2$ and $\eta_r=r'/r=-1/(2(a+2bx_0))$. Pair the opposite marks in $2L_r$. In the sum over all $i$ their net expression is
$$
 \sum_i m_i\,\frac{u_i(v_i^2+\eta_r^2x_0)-2\eta_r x_0v_i}
                         {u_i^2-x_0}.
$$
Use $bx_0^2=-1-ax_0$, $\eta_r^2=1/(4\Delta)$ and $(u^2-x_0)^{-1}=(bu^2+a+bx_0)/P(u)$. Reading its constant and linear coefficients in $x_0$ gives
$$
\begin{aligned}
 A_0&=\sum_i\frac{m_i}{P(u_i)}
  \left\{u_i(bu_i^2+a)v_i^2-\frac{u_i}{4\Delta}
                       -\frac{(2bu_i^2+a)v_i}{\Delta}\right\},\\
 B_0&=b\sum_i\frac{m_i}{P(u_i)}
  \left\{u_i v_i^2+\frac{u_i^3}{4\Delta}
                       -\frac{(2+au_i^2)v_i}{\Delta}\right\}.
\end{aligned}
$$
Subtract $Z=\sum m_i v_i^2/u_i$ from $A_0$ and substitute $v_i=-y_i A_*/\Delta$. For each individual fiber the difference is $-4m_i(S_3(P)+S_3(P'))/(3\Delta^2)$ by (12). Frobenius on the old coordinates is already included in $u_i,v_i$ here, so comparison with (11) gives
$$
 D^2 f_{p-3}=A_0-Z,\qquad D^2\mathsf A=A_0 .                       \tag{13}
$$

For the reciprocal pair write $C_0=c^p$ in the residue field (or use the corresponding fixed automorphism of $c$ in characteristic zero), so $C_0^2=b$. Mark and branch coordinates on the other source are $u^\#=1/(C_0u),\, v^\#=-v/(C_0u^2),\,r^\#=1/(C_0r)$, with $\eta_{r^\#}=-\eta_r$. The exact reciprocal identity is
$$
 2L_r+2C_0r^2 L_{r^\#}^{\,\#}
   =Z+r^2 Z_3,\qquad Z_3=\sum_i m_i v_i^2/u_i^3 .
$$
Indeed the summand on the left is
$$
 m_i\{(v_i-\eta_r r)^2-r(rv_i-\eta_r u_i^2)^2/u_i^3\}/(u_i-r).
$$
Its degree-one part in $r$ has signed sums of $(v_i/u_i)^2$, $v_i/u_i$, and $1$, all zero by negation. The displayed constant and quadratic terms remain. Equating coefficients gives $A_0+C_0^{-1}B_0^\#=Z$ for each source. By (13) and the unsimplified end $\mathsf B=-C_0 f_{p-3,\#}$ this implies
$$
 D^2\mathsf B=B_0.                                                  \tag{14}
$$
Thus each of the two columns on the right of (8) is identically compensated on the indicated simultaneous reciprocal ray. Testing invertibility of its $2$ by $2$ coefficient matrix could not give an extra bad-prime restriction there. The complete integral Selmer and Gauss–Manin inequalities above it, including the native coefficient of index $p-1$, retain their stated consequences. This closes these two particular reductions without proving the required infinitude of primes.


### Finite strips of reciprocal Laurent coefficients

The formula underlying (11) treats every bounded strip just below a fixed positive multiple of $p$. For fixed integers $d_0\ge1$ and $b_0\ge0$, define in characteristic zero the fixed polynomials in a variable $A$ with elliptic meromorphic coefficients on $C$
$$
 K_j(Z,A)=[W^{j-1}]e^{(A-\zeta(Z))W}
                 \frac{\sigma(Z+W)}{\sigma(Z)\sigma(W)},\qquad j\ge1,
$$
and put $\zeta_c(Z)=\zeta(Z)-A_C Z$, with $A_C=9d/4$ for this curve. These coefficients are polynomials over the fixed coefficient field in $A,x(Z),y_C(Z)$ and the Weierstrass invariants, by the Taylor series of the logarithm of sigma. Their only geometric pole is at $O$. Let $\mathscr D$ be invariant differentiation on the elliptic coefficients with $\mathscr D A=-x-A_C$. Set
$$
 H_{d_0,b_0}=\frac{(-1)^{d_0-1}}{(d_0-1)!}
                 \mathscr D^{d_0-1} K_{b_0+1}.
$$
For every fixed such pair and all sufficiently large inert primes,
$$
 k^{b_0} f_{d_0p-b_0-1}
 =-b_0!\sum_{P}m_P H_{d_0,b_0}(P,a_P)^p \pmod p .               \tag{15}
$$
The sufficiently large threshold may depend on both fixed integers. No uniform conclusion for a strip growing with $p$ or for positive excess above $d_0p$ is asserted.

Here is the precision needed in the single-pole primitive. Write $s_j=[Y^{jp}]S$ for $j\ge1$; all its nonconstant regular coefficients outside degrees divisible by $p$ consist of $kY$. Write $b_j=[Z^j]\zeta_c(Z)$. For any fixed bound $d_1$, for all sufficiently large inert primes and $1\le j\le d_1$ one has $s_j=b_j^p$. Indeed the fixed rational function
$$
 H_\delta(P)=a_{[\delta]P}-\bar\delta a_P
        =\zeta_c(\delta Z)-\bar\delta\zeta_c(Z),\qquad \delta=\sqrt{-7},
$$
was established explicitly in [the fixed complementary scalar](2026-12-07-the-fixed-complementary-scalar-and-the-third-quartic-coefficient.md). The identity $S([\delta]P)-\delta S(P)=H_\delta(P)^p$ follows from the zeta addition law just proved: the difference is additive (first on a Zariski-dense family of prime-to-$p$ torsion points, or directly from the two addition laws), hence is zero. More concretely its values agree on every tame torsion point over $\overline{\mathbf F}_p$: for each such point lift its prime-to-$p$ order étale-locally and apply the finite addition identity there. In the strict coordinate $[\delta]Y=\delta Y+O(Y^q)$. The negative $p$th-power monomial can change only beyond degree $p(q-2)$ under this replacement. Through degrees $d_1p<q$ the remaining terms are unaffected. Comparing $Y^{jp}$ gives
$$
 (\bar\delta^j-\delta)s_j
     =([Z^j]H_\delta)^p=(\bar\delta^j-\delta)b_j^p.
$$
The fixed denominator $\bar\delta^j-\delta$ is nonzero (also for $j=1$), and its prime factors can be excluded. Only finitely many coefficients of the characteristic-zero Laurent expansion are used.

For the needed principal part, work first in characteristic zero with a separate additive variable $U=A-\zeta_c(Z)$. At $Z=0$ the kernel $\sigma(Z+W)/(\sigma(Z)\sigma(W))$ has sole negative term $1/Z$ independent of $W$. Its Laurent expansion after multiplication by $e^{(U-A_C Z)W}$ shows that $K_{b_0+1}(Z,\zeta_c(Z)+U)$ has sole polar term $U^{b_0}/(b_0! Z)$. Acting by $\mathscr D$ holds $U$ fixed. Therefore the sole polar term of $H_{d_0,b_0}$ in these variables is $U^{b_0}/(b_0! Z^{d_0})$. Reduce the polynomial $H_{d_0,b_0}$, evaluate its coefficients at $(x(P)^p,y_C(P)^p)$ using Frobenius also on the fixed coefficients, and set $A=S(P)$. In the Laurent expansion put $Z=Y^p$. The finitely many expansions required for negative terms are legal after excluding their fixed denominators: $x(Y),y_C(Y)$ agree with their characteristic-zero invariant expansions in all these bounded degrees before raising to $p$, since $\ell(Y)=Y+O(Y^q)$. The primitive estimate with $d_1>d_0+b_0+2$ gives $U=kY+O(Y^{(d_0+1)p})$ to the required precision. All unretained terms are regular. This gives the single principal part $k^{b_0}Y^{b_0-d_0p}/b_0!$ and no poles away from $O$. Adding a constant to the Faber function has no effect on the marked sum because $\sum m_P=0$. Applying the residue theorem as in (11) proves (15). It accounts, in particular, for all fixed small negative offsets from $2p$ or $3p$ in a future higher-window comparison. Additional $p$-adic digits and the full $p^2$-scale windows require their own arguments.

## Polynomial ends of the next window and the regularization range

For the cubic section $W_3=C_{p-1}(JT^3)$ the proper part is $-D^{-3}\sum_i m_i v_i^3/(u-u_i)$. Its polynomial part has the form $A_3u+B_3u^3$. Indeed $J$ is even, $T$ is odd, and $T$ has degree at most $2p-1$; at infinity $J=O(t^{-4})$ by the reciprocal central mass. Thus the possible nonnegative degrees after applying $C_{p-1}$ are the displayed two. Irrespective of a full cubic-window evaluation, both coefficients have finite-Frobenius descriptions after multiplication by $D^3$.

In the notation of the preceding section let $C_0=c^p$. We have $T(1/(ct))=-C_0^{-1}t^{-2p}T(t)$. This follows by differentiating both sides, since $P(1/(ct))=P(t)/(c^2t^4)$; neither Laurent polynomial has a degree divisible by $p$, so the integration constant in $k(t^p)$ is zero. The pullback compatibility of the Cartier operator on differentials (here coefficients are not conjugated in $C_{p-1}$) gives, for any fixed $j$,
$$
 W_{j,+}(1/(C_0u))=(-1)^{j+1}C_0^{1-j}u^{2-2j}\,W_{j,-}(u).
$$
Indeed pull back $JT^jdt$ first and use that $t^{-2pj}$ is a $p$th power. Looking at the leading $u^{-3}$ for $j=3$ gives $B_{3,+}=C_0 W_{3,-}'(0)$, and conversely. Also
$$
 W_3'(0)=[t^{2p-1}]JT^3=f_{2p-4}-3g_1 f_{p-3}\pmod p,
 \qquad Dg_1=\kappa .
$$
In fact $Y=T+g_1t^p+O(t^{2p+1})$, since $t^p$ is the only odd positive $p$-divisible degree below $2p$, and $Y=I(t)$ through all these orders. In Lagrange inversion for $f_{2p-4}$ the factor multiplying $JI(t)^3$ is $(I(t)/t)^{-2p}$, whose nonconstant terms start at $2p$. Any potential nonintegral coefficient from degrees $p^2-1$ onward is beyond the truncation. The analogous identity for $f_{p-3}$ was proved above. Finally $A_3=W_3'(0)-D^{-3}\sum_i m_i v_i^3/u_i^2$ by the proper fraction. Formula (15) with $(d_0,b_0)=(2,3),(1,2)$ and $2k=\Delta D$ now yields the stated finite-Frobenius evaluations of both ends.

The regularization of $Z(z)=\zeta(2z-z_B)+\zeta(z_B)-2A_Cz$ needs removal of only its $z^p$ coefficient in any **fixed** range of degrees below $C_1p$ for $p$ sufficiently large depending on $C_1$. Indeed $Z'=-2x_C(2z-z_B)-2A_C$, whose associated differential on $C$ has at most double poles with zero residues. Its Cartier image is therefore holomorphic, hence a scalar multiple of the invariant differential. For $2\le i\le C_1$ its coefficient of degree $i-1$ in the strict coordinate vanishes modulo $p$. Since the strict and invariant coordinates agree below degree $q$, this says that $[z^{ip-1}]Z'$ is divisible by $p$. The loss on integration by $ip$ is one, so $[z^{ip}]Z$ is integral. The other required coefficients are integral by ordinary differentiation and integration. Integration in the residue field still permits additional terms in degrees divisible by $p$; this argument does not determine their integral coefficients.

For reference the characteristic-zero recurrence for the higher proper parts is also exact. Put $U_j=H_0^{j-1}\sum_i m_i(v-v_i)^j/(t-u_i)$, so $U_0=F_z,\ U_1=\nabla F$, and write $L(z)=d'd+2ad/\Delta+z/(4\Delta)$. For every $j\ge2$,
$$
 \partial_z U_j=(\nabla+j d'+(j-1)2a/\Delta)U_{j-1}
 -(j-1)L(z)U_{j-2}
 +(j-1)H_0^{j-2}\sum_{r,i}
 \frac{m_i(v-v_i)^{j-2}(v_i-r')^2}{2(u_i-r)(t-r)} .
$$
Indeed apply $\partial_t$ to the unscaled sum for $j$ and subtract $\nabla$ of the sum for $j-1$: their negative double-pole terms coincide. Substitute the accelerations of the mark and of the moving variable from (6), and combine $H_{0,t}/H_0=-A(t)$ with $v_t=d'-H_{0,a}/H_0+A(t)v$ and $B(t)=-2H_{0,a}/H_0-2a/\Delta$. The remaining divided differences are exactly the three already evaluated in (6). For $j=3$ the last term is $2H_0\sum_r(vL_r-M_r)/(t-r)$, with $M_r=\sum_i m_i v_i(v_i-r')^2/(2(u_i-r))$ fixed algebraic. The full cubic section also includes the lower $W_2$ polynomial end and the regularized primitive, as well as the just-evaluated $W_3$ ends. The recurrence and these separate evaluations do not give its full native value or its nonvanishing for infinitely many primes.

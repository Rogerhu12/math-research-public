# R20. The original 219 first residue as an integrally normalized real-quadratic torus period

**Status. Proved intermediate result.** The equality of valuations at the end holds on the stated regular ray, outside a fixed finite set of study primes. The torus period still depends on the auxiliary prime.

Use $k=\mathbf Q_l$, $E=F\otimes k$, $F=\mathbf Q(\sqrt{219})$, $\tau=\sqrt{219}$, $d=2\tau$, $G=\mathrm{GL}_2(k)$. The open orbit is represented by $\eta$ with rows $(1,\tau^c),(1,\tau)$, so $\det\eta=d$. Embed $E^\times$ by multiplication in the basis $(1,\tau)$, with $(1,\tau)\iota(t)=t(1,\tau)$. Thus $\eta\iota(t)\eta^{-1}=\operatorname{diag}(t^c,t)$ and $T=\iota(E^\times)$. The normalized Hilbert inducing characters are
$$
 u=\chi_8\circ N,\qquad v=u\cdot((\chi_{-4}\nu)\circ N),\qquad
           \Omega(t)=u(t^c)v(t)=(\chi_{-4}\nu)(Nt).
$$
At the conductor use the local unit character of the Hecke character (inverse to its arithmetic Dirichlet residue character) and take $\nu_Q(Q)=1$. The cusp test belongs to the contragredient $\pi$ of $F_\theta=\operatorname{AI}_{\mathbf Q(i)}^\mathbf Q(\lambda\theta^2)$, of central character $\nu^{-2}$. Use $\psi_\mathbf Q$ with real component $e^{2\pi i x}$ and conductor $\mathbf Z_l$ at finite places; $\psi_E=\psi_k\circ\operatorname{Tr}_{E/k}$. The section of $I_E(u,v;s)$ transforms by $u(a)v(d')|a/d'|_E^{s+1/2}$ under upper triangular matrices. The weight-one value is $s=0$. Take additive measures of ring-of-integers mass one, multiplicative unit mass one and $K=\mathrm{GL}_2(\mathbf Z_l)$ mass one. For nonsplit $E$ take $T/Z$ mass one. Global-measure comparisons with these choices, using the fixed field $F$, are independent of the auxiliary character.

The global integral unfolds by the two rational orbits in $\mathbf P^1(F)$. The rational closed orbit integrates to zero against the cusp test. The open orbit gives integration of $f_{E,s}(\eta g)$ against the $\Omega$-toric period of the translated cusp vector. This holds first by convergence and then by meromorphic continuation; see Hsieh–Yamana, §4.2, Theorem 4.2 (Keaton–Pitale), (4.2)–(4.4). Keep the actual local vectors of R18; the $Q$-newvector has no further $t_n$-translate. In a principal-series cusp model $I_k(\rho,\beta)$ a nonsplit toric functional is
$$
             \mathscr L(v_\pi)=\int_{E^\times/k^\times}v_\pi(\iota(t))\Omega(t)\,dt.
$$
Changing variables gives the local raw integral $R_s=\int_{Z\backslash G} f_{E,s}(\eta g)v_\pi(g)\,dg$. For a toric period taken on the original cusp vector its factor is $R_s/\mathscr L(v_\pi)$ whenever the denominator is nonzero. To use standard ideal Fourier coefficients, also divide by the local Jacquet Whittaker coefficient at $a(\mathfrak d_E^{-1})$, where $a(y)=\operatorname{diag}(y,1)$ and
$$
       W(a(y))=\int f_{E,0}(w n(x)a(y))\psi_E(-x)\,dx,\quad w=(0,-1;1,0).
$$

## The auxiliary prime

Here $q=Q$, $E/k$ unramified quadratic, $u=1$, $v=\nu_Q\circ N$, $\tau\bmod q\notin\mathbf F_q$, and $d$ is a unit. In the contragredient take $\rho$ unramified and $\beta$ of conductor one. Its newvector in the induced model is supported on $B I_k$ with $v_\pi(1)=1$, where $I_k=K_0(q)$. The Hilbert newsection is similarly supported on $B I_E$ with $f(1)=1$, by the transformation law on the two Bruhat cells (the other forces the unramified and ramified unit characters to agree). On $T$ the test survives exactly at scalars modulo $q$, whose quotient has index $q+1$. There its character cancels $\Omega(t)$. Hence $\mathscr L(v_\pi)=1/(q+1)$.

In $g=n(x)a(y)k_0$ the outer compact integral has mass $1/(q+1)$: the two right $I_k$-characters cancel. The bottom row of $\eta n(x)a(y)$ is $(y,x+\tau)$, so the $BI_E$-support is $v_q(y)>\min(0,v_q(x))$. When $|x|>1$ each $x$-shell integrates to zero by nontriviality of $\nu_Q^2$ on its unit factor. For $x\in\mathbf Z_q$ the surviving scalar is
$$
      J_\nu/q,\qquad J_\nu=\sum_{a\in\mathbf F_q}\nu_Q(a^2-219).
$$
The remaining $y$-annuli have $v_q(y)=n\ge1$. Include the Iwasawa Jacobian $|y|^{-1}$ and $v_\pi(a(y))=\rho(y)|y|^{1/2}$. Their sum is $A/(1-A)$ with $A=\rho(q)q^{-2s-1/2}$. At zero $A=1/(\lambda(\bar\pi)\theta(\bar\pi)^2)$ by unitary normalization of the contragredient. In $W(1)$ the bottom row $(1,x)$ forces $v_E(x)<0$ and only $v_E(x)=-1$ survives, giving
$$
 W(1)=q^{-2}\sum_{z\in\mathbf F_{q^2}^{\times}}\nu_Q(Nz)\psi_E(-\widetilde z/q).
$$
Here $\widetilde z$ is any integral lift. The *exact* auxiliary factor for ideal coefficient normalization is consequently
$$
 \boxed{Z_q=\frac{J_\nu}{qW(1)}\frac1{\lambda(\bar\pi)\theta(\bar\pi)^2-1}}.       \tag{1}
$$
The determinant $d$ in $\eta$ introduces no character since $u=1$; $W(a(d^{-1}))=W(1)$ by its right lower-right diamond at this unit first diagonal entry. Every summand of $J_\nu$ reduces to $1\bmod\varpi$ by inertness of $219$; the Gauss sum in $q^2W(1)$ reduces to $-1$ by additive orthogonality. Thus $Z_q\equiv-1/(r-1)\bmod\varpi$ on the R16 ray. If extracting a *complete* global $L(1/2,\pi)$, its own $q$-factor is $(1-A)^{-1}$, leaving correction $(J_\nu/(qW(1)))A$, also a unit.

## Ramified odd primes $3,73$

Here $q=l=3,73$, $\tau$ is a uniformizer of $E$ and $d=2\tau$ generates the different. Both cusp parameters and both Hilbert characters are unramified. Take spherical vectors equal to one at identity. Put $a=\rho(q)/\sqrt q$, $V=(v/u)(\tau)=(\chi_{-4}\nu)(q)$. The two equal-measure cosets of $(\mathcal O_E^\times k^\times)/k^\times$ in $E^\times/k^\times$ have representatives $1,\tau$. The matrix of $\tau$ has bottom row $(1,0)$ and determinant $-219$, hence $\mathscr L(v_\pi)=(1+aV)/2$. This is nonzero since $|a|=q^{-1/2}$ in the complex embedding.

For $m=v_q(x)$, $n=v_q(y)$ in the Iwasawa integral, the bottom-row valuation in $E$ is $h=\min(2n,2m,1)$. Set $b=qV$. Before $x$-integration the summand is $u(\tau)q^{-1/2}a^n b^h$. Summing in $n$ for $m\le0$ gives $(ab^2)^m C$ with $C=ab^2/(ab^2-1)+a/(1-a)$. For $m\ge1$ it gives $C_1=ab^2/(ab^2-1)+ab/(1-a)$. Thus
$$
 R_0=u(\tau)q^{-1/2}[(1-q^{-1})C\,ab^2/(ab^2-q)+C_1/q].
$$
Using $\beta(q)/\sqrt q=1/(V^2qa)$ yields
$$
 R_0/\mathscr L(v_\pi)=2u(\tau)q^{-1/2}(1-1/(Vq))L_q(1/2,\pi).
$$
For $\psi_0(x)=\psi_E(d^{-1}x)$ of conductor $\mathcal O_E$, the spherical Jacquet integral at the identity is $1-1/(Vq)$. Changing $x$ to $d^{-1}x$ in the trace-character Whittaker integral gives $W(a(d^{-1}))=v(\tau)^{-1}q^{1/2}(1-1/(Vq))$. Hence the actual normalized factor is
$$
                    Z_q=(2\chi_{-4}(q)\nu(q)/q)\,L_q(1/2,\pi).         \tag{2}
$$
Its correction to the complete $L$-function is a unit for $p\notin\{2,3,73\}$.

## The fixed dyadic test on the subfamily $\nu(2)=1$

At two $y=(1+\sqrt{219})^{-1}$ represents the component since $\mathfrak c\mathfrak d_F=\mathfrak q_2$ and $N_{F/\mathbf Q}(1+\sqrt{219})=-218$. The actual Hilbert local test is the odd-projection of its translated newvector,
$$
         \tfrac12(1-\pi_{E,2}(n(1/2)))\pi_{E,2}(a(y))v_{\rm new}.
$$
The sign of the translation gives the same odd projection, differing by an integral rational translation fixing this component. The CM newvector at two is that of the conductor-32 representation if $\nu(2)=1$: $\theta^2(1+i)=\nu(2i)=\nu(2)$ and the dyadic twist is unramified. The Hilbert $\nu_F$ is then trivial there as well.

These actual dyadic and archimedean vectors have nonzero local open-orbit integrals. Indeed at $Q=1321,p=11,\sqrt{-1}=257$ the R3 program gives four counts $338,328,328,328$ and $\mathcal B_Q=685$; $2^{120}\bmod1321=1$ and $685^{120}\bmod1321=722$. For full reproduction, execute the Python block in [R3, the four-colour product](R3-the-four-colours-and-original-219-brandt-product.md), then run the following with exactly those flags, marks and normalization.

```python
counts, B = product_at(1321, 257)
assert (counts, B) == ([338, 328, 328, 328], 685)
assert (pow(2, 120, 1321), pow(B, 120, 1321)) == (1, 722)
assert (pow(3, 660, 1321), pow(219, 660, 1321)) == (1, 1320)
assert 1321 == 5**2 + 36**2
```

Also $r+s=10\bmod11$, $rs=1$. Thus R18 proves a nonzero complex Petersson numerator at these data. The factorization of the open-orbit functional forces the actual dyadic and archimedean local factors to be nonzero. The example is only a certificate for fixed local data.

No division by the value of a toric functional at the untranslated dyadic cusp newvector is assumed. In a fixed nonzero smooth algebraic realization of the toric functional the dyadic local integral is algebraic: the elliptic representation is supercuspidal, its matrix coefficients are compactly supported modulo center, and the nonsplit dyadic torus is compact modulo center. The toric projection of a suitable fixed smooth dual vector gives the functional by averaging such matrix coefficients (local multiplicity one). The integral becomes a finite sum of fixed algebraic values over compact cosets with rational Haar volumes. The product of this factor with the global period is independent of this fixed normalization. Neither (1) nor (2) subsumes the changing global Petersson norm or the remaining toric period.

## Good spherical factors and the remaining global normalization

At $l\nmid 2\cdot3\cdot73\cdot Q$ the chosen component is untranslated and $\eta$ has unit determinant. In both the split and the inert unramified cases, the spherical local zeta factor divided by the toric value on the spherical vector equals
$$
 L_l(2s+\tfrac12,\pi\otimes u|_{k^\times})/
                                  L_{E,l}(2s+1,u/v)
$$
for the section with value one at identity. This is Keaton–Pitale, *Restrictions of Eisenstein series and Rankin–Selberg convolution*, Theorem 4.1 with their $V_{K,0}=1$. Our $(1,\tau)$ torus model is integral in an unramified optimal basis, and their open representative differs by integral triangular and spherical changes of basis (all relevant characters unramified). The denominator at $s=0$ is the reciprocal of the standard first Jacquet coefficient of this section. As $u|_{k^\times}=1$, the resulting ideal-coefficient-normalized local factor is $L_l(1/2,\pi)$. [Keaton–Pitale, Theorem 4.1](https://math.ou.edu/~apitale/Doc-math-paper.pdf) · [Hsieh–Yamana, §4](https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.1182/)

To specify a single global period for the fixed tests, keep the original cusp newvector at every finite place except possibly 2. At 2 choose once a rational translate $g_2$ of the fixed cusp newvector on which the local toric functional is nonzero. Such a translate exists by irreducibility and the local nonzero certificate above. Rational matrices dense in $\mathrm{GL}_2(\mathbf Q_2)$ suffice by smoothness. Normalize the dyadic factor by its value there, not by its value on an unspecified test vector varying with $Q$. At infinity choose
$$
 g_\infty=\begin{pmatrix}\sqrt{219}&-\sqrt{219}\\1&1\end{pmatrix}
$$
whose columns diagonalize $T(\mathbf R)$; it sends $0,\infty$ to the two ends of the associated oriented real geodesic. The resulting toric functional on the weight-two lowest (or contragredient highest) vector is nonzero: in the split Whittaker model the diagonal Mellin integral is a sign times $\int_0^\infty y e^{-2\pi y}\,d^\times y=1/(2\pi)$. This also fixes an archimedean reference vector for the original local zeta integral. Both exceptional original local-to-reference factors are fixed, nonzero on $\nu(2)=1$.

Denote by $\mathcal I_\nu$ the resulting global real-torus period, using the normalized arithmetic differential of the weight-two cusp test (thus including $2\pi i$ in the classical differential) and the toric character $\Omega=(\chi_{-4}\nu)\circ N$. At infinity the Haar parameter on a connected component is $d^\times y$ for $y=t^{\sigma_1}/t^{\sigma_2}$. On the $g_\infty$ translate, integration of the weight-two lowest or highest vector against this Haar parameter is exactly, up to a fixed nonzero scalar, integration of the appropriate holomorphic or antiholomorphic differential on the geodesic between $\pm\sqrt{219}$. At finite places it is the sum over the induced class set with the volumes of the stabilizers. Use unit mass for the maximal compact of a split torus (in the quotient by the center), and total mass one for each nonsplit local torus modulo center. The actual newvector at $Q$ has stabilizer modulo the center given by the preimage of $\mathbf F_q^\times$ inside $\mathbf F_{q^2}^\times$; allowing the matching character $\Omega$ gives index $q+1$. In particular this gives the explicit relative measure $1/(q+1)$ on each of the corresponding finite unit cosets. Integral units that identify pieces of geodesics only concatenate the corresponding paths. Repetitions caused by a larger fundamental unit dividing the direction orbit have index dividing $q+1$, which is prime to $p$. Away from $Q$ the stabilizers contribute only fixed rational factors. These assertions also follow directly by lifting the fixed compact real-torus cycle from old dyadic level to level $Q$: at $Q$ the torus acts transitively on the $q+1$ choices of direction; its stabilizer's character on the cusp local system is exactly cancelled by $\Omega$. The reference $g_2$ changes only a fixed dyadic index.

Put $f=F_\theta$, $f^\#(z)=\sum\overline{a_n(f)}e^{2\pi inz}$, the unitary representation of $f^\#$ being $\pi$. The unfolded expression for R18's Petersson coefficient therefore has shape
$$
 C_{\nu,\pi}^{\rm Eis}
 =K_0\,(Q+1)\left[\prod_{l=3,73}\frac{2\chi_{-4}(l)\nu(l)}l\right]
     \frac{J_\nu A}{Q W(1)}
     \frac{L(f^\#,1)\ \mathcal I_\nu}{\langle f,f\rangle_{\Gamma_0(32Q)}}.       \tag{3}
$$
The local Euler at two of $L(f^\#,s)$ is 1 (supercuspidal). The level-$32Q$ classical Petersson product in (3) is the integral on the fundamental domain without dividing by its volume. The displayed $Q+1$ is essential in this convention: the adelic compact volume of $K_0(32Q)$ is the fixed dyadic volume times $1/(Q+1)$. At any higher dyadic common level the same comparison gives a further fixed power-of-two ratio. $K_0$ is independent of $Q,p,\nu$ once $\nu(2)=1$; it consists of the fixed archimedean measure and differential constants, the reference two-adic and archimedean local factors, the single component's fixed scalar, and the change between these fixed global quotient measures. At this stage (3) makes no claim that this complex constant is rational; algebraicity of the fixed constant *after* Betti normalization will follow below. The level condition $\nu(2)=1$ can be imposed on the original split study rays for each sufficiently large $p$: adjoining a $p$-th root of $2$ over $K(\mu_p)$ is a $p$-extension, disjoint there from the prescribed prime-to-$p$ Gaussian ray fields. The base ray fixes $\mu_p$.

### Integral comparison by twisted Betti symbols

Work over a DVR at $p\ge7$, with coefficient extension as necessary, and use the locally constant rank-one character sheaf of $\nu^2$ on $\Gamma_0(32Q)$ and its inverse for $f^\#$. It extends over the cusps: their stabilizing parabolic elements have trivial $p$-diamond (equivalently use the étale cover in R16). This description does not divide the pairing by the degree of the $p$-diamond cover. The compactly supported/ordinary parabolic Betti lattices agree after localization at the prime-to-$2pQ$ residual packet of $E_1$. Indeed the boundary is Eisenstein; $H^0$ and $H^2$ on the special fibre local systems are constants with possible cyclotomic twist, also Eisenstein. The same is true for the torsion obstructing base change, by the integral cohomology sequence of multiplication by the uniformizer and Nakayama. One can use singular cochains on the compact surface relative to the cusps: they are a bounded complex of free coefficient modules, whose special fibre has only degree one in the non-Eisenstein packet. Integral cohomology in that localization is therefore free and its reduction is the untwisted residual parabolic cohomology there.

Here are the integral old/new details at trivial residual diamond. Let $M=H^1_{\rm par}(X_0(32Q),\mathcal O)$ in the indicated non-Eisenstein localization, keeping both signs and both old roots for this step. Parabolic and compact curve cohomology have the same localization. By Poincaré duality the cup is perfect there, including the dual Hecke localization; the old conductor-32 rational system is self-dual. The image of the two old degeneracy maps on the two copies of $H^1(X_0(32),\mathcal O)$ is a direct saturated submodule. Indeed pullback followed by the two adjoint pushforwards has Gram endomorphism
$
       \begin{pmatrix}Q+1&a_Q\\a_Q&Q+1\end{pmatrix}
$
on the conductor-32 system. Its determinant $(Q+1)^2-a_Q^2$ is a unit because $Q=1\bmod p$, $r s=1$ and $r,s\ne\pm1$. Inverting that integral matrix yields a left inverse on the full integral lattice and the orthogonal splitting. The orthogonal complement is stable under $U_Q$: rationally it is the $Q$-new space, and intersection with the integral lattice is saturated. The operator $U_Q$ on this complement satisfies $U_Q^2=1$ integrally, since it does so rationally on trivial-nebentypus weight-two $Q$-new cohomology and the lattice is torsion-free. Hence it contains no generalized $r$- or $s$-part even after reduction. The integral old summand gives precisely one line on each of the two complex-conjugation signs at each simple root. This proves the dimension assertion for the trivial residual local system without discarding possible congruences. With the free localized Betti complex and base change just proved, Hensel projection and Nakayama now give a saturated rank-one line on each sign and each root in the character and inverse-character packets; the CM forms supply the primitive characteristic-zero eigenlines. Their reductions are the indicated actual old symbols up to units. For $f$ the root is $r$; for $f^\#$ it is $s$ because complex conjugation exchanges $\lambda(\bar\pi)$ and $\lambda(\pi)$ and the finite character reduces to 1.

For additional precision, the reductions of a pair of opposite-sign saturated generators on the $r$ and $s$ lines have unit cup product. Let $d_1,d_2$ be the two degeneracy pullbacks on cohomology from $X_0(32)$; $d_2$ on weight-two differentials is $Q V_Q$. The stabilized vectors are $d_1-(s/Q)d_2$ and $d_1-(r/Q)d_2$. Their crossed pairing is the old opposite-sign cup times
$$
  (Q+1)-a_Q(r+s)/Q+(Q+1)rs/Q^2
       =((Q+1)^2-a_Q^2)/Q \quad\bmod\varpi,
$$
by the degeneracy Gram matrix with diagonals $Q+1$ and off-diagonals $a_Q$. The old genus-one opposite-sign pairing is a unit for odd $p$ (or exclude its fixed prime divisors). The displayed factor is a unit since $r,s\ne\pm1$, $rs=1$. This proves the desired assertion including the actual varying-prime factors.

Take saturated eigen-generators $b_f^\pm,b_{f^\#}^\pm$ on these lines and let $\Omega_f^\pm,\Omega_{f^\#}^\pm$ be the coefficients of the arithmetic holomorphic differential $2\pi i f(z)dz$ and its $f^\#$ analogue on the respective generators. For all these CM newforms $a_n=0$ unless $n=1\bmod4$: ideal norms in $\mathbf Z[i]$ coprime to 2 have this property. The rational normalizer $j:z\mapsto z+1/4$ preserves $\Gamma_0(32Q)$ and its $\nu^2$ local system ($a=d\bmod4$, $32Q\mid c$), with $j^* f=i f$. On each eigenspace the conjugation involution $c:z\mapsto-\bar z$ gives $cjc=j^{-1}$ and $j^2=-1$ (on the antiholomorphic vector $j$ acts by $-i$). Thus $j$ integrally exchanges the two sign lattices, and choosing $b^+=j^*b^-$ gives exactly $\Omega^-=i\Omega^+$. This applies to the inverse character as well. It permits the whole actual geodesic cycle, with either Betti sign present, to be normalized by one primitive period. Fricke at $32Q$ also identifies the two newform packets $f,f^\#$ with algebraic $p$-unit scalar: it is an integral automorphism on the prime-to-$p$ modular curves and local systems, and $f,f^\#$ are primitive by $a_1=1$. Applying its integral inverse proves the unit assertion. It commutes with complex conjugation up to the central sign, which acts trivially. Hence same-sign primitive periods for the two packets differ by an algebraic $p$-unit.

Let the pairing below be cup product on the local system and its dual. The holomorphic differentials for $f$ and $f^\#$ have zero cup product (type $(1,0)$ against type $(1,0)$). Same-sign generators also pair to zero since $c$ reverses orientation. Replacing the second differential by its $c$-pullback changes the sign of just its negative component. Consequently the analytic Petersson integral of $f$ with itself equals a fixed archimedean factor times exactly $2\Omega_f^-\Omega_{f^\#}^+$ times the crossed unit pairing of $b_f^-,b_{f^\#}^+$. This uses $c^*(2\pi i f^\# dz)=\overline{2\pi i f dz}$. In particular there is no moving Petersson denominator after these canonical Betti periods and the displayed crossed unit are retained.

The modular symbol from $0$ to $\infty$ is in the plus sign. Its value on $2\pi i f^\#dz$ is a fixed sign times $L(f^\#,1)$. Its evaluation on a saturated plus symbol reduces, up to a unit, to the value on the old $s$-stabilized plus symbol. The latter is $(1-r/Q)$ times the old normalized value, because $L(V_Q f_{E_1},1)=L(f_{E_1},1)/Q$. The old value is a fixed nonzero rational: the genus-one rational symbol line gives rationality, and one can see strict positivity of $L(f_{E_1},1)$ directly by the Mellin integral of $\eta(4z)^2\eta(8z)^2$ at purely imaginary $z$. Thus $L(f^\#,1)/\Omega_{f^\#}^+$ is an algebraic $p$-unit after excluding finitely many fixed primes. The sign convention for differential or path changes a fixed unit.

Combine the calculations. The class-set geodesic integral, after its fixed archimedean differential normalization, is an algebraic (indeed locally $p$-integral outside fixed factors) evaluation on a saturated Betti symbol. At $Q$ its local stabilizer index is $Q+1$, a unit at $p$; unramified finite torus weights are roots of unity and finite group identifications at the fixed levels introduce only fixed denominators. Write $\mathcal P_\nu$ for this period divided by the appropriate primitive CM Betti period, choosing the holomorphic or antiholomorphic realization in the preceding formulas; Fricke and the $j$-operator identify any of these choices up to algebraic $p$-units. The fixed archimedean conversion constants in (3) combine with the Riemann bilinear constants to one fixed nonzero complex scalar. This scalar is algebraic: evaluate (3), with the indicated Betti factors, at the nonzero $Q=1321,p=11$ example. The normalized geodesic and modular symbols, crossed cup, elementary local factors and normalized Petersson coefficient are all algebraic there; nonvanishing of the Petersson coefficient ensures that no divisor used to solve for the constant vanishes. One may choose arbitrary primitive generators at this calibration pair as all comparisons of algebraic Betti lines are algebraic. The resulting fixed scalar is a $p$-unit outside finitely many fixed primes. In the other factors of (3) every $Q$-dependent denominator has been displayed or paid by the integral Betti and old-gram calculations. We obtain, outside a fixed finite exceptional set and on $\nu(2)=1$,
$$
                v_\varpi(C_{\nu,\pi}^{\rm Eis})=v_\varpi(\mathcal P_\nu).
$$
Thus R18 detects the original first residue by whether this genuine real-quadratic toric period of the moving CM cusp form has valuation exactly one. Neutralizing the central character by a rational determinant twist gives the equivalent real-torus character $\chi_{-4}\circ N$ and the CM cusp representation induced by $\lambda(\theta/\theta^c)$; this change carries the original local vectors with it. The fixed curve's Sha conclusion still requires a proof of first-order, cross-prime nonvanishing of these primitive periods.

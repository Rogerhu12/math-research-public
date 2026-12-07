# The degree-fourteen polarization, its two magnetic traces, and a definite toric comparison

Let $E:y^2=x^3+B$, $B=17$, with sigma function and periods as in R295. Put $K=\mathbb Q(\delta)$, $\delta^2=-3$, $\lambda=2+\delta$. In the original six-factor holomorphic marking take $d=(0,0,0,0,\lambda,-\bar\lambda)$. Its Hermitian polarization is $\operatorname{diag}(34,14)$ and its actual section is
$$
F(z,w)=C(z)\sigma(\lambda(z+w))\sigma(\bar\lambda(z-w)),\quad
C(z)=-\sigma(z)\sigma(\delta z)\sigma(2z)\sigma(2\delta z)/84.
$$
Thus $F(z,0)=S(z)$ with its original normalization. The special unitary group is $\mathrm{SL}_1((-3,-7/17))=\mathrm{SL}_1((-3,-17))$ up to rational isomorphism: $7=N(\lambda)$, $17^2=N(17)$. The latter quaternion algebra ramifies only at 17 and infinity; at 3 the norm coefficient $-17$ reduces to 1. The maximal-order class number is two. The order $\mathcal O_K+\mathcal O_Kj$, $j^2=-17$, has reduced discriminant 51 and is not maximal. A two-class number alone does not compute any ordinary toric distribution.

## Native shell and both transverse traces at 7

For $u=z+w,v=z-w$ let $X=x(u)^3$, $Y=x(v)^3$. There are distinct conjugate constants $a,a'$ for which
$$
\sigma(\lambda u)=\lambda\,\sigma(u)^7(X-a),\quad
\sigma(\bar\lambda v)=\bar\lambda\,\sigma(v)^7(Y-a'),\quad
a+a'=4B/7,\quad aa'=16B^2/7 .
$$
The ratio is elliptic by equianharmonic sigma quasi-periodicity. The six nonzero kernel points form a single $\mu_6$-orbit, and comparison at 0 fixes the leading coefficient. At the union of the two nonzero kernels $x(2P)=x(\delta P)$; addition gives $x(\delta P)=-(x^3+4B)/(3x^2)$. The duplication formula gives $7X^2-4BX+16B^2=0$.

The even part under $w\mapsto-w$ is therefore
$$
7C(z)(\sigma(u)\sigma(v))^7
\left[XY-\tfrac{2B}{7}(X+Y)+\tfrac{16B^2}{7}\right].
$$
It restricts to $S$ and has zero first transverse derivative. At the split place 7 choose the Schrödinger polarization given by one of the two $K_7$ factors. The local $\mathrm{SL}_2(\mathbb Q_7)$ acts on the two configuration coordinates by linear substitution: the Siegel Levi determinant is one and the splitting on $\mathrm{SL}_2$ is unique. Its central $-I$ therefore acts by ordinary reflection. The 7-primary finite factor occurs only in $w$; $V_{14}=V_2\otimes V_7$, and inversion is identity on the $V_2$ factor (both degree-two sections are even). The raw 7-central plus projection is exactly the displayed even part. In particular an unramified quaternionic representation at 7 cannot carry the original odd transverse derivative.

Write $A=j_\lambda\sigma$, $A'=j_{\bar\lambda}\sigma$. Use canonical order-seven Heisenberg lifts on the isotropic lines $E[\lambda],E[\bar\lambda]$ and denote the corresponding averages by $P_\lambda,P_{\bar\lambda}$. The two $z$ phases cancel in
$$
U_h^{(w,14)}(A(z+w)A'(z-w))
=(U_h^{(7)}A)(z+w)(U_{-h}^{(7)}A')(z-w).
$$
The first degree-seven line is fixed by $E[\lambda]$ (pullback from degree one); the second is fixed by $E[\bar\lambda]$. Equivalently, the character on either line is invariant under $\mu_6$ and consequently trivial. The two subgroups pair perfectly in the order-seven Heisenberg group. In its dimension-seven representation the two invariant lines are transverse Fourier lines. With the same norms on the two isogeny pullbacks, write $P_\lambda A'=cA$, $P_{\bar\lambda}A=\bar c A'$. Then $|c|^2=1/7$. This fixes the scalars by genuine projection without choosing a seventh root in a numerical complex Fourier transform. We obtain exact identities
$$
P_\lambda^{(w)}F=cC(z)A(z+w)A(z-w),\qquad
P_{\bar\lambda}^{(w)}F=\bar c C(z)A'(z+w)A'(z-w).
$$
At $w=0$ the residual polynomials in $x(z)^3$ are $(X-a)^2,(X-a')^2$, while the native residual polynomial is $(X-a)(X-a')$. They are linearly independent since $a\ne a'$. The two transverse traces do not constitute a recovery of the native section by scalar addition.

## The full unramified spherical reading at 7

Fix the split polarization and one of the two neighboring integral lattices. In its configuration model the finite section has the form $\phi(x,y)=1_{\mathbb Z_7^2}(x,y)\,h(y\bmod7)$, with all remaining theta variables treated as coefficient vectors. Indeed the first coordinate has self-dual unit lattice, and the symplectic coefficient of the second has valuation one. Invariance by its integral modulation and translation lattices gives the functions on one residue coordinate. Reversing the polarization interchanges its delta and constant lines. Write $\bar h=7^{-1}\sum_{r\in\mathbb F_7}h(r)$.

For an unramified unitary character $\chi$ of $\mathbb Q_7^\times$ put $\beta=\chi(7)/7$. The map
$
T_\chi\phi(g)=\int_{\mathbb Q_7^\times}\phi(g^{-1}t e_1)\chi(t)|t|\,d^\times t,\qquad
\operatorname{vol}(\mathbb Z_7^\times)=1,
$
takes values in the normalized principal series of $\mathrm{SL}_2(\mathbb Q_7)$ with inducing character $\chi$, by direct substitution in its Borel transformation law. After averaging over $\mathrm{SL}_2(\mathbb Z_7)$ its value at 1 equals
$
\frac{49}{48}\bar h+\frac{49\beta-1}{48(1-\beta)}h(0).
$
For $v_7(t)=0$ the first column modulo 7 is uniform among 48 nonzero vectors. The corresponding average is $(49\bar h-h(0))/48$. For $v_7(t)\ge1$ the averaged value of $\phi$ is $h(0)$, which gives the geometric series $\beta/(1-\beta)$. Both coefficients are nonzero because $|\chi(7)|_{\mathbb C}=1$. This applies to either order of the normalized Satake characters of $\sigma_{a,7}$, taking their quotient.

The two coefficient vectors $\bar h,h(0)$ are independent for the actual $F$. Projecting to the constant or delta line is precisely one of the two magnetic averages above. To compare the residual vectors, descend each in $w$ by its own isogeny. The addition formula gives, on one endpoint,
$
cC(z)A(z)^2\sigma(w)^2\,[x(w)-x(\lambda z)]
$
and the conjugate expression on the other. Changing from these two isogeny identifications to a common prime-to-seven tensor frame acts on the remaining degree-two $w$-space only. The relative identification preserves its two unit characters: the isogenies commute with $\mu_6$, and the two level-seven endpoint lines have the same unit character (both come from the degree-one sigma line). Thus it scales the $\sigma(w)^2x(w)$ and $\sigma(w)^2$ coordinates separately. The former coordinates $C A^2,C (A')^2$ are linearly independent by their divisors. This proves independence already in the residual tensor space. In particular the full displayed unramified local spherical reading of $F$ is nonzero. A simultaneous global Hecke projection, and then an ordinary toric derivative, are further operations.

## Literal CM characters and the sign-positive toric line

Write $\psi_{17}$ and $\psi_1$ for the ideals-normalized Hecke characters of $y^2=x^3+17$ and $y^2=x^3+1$ respectively, using the R290 embedding convention. After division by the principal generator $t$, their common 2- and 3-factors are $\omega_2(t)^{-1}s_\delta(t)$ and the additional 17-factor for the former is $(t\bmod17)^{-48}$. Here $s_\delta(t)=\pm1$ is its residue in $\mathbb F_3^\times$, and $\widetilde t$ denotes the multiplicative lift of the reduction at the inert prime 17 with the fixed embedding of its roots of unity. Set
$$
\eta((t))=s_\delta(t)\widetilde t^3,\qquad
\psi_a=\psi_{17}/\eta,\qquad \sigma_a=\mathrm{AI}_{K/\mathbb Q}(\psi_a).
$$
The two signs on $-1$ cancel and cubes kill $\mu_3$, so $\eta$ is well defined on ideals prime to $17\delta$. Its conductor is $17\delta$. We have $\eta^c/\eta=\widetilde t^{48}$, hence $\psi_a\eta=\psi_{17}$ and $\psi_a\eta^c=\psi_1$. The conductor of $\psi_a$ is $2\cdot17$, and $\sigma_a$ has level $3(2\cdot17)^2=3468$, weight two, central character $\omega_a|_{\mathbb A_\mathbb Q^\times}=\eta^{-1}|_{\mathbb A_\mathbb Q^\times}$ in the unitary normalization.

For the restriction of toric periods take $\eta$ or $\eta^c$; conjugation by the normalizer of $K^\times$ exchanges the two local choices. At 2 the cuspidal type on $\mathrm{GL}_2(\mathbb F_2)=S_3$ is the sign character, trivial on $\mathbb F_4^\times$. Its inflation therefore admits the required toric quotient on the split algebra since $\eta_2$ is unramified and $K_2/\mathbb Q_2$ is unramified. At 3 the inducing character of $K_3^\times$ is unramified and conjugation invariant, so the local representation is a principal series. In the induced model the nonsplit torus acts simply transitively on the projective line, modulo its center. A function on the torus transforming by the required character extends by induction to a nonzero test vector (the central characters agree). At 17 the depth-zero division representation has unit characters of exponents $51,3\bmod288$ in idelic convention. The toric character to pair with $\eta$ selects the exponent 3, and $\eta^c$ selects 51. A unit match is sufficient because $17$ itself is a rational central uniformizer of $K_{17}$. The weight-two transfer at infinity is the trivial representation on the compact norm-one group. At all the other finite places take the spherical data. This gives the definite algebra of discriminant 17 and fixed nonzero local test vectors away from $p$.

Fix a good split $p>7$, $p\ne17$, a place defining the ordinary CM type $\Sigma$, and a coefficient field containing the finite character values. The central product has sign $+1$ by the local toric alternatives just checked (the coherent definite algebra ramifies at two places), or by the signs of $E_{17}$ and $E_1$. In the conventions of Burungale–Disegni put $\chi_0=(\eta^c)^{-1}$. Formula (2.10), with its argument conjugated as in (2.12), identifies the two Katz inputs in (2.11) literally as
$$
(\Sigma,\psi_a\chi_0^{c,-1})=(\Sigma,\psi_{17}),\qquad
(\Sigma^c,\psi_a^c\chi_0^{c,-1})=(\Sigma^c,\psi_1^c).
$$
The background text assumes sign $-1$ in (2.6) for its Shimura-curve application. The sign-positive identity used here follows from the same interpolation proof: the general Rankin interpolation of §2.3 applies, equality of the central complex values is (2.10) and (2.12), $\alpha_p=\psi_{a,\bar{\mathfrak p}}$ is the ordinary inducing character, and (2.13) identifies the two pairs of ramified epsilon factors by the local functional equation. The adjoint period comparison on pp. 2092–2093 is independent of the finite varying character and uses only the CM adjoint induction. Restriction to sufficiently ramified finite anticyclotomic characters determines bounded measures on this component. With the displayed choice of $\chi_0$ the second factor is in its own interpolation range. Its central value is nonzero: the unique normalized weight-two level-36 form is $\eta_{\rm Dedekind}(6z)^4$ (the eta-product criterion and the genus formula give this directly), and its central Mellin integral on the positive imaginary axis is strictly positive. The unramified ordinary Euler factors cannot vanish since the underlying Weil numbers have absolute value $\sqrt p$.

For the fixed local test vectors and duals with nonzero pairing, the sign-positive anticyclotomic Waldspurger formula of Disegni, Theorem C.1–3, gives the product of two genuine definite ordinary theta elements. Its order at the marked character equals the order of the native Katz factor. The local factors away from $p$ at the center are nonzero by the choices above, hence units near that point. Each of the two individual theta elements vanishes at the center: the classical toric period is zero on the entire representation because $L(E_{17},1)=0$, by the classical Waldspurger formula using complex conjugate test vectors. Consequently nonzero first derivatives of both of these definite theta elements would give native Katz order two. This supplies an alternative fixed tame toric test for the usual arithmetic criterion where R295/R300 apply. The multiplicities of the two ideal classes do not compute their ordinary derivatives. The identification of the even six-sigma section with this global Hecke constituent and its nonzero toric period is also open.

The primary interpolation and factorization formulas are [Burungale–Disegni, §§2.2–2.5](https://www.numdam.org/item/10.5802/aif.3381.pdf) and [Disegni, Theorem C and §10.2](https://arxiv.org/pdf/1510.02114). For the auxiliary curve see [the level-36 isogeny class](https://www.lmfdb.org/EllipticCurve/Q/36/a/).

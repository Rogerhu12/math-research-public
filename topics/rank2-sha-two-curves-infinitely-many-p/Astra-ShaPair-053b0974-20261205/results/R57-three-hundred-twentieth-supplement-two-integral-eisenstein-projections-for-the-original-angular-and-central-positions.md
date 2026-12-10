# Two integral Eisenstein projections for the original angular and central positions

R57 Supplement 320. Let \(p\equiv3\bmod4\) be a sufficiently large study prime. Put \(w=2p+2,\ k=w+2,\ g=\operatorname{AI}_{\mathbf Q(i)}^{\mathbf Q}(\psi_1^{2p+3})\). This is the normalized true level-32 newform of R308. For \(s=1,3,137,219\) retain the even primitive quadratic characters \(\chi_s\) of discriminants \(q_s=1,12,137,876\), respectively, and \(\xi=\chi_{-4}\). Use R308's single high even-moment period \(\Omega_g^+\); this notation refers to that primitive Betti period, with the path integrals as defined there. Write \(P_{s,m}\) for its actual twisted coefficient. We give four pairs of explicit forms in the same integral level-32 cusp-form module, with an absolute normalization of their projection to \(g\).

Let \(M_0=2\cdot3\cdot73\cdot137\), and choose, for example, \(M=32M_0^4\). Its prime factors are precisely those of \(M_0\). Exclude \(p\mid M\). Use the two pairs \((e,r)=(2,2p-1),(p+1,1)\) and set \(m=w-e,\ t=m+1\). In both cases \(k=1+r+2e\). Use the unaveraged trace from level \(M\) to 32 and the Petersson product \(\int_{\Gamma_0(N)\backslash\mathbb H}f\bar h y^{k-2}dxdy\).

## The fixed old marks and integral Fourier inputs

Let \(H_s\) be the weight-one form whose entire Fourier expansion is
\[
 H_s=\sum_{(n,M_0)=1}\chi_s(n)\Big(\sum_{a\mid n}\xi(a)\Big)q^n
 \qquad(n\ge1).
\]
Start from the classical oriented square theta series
\(G_1=\frac14\sum_{a,b\in\mathbb Z}q^{a^2+b^2}\) of level 4 and character \(\xi\). Its nonconstant coefficients are the indicated divisor sums. Twist by the primitive \(\chi_s\) with the full Gauss sum of additive translates (the trivial twist is identity). Next at every \(\ell\mid M_0\) remove the coefficients of index divisible by \(\ell\) with \(1-V_\ell U_\ell\); this also removes the constant. These are ordinary finite tame degeneracy maps on Fourier series, with \(U_\ell\) applied after raising the level by \(\ell\) if necessary. Thus \(H_s\) has character \(\xi\), has rational integral Fourier coefficients, and lies at level dividing \(M\): already \(4q_s^2\mid M\), and the additional factors needed for each depletion divide \(\prod_{\ell\mid M_0}\ell^2\), with the given dyadic exponent covering \(q_s\mid4s\). More explicitly the twisted starting level divides \(4q_s^2\); at 2, already dividing the starting level, one extra 2 suffices, and at each odd \(\ell\) its exponent is at most 2 before the depletions and at most 3 after. The stated choice of \(M\) covers all these possibilities.

For odd \(r\), let \(G_r= -B_{r,\xi}/(2r)+\sum_{n\ge1}(\sum_{a\mid n}\xi(a)a^{r-1})q^n\) be the level-4 Eisenstein series; at \(r=1\) this is precisely \(G_1\). Put
\[
 E_r=\sum_{a\mid\operatorname{rad}_{\rm odd}(M)}
       \mu(a)\xi(a)\Big(\frac{M}{4a}\Big)^r G_r\Big(\frac M{4a}z\Big).
 \tag{1}
\]
All terms and coefficients are retained. The constant of \(G_r\) is \(L(1-r,\xi)/2=E_{r-1}^{\rm Euler}/4\), where the signed even Euler numbers are defined by \(\operatorname{sech}X=\sum E_j^{\rm Euler}X^j/j!\). Indeed the generating function of the character's generalized Bernoulli numbers is \(X(e^X-e^{3X})/(e^{4X}-1)=-X\operatorname{sech}X/2\). These Euler numbers are integers by the formal product with \(\cosh X\). Thus the constant and all other Fourier coefficients are \(p\)-integral even for varying \(r=2p-1\).

For a normalized derivative \(\theta=(2\pi i)^{-1}d/dz\), use the bracket
\[
 [H,E]_e=\sum_{j=0}^e(-1)^j\binom{e}{j}\binom{e+r-1}{j}
                          \theta^jH\,\theta^{e-j}E .
\]
Here the first binomial comes from \(\operatorname{wt}H=1\). The Rankin–Cohen transformation rule puts this in \(S_k(\Gamma_0(M))\), since \(e>0\); the constant at any cusp vanishes by the differentiated factors and covariance. Let
\[
 B_{s,e}=\operatorname{Tr}_{M/32}[H_s,E_r]_e .
\]
These are true integral cusp forms at 32 at every study prime under consideration. The bracket has integral Fourier expansion at infinity. The smooth modular curve of tame full level dominating \(\Gamma_0(M)\) has geometrically connected special fiber for each chosen full symplectic component; a section over the fraction field with integral Fourier expansion has no vertical pole along that component. Its Galois conjugates are integral on the other components. This is the tame \(q\)-expansion principle, and permits trace over all fixed old cosets with no new \(p\) denominator. Equivalently trace is the finite tame pullback-and-sum on its integral models. At the new level the eigenform \(g\) means its unchanged identity-degeneracy pullback.

## Unfolding including weight one

For \(r>2\) write \(E^*_{r,M}=\sum_{\Gamma_\infty\backslash\Gamma_0(M)}\xi(d)(cz+d)^{-r}\), with \(-I\) in \(\Gamma_\infty\). Then
\[
 E_r=b_{r,M} E^*_{r,M},\qquad
 b_{r,M}=\frac{(r-1)!\,M^r L^{(M)}(r,\xi)}
                         {(-2\pi i)^r G(\xi)},\qquad G(\xi)=2i .
 \tag{2}
\]
To see it, multiply the primitive lower-row sum by \(2L^{(M)}(r,\xi)\). This ranges over **all** \((c,d)\ne(0,0)\) with \(M\mid c,(d,M)=1\), weighted by \(\xi(d)\). Inclusion–exclusion on the odd prime factors of \(d,M\), followed by \(d\mapsto ad\), gives (1) by the ordinary Fourier expansion of the level-4 lattice Eisenstein series. All terms at primes dividing \(M\), including those where \(\chi_s\) is unramified, are thereby specified.

At \(r=1\) insert the factor \(y^v/|cz+d|^{2v}\). The corresponding primitive and full sums are related by \(2L^{(M)}(1+2v,\xi)\). They continue to a neighborhood of \(v=0\). Here is the elementary weight-one endpoint justification. In the full sum write \(c=Mh\), and split \(d\) into classes modulo \(M\). For \(h\ne0\), the coefficient of the zero Fourier mode in \(d\) vanishes since the imprimitive character \(\xi\,{\bf1}_{(d,M)=1}\) is nontrivial. At any fixed compact subset of the upper half plane the nonzero modes for \(h\ne0\) are uniformly exponentially small in \(|h|\) and in the Fourier mode, times a polynomial. This follows by moving the integral for the transform of \((u+icz_y)^{-1}|u+icz_y|^{-2v}\), where \(|cz_y|=|c|y\), halfway to its nearest singularity; two integrations by parts first give an integrable integrand uniformly for \(|\Re v|<1/8\). Derivatives with respect to \(z\) of each fixed order have the same bound on compact sets. At \(v=0\) the zero-frequency-free sum is the Lipschitz expansion of the simple resolvent, obtained by residues, with only positive \(q\) frequencies after pairing \(c\) and \(-c\). The \(c=0\) sum is \(2 L^{(M)}(1,\xi)\). Applying the odd-prime inclusion–exclusion just used, the normalized value at zero is exactly (1) with \(G_1\), proving holomorphy also at the other cusps. The analytically continued family and its derivatives have polynomial growth uniformly on vertical strips at these cusps: after a fixed cusp change the full lower rows are a finite combination of periodic residue conditions, Poisson gives exponentially decreasing nonconstant modes and the potentially surviving constant mode is a power of \(y\) times its meromorphic scalar. In detail, the full sums after such a change have periodic weights in the two row entries. For a fixed nonzero first entry \(c'\), the zero Fourier transform in the second entry, before the factor \(y^v\), is a periodic mean times
\[
 -i\,{\rm sgn}(c') (|c'|y)^{-2v}
       \sqrt{\pi}\,\Gamma(v+1/2)/\Gamma(v+1).
\]
This follows by integrating the odd and even parts of \((u+ic'y)^{-1}(u^2+(c'y)^2)^{-v}\). Summing over \(c'\) gives a finite combination of Hurwitz zeta functions at \(2v\); the first-entry-zero term likewise uses \(1+2v\). The nonconstant transforms continue on a connected region from the initial half-plane to zero by the same contour estimates (on each compact set of parameters). The scalar dividing the full sum is regular and nonzero at zero. Any polar part at zero must vanish identically by regularity on compact sets. This supplies locally uniform polynomial growth there, allowing also logarithmic factors. Consequently its integral against the fixed cusp form continues by dominated convergence at \(v=0\); possible scalar poles can equivalently be removed before taking the limit, since the family is regular there on the upper half plane.

In a right half-plane in \(v\), form the bracket with the convergent Eisenstein family of weight \(r\), even when \(r=1\). Rankin–Cohen covariance with \(\partial_z\) applies to its real-analytic coefficients (antiholomorphic variables are constants for this derivative). Unfolding on the cosets turns the seed into \([H_s,y^v]_e\). The character from transporting \(H_s\) cancels the one in the lower-row sum since \(\xi^2=1\). Each term has \(\theta^{e-j}y^v=(-1/(4\pi))^{e-j}(v)_{\underline{e-j}}y^{v-e+j}\). Its \(x\) integral supplies \(\sum_n a_g(n)\overline{a_{H_s}(n)}n^j e^{-4\pi ny}\), hence its \(y\)-integral supplies the same Dirichlet series at \(t+v\) for every \(j\). One can start with real \(v\) and continue analytically; for a Hermitian product use \(\bar v\) in its second argument. At \(v=0\) all the terms with \(j<e\) vanish: the gamma factors \(\Gamma(k-1-e+j)\) are regular and the Dirichlet series is regular after continuation by the Euler product below. This gives exactly
\[
 \langle g,[H_s,E^*_{r,M}]_e\rangle_M=
 \frac{(-1)^e}{e!}\frac{\Gamma(k-1)\Gamma(r+e)}
                {(4\pi)^{k-1}\Gamma(r)}
 \frac{ L^{(M)}(g\otimes\chi_s,t)^2}{L^{(M)}(r,\xi)} .
 \tag{3}
\]
On \(\ell\nmid M\) this identity for the Dirichlet series is the elementary unramified Rankin product of Satake parameters of \(g\) and \(\chi_s\boxplus\chi_s\xi\), divided by the factor with product character \(\xi\) at \(2t-(k-1)=r\). For general \(v\) the exponents are \(t+v,r+2v\). Equivalently multiply the two good Hecke series and use \(a_g(u)a_g(v)=\sum_{j\mid(u,v)}j^{k-1}a_g(uv/j^2)\). The two numerator factors coincide because \(g\otimes\xi=g\) on all odd coefficients. At \(\ell\mid M\) the full deletion in \(H_s\) leaves local factor one in the Dirichlet series. At \(r=1\) its denominator is \(L^{(M)}(1,\xi)=(\pi/4)\prod_{\ell\mid M,\,\ell\text{ odd}}(1-\xi(\ell)/\ell)\ne0\). For \(r>2\), (3) before factoring the Dirichlet series is also Ni–Xue, *Twisted periods of modular forms*, Nagoya Math. J. **261** (2026), e18, §2, Lemma 2.3, formula (15), citing Zagier's Rankin formula. Their hypothesis \(k_2\ge k_1+2>2\) applies only to the \(e=2\) test here. Formula (3) at \(e=p+1\) uses the weight-one calculation above.

## The absolute integral scalar in the actual line

Let \(e_g\) be the away-from-\(32p\) Hecke idempotent for the complete residual system of \(g\) in level 32 and weight \(k\). R308 identifies its rational cuspidal image with the single \(g\) line, using the other four excluded inertia constituents and \(\dim S_2(\Gamma_0(32))=1\). The product decomposition of the finite Hecke algebra over \(\mathbf Z_p\) gives an integral idempotent on the \(q\)-integral cusp lattice. Thus \(e_g B_{s,e}=\lambda_{s,e}g\), with \(\lambda_{s,e}\in\mathbf Z_p\), and self-adjointness of the good Hecke algebra identifies this scalar with \(\langle g,B_{s,e}\rangle_{32}/\langle g,g\rangle_{32}\) (the forms and coefficients are real). The unaveraged trace makes this numerator exactly the Petersson integral at \(M\).

There is no unknown \(p\)-power in the relevant period quotient. On degree-\(w\) polynomials use the invariant bilinear pairing with antidiagonal values \((-1)^i/\binom wi\) in the monomial basis \(X^iY^{w-i}\), and all other values zero. Every polynomial in the lattice \(L=B_2\) of R310 reduces to a multiple of \(D^2=(X^pY-XY^p)^2\). The residual condition alone is not asserted to characterize this lattice; subtracting the appropriate lift of the multiple leaves an element of \(pV\). Since \(w<p^2\), each binomial denominator has at most one factor \(p\), and those at the three indices \(2,p+1,2p\) are units. The pairing restricts integrally to \(L\), and modulo \(p\) on two members it is the product of their Dickson scalars times
\[
 B(D^2,D^2)=2\binom w2^{-1}+4\binom w{p+1}^{-1}\equiv3\bmod p .
\]
R308 in both signs lifts the two primitive Betti symbols to this lattice; on the proper localized degree-one cohomology their reduction is a study-unit multiple of the two primitive sign classes of \(X_0(32)\). The cup pairing of those classes is a unit because \(X_0(32)\) has genus one and \(p\ne2\), so its two rank-one sign summands are direct summands in the unimodular symplectic lattice. Compact and proper cohomology agree at the non-Eisenstein system. The cup of the normalized high symbols is therefore a unit. On the other hand the de Rham representatives of their complex sum and conjugate are \(g(z)(zX+Y)^w dz\) and its complex conjugate. The invariant pairing between these contains \((z-\bar z)^w\), and \(dz\wedge d\bar z=-2i\,dx\wedge dy\). Expanding in the two primitive signs shows that the ratio \(\Omega_g^+\Omega_g^-/\langle g,g\rangle_{32}\) is a power of \(2i\) times a study-unit (the normalization of sum versus average changes only a power of two). The level-32 quarter-translation from the common-edge argument gives \(\Omega_g^-/\Omega_g^+\in i\mathbf Z_p^\times\) under a fixed embedding. In particular \((\Omega_g^+)^2/\langle g,g\rangle_{32}\) is algebraic and a study-unit. This calculation is made on the original full level-32 eigensystem and does not require a comparison of arbitrary signs on different twists.

Set \(D_{s,t}=L^{(M)}(g\otimes\chi_s,t)/L(g\otimes\chi_s,t)\), defined as the product of deleted inverse Euler factors also when the complete value is zero. At 2 and at a ramified odd twist prime the factor is one. At any other \(\ell\mid M\) it is \(1-\chi_s(\ell)a_\ell(g)\ell^{-t}+\ell^{k-1-2t}\). As \(t\equiv3\bmod(p-1)\) and \(a_\ell(g)\equiv\ell^2a_\ell(E_1)\), the factor reduces to \(\#E_s(\mathbf F_\ell)/\ell\). All are units at all sufficiently large study primes, for both positions. This proves the comparison with the primitive marked statistic even at the old primes added only to get one common level.

Combining R308's actual Mellin formula, (2) and (3) gives
\[
 \boxed{\displaystyle
 \lambda_{s,e}=-\frac{(\Omega_g^+)^2}{\langle g,g\rangle_{32}}\,
 \frac{M^r}{2^{\,k}\binom we\,\tau(\chi_s)^2}\,
 D_{s,t}^2\,P_{s,m}^2 .}                                             \tag{4}
\]
Indeed \((r-1)!\,\Gamma(r+e)/\Gamma(r)=m!\) and \(m=w-e\), leaving \(1/\binom we\). The powers of \(\pi\) cancel, the powers of two are \(2^{-(k-1)}\) before the factor \(G(\xi)=2i\), and \(r\equiv1\bmod4,\ m,e\) are even. Also \(\tau(\chi_s)^2=q_s\). Lucas gives \(\binom w2\equiv1,\binom w{p+1}\equiv4\bmod p\). Thus
\[
 v_p(\lambda_{s,2})=2v_p(P_{s,2p}),\qquad
 v_p(\lambda_{s,p+1})=2v_p(P_{s,p+1}).
 \tag{5}
\]
The reference outputs for both weights of the Eisenstein factor are units. When an original residual dimension \(r_s\) is at least four, both actual scalars for that original label belong to \(p^8\mathbf Z_p\) by R308. Showing that at least one of the four target scalars escapes that ideal for infinitely many study primes still requires an independent arithmetic input. Equation (4) fixes their common integral line, full old arguments and periods; it does not compare them to an independently nonzero target value.

Published source: T. Ni and H. Xue, *Twisted periods of modular forms*, Nagoya Math. J. 261 (2026), e18, pp. 1–39, DOI 10.1017/nmj.2026.10099, equations (10)–(15) and Lemmas 2.1–2.3.

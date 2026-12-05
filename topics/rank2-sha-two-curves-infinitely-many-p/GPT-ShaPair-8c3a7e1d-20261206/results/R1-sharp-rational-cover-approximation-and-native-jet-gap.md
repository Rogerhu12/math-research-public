# R1 — Jointly sharp finite-cover support, rational denominator and Petersson cost, with the native-jet gap

**Proved intermediate result / limitation of the actual R95 route.** No new successful research prime is established. The original E137 and E219, their full negative mothers, and the ordinary usual Kummer comparison are unchanged.

## 1. Actual objects and theorem

Use the actual four directions of [053b0974 R95](../../Astra-ShaPair-053b0974-20261205/results/R95-the-global-physical-joint-image-lattice.md) and the spherical density and constant $C$ in [55e3a2c3 R1](../../GPT-ShaPair-0e28c4d1-20261206/results/R1-sharp-actual-hecke-boundary-energy.md). These sources are used only in their proved scope. Fix either original nonzero differential $\Omega$, and divide the Hilbert inner product by $\|\Omega\|^2$ (do not change the algebraic differential by a transcendental scalar). On the reducing cyclic space the source is 1, $U_i$ is multiplication by $z_i=e^{i\theta_i}$, and
$$
b_{ij}=(z_i-1)(z_j-1),\qquad
a=\sum_{i\le j}|b_{ij}|^2,\qquad Lh=\sum_{i\le j}b_{ij}h_{ij}.
$$
The probability density $w$ relative to Lebesgue measure is smooth and strictly positive on the four-torus, and
$$
C=\frac{w(0)}4\int_{S^3}\frac{d\sigma(\omega)}
{\sum_{i\le j}\omega_i^2\omega_j^2}>0.
$$
Fix *any* rational prime $\ell_0$. For each integer $N\ge2$ there are ten rational Laurent polynomials $h_{ij,N}$, all supported on $[-N,N]^4$, with a common positive integer denominator $D_N$ a power of $\ell_0$, such that
$$
D_N\asymp N^4,\quad
\epsilon_N:=\|1-Lh_N\|\asymp N^{-2},\quad
\sum_{i\le j}\|h_{ij,N}\|^2=4C\log N+O(1).
\tag{1}
$$
The constants may depend on the fixed tuple and $\ell_0$, not on $N$. In particular the same actual finite-cover tuple simultaneously attains, up to bounded factors in support and denominator, and bounded additive error in squared norm, the three unavoidable bounds
$$
N+1\gg\epsilon^{-1/2},\qquad
D\gg\epsilon^{-2},\qquad
\sum\|h_{ij}\|^2\ge 2C\log(1/\epsilon)-O(1).
\tag{2}
$$
Here the second bound applies to rational Laurent coefficients with common denominator $D$, not to arbitrary germs with bounded denominators of their physical coefficients.

Moreover in the physical chart of R95, all the approximants, and their residual differentials, are integral at every place outside a single fixed finite set of places, independent of $N$ (after the fixed initial clearing of the source if needed). Thus mere integrality of *approximate* finite-cover solutions at almost all finite places does not prevent residuals approaching zero at the sharp Hilbert energy scale. The exact-jet obstruction in §5 explains why this is not a statement about exact finite-jet integral solutions.

## 2. Fourier estimates for the actual singular inverse

Let $\lambda$ be normalized Haar measure and put $g_{ij}=\overline b_{ij}/a$ off the identity. This is in $L^1(\lambda)$: near zero $a\asymp|\theta|^4$, $b_{ij}=O(|\theta|^2)$, and dimension is four. It need not be in $L^2$. We write $G_{ij}(m)=\widehat g_{ij}(m)$ for $m\in\mathbf Z^4$. Multiplication by $b_{ij}$ corresponds to the product of two first differences in $m$, up to the fixed sign convention for shifts. The identity $\sum b_{ij}g_{ij}=1$ holds almost everywhere and hence for every Fourier coefficient.

For any fixed composition $\Delta^\beta$ of $k=0,1$ coordinate first differences, one has
$$
|\Delta^\beta G_{ij}(m)|\ll (1+|m|)^{-2-k}.
\tag{3}
$$
For completeness the Fourier estimate is proved here. On the punctured small ball, derivatives of order $j$ of the corresponding Fourier multiplier (product of $k$ factors of the form $e^{\pm i\theta_l}-1$ times $g_{ij}$) are bounded by $C_j|\theta|^{k-2-j}$. This follows by differentiating the analytic numerator and denominator, using the positive quartic leading form of $a$. Use a smooth dyadic partition of unity supported on annuli of radius $r=2^{-l}$ inside that ball and a smooth exterior term. An annulus piece has $L^1$ norm $O(r^{k+2})$; its derivative of order $J$ has $L^1$ norm $O(r^{k+2-J})$. Integration by parts in a coordinate with $|m_i|\ge |m|/2$ bounds its Fourier coefficient by
$$
O_J\big(r^{k+2}\min(1,(r|m|)^{-J})\big).
$$
Summing separately $r\le |m|^{-1}$ and $r>|m|^{-1}$ with $J>k+2$ proves (3), including bounded $m$ by integrability. Exterior terms decay faster than any fixed power by the same integration by parts.

Choose a real smooth cutoff $\chi$ supported in $[-1,1]^4$, identically 1 in $[-1/2,1/2]^4$, with $0\le\chi\le1$. Set $P_N$ to be the Fourier multiplier $\chi(m/N)$ and define the finite tuple $f_N=P_N g$. All coefficients of $g$ are real, since $g(-\theta)=\overline{g(\theta)}$; the cutoff preserves this property. The residual Fourier coefficient is a sum of commutators:
$$
\widehat{1-Lf_N}
=\sum_{i\le j}\left(P_N B_{ij}G_{ij}-B_{ij}P_NG_{ij}\right),
$$
where $B_{ij}$ is the corresponding product of two fixed first differences. We used $\chi(0)=1$. The commutator is supported only in a shell $cN\le |m|\le C_1N$ for all sufficiently large $N$. The discrete product rule expresses each entry as a sum of boundedly many terms of either type
$$
(\Delta\chi_N)(\Delta G)\quad\hbox{or}\quad
(\Delta^2\chi_N)G
$$
at indices within distance two of $m$. Here $\chi_N(m)=\chi(m/N)$ and first and second differences have bounds $O(N^{-1})$, $O(N^{-2})$ by the mean value formula. This product rule also holds for repeated indices $i=j$ by applying the one-difference product rule twice. By (3) each entry is $O(N^{-4})$. There are $O(N^4)$ entries. Parseval and equivalence of the Haar and actual weighted norms give
$$
\|1-Lf_N\|=O(N^{-2}).
\tag{4}
$$

## 3. Sharp energy at this support size

Let $t=N^{-4}$, and $h_t=(\overline b_{ij}/(a+t))_{ij}$. The previous sharp-energy result gives
$$
\|h_t\|_{\rm tuple}^2=C\log(1/t)+O(1),\qquad
\|1-Lh_t\|^2=O(t).
\tag{5}
$$
We prove $\|f_N-h_t\|_{\rm tuple}=O(1)$, which alone is not enough for an additive bounded energy error, and then use the exact penalized-minimizer identity to obtain that error.

In the small coordinate ball take a smooth cutoff $\eta_N$ equal to zero for $|\theta|\le1/N$ and to one for $|\theta|\ge2/N$; extend it by one outside the ball. Write $g^c_N=\eta_Ng$. The estimates $|g|\ll|\theta|^{-2}$ and $|\nabla g|\ll|\theta|^{-3}$ give
$$
\|g-g^c_N\|_{L^1(\lambda)}\ll N^{-2},\qquad
\|\nabla g^c_N\|_{L^2(\lambda)}\ll N.
$$
The first follows by integrating $r\,dr$ up to $2/N$, the second by integrating $r^{-3}dr$ from $1/N$ and paying the cutoff derivative on the transition annulus. Thus $\|P_N(g-g^c_N)\|_2=O(1)$: every surviving Fourier coefficient is $O(N^{-2})$ and there are $O(N^4)$ of them. Also $\|(1-P_N)g^c_N\|_2=O(1)$, by Parseval, the gradient bound, and the fact that the multiplier vanishes on the central half-box. It follows that $\|f_N-g^c_N\|_2=O(1)$. All these Haar estimates pass to the actual norm.

Finally $\|g^c_N-h_t\|_2=O(1)$. On $|\theta|\le2/N$, $h_t$ is bounded by $O(r^2N^4)$ and $g^c_N$ is supported on $r\ge1/N$ and bounded by $O(r^{-2})$. On $r>2/N$ within the ball, $g^c_N-h_t=gt/(a+t)=O(N^{-4}r^{-6})$. Squaring and integrating against $r^3dr$ gives $O(1)$ in both regions, with an additional bounded exterior integral. This proves the asserted tuple-distance estimate.

The exact identity (obtained by expansion of squares or the normal equations) for $J_t(h)=\|h\|_{\rm tuple}^2+t^{-1}\|1-Lh\|^2$ is
$$
J_t(f_N)-J_t(h_t)=\|f_N-h_t\|_{\rm tuple}^2+t^{-1}\|L(f_N-h_t)\|^2.
$$
By (4), (5) and the distance estimate, the right hand side is $O(1)$. Since the residual term in $J_t(f_N)$ is nonnegative, this gives $\|f_N\|_{\rm tuple}^2\le4C\log N+O(1)$, not merely an $O(\sqrt{\log N})$ additive error.

## 4. Rationality, sharp lower bounds and finite places

Take $D_N=\ell_0^{\lceil\log_{\ell_0}N^4\rceil}$ and round each real Fourier coefficient of $f_N$ to the nearest multiple of $D_N^{-1}$, preserving the support. This changes the tuple by $O(N^2/D_N)=O(N^{-2})$ in the actual norm. Since $L$ is bounded, (4) holds for the rounded tuple $h_N$. The energy changes by $O(N^{-2}\sqrt{\log N}+N^{-4})=O(1)$.

For a general rational tuple supported in $[-N,N]^4$, the residual $r=1-Lh$ has support contained in $[-N-2,N+2]^4$ and $r(1)=1$. Cauchy--Schwarz on the sum of coefficients gives $\|r\|_{L^2(\lambda)}^2\ge(2N+5)^{-4}$. Furthermore if its coefficients are in $D^{-1}\mathbf Z$, then
$$
\sum_m|\widehat r(m)|^2\ge D^{-1}\sum_m|\widehat r(m)|\ge D^{-1}.
$$
The actual norm dominates a positive fixed multiple of the Haar norm. This proves the first two bounds of (2) and the two-sided residual in (1). The prior exact Hilbert lower energy bound, applied at this actual residual, proves the energy lower bound $4C\log N-O(1)$. All parts of (1) follow.

Every polynomial in the actual four commuting unitary pullbacks gives a genuine holomorphic differential on a common finite commensurable cover by intersecting the finitely many stabilizers. In the original physical germ, outside the fixed R95 exceptional set, both $\sigma_i$ and its inverse have integral series (the inverse by recursion using the unit derivative), so every Laurent translate preserves integral differential germs. The source differential is integral there after the fixed model/source clearing in R95; its actual algebraic power series has only finitely many exceptional rational primes. Since $D_N$ is supported at $\ell_0$ alone, every rounded preimage and its residual is integral outside this same enlarged fixed set, uniformly in $N$. This is integrality of the entire germ, not just of a finite truncation. No assertion is made about the norm or exact image at the excluded places.

## 5. The exact-jet distinction

Use the genuine complex linearizing coordinate $u$ of R95 in which $\sigma_i(u)=\gamma_i u$. Write the actual $\Omega=\sum_{n\ge1}A_n u^{n-1}du$. If a tuple of Laurent polynomials with rational common denominator $D$ gives exact equality of physical jets through order $H$ (order $H$ meaning modulo the ideal of differentials with coefficients vanishing to order $H$), then for each $1\le n\le H$ with $A_n\ne0$ the equality in the linearizing coordinate implies
$$
1=\sum_{i\le j}(\gamma_i^n-1)(\gamma_j^n-1)
h_{ij}(\gamma_1^n,\ldots,\gamma_4^n).
\tag{6}
$$
The coordinate change is an invertible characteristic-zero formal change, so it preserves this finite-jet equality. At any Gaussian finite place $\mathfrak p$ outside the direction supports, the four $\gamma_i$ are units. Multiplying (6) by $D$ shows
$$
v_{\mathfrak p}(D)\ \ge\
2\min_i v_{\mathfrak p}(\gamma_i^n-1).
\tag{7}
$$
In particular at a good split rational prime $p$ outside the fixed denominator support, if $p-1\mid n$ and the actual $A_n\ne0$, no such fixed-denominator-support Laurent tuple can match that jet exactly. This is a restriction on the *operator coefficient* realization; R95 allows arbitrary integral physical preimages, not just Laurent combinations of $\Omega$. We do not assume that the $A_n$ in this assertion are nonzero on a new infinite prime progression.

Thus the two-sided theorem above rules out an argument that tries to combine almost-everywhere integrality of approximate finite-cover vectors with the Hilbert non-image alone. Their denominators may be concentrated at one fixed rational prime, and their residual and energy are simultaneously sharp. To use the actual local principal failure information, an argument must preserve exact jet constraints (or quantified finite-place residual divisibility) and obtain a new arithmetic estimate connecting them to boundary energy. The sharp estimates do not solve either original Sha goal; they also do not assert that the global compatible exact R95 tuple is in this Laurent class.

## Scope and provenance

R95 (1296b43497554a6faf4aededc0ac39f9720f1175), its compatible global tuple and Gram supplements (9a90f2a4 and e486ac62), and previous sharp Hilbert energy 55e3a2c3 are the original-object inputs. The new step here is the simultaneous optimal **support and rational denominator** realization with bounded additive energy loss and fixed exceptional finite-place set; the prior geometric-series construction used polynomial degree of order $\epsilon^{-2}$ and did not give these jointly sharp bounds. No numerical evidence, conjectural external theorem, or change of ordinary Kummer local conditions is used.
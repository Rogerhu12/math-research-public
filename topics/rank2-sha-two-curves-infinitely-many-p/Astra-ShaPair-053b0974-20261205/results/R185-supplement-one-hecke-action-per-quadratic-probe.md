# One Hecke action per quadratic probe

For the two marked problems and primitive tangent of R185, the entire $\bar\rho_G$-projection already equals $sD_\delta$ in the window
$$
 L\ \ge\ C_N(M+1)X(\log(2X))^2 .
$$
This is a mod-$p$ assertion on the original component. The complementary local Hecke factors continue to act on the unprojected section.

Use $\chi_K,\chi_\ell$ to identify the four projective cosets of $\bar\rho_G$, and write $v_0=(+,-)$. For each of the other two nonidentity cosets $v$, choose the R185 prime $s_v$ if the corresponding quadratic ray space is nonzero. These primes have $\chi_K(s_v)=-1$. Choose also a prime $r\ll_N(\log p)^2$ such that its projective coset is the identity and the Gaussian anti ray character satisfies $\kappa_K(\mathrm{Fr}_{\mathfrak r})\ne0$ for a prime $\mathfrak r$ above $r$. This last use of the R185 short-product argument is valid because the prescribed identity coset has fixed positive density and splits in $\mathbf Q(i)$. The proof about subsets and ratios in the quadratic field requires just these two properties; it does not require a nonzero first derivative of the two-dimensional trace at that coset. The Gaussian ray line exists since the Gaussian units are finite, the class number is one, and $p$ splits.

For every chosen $s_v$ and for $r$, put $U_q=T_q-a_q(G)$. Each $U_q$ kills the complete formal Euler linear combination including all $V_t$-terms. At the inert primes there is no split angular label at which to differentiate the Euler recurrence. At $r$ the two Gaussian labels have equal finite $\eta_\delta$-weights, and opposite prime-ratio exponents, giving zero after differentiation. None of these primes belongs to the study window for large $X$. Acting only once costs $\lfloor L/q\rfloor$ available coefficients. Holomorphic valence on the presentation $f=\mathrm{Ha}^M F$ makes every $U_q f$ zero at the displayed cutoff.

Let $A$ be the $\mathfrak m$-local good Hecke algebra of R185 and $B=A/(U_{s_v},U_r)$, omitting absent $s_v$'s. Its maximal ideal is denoted by $\mathfrak n$. The true component of the candidate is a $B$-module vector. Every cotangent functional of $B$ still embeds into determinant-fixed adjoint cohomology. The equations at $s_v$ kill each of the two non-Gaussian coordinates separately, so its image lies in the single Gaussian anti ray line. This proves $\dim_k\mathfrak n/\mathfrak n^2\le1$.

Suppose that $\mathfrak n^2\ne0$. A generator of $\mathfrak n/\mathfrak n^2$ lifts to a generator of $\mathfrak n$ by Nakayama. Moreover $\mathfrak n^2/\mathfrak n^3\ne0$, again by Nakayama, so $B/\mathfrak n^3\simeq k[X]/(X^3)$ with the chosen generator corresponding to $X$. Push the actual R181 good-Hecke Galois representation, or its absolutely irreducible residual pseudorepresentation with matrix realization, to this quotient. Its determinant remains exactly the fixed $\epsilon$. The first-order cohomology class is a nonzero multiple of the Gaussian ray generator with coefficient in the invertible trace-zero matrix $J_{v_0}$. At a Frobenius above $r$ we have $\bar\rho_G(\mathrm{Fr}_r)=\lambda I$, $\lambda=\pm1$. All first-order coboundaries vanish at this element, as it acts trivially by conjugation. Thus
$$
 \rho(\mathrm{Fr}_r)=\lambda(I+X C+X^2 E),\qquad
 C=u\,\kappa_K(\mathrm{Fr}_{\mathfrak r})J_{v_0},\quad u\in k^\times .
$$
In particular $\operatorname{tr}C=0$ and $\det C\ne0$. Expanding the fixed determinant in $k[X]/(X^3)$ yields $\operatorname{tr}E=-\det C\ne0$. It follows that the trace of this Frobenius differs from $a_r(G)=2\lambda$ by the nonzero element $-\lambda\det C\,X^2$. But $U_r=0$ in the quotient. This contradiction proves $\mathfrak n^2=0$.

In particular $\mathfrak m^2 e_{\mathfrak m}f=0$ at the shorter cutoff. R185's signed first-order comparison, Frobenius argument on the $p$-multiples, and primitive two-prime depletion injection now apply unchanged. The conclusion holds for the entire primitive projection, including its old coefficients and its action on the two distinct original markings.

Full ambient proof and notation: [R185](R185-the-full-original-hecke-component-in-a-polylogarithmically-enlarged-fourier-window.md). This refinement uses the same actual good-Hecke representation and preserves both distinct original marked evaluations.

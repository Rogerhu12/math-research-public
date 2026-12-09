# The two opposite pure endpoints for the original first moments, with a common fixed-level denominator

Let \(K=\mathbf Q(i)\), \(a=\chi_{137}\circ N\), \(c=\chi_{73}\circ N\), \(\theta=\delta_{-3}^{-1}\), and \(\kappa=\theta^2=\chi_{-3}\circ N\). Use exactly the common integral rational vector \(v\), the definite transfer of \(f=f(E'), E':y^2=x^3+3x\), and the characters \(e=\chi_\lambda=\lambda\theta\) of R195, not the representation of \(y^2=x^3+30003x\). Its normalized Hecke character is \(\psi=\psi_1\theta\), its level is \(N=288\), and the old set is \(S=\{2,3,73,137\}\). At \(p=\pi\bar\pi\) split, sufficiently large throughout, \(\pi\) is primary and uniformizes the chosen Gaussian embedding, \(\alpha=\bar\pi\theta(\bar{\mathfrak p})\), \(\beta=p/\alpha\), \(\ell=\log_p(1+p)\). We keep this same unit root also on the inverse torus-character rows. \(D_\lambda=\Theta_\lambda'(0)\) is the full first moment of R195 over \(\mathbf Q_p\). In its orientation the ideal coordinate is \(+\log\langle z/\bar z\rangle/\ell\); the corresponding local ratio unit \(u\) at \(p\) has coordinate \(-\log\langle u\rangle/\ell\). Write \(\epsilon_{\rm loc}=-1\) for this choice; simultaneous inversion gives \(+1\). Thus the signed coordinate \(x-h\) of R195 is \(\epsilon_{\rm loc}(\log_p u-\frac12\log_p(-3))/\ell\). We keep \(i S_{\lambda,r}\) equal to the original signed Gaussian first sum. In particular
\[
 i S_{\lambda,r}-\beta i S_{\lambda,r-1}\equiv\alpha^r D_\lambda
                 \pmod {p^{r-1}}.                                           \tag{1}
\]
The usual-group implication used below is the R195 identity
\(v_\pi(\mathcal M_d)=v_\pi(r_d(0))+2v_p(D_\lambda)\), where \(r_d(0)\ne0\). It makes \(D_\lambda\ne0\) sufficient for usual finiteness for \(d=137,219\), respectively. We give a weight-three computation of its first digit, and fixed characteristic-zero coefficients in weight \(t+2\) which read the same full value.

**The physical coefficients.** Take the full order \(\mathcal O=\mathbf Z[\omega]+i\mathbf Z[\omega]\), \(\omega=(-1+j)/2,\ j^2=-3,\ jz=\bar z j\), as in R168. Choose the deep normal old kernels and the full finite old projective torus unit quotient \(H\) of R195, with integer period \(M\) supported at \(S\). For \(x=X+Yj\) set
\[
 w_e(x)=\sum_{b\in H}e(b)v((x_l^{-1}b_l)_{l\in S},1^S)
\]
if \((Nx,\prod S)=1\), and zero otherwise. In \(w_{e,s}(x)=w_e(xs)\) the argument \(s\) is an old Gaussian *unit residue* (the change at the old places only); the prime-to-\(S\) support concerns \(x\). This definition is invariant under central old units. It is periodic on a fixed old lattice, also if the original \(v\) is a sum of tensors. The two physical columns are \((U_1,V_1)=(X,\bar Y)\), \((U_2,V_2)=(-3Y,\bar X)\). For \(\lambda=a\) put \(E_i=U_i\); for \(\lambda=c\) put \(E_i=V_i\). Take one common fixed tame level \(L\), divisible by \(12\operatorname{lcm}(N,36(6M)^6)\) and \(N73^2137^2\), supported at \(S\), with any old kernel enlargement made once. For \(4\mid t,\ t>0\) let \(P_t\) be the characteristic-zero Hecke projector on cusp forms at level \(L\), trivial nebentype, onto *all* tame degeneracies of the primitive rational CM form
\[
 f_t=\operatorname{AI}(\psi\xi_t),\qquad \xi_t((z))=z^t.
\]
Its tame conductor is still \(N\). At 2 the old representation is unchanged up to an unramified twist (the unitary part on \(1+i\) may be a sign); at 3 the unramified character of \(K_3\) extends from \(\mathbf Q_3\); at the other places check the two inducing characters separately. The unit issue at 2 does not alter its conductor. Its good coefficients are rational because conjugation of ideals conjugates the Hecke values. Put
\[
 A_{\lambda,s,t}=a_1P_t\sum_{x\in\mathcal O}w_{e,s}(x)E_1(x)^t Q^{Nx},\qquad
 B_{\lambda,s,t}=a_1P_t\sum_{x\in\mathcal O}w_{e,s}(x)E_2(x)^t Q^{Nx}.
                                                                         \tag{2}
\]
These are fixed Gaussian sequences independent of \(p\). The polynomials are homogeneous harmonic in the original four real variables. Decomposing the old residue test into its finite discriminant components, or using the unary decomposition below, shows modularity at this common level; positive degree gives cuspidality at every cusp. The two columns have the same \(w_{e,s}\) in (2); it is only on specializing an actual split prime that their labels become \(1,\gamma\), \(\gamma=\pi\bmod M\). Since \(R(j_S)v=v\) for the simultaneous old tuple and \(j\) is an integral unit outside \(S\), conjugation by the rational \(j\) gives \(\bar A_{\lambda,s,t}=A_{\lambda,\bar s,t}\) and \(\bar B_{\lambda,s,t}=B_{\lambda,\bar s,t}\). Indeed \(j\) normalizes the order (at 3 the maximal order in the division algebra is unique), conjugates both Gaussian coordinates, sends old torus units to their conjugates, and \(v\) is rational. The old projector is rational by semisimplicity and descent. In particular the two unshifted terms are rational.

For \(p-1\mid t,\ h=1+v_p(t)\), the claims include
\[
 \begin{split}
 &v_\pi(A_{\lambda,s,t}),\,v_\pi(B_{\lambda,s,t})\ge h
        \quad\text{for every old }s,\\
 &\min\bigl(v_\pi(\alpha A_{\lambda,1,t}+B_{\lambda,\gamma,t})-h,h\bigr)
       =\min(v_p(D_\lambda),h)=\min(v_p(S_{\lambda,h+1}),h).           \tag{3}
 \end{split}
\]
All valuations use \(v(p)=1\). Positive infinity is allowed. Unlike a two-positive-exponent polynomial, a pure endpoint stays nonzero on one of the excluded axes. We compute the spherical correction for this axis exactly.

**Two weight branches and the full relative Hecke count.** At \(\pi\) write \(\mathcal L(z)=z/\omega_p(z)\) on units, where \(\omega_p\) is the Teichmüller character transported to characteristic zero for classical ideal characters. Thus \(\mathcal L((z))\) is a well-defined character of type \((1,0)\), conductor \(\pi\), since the four units are fixed by Teichmüller lifting. Take either \(t=p^{r-2}\) with \(r\ge2\), or \(p-1\mid t\) and \(r=2+v_p(t)\). Write \(k_t=(1+\mathcal L(3)^t)/2\). On the latter branch \(\mathcal L(z)^t=z^t\) for units and \(k_t=(1+3^t)/2\). For each physical column with old weight \(w_1=w_{e,1}\), \(w_2=w_{e,\gamma}\), let \(\Phi_{i,U}\), \(\Phi_{i,V}\) be the whole shell theta series restricted by both \(U_i,V_i\) being \(\pi\)-units, weighted by \(\mathcal L(U_i)^t\), \(\mathcal L(V_i)^t\), respectively, and \(w_i(x)\). The coefficientwise integral difference
\[
 {\cal D}_i=\frac{\Phi_{i,U}-k_t\Phi_{i,V}}{t\ell}
\]
has at each allowed point the weight \((\log U_i-\log V_i-\tfrac12\log(-3))/\ell\bmod p^{r-1}\): expanding the exponential has error \(O(p^{2(r-1)})\) before division. The excluded axes are omitted even when a coordinate has exponent zero.

At every positive index, with \(f^{[S]}\) denoting prime-to-\(S\) depletion, the exact precision is
\[
 U_p^r{\cal D}_1+\mathcal L(\bar\pi)^t U_p^{r-1}{\cal D}_2
 \equiv24\epsilon_{\rm loc}\bigl(iS_{\lambda,r} f^{[S]}
              -p\,iS_{\lambda,r-1}V_p f^{[S]}\bigr)\pmod {p^{r-1}}.    \tag{4}
\]
Here and below \(V_p g(z)=g(pz)\). To verify the multiplicity, the norm-Euclidean order has twelve norm-one units and the full Gaussian unit quotient modulo signs acts with two elements before the old torus labels and the \(p\)-slope are identified. The old quotient is retained whole; there is no division by its order or by \(p-1\). For a norm-\(p^r n\) generator \(p^j y,\ j<r,\ y\) primitive, the allowed lines above the slope at \(r-j\) have \(p^j\) lifts precisely when \(p^j\mid n\). Their centered *linear* sum equals \(p^j\) times the lower centered value, since the lift digits can be taken symmetric around zero. For \(j\ge r\) the sum on all units is zero. Subtract \(p\) times the relative norm formula at \((r-1,n/p)\) to retain the primitive terms. The case \(r=2\) uses the zero lower first moment. A primitive with first column zero modulo \(\pi\) has generator \(y\pi\); its physical second column is \(\bar\pi\) times the second column of \(y\). This proves (4), as in R172 (4), with the extra \(\epsilon_{\rm loc}\) for the local chart and the linear lift above. The weight \(w_i\) does not assert separate old \(j_l\)-invariance. At \(2,3\) the primitive standard Euler factor of \(f\) is one, while 73 and 137 are good for this curve. Here \(f^{[S]}=\prod_{l=73,137}(1-a_l(f)V_l+lV_l^2) f\). This is why (4) also holds at all old-multiple indices.

Partition the old periodic functions in \(2U_i,2V_i\) by their truncated valuations at primes of \(6M\), then Fourier-expand the remaining unit residues. The saturated (zero) classes give unrestricted remaining variables; when a unit is required a missing Euler factor is removed by a fixed prime-norm dilation. Extracting the old Gaussian divisors gives old dilations and algebraic scalars, with denominators supported on a fixed finite set independently of \(t\). At the two charts the common substitution \(z\mapsto12z\) gives norm exponents \(3N(2U)+9N(2V)\) and \(N(2U)+3N(2V)\); the level bound and removal of that substitution are as in R172, valid for pure exponents too. Summing over Gaussian associates in each variable leaves the descending old ideal characters \(\tau_1,\tau_2\). Left multiplication by an old Gaussian unit \(b\) sends \((U,V)\mapsto(bU,\bar bV)\) and multiplies the old weight by \(e(b)\), including for a right-shifted \(s\). Triviality of the global idelic \(e\) on a prime-to-\(S\) generator changes the old-unit character to the *inverse* ideal character. Therefore
\[
                 \tau_1\tau_2^c=e^{-1}.
\]
The product of the two unary nebentypes is trivial away from the study prime. In this formula the superscript \(c\) on an ideal character means Gaussian conjugation. Both \(\tau_j\) are non-self-conjugate in every surviving old row. Indeed if either is self-conjugate, the right old unit character in this row is \(e\) or \(e^{-1}\), with the two interchanged at the second chart. The right projector at that character is a global weight-two toric period of an actual translate of \(v\) as in R172 (6). It vanishes by \(L(E_{137},1)=0\) or \(L(E_{219},1)=0\) in (3a) of R195, for every translate. This vanishing is pointwise in the projected old function, and persists on each torus-stable valuation stratum and after any right old shift. In particular even the degree-zero unary forms used below are cuspidal. Old dilations stay in the same automorphic representations. On the branch \(t=p^{r-2}\) the positive unary is of weight \(1+t\), conductor \(\pi\) at \(p\), and the degree-zero factor is depleted at \(\pi\) by one level-\(p\) degeneracy. On the second branch both underlying unaries are unramified at \(p\) and each receives a single \(\pi\)-deletion. Products have level dividing \(Lp\), weight \(2+t\), and \(\omega_p^{-t}\) at \(p\), also when this character is trivial.

**The integral projector and the surviving end.** The true scalar output in weight \(2+t\) is the ordinary packet of
\(F_t=\operatorname{AI}(\psi\mathcal L^t)\) on the first branch, and the ordinary stabilization of \(f_t\) on the second. Its root is \(A=\alpha\mathcal L(\bar\pi)^t\). On the latter branch put \(B=\beta\pi^t\), so \(AB=p^{1+t}\). The normalized coefficient is \(a_1=1\). At the good split or inert places its residual eigensystem is that of \(f\); at all old places its conductor exponents stay the same. This also follows on the first branch from the unramified finite factors of \(\mathcal L\) at the old places (its infinite type does not introduce old conductor). A fixed tame principal-series compact model at 73 or 137 does not identify ratios of the periods of different weights.

Here we use the full ordinary Hecke summand \(e_t\), retaining all old degeneracies and fixing the residual ordinary root and all good eigenvalues of \(f\). The integral justification is that of R172 (7)–(8), now with \(N=288\). More precisely fix the trivial tame diamond and the total Teichmüller diamond of weight two with trivial nebentype. At weight two the prime-to-\(Lp\) good systems of the finitely many other weight-two tame forms can be excluded at all sufficiently large \(p\) by finitely many fixed coefficients. Residual Eisenstein systems are excluded there as well (or use the absolutely irreducible CM residual representation for large \(p\)). A \(p\)-new ordinary weight-two form with unramified central character would have \(U_p=\pm1\) at conductor one, or zero at higher conductor; the unit \(\alpha\bmod p=a_p(f)\bmod p\) is neither sign since \(a_p(f)\) is even and \(|a_p(f)|\le2\sqrt p<p-1\) for large \(p\). Hence all surviving weight-two degeneracies are those of \(f-\beta V_p f\), in number \(\tau(L/N)\). The control and finite freeness theorem of Emerton–Pollack–Weston, final version Th. 2.1.1, together with the nondegenerate \(a_1(T_n\,\cdot)\) pairing on the ordinary cusp space, preserves this full rank in weight \(2+t\), with nebentype \(\omega_p^{-t}\). The independent prime-to-\(p\) old translates of the specified CM form or stabilization attain the rank. The ordinary summand is integral (sum the full finite local factors), so the comparison applies also to integral differences before dividing any individual projected term. As in R172, choose the same polynomials in \(U_p,T_l,\ l\nmid Lp\), converging to the appropriate simultaneous projector in the two spaces. The second coefficient of \(T_l\) changes by \(\langle l\rangle^t\equiv1\bmod p^{r-1}\). Thus projection preserves (4) to that precision. On \(f,V_pf\) at weight two the projected first coefficients are \(\alpha/(\alpha-\beta),1/(\alpha-\beta)\), the same on the two old-depleted forms since \(a_1(V_m\,\cdot)=0\) for \(m>1\) prime to \(p\).

For an actual product with exponent \(b=t\) in \(U\) or \(b=0\) there, put \(\Lambda_0=\mathcal L/\sqrt N\) on the first branch and use \(\xi_1/\sqrt N\) in expressions raised to multiples of four on the second (equivalently use \(\mathcal L/\sqrt N\) throughout, raised to \(t\)). Restriction to \(K\) of the tensor parameter paired with \(F_t^\vee\) has among its conjugate pairs
\[
  (\psi^u)^{-1}e^{-1}(\Lambda_0^c/\Lambda_0)^{t-b},\qquad
  ((\psi^u)^c)^{-1}e^{-1}(\Lambda_0/\Lambda_0^c)^b .
\]
Here \(u\) denotes unitary normalization; these are obtained by multiplying the two unary characters using \(\tau_1\tau_2^c=e^{-1}\), not by identifying any independent old periods. Thus in column \(U\) the *fixed* central factor is \(L(\psi_1\lambda\kappa,1)\); in column \(V\) it is \(L(\psi_1\lambda,1)\). For \(\lambda=a\) these are \(L(E_{411},1)\ne0\), \(L(E_{137},1)=0\). For \(\lambda=c\) they are \(L(E_{219},1)=0\), \(L(E_{73},1)\ne0\). Every surviving old unary is cuspidal. The remaining Hecke factors have no pole at the central point. The Harris–Kudla trilinear implication or Ichino's formula (as applied in R172 (9)–(10)) therefore annihilates the other endpoint against *every* old or \(p\)-depleted vector of \(F_t\). The one fixed donor is part of the normalization of the surviving end; its nonzero central value by itself says nothing about that complete projection.

Write \(J_{\lambda,t}=a_1e_t(A\Phi_{1,E}+\mathcal L(\bar\pi)^t\Phi_{2,E})\), \(d_{\lambda,t}=1\) for \(a\), \(d_{\lambda,t}=-k_t\) for \(c\). Applying (4) and (1) gives
\[
 \frac{d_{\lambda,t} A^{r-1}}{t\ell}J_{\lambda,t}
  \equiv24\epsilon_{\rm loc}\frac{\alpha\,iS_{\lambda,r}-p\,iS_{\lambda,r-1}}{\alpha-\beta}
  \equiv\frac{24\epsilon_{\rm loc}\alpha^{r+1}}{\alpha-\beta}D_\lambda
                                      \pmod {p^{r-1}}.                 \tag{5}
\]
In particular \(J_{\lambda,t}/(t\ell)\) is integral at the chosen place. At \(r=2,\ t=1,\ A=\alpha_1=\alpha\mathcal L(\bar\pi)\),
\[
 \frac{J_{\lambda,1}}p\equiv
 \frac{24\epsilon_{\rm loc} i\alpha}{d_{\lambda,1}\alpha_1(\alpha-\beta)}
                 S_{\lambda,2} \pmod p .                              \tag{6}
\]
This is the actual weight-three, level-\(Lp\), nebentype \(\omega_p^{-1}\) first residue. For \(t=p^j\), \(A/\alpha\equiv1\bmod p^{j+1}\) and \(d_{\lambda,t}\to d_\lambda\), where \(d_a=1,d_c=-1\). Thus the full original derivative is
\[
        D_\lambda=\frac{\epsilon_{\rm loc}d_\lambda(\alpha-\beta)}
                         {24\alpha^2}
                   \lim_{j\to\infty}\frac{J_{\lambda,p^j}}{p^j\ell}.
                                                                         \tag{7}
\]
This equality uses the true ordinary normalization at all depths; it is not just a test for the derivative modulo \(p\).

**The exact spherical calculation on the prime-to-\(p\) branch.** Suppose now \(p-1\mid t\) and work over characteristic zero. In each of the surviving pure unary products use \(g\) for the weight \(l=t+1\) form and \(h_0\) for the weight \(m=1\) form. They have weights adding to \(k=2+t\), tame nebentypes \(\epsilon_g\epsilon_{h_0}=1\), and are unramified at \(p\). Old dilations and fixed old Euler subtractions commute with their good \(T_p\). Write
\[
 z_1=\tau_g(\pi)\pi^t,\quad z_2=\tau_g(\bar\pi)\bar\pi^t,\quad
 w_1=\tau_{h_0}(\pi),\quad w_2=\tau_{h_0}(\bar\pi).
\]
Values at a Gaussian generator denote the *ideal* values. Then \(a_p(g)=z_1+z_2,\ a_p(h_0)=w_1+w_2,\ z_1z_2=p^t\epsilon_g(p),\ w_1w_2=\epsilon_{h_0}(p)\). The two deleted unaries are precisely \(g-z_1 V_pg,\ h_0-w_1 V_p h_0\). The multiplicative calculation here uses these unnormalized degeneracy operators.

We claim the exact ordinary projection relative to \(C=a_1 P_t(gh_0)\) is
\[
 a_1e_t\big((g-z_1 V_pg)(h_0-w_1 V_ph_0)\big)
 = \frac A{A-B}\,
   \frac{(1-z_1w_1/A)(1-z_1w_2/A)(1-z_2w_1/A)}{1-p^t/A^2}\ C .        \tag{8}
\]
This multiplication identity includes \(C=0\). To prove it, first take the full two-\(p\)-old projection to the packet of \(f_t\) at level \(Lp\). At each tame degeneracy \(f^\circ=V_b f_t\), write its coordinates on \(g V_p h_0\) as \(x f^\circ+y V_p f^\circ\), and \(C^\circ\) for the coefficient of \(f^\circ\) in \(P_t(gh_0)\). The traces to level \(L\) commute with the good automorphic projectors and are computed on the full indicated packet; new packets contribute zero to these projected identities. For a good form \(h\) of weight \(m_0\), nebentype \(\epsilon\), the unaveraged trace is \({\rm Tr} V_p h=p^{1-m_0}\epsilon(p)^{-1}T_p h\), directly by the double coset with determinant \(p\) (the coefficient of \(V_p h\) in \(T_p h\) is \(p^{m_0-1}\epsilon(p)\)). Choose the determinant-\(p\) Fricke matrix with lower right \(pd\equiv1\bmod L\); on \(h,V_ph\) its action is \(p^{m_0/2} V_p h,p^{-m_0/2}\epsilon(p)^{-1}h\). Indeed right-dividing it by \(\operatorname{diag}(p,1)\) gives an element of \(\Gamma_0(L)\) of lower right \(pd\), and left-multiplying by that diagonal and dividing by the scalar \(p\) gives one of lower right \(d\). The two squared factors on a product cancel because the total nebentype is trivial. Taking first trace and then Fricke-trace yields
\[
 (p+1)p^{k-1}x+(A+B)y=p^l\epsilon_{h_0}(p)^{-1}a_p(h_0)C^\circ,
 \quad p(A+B)x+(p+1)y=p\,a_p(g)C^\circ.
\]
Subtract the first equation from \(A\) times the second and use \(AB=p^{k-1}\). The ordinary coordinate is \((Ax+y)/(A-B)\). This obtains its value on \(gV_p h_0\) as \(C^\circ(Aa_p(g)-p^{l-1}\epsilon_{h_0}(p)^{-1}a_p(h_0))/((A-B/p)(A-B))\). Interchanging the two forms gives the value on \((V_pg)h_0\). The last term \(V_p(gh_0)\) has factor \(1/(A-B)\). Expanding all four terms and using \(z_1z_2w_1w_2=p^t\) factors the result exactly as (8) on each tame degeneracy. Only \(b=1\) survives \(a_1\). This calculation also applies to linear combinations of pure old test vectors; it does not presume that such a product is itself an eigenform.

Set \(R_t=(\pi/\bar\pi)^t\), and write \(j_{\lambda,+},j_{\lambda,-}\) for two old character values:
\[
 (j_{a,+},j_{a,-})=(e(\bar{\mathfrak p})^{-1},e(\mathfrak p)^{-1}),
 \qquad
 (j_{c,+},j_{c,-})=(e(\mathfrak p)^{-1},e(\bar{\mathfrak p})^{-1}).
\]
The last two factors in (8) in order \(z_2w_1,z_1w_2\) are \(1-j_{\lambda,+}/\alpha,\ 1-R_t j_{\lambda,-}/\alpha\). This follows termwise from the actual old relation, with \((\tau_g,\tau_{h_0})=(\tau_1,\tau_2)\) for \(a\), \((\tau_2,\tau_1)\) for \(c\). In \(z_1w_1\) the remaining coefficient is the *right* residue character \(\tau_1(\pi)\tau_2(\pi)\). On the first chart this is multiplication of its old label by \(\gamma\): right multiplication by an old unit \(s\) sends \((U,V)\mapsto(sU,sV)\) there. On the second the action is by \((\bar sU,\bar sV)\), so effecting the same character multiplies the label by \(\bar\gamma\). These are actions on periodic test values only, not on the archimedean polynomial. This can be checked on each extracted old residue stratum by multiplication by the local unit represented by \(\pi\), before any archimedean Gaussian divisor is reinserted. The original labels \(1,\gamma\) thereby become \(\gamma,\gamma\bar\gamma\); the second is the central unit \(p\) at \(S\), equivalent to 1. Therefore
\[
 \begin{split}
 J_{\lambda,t}
  &=\bar\pi^t\,\frac{A}{A-B}
     \frac{(1-j_{\lambda,+}/\alpha)(1-R_t j_{\lambda,-}/\alpha)}
          {1-p^t/A^2}\\
  &\hspace{5mm}\cdot\left\{\alpha A_{\lambda,1,t}+B_{\lambda,\gamma,t}
        -\frac{R_t}{\alpha}(\alpha A_{\lambda,\gamma,t}+B_{\lambda,1,t})\right\}.
                                                                    \tag{9}
 \end{split}
\]
There is no division by a possibly zero projected coefficient. The finite-place Euler factor \(E_{\lambda,p}=1-j_{\lambda,+}/\alpha\) is a unit for all sufficiently large split \(p\). More specifically \(e=\lambda\theta,\theta(\bar{\mathfrak p})^2=\pm1\) and the scalar in \(j_{\lambda,+}/\alpha\) is \(\pm1/\bar\pi\). Since \(\bar\pi\bmod\pi=2\Re\pi\) is even and \(|2\Re\pi|<p-1\), it cannot agree with either sign modulo \(p\). Every other factor outside braces in (9) is also a unit.

**The separate first divisibilities.** These are stronger than merely observing that the physical mixed row in (9) is divisible by \(p^h\). Reduce the *whole* fixed single-coordinate polynomial in (2) at \(p-1\mid t\). On the entire lattice \(E_i^t\) reduces modulo \(p^h\) to the characteristic function that \(E_i\) is a \(\pi\)-unit: for a nonunit one has \(t\ge h\). The resulting form is the weight-two product sum with the *one* \(\pi\)-Euler deletion in the \(E_i\) variable and no deletion in the other. Every one of its terms pairs trivially with the full isotypic space of \(f\) at level \(Lp\). In fact in weight two the two displayed fixed constituents both occur in each triple parameter. For \(e=a\theta\) one of them is \(E_{137}\); for \(e=c\theta\) one is \(E_{219}\). Both unary cusp conditions were proved above already for the old characters; in particular one is not applying a cuspidal period formula to two unexamined finite characters. These assertions also hold at an arbitrary physical right label since the old character relation and the vanishing right isotypic pieces are preserved. The \(\pi\)-deletion and the old degeneracies simply give vectors in those representations. Apply exactly the integral projector comparison of (4), this time to the unscaled congruence with the single-deletion term. In the fixed-level source the resulting \(a_1\) acquires the unit \(A/(A-B)\). Thus both inequalities in the first line of (3) hold *at every old label*. No arithmetic comparison of two complex Petersson periods is involved.

Since \(t\ge (p-1)p^{h-1}\ge2h\), (9) differs modulo \(p^{2h}\) from the unit \(\bar\pi^t A E_{\lambda,p}/(A-B)\) times \(\alpha A_{\lambda,1,t}+B_{\lambda,\gamma,t}\). Equations (1) and (5) prove (3). All Euler/old-label factors in (9) were computed first, rather than inferred from this congruence. As \(t_j=(p-1)p^j\) grows, \(R_{t_j}\to0\) and \(\bar\pi^{t_j}\to1\) in the chosen \(K_\pi=\mathbf Q_p\), \(A/(A-B)\to1\), and \(A^{j+1}/\alpha^{j+1}\to1\). Polynomial division by \(t_j\ell\) does not disturb the exponentially deep error; the old projected values are integral at this place. In particular
\[
 D_\lambda=\frac{\epsilon_{\rm loc}d_\lambda(\alpha-\beta)E_{\lambda,p}}
                   {24\alpha^2}
       \lim_{j\longrightarrow\infty}
       \frac{\alpha A_{\lambda,1,t_j}+B_{\lambda,\gamma,t_j}}{t_j\ell}.
                                                                         \tag{10}
\]
The Gaussian quantities in this last limit are independent of \(p\) as sequences after fixing the old label; \(\alpha,\gamma\), the Euler factor, the embedding and the chosen indices still use the study prime.

**A common arithmetic denominator and two genuine one-variable restrictions.** For \(i=1,2\) define \(F_{i,e,s}(u,v)\) by the raw null-vector residue in R174 (8), with the weight \(w_{e,s}(x)\overline{\varepsilon(z)}\) and \(\psi((z))=\varepsilon(z)z\). Extend \(\varepsilon\) by zero at all of \(S\), including the two good split primes, and use the same finite conductor convention on both sides. In particular \(F\) includes imprimitive vectors and all exceptional terms in the cone frame. Put
\[
 G(w)=\sum_{z\ne0}\frac{\varepsilon(z)^2}{(\bar z-wz)^2}
\]
in the complete-cell sense of R174. There is a *single* such denominator, independent of \(e,i,s\). Let \({\cal F}_{\lambda,i,s}(w)\) be \(F_{i,e,s}(w,0)\) for \(\lambda=a\) or \(F_{i,e,s}(0,w)\) for \(\lambda=c\). Then
\[
      A_{\lambda,s,t}=\frac{[w^t]{\cal F}_{\lambda,1,s}}
                                   {C_S[w^t]G},\qquad
      B_{\lambda,s,t}=\frac{[w^t]{\cal F}_{\lambda,2,s}}
                                   {C_S[w^t]G},\quad
             C_S=\frac{816}{851\pi_{\rm circ}}.                       \tag{11}
\]
In particular there is no middle binomial divisor in these physical jets.

Here are the normalization details. Put \(f_t^{[S]}=\prod_{l=73,137}(1-a_l(f_t)V_l+l^{t+1}V_l^2)f_t\). This is \(f_t\) plus a combination of proper old translates at our chosen \(L\), has \(a_1=1\), and is orthogonal to all \(V_m f_t,\ m>1,\ m\mid L/N\). The last assertion follows by unfolding their inner product: the first form has prime-to-\(S\) Fourier support, and the translates have none on that support. Therefore \(a_1 P_t \Xi=\langle \Xi,f_t^{[S]}\rangle/\|f_t^{[S]}\|^2\). The unramified tensor factors off \(S\) as in R174, now with \(t+1\) instead of \(2t+1\). The residue of the coefficient-square Dirichlet series of \(f_t^{[S]}\) is \(C_S G_t/(4(t+1))\), where \(G_t=[w^t]G\); the four associates are counted in \(G_t=4(t+1)L_K^S(1,\varepsilon^2(z)(z/\bar z)^{t+1})\). This number is nonzero, by the norm. For each numerator use the *pure Wirtinger* coefficient \([w^t]\) on the corresponding axis. In the convergence half-plane the coefficient of the raw summand is multiplied by \((1+s)_t/t!\) and \((E_i/z)^t\), while the metric contributes one in degree zero and nothing in positive pure degree. The null-point sum counts four associates per Gaussian ideal and has \(\bar z\,z^{-t}/n^{s+1}=\bar z^{t+1}/n^{s+t+1}\). Continuation and evaluation of the full residue at \(s=1\) thus give numerator \([w^t]{\cal F}_{\lambda,i,s}/(4(t+1))\), where the last subscript \(s\) in \({\cal F}\) denotes the old label, not the Eisenstein parameter. All discriminant classes and normalizations of R174 and its weight-one/full-tube source in R178 apply verbatim: the signature, rational Witt rank two, old periodicity, two cone frames and norm-depleted Euler factors are the same. This proves (11).

The geometry of the restrictions also keeps their old orientation. As a full identity of meromorphic families, hence also of their residues,
\[
       F_{2,e,s}(-v/3,u)=F_{1,e^{-1},\bar s}(u,v).                   \tag{12}
\]
Conjugate \(x\) by the rational \(j\), so \(X,Y\) are both conjugated, while leaving \(z\) untouched. Then the second-chart denominator becomes \(z-uX-v\bar Y\), its metric becomes \(1-|u|^2-|v|^2/3\), and the old weight becomes \(w_{e^{-1},\bar s}\) using the simultaneous invariance proved above. Thus in the first chart the four numerators at a fixed physical \(\gamma\) are restrictions to the two unitary disks for the rational Hermitian planes \(\langle1,-1\rangle\) and \(\langle1,-3\rangle\), with the indicated \(-3\) rescaling on the second disk when changing charts. The first plane is isotropic over \(K\); the second is anisotropic since 3 is inert and has odd 3-adic valuation. Their arithmetic quotients give a split modular curve and the Shimura curve of the indefinite quaternion algebra \((-1,3)\) up to level and isogeny (the norm-one group is the special unitary group of this binary plane). The old functions and the complete Hodge-line frames are part of (12). No global identification between these two different rational disks is needed.

The CM-frame comparison of R176 applies to each of these *single-axis* ordinary derivatives. Explicitly, use the fixed framed PEL varieties at the Gaussian product CM point of R178 for \(F\), and the framed modular curve at the square CM point for \(G\). On the affine frame torsor an algebraic Gauss–Manin vector field is the preimage of the elementary column addition under the connection together with Kodaira–Spencer. Along its flow the Betti ball coordinate is a fixed nonzero algebraic multiple of \((2\pi i/\Omega^2)z_{\rm dR}\), for a real period \(\Omega\) of the lemniscatic curve. Indeed the holomorphic Gaussian de Rham eigenline has Betti coefficient algebraic times \(\Omega\), and the complementary eigenline has coefficient algebraic times \(2\pi i/\Omega\) by the nonzero algebraic polarization pairing. The complementary frames are fixed along the indicated unipotent flow. The elliptic Eisenstein form divided by \((2\pi i)^2\) is algebraic in its elliptic cone frame by the finite cotangent expansions of R176. R178 supplies the algebraic finite theta span for each fixed old residue or one can apply R176's finite linear-system argument: choose fixed algebraic numerator bases with the computed de Rham directions, then solve their linear system on finitely many *actual* orders spanning all rows. The rational/Gaussian numbers in (11) times the de Rham denominator belong to the same number field, so a single algebraic combination works for all orders even if there is a kernel. One cannot choose a different scaling at every \(t\). Here the same factor \((2\pi i/\Omega^2)^t\), with fixed algebraic direction constants to the power \(t\), cancels between numerator and denominator. These are undivided derivatives of order \(t\) on both sides; passing to Taylor coefficients divided each by the *same* \(t!\).

In particular over one fixed number field we have numbers \(g_t\ne0\) and \(g_tA_{\lambda,s,t},g_tB_{\lambda,s,t}\), all cleared by a fixed integer to the power \(O(t+1)\), of common logarithmic projective height at most \(t\log t+O(t)\). Choose one simultaneous clearing \(Y_t=N_0^{C(t+1)}g_t\) with integral numerator coordinates. To see the bound, in an affine neighborhood of each CM frame point containing the finitely many sections and vector fields, each derivative increases the polynomial degree in fixed generators by \(O(1)\) and denominators by a fixed factor. Evaluation at the fixed algebraic point costs another fixed denominator to \(O(t+1)\). At every archimedean embedding Cauchy's estimate on a fixed small disk gives \(C_1^{t+1}t!\), also for \(G\); take the maximum over the finite list of embeddings, labels and sections. Any fixed direction constants and basis changes increase only \(O(t)\). One does not subtract \(\log(t!)\) from the all-place cost a second time. The statement includes the projected Euler-depleted norm rather than a row scaled by an unknown weight-dependent Petersson period.

**Joint and individual minors, and the remaining estimate.** For a physical \(\gamma\) put
\[
 \Delta_{t,\gamma}=Y_t^2\big(A_{a,1,t}B_{c,\gamma,t}
                                -A_{c,1,t}B_{a,\gamma,t}\big).
\]
Its upper logarithmic absolute height is \(2t\log t+O(t)\) and it is an algebraic integer. At any place over the selected \(\pi\), with \(v(p)=1\), the unconditional lower bound is \(2v(Y_t)+2h\). If \(D_a=D_c=0\) at that study prime the bound is \(2v(Y_t)+3h\), since each unshifted row is already divisible by \(p^h\), each mixed row by \(p^{2h}\), and their coefficient \(\alpha\) is exactly the same. Infinite usual primary groups for both curves imply this conditional bound; the converse was not used. The lower orders are the same numerical \(2h,3h\) as the older, double-axis common determinant, while the upper bound for the *present* fixed determinant has leading coefficient \(2\), rather than \(4\), in front of \(t\log t\).

There are also separate minor tests, since \(\Theta_{\chi_\lambda^{-1}}'(0)=-D_\lambda\) by R195 (4) and zero target mass. The inverse row uses the *opposite* pure end and the same \(\alpha\); the local relative norm and ordinary arguments above apply identically with the roles of the two fixed central factors interchanged. For \(a\) the inverse row's two fixed terms are \(3^{-t}\bar B_{a,1,t}\), \(\bar A_{a,\gamma,t}\); for \(c\) they are \(\bar B_{c,1,t}\), \(3^t\bar A_{c,\gamma,t}\). This follows already coefficientwise from the rationality of \(v\) and the two chart formulas. Thus its mixed row combined with the original one eliminates \(\alpha\) as well: at \(D_\lambda=0\),
\[
 v\left(Y_t^2(3^t A_{\lambda,1,t} A_{\lambda,\bar\gamma,t}
                         -B_{\lambda,1,t}B_{\lambda,\gamma,t})\right)
                 \ge 2v(Y_t)+3h .
\]
Without that condition the separate lower bound is \(2v(Y_t)+2h\). Their heights obey the same \(2t\log t+O(t)\) bound. These are divisibility statements for actual minors; they do not prove a fixed minor is nonzero.

Even a nonzero minor here does not settle the full primewise question by a one-index product formula. At a fixed \(t\), \(\sum_{p-1\mid t}(1+v_p t)\log p\le d(t)\log(t+1)+\log t=t^{o(1)}\log(t+1)\), where \(d(t)\) counts divisors. Restricting to Gaussian-split primes of a specified old label only reduces this sum. The correct normalized weight at a place in the number field \(L_0\) of the common denominator is \([L_{0,v}:\mathbf Q_p]/[L_0:\mathbf Q]\); the two Gaussian orientations cannot both receive full weight. The common \(2v(Y_t)\) belongs on both sides of any comparison using a common denominator. The scale \(2t\log t+O(t)\) is an upper bound, not a matching lower estimate, so this count supplies no contradiction.

To distinguish the outstanding matrix problem, the earlier native matrix [4b71048c](https://github.com/Rogerhu12/math-research-public/commit/4b71048c4221be8ed1e94a73f3762f7e2458e905) has the \(9(L+1)\) columns \(u^a,u^a(\Delta_b^{-j} f_d)\), \(1\le j\le4,\ d=137,219\), for the *two fixed elliptic Robert functions*, \(u=1/x\) and \(\Delta_b=[b]^*-1\). Its native zero estimate, denominator [1d6d72c7](https://github.com/Rogerhu12/math-research-public/commit/1d6d72c7c77f7b334b2e9ba3e71b71feaa9736bf), and the arithmetic [f46d150b](https://github.com/Rogerhu12/math-research-public/commit/f46d150bd155503609a98306a5ed279882d78393) factorial transition concern the same matrix. Here the objects are the four sections at the two fixed disks in (11)–(12) and their common \(G\), with \(e_t\) and the exact three-factor local calculation (8) connecting them to R195's original first moments. A count of these sections alone gives neither an integral intertwining of those native columns nor a new greedy nonzero minor with all-prime costs controlled. In particular this calculation leaves open the existence of infinitely many ordinary \(p\) with a nonzero original first moment.


## Independent review and exact scope

The root has read the complete frozen proof (blob 94701eb79614acf305d143a0607a521d1612adff, 35,538 UTF-8 bytes), and the independent global reviewer has read the same complete text. Both reviews preserve the R195 representation, old vector, coordinate orientation, unit root, and ordinary Kummer-group reader. In the two trace equations, eliminating the first equation from A times the second gives (pA−B)(Ax+y)=pA a_p(g)C−p^l ε_h(p)⁻¹a_p(h)C; hence both denominators and the three factors of (8) are retained. The right-residue correction in (9) acts on the old labels, not on the archimedean polynomial. It is discarded only after its exact value and depth have been established. The separate h divisibilities use the zero fixed central factor for every old vector, not an assumed nonzero target period. In (11), (3/(2π))·(2/3)·(36/37)·(68/69)=816/(851π), with the same complete-cell norm and the same undivided derivative scale. The new single-axis bounds are not substituted for the previously registered nine-block native matrix. The infinitude assertion and the further full-Sha goal remain open.


## Full ordinary unit refinement for the same denominator

For this same denominator one also has the full unit assertion on the split weight ray. In R179's fixed Néron frame put \(\varphi_t((z))=\varepsilon(z)^2z^{t+2}\bar z^{-t}\), where \(\varepsilon=\varepsilon_1\theta\) is extended by zero at the four old primes. Since \(4\mid t\) and \(\varepsilon^2=\varepsilon^{-2}\) is conjugation invariant, the comparison of the undivided derivative with the imprimitive critical value in R179 applies with \((k,l)=(t+2,t)\). Its two nonarchimedean Euler factors are \(1-\varepsilon(\pi)^2\pi^{t+2}/(p\bar\pi^t)\) and \(1-\varepsilon(\bar\pi)^{-2}\pi^t/\bar\pi^{t+2}\). For \(t>0\) they reduce to one. At zero the first is a unit and failure of the second would imply \(\bar\pi\equiv u\bmod\pi\) for a Gaussian unit \(u\), since \(\varepsilon(\bar\pi)^2=\pm1\). This forces \(p\mid N(\bar\pi-u)=p+1-2\operatorname{Re}(\bar\pi\bar u)\). The difference from \(p\) is an odd nonzero integer of absolute value less than \(p\) for large \(p\). On \(p-1\mid t\) the character ratio \((z/\bar z)^t\) on the prime-to-\(Sp\) ideal group is one modulo \(p^{1+v_pt}\); thus the integral Katz measure specializes to the same unit as at zero, after excluding the fixed primes of the nonzero base value and the fixed frame constants. Its ordinary period is a unit. R179's comparison, now in order \(t\), gives \(v_{\mathfrak P}(Y_t)=0\) at every place over either split Gaussian prime. The two integral minor bounds there are consequently \(2h\) and \(3h\).

The root reread all of R179, including its fixed auxiliary CM period comparison and the two separate Euler factors, before applying this change of character and derivative order. The nonzero base value is the same fixed depleted norm for the present representation, as proved in (11); the character is real and conjugation invariant after squaring. This argument uses the ordinary period only as a unit, and makes no assertion that its changing powers converge or are congruent.

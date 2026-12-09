# One weight-one tangent, two classical quadratic twists, and an independent proper cup for every inert study prime

Write \(K=\mathbf Q(i)\), \(\psi_b=\chi_b\circ N_{K/\mathbf Q}\) for the real quadratic norm characters in this note, \(\theta=\delta_{-3}^{-1}\), and \(\kappa=\theta^2\). Take the unreflected \(e_d=\psi_d\theta\), \(d=137,73\), and the R195/R199 (4) vector \(v\) of \(\Pi'=\operatorname{JL}(y^2=x^3+3x)\) on \(B=(-1,-3)\). As in R210 the respective original curves are \(E_{137},E_{219}\). Put \(g_p=(1+ip)/(1-ip)\), \(\epsilon_{\rm loc}=-1\), \(c_p=-48\epsilon_{\rm loc}\log_p(g_p)/p\) and \(D_{d,p}=(\Theta^-_{e_d})'(0)\). All units, logarithms, toric coordinates and signed measures use the conventions of R210 and R225.

For **every sufficiently large inert study prime** \(p\), two maps on a single two-dimensional weight-one space recover
\[
          \frac{c_p}{2}D_{137,p},\qquad
          \frac{c_p}{2}D_{73,p} .                                   \tag{1}
\]
The image is measured in the proper \(E'\)-cohomology of one fixed tame modular curve as in R225. Only three fixed pairs of weight-one newforms are needed over all these primes. For each \(p\), the differentiated form is common to both tests; the undifferentiated partners are the quadratic twists, by \(\chi_{137}\) and \(\chi_{73}\), of a common classical form. Fixed finite old operators on both factors are included. We also give an independent, provably nonzero proper cup using the **same** tangent and the untwisted classical partner. On the common two-dimensional Hecke module the calibration and its image under one good Hecke operator give two independent linear forms with explicit determinant. The two target forms occupy one specified line in its dual and their scalar multiples on that line are given, including all factors, below.

**1. Rank-zero donors and simultaneous real splitting.** Use
\[
                 t_1=89,\qquad t_2=569,\qquad t_3=50641=89\cdot569 .
\]
For \(d=1,73,137\), choose the left donor in R225's Poincaré construction to be \(e'_{d,t}=\psi_{dt}\theta\). All these donors have a nonzero toric functional on the fixed \(\Pi'\). Here are the integer certificates, with \(N_h(b)=\#\{(x,y,z)\in\mathbf Z^3:x^2+2y^2+hz^2=b\}\). The two triples in each row are \((N_8,N_{32},2N_{32}-N_8)\), first for \(dt\) and then for \(3dt\).

| \(t\) | \(d\) | \(dt\) | \(3dt\) |
|---:|---:|---:|---:|
|89|1|\((48,20,-8)\)|\((24,16,8)\)|
|89|73|\((256,144,32)\)|\((672,368,64)\)|
|89|137|\((224,88,-48)\)|\((432,240,48)\)|
|569|1|\((128,56,-16)\)|\((120,72,24)\)|
|569|73|\((608,280,-48)\)|\((816,432,48)\)|
|569|137|\((448,208,-32)\)|\((1392,688,-16)\)|
|50641|1|\((544,264,-16)\)|\((720,336,-48)\)|
|50641|73|\((2304,1056,-192)\)|\((13536,6720,-96)\)|
|50641|137|\((12224,5968,-288)\)|\((16128,8000,-128)\)|

For an independently reproducible short integer computation write \(R(m)=\#\{x^2+2y^2=m\}\). The norm-Euclidean ring \(\mathbf Z[\sqrt{-2}]\) gives \(R(0)=1\) and \(R(m)=2\sum_{k\mid m}(\frac{-8}{k})\) for \(m>0\). Indeed the two units give 2, the prime above 2 gives one choice, split prime powers give \(v_\ell(m)+1\) choices, and an odd inert exponent gives zero. Thus \(N_8(b)=\sum_{0\le z\le\sqrt{b/8}}(2-{\bf1}_{z=0})R(b-8z^2)\); restricting the identical sum to even \(z\) gives \(N_{32}(b)\). This is an exact integer formula for every entry including the endpoints. All \(dt,3dt\) are odd squarefree. Put \(\beta=\int_1^\infty (x^3-x)^{-1/2}\,dx\). In Tunnell's normalization the odd squarefree central value is exactly \(\beta(2N_{32}(b)-N_8(b))^2/(16\sqrt b)\). Indeed Lemma 1 and the product \(f=g\,\theta_2\) on pp. 326--327 give \(a(b)=\frac12\sum_{x^2+2y^2+8z^2=b}(-1)^z\) for odd \(b\), since then \(x\) is odd. The sum over even \(z\) is \(N_{32}(b)\). Theorem 3 on p. 329 gives \(L(E_b,1)=\beta a(b)^2/(4\sqrt b)\), unconditionally. Thus \(L(E_{dt},1)L(E_{3dt},1)\ne0\) in every row, with \(E_b:y^2=x^3-b^2x\). This is precisely the R195 (3a) global product at the untwisted vertical character for \(e'_{d,t}\).

At 2 all \(dt\) are \(1\bmod8\), hence squares in \(\mathbf Q_2^\times\); at 3 they are units and the unramified rational quadratic character is trivial after pullback to the unramified quadratic \(K_3\). At these two places the R195 \(\theta\) tests on the discriminant-3 algebra are unchanged. Every new odd ramified place \(73,89,137,569\) is split in \(K\), with \(\Pi'\) unramified there. Its open spherical Kirillov test translated by a primitive additive frequency restricts on one unit annulus to the primitive multiplicative Gauss sum; hence it gives a nonzero period for a conductor-one quadratic unit character. Unramified places have the ordinary spherical local test. Waldspurger, the preceding central values, and these local tests give a nonzero global functional on \(\Pi'\) for each donor; no assertion that the old \(v\) itself already tests every new donor is needed. Use the same \(v\) as original **target** throughout. For \(d=1\) take \(e_1=\theta\), so \(w^0_\theta(1)=\sum_{b\in H_0}\theta(b)v(b)\ne0\) by the original R195 calibration and \(R(j_S)v=v\). It is a real Gaussian integer. One may retain \(H_0\) at its original level and integrate with probability on all newly added unit factors. Thus enlargement does not multiply the original \(w^0_e\).

For each large \(p\) inert in \(K\), select the first \(t\) in this list with \((t/p)=+1\). Such a choice exists since the third symbol is the product of the first two. Finitely many excluded divisors of tame levels or fixed denominators are dropped once. No additional splitting in \(\mathbf Q(\sqrt3)\), \(\mathbf Q(\sqrt{137})\) or \(\mathbf Q(\sqrt{73})\) is required.

**2. The two orientations of the same old seed.** In R225 §2 replace its donor \(\theta\) by \(e'_{d,t}\). The finite periodized seed can be made simultaneous for the two orientations. First solve, at the initial old level, the finite algebraic spanning problem on \(\Pi'\) to obtain \(\phi\) of left type \((e'_{d,t})^{-1}\), right type \(e_d^{-1}\), with \({\rm pr}_{\Pi'}P\phi=6w^0_{e_d}\). The full \(G_S\) unfolding uses the nonzero donor just proved; here \(S\) can include the new primes, and the right type, right vector and all original counts are extended there by spherical invariance. Next shrink to a bilateral principal compact level fixing the finitely many chosen \(\phi\)'s and their inverses \(\phi^\vee(g)=\phi(g^{-1})\). Orthogonal projection to the automorphic isotypic component is compatible with passing to this smaller level on the initial functions. Choose one good Hecke polynomial effecting the projection at the enlarged level. In the projective quaternion group every spherical double coset has inverse equal to itself (\({\rm diag}(\ell^j,1)^{-1}\) differs by the center and the Weyl element); the rational polynomial equals its adjoint and involutes with the seed without change. Convolve before periodizing as in R225. Let the complete resulting functions be \(\Phi_{d,t}\), and denote the union of the resulting fixed exceptional levels by \(S'\).

For \(d=137,73\) one obtains the whole-function identities
\[
             P\Phi_{d,t}=6w^0_{e_d},\qquad P(\Phi_{d,t}^\vee)=0 .       \tag{2}
\]
Indeed, when pairing the reverse seed with \(\Pi'\), its left \(H\)-type tests \(L_{e_d}\) or its conjugate **at the unshifted old torus** on every right translate of a vector. Both vanish identically by the original global central value \(L(E_{137},1)=0\) or \(L(E_{219},1)=0\), R195 (3a), and Waldspurger for arbitrary old vectors. Using the full compact unit torus computes that global functional on the outside-spherical space by \(h(K)=1\). The good projector annihilates the other systems at the common bilateral level. This proves the second equality without mistaking a translate on the left for a right oldform. For the reference \(d=1\) use the first equality only.

On each R225 determinant-parity cell fix \(N\delta=A n\), \(\delta=X+Yj\), with \(n\) prime to \(S'\), including the fixed rational scaling of the norm. Use \(X,Y\) both units at \(p\). For the two targets use the old coefficient \(i^{-1}\operatorname{Im}\Phi_{d,t}(\delta_{S'}^{-1})\). Define \(H^X,H^Y\) by putting just \(\log_p(X/\bar X)\), respectively just \(\log_p(Y/\bar Y)\), in that complete shell. Their sum is the full R225 logarithmic form for the new calibrated seed; its coefficient estimate is exactly (6) there. Under the global quaternionic conjugation \(\delta\mapsto\bar\delta=\bar X-Yj\), the old projective labels invert, the positive representative norm stays \(An\), and the two logs transform respectively by \(-1,+1\). Therefore \(H^Y-H^X\) equals the *sum*-log form for \(\Phi^\vee_{d,t}\) as a complete characteristic-zero \(q\)-expansion. Each outside cell is included; the two signed lifts and all integral or imprimitive away ideals remain present. Applying the image-line congruence to this reverse sum and (2) at each vertex gives \(\|U^{2k}(H^Y-H^X)\|_q\le p^{-2k}\) (for all sufficiently large \(p\)). No reverse-side first moment or chosen orientation has been assumed to vanish a priori. Combining with R225 (6) gives
\[
   \left\|(-p)^{-k}U^{2k}H^Y
               -\frac{c_p}2 D_{d,p}f_{E'}^{[S']}\right\|_q\le p^{-k}.
                                                                       \tag{3}
\]
This argument requires only the coefficient identities for \(H^X\); its overconvergence is unnecessary.

**3. The common tangent and the two classical partners.** For each \(\ell\mid t\) choose once one prime \(\mathfrak l\) in \(K\) over \(\ell\). For ideals prime to these factors define \(\xi_t((z))=\prod_{\ell\mid t}(\frac{z\bmod\mathfrak l}{\ell})\). The quadratic ideal character \(\xi_t\) is well defined since \(\ell\equiv1\bmod8\) makes \(i\) a square at every such \(\ell\). It satisfies \(\xi_t^2=1,\ \xi_t/\xi_t^c=\psi_t\); the latter identity follows from multiplying the two conjugate residue symbols, equivalently from the Legendre symbol of \(N z\). It holds for the entire primitive character by class number one. The weight-one cusp form \(G_t=\Theta(\xi_t)\) is a fixed, normalized newform. Define \(H_t=\Theta(\theta\,\xi_t^{-1})\), another fixed normalized weight-one cusp form. Their two projective quadratic ratios on \(G_K\) are respectively \(\psi_t,\kappa\psi_t\), both nontrivial.

In each actual stratum of the old Fourier expansion write the surviving ideal characters of the \(X,Y\) slots as \(\eta_X,\eta_Y\). The two torus equations are now \(\eta_X\eta_Y=e_d\), \(\eta_X\eta_Y^c=e'_{d,t}\), so
\[
 \eta_Y/\eta_Y^c=\psi_t,\qquad \eta_X/\eta_X^c=\kappa\psi_t,\qquad
 \eta_Y=\xi_t(\chi\circ N),\qquad
 \eta_X=\theta\,\xi_t^{-1}\bigl((\chi_d\chi^{-1})\circ N\bigr) .        \tag{4}
\]
Here \(\chi\) is a fixed Dirichlet character for that stratum. Indeed \(\eta_Y/\xi_t\) is invariant under complex conjugation as a Galois character on \(G_K\); extend it to \(G_{\mathbf Q}=G_K\rtimes\langle c\rangle\) by prescribing the value \(+1\) on a fixed complex conjugation. The resulting finite abelian character of \(G_{\mathbf Q}\) corresponds to a Dirichlet character; the other extension differs by \(\chi_{-4}\) and has the same restriction. This proves the full global statement, including primitive conductor conventions. On the conjugate coefficient row, \(e_d,e'_{d,t}\) are inverted; \(\bar\xi_t=\xi_t\) and \(\bar\theta=\theta\kappa\), where \(\kappa=\chi_{-3}\circ N\). Thus that row uses the same \(G_t,H_t\) with the extra fixed rational quadratic twist \(\chi_{-3}\) on the \(X\)-slot. These are identities of primitive automorphic inductions. When a Dirichlet coefficientwise twist artificially deletes a rational bad Euler annulus, use the original ideal-character prescription in R225 §3, or equivalently primitive local Artin factors with the indicated unramified tails restored.

Let \(G_t^{[p]}\) be the \(p\)-depletion of \(G_t\). Denote by \(G^\log_{t,p}\) its normalized angular tangent, with ideal coefficient at \((z)\) prime to \(p\) equal to \(\xi_t((z))\log_p(z/\bar z)\), preserving the primitive excluded ideals. Its first Fourier coefficient is zero. Since \((t/p)=1\), \(p\) splits in the real multiplication field \(\mathbf Q(\sqrt t)\) of this master form, and is inert in \(K\) and in the other imaginary quadratic subfield \(K_*\). R225 §4 therefore proves that this exact series is the mean of the two genuine \(p\)-depleted ordinary tangents. In particular their two regular roots are opposite, their local inertia directions cancel via the explicit \(a_2/(q_*b_2),a_1/(q_*b_1)\) in R225 (12), their mean is exactly the Galois derivative of (10) there, and complete tame Euler factors are read by Bellaïche–Dimitrov, Proposition 7.1. This statement is needed only for \(G_t\). The other slot is the classical form \(H_t\) with the twists in (4); if \((3t/p)=-1\), none of its infinitesimal ordinary deformations is used. A primitive Dirichlet twist of the dual-number form in the \(Y\)-slot has angular coefficient \(\eta_Y((z))\log_p(z/\bar z)\); the derivative of each required deletion and each fixed Gaussian generator in the lattice remains as in R225 §3. The separate \(p\)-depletions, fixed degeneracies, finite old sums, and multiplication then give \(H^Y\) as a genuine weight-two overconvergent form. Coleman's proper-cohomology argument applied to (3) proves (1) with the same fixed good Hecke projector. One takes the common tame cover of the finitely many constructions. In particular \(D_{d,p}=0\) precisely when that projected single-slot form has an overconvergent weight-zero primitive.

**4. A rank-zero measurement on the very same angular Hecke module.** Fix \(t\). Choose a rational prime \(\ell_t\) away from all of the preceding fixed levels, split in \(K\) and inert in \(\mathbf Q(\sqrt t)\). Such primes exist by Dirichlet's theorem in arithmetic progressions or the quadratic Chebotarev theorem. Choose once \((\varpi_t)=\mathfrak l_t\mid\ell_t\) in \(K\); the choice of unit does not change its logarithm. Let
\[
 W_{t,p}=\langle G_t^{[p]},G^\log_{t,p}\rangle,\qquad
 b_{t,p}=2\xi_t(\mathfrak l_t)\log_p(\varpi_t/\bar\varpi_t).
\]
The factor \(b_{t,p}\) is nonzero for **every** inert \(p\) under consideration. The ratio is a \(p\)-unit and cannot be a root of unity by its two different valuations at \(\ell_t\); the kernel of the logarithm on units of the finite extension \(K_p\) is torsion. The two summands at \(\ell_t\) in the weight-one eigenvalue are opposite since \(\psi_t(\mathfrak l_t)=-1\); differentiating their actual ideal factors gives
\[
 T_{\ell_t}G_t^{[p]}=0,\qquad
 T_{\ell_t}G^\log_{t,p}=b_{t,p} G_t^{[p]}.                       \tag{5}
\]
The usual eigenrelation for every Fourier coefficient follows by the local Euler recurrence or the primitive dual-number eigenform prior to \(p\)-depletion. This proves \(\dim W_{t,p}=2\). For a twist by \(\chi\) in (4), the differentiated coefficient is \(\chi(\ell_t)b_{t,p}\); \(\ell_t\) is good for every twist. The induced choice of \(\mathfrak l_t\) is harmless: switching it negates both the Legendre value and the logarithm.

We describe precisely the linear maps on \(W_{t,p}\) to which the two rows and the reference refer. On an old Fourier term of §3 send \(G_t^{[p]}\) to the primitive, \(p\)-depleted \(\Theta(\xi_t(\chi\circ N))\) and \(G^\log_{t,p}\) to its angular derivative. This is the primitive Galois-twist comparison of its fixed determinant tangents: the representation is tensored with the finite character, with the same first-order cocycle, and each required tame Euler is evaluated on its own inertia-invariant subspace. This specifies the maps even if the imprimitive Dirichlet coefficientwise twist deletes indices of the new primitive form. Apply all the original fixed stratum operators and multiply by the undeformed \(X\)-term. In doing this, on the angular basis vector also include the derivative of each old lower-bound multiplier and every old deleted Euler of the \(Y\)-slot. Equivalently, the constant-to-constant and derivative-to-derivative maps are the two coefficients of the same dual-number factor; the fixed nilpotent sending \(G^\log_{t,p}\) to \(G_t^{[p]}\) and \(G_t^{[p]}\) to zero can be written as \(T_{\ell_t}/b_{t,p}\) on this two-dimensional space. These maps are over the \(p\)-adic field; no integral inverse to \(b_{t,p}\) is claimed. There are only finitely many algebraic old data. With the weights of §2 this gives \(\mathcal V_{d,t,p}(G^\log_{t,p})=H^Y\) and \(\mathcal V_{d,t,p}(G_t^{[p]})\) the same shell with both logarithms omitted. In a coefficient-conjugate old term use the actual inverted character and then the same logarithm; logarithmic conjugation is not applied to the slot.

For a common normalization on arbitrary inputs, take the slope-\(1/2\) projector of \(U\) on these overconvergent weight-two forms, pass to proper cohomology (the boundary residue quotient has slope zero), and apply the one fixed good Hecke projector \(e_{E'}\) of R225. Choose a rational class \(b\) on this fixed curve with \(\langle[f^{[S']}_{E'}dq/q],b\rangle\ne0\), and divide its cup product by that number. Write \(\mathscr L_{d,t,p}\) for the composite linear form on \(W_{t,p}\). For the reference \(d=1\) use the real weight \(\operatorname{Re}\Phi_{1,t}\), with no \(i^{-1}\), on exactly the same slots and normalizations. This is a test with the original rank-zero torus \(\theta\), using donor \(\psi_t\theta\) from the table. Since \(R(j_S)v=v\), its full old central sum at the identity is real and nonzero. The normalization (7) of R225 is kept verbatim for each of these finite seeds.

For \(d=137,73\) the ordinary unweighted shell at \(mp^r,\ r\ge1\) vanishes: the exact sums over each signed projective fiber give \(2 P\Phi_{d,t}\), the sum of all two-sided old labels is the central target mass times the spherical eigenvalue, and that mass is zero. The \(Y\)-angular term is (3). For the reference, on an unweighted shell of norm divisible by \(p\), being a unit in both \(X,Y\) is the same as being \(p\)-primitive. The Hecke eigenvalue of its sphere is \(a_{p^r}-a_{p^{r-2}}\), where negative indices give zero and the case \(r=1\) has its \(p+1\) neighbors. Indeed removing the central \(p\) times every lower ideal is a bijection on the nonprimitive ideals and right translation by that central element is trivial. Hence at \(r=2h\ge2\) the compact norm sum equals
\[
          12\,w^0_\theta(1)\,a_m(E')\,(-p)^h(1+1/p);
\]
at odd \(r\) it is zero. The 12 is \(2\cdot6\) from (2), **without** dividing the trace by the number of vertices. Therefore \((-p)^{-k}U^{2k}\mathcal V_{1,t,p}(G_t^{[p]})\) equals \(C_{0,p} f_{E'}^{[S']}\) exactly for \(k\ge1\), where \(C_{0,p}=12(1+1/p)w^0_\theta(1)\ne0\). This proves the following full matrix of proper measurements, with columns ordered as the two stated vectors of \(W_{t,p}\):
\[
\begin{array}{c|cc}
 & G_t^{[p]} & G^\log_{t,p}\\ \hline
 \mathscr L_{1,t,p} & C_{0,p} & R_{t,p}\\
 \mathscr L_{1,t,p}\circ T_{\ell_t}&0& b_{t,p} C_{0,p}\\
 \mathscr L_{137,t,p} &0&c_pD_{137,p}/2\\
 \mathscr L_{73,t,p} &0&c_pD_{73,p}/2 .
\end{array}                                                        \tag{6}
\]
Here \(R_{t,p}\) is a well-defined proper measurement and its value is not needed. In particular the first two rows form a basis of the dual with known nonzero determinant \(b_{t,p} C_{0,p}^2\). On the *actual common tangent*, the second row is an independently proved nonzero proper \(E'\) cup. If implemented by acting on each already twisted \(Y\)-slot use \(\chi(\ell_t)^{-1}T_{\ell_t}\) before multiplying by the \(X\)-slot; the good operator commutes with the old deletions and annihilates all undifferentiated classical correction terms. This is the same operation as the second row of (6), not the \(T_{\ell_t}\) of the final weight-two product.

Thus the target forms are individually
\[
  \mathscr L_{d,t,p}
      =\frac{c_pD_{d,p}}{2 b_{t,p}C_{0,p}}\,
                       \mathscr L_{1,t,p}\circ T_{\ell_t} .          \tag{7}
\]
The exact normalization permits nonzero logarithms of arbitrary finite valuation, and does not require a study-\(p\) unit Friedberg–Hoffstein or Stark-period assertion. At least one target signed derivative is nonzero exactly when the three-row matrix with rows \(1,3,4\) in (6) has rank two. Either nonzero target gives finiteness of its original usual \(p\)-primary group by R210. The rank-two calibration in rows \(1,2\) fixes the line and its scale; it gives no theorem that either target row has nonzero coefficient on it. The full fixed old sums vary by the indicated character tests and cannot be replaced with the rank-zero row on the ground that their common input has a nonzero angular Hecke coefficient.

The prior fixed proper-class result R225 supplied both logarithmic factors on a smaller splitting set. Its Bellaïche–Dimitrov and Darmon–Lauder–Rotger tangent comparison and Coleman's Theorem 5.4 supply the geometric statements here. For the actual donor input see Tunnell, *A classical Diophantine problem and modular forms of weight 3/2*, Invent. Math. 72 (1983), 323–334, Theorem 3, DOI 10.1007/BF01389327, and R195 (3a) with its split old tests. The finite table, vanishing of the reversed Poincaré seed, and three fixed choices with a common differentiated factor are used in addition to those inputs.


## Root review: simultaneous splitting, the common input, and the specified two outputs

The root read all 21,408 bytes of the actual source blob
24319bbcec362884bd89664e5cdfaae8dcda0b32, including the finite
integer certificates, both orientations, the primitive character
identities, and the complete matrix (6). The already registered
R225 tangent and cohomology results are used with their hypotheses;
they are not replaced by a general assertion about formal
logarithmic theta series.

The 18 central-value certificates are exact integer formulas on
the displayed squarefree arguments. The contributor checked
Tunnell's Lemma 1 and Theorem 3 in the original paper. The root
checked the stated normalization and its use in the argument;
the scanned PDF obtained by the root did not expose readable
page-image payloads, so this is not a claim of a new independent
visual transcription of those pages. The formula uses
\(a(b)=(2N_{32}(b)-N_8(b))/2\), hence the denominator \(16\)
in the central value, and not a different convention for the
real period. The reproducible integer divisor sums are part of
the proof. Their recorded computation is not mechanically rerun.

The three choices are necessary for the stated quantifier.
For a prime away from the fixed levels, the two quadratic symbols
of 89 and 569 are signs, and the symbol of their product is their
product. At least one of the three is positive. Each selected
branch then has the exact real splitting needed for the common
differentiated form. The classical \(X\)-slot requires no
ordinary infinitesimal deformation at that prime. This is why
the argument extends from R225's smaller simultaneous splitting
set to every sufficiently large inert study prime.

The primitive characters in (4) deserve their full conductor
interpretation. A conjugation-invariant finite character of
\(G_K\) extends across the actual complex conjugation of order
two, so it comes from a rational Dirichlet character. The
coefficientwise Dirichlet twist alone may erase primitive local
terms and is not the operation being used. The proof preserves
those terms, the old Euler deletions and their first derivatives,
and the logarithms of fixed old Gaussian multipliers. On the
conjugate coefficient row only the classical partner receives
the additional \(\chi_{-3}\)-twist; the differentiated master
form remains the same.

The second identity in (2) uses the full original unshifted
toric functional, whose central value is zero on the entire
original automorphic representation. A fixed bilateral old
level permits one good Hecke projector for the seed and its
inverse. Thus reversing the Poincare seed really annihilates
its whole periodization. Quaternionic conjugation then gives
the difference of the two logarithmic slots, including all
complete signed lifts. This is the reason the surviving
single-slot answer is exactly one half of the full R225
moment, rather than an independently postulated half.

There is no continuity assumption for a projection on arbitrary
finite Fourier windows. For each fixed prime and its chosen
\(t\), the two genuine ordinary tangents and the finitely many
old operations give one overconvergent form on a common strict
neighborhood. Apply compact \(U_p\) there. For the difference
between this form and its asserted multiple of \(f\), the
complete shell estimate bounds \(U_p^{2k}\) in the \(q\)-sup
norm by \(O(p^{-2k})\). Split the fixed Banach module into
slopes below 1 and the complementary part. The first part
is finite dimensional; finitely many coefficients detect
its norm. If its maximum slope is \(s<1\), the inverse
iterate costs at most \(p^{2k(s+\delta)}\), whereas the
complementary iterate is bounded by
\(O_\delta(p^{-2k(1-\delta)})\). Choosing
\(2\delta<1-s\) forces the first component to vanish.
The boundary residue quotient has \(U_p\)-slope zero.
Coleman's quotient and the \(E'\)-projector therefore give
the asserted proper class with its two slopes \(1/2\).
This argument is for actual \(U_p\)-iterates in a fixed space,
not for classical approximants at growing levels.

The reference is calibrated on the very same input space.
Removing central nonprimitive quaternions gives
\(a_{p^r}-a_{p^{r-2}}\), so its factor is precisely
\(12(1+1/p)w_\theta^0(1)\). For the chosen split auxiliary
prime, the quotient of its conjugate generators is a
\(p\)-adic unit and is not torsion, since its two Gaussian
prime valuations differ. Its logarithm is consequently
nonzero, with no assertion that it is a unit after a
prescribed normalization. The slot Hecke operation gives
the second reference row of (6); it is not a Hecke
operation on the weight-two product.

Finally, the two nonzero reference rows are a basis of
the dual input space, but both target rows lie in the
one-dimensional annihilator of its classical vector.
The specified coefficients on that line are exactly
\(c_pD_{137,p}/2\) and \(c_pD_{73,p}/2\). Nothing in the
reference determinant proves either coefficient nonzero.
The result provides an actual common input and an
independent scale, and leaves precisely the original
nonvanishing and usual-Sha infinitude to be proved.

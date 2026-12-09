# The positive diagonal as two fixed Gaussian periods and the complete original Katz norm

Let \(T=\mathbf Q(\sqrt3),D=T(i),K=\mathbf Q(i)\). Retain the four open stars, the Hilbert form \(f_T(1)=3\), the simultaneous choice of the root \(I\) of \(-1\bmod q\), and the one-log convention \(X^{J(u)}\) of R57.188. In particular \(H(X,Y)\) includes both 73 stars. Work on its original generic ray \(q\equiv13\bmod24,(73/q)=-1\), \(a=a_q(E_1)\), \(m=p^e\mid q-1\) with the same sufficiently large study primes and \(\lambda\ne\pm1\); these guarantee \(a\pm2\) are study units. Write \(E_j:y^2=x^3-j^2x\), \(\Omega_j=\Omega_1/\sqrt j\) for the positive lattice generator. Write \({}^*\) for inversion in \(C_m\) fixing the scalar coefficients, and \(N_X=\sum_{s=0}^{m-1}X^s\). Let \(K_{j,q}\) be the actual, integral, two-puncture Eisenstein–Kronecker element of R57.55/105, in their simultaneous Artin orientation. Reversing it has no effect on any \(K_{j,q}K_{j,q}^*\) below.

There are two integral, inversion-invariant polynomials \(S(X),T_3(X)\), on the very same Gaussian torus in the fixed rational definite representation \(\pi(E_1)^B\). Their zero-neighbor readings before the \(q\) and 73 tests are respectively \(1,4\), and their readings with the actual 73 test alone are \(16,0\). One has, for both study splitting types,
\[
\begin{split}
 T_3^2 &=16q\,K_{219,q}K_{219,q}^*,\\
 S^2 &=16q\,K_{73,q}K_{73,q}^*
       +\frac{256(q-1)((a+1)^2-q)}{qm}\,N_X,\\
 (4H(X,X))^2 &=(3S(X)T_3(X))^2 .
\end{split}                                                        \tag{1}
\]
In particular the \(q\)-moving reference has a genuine correction on the norm line. At **every** nontrivial specialization \(\xi\) of this \(p\)-group the valuation of \(T_3(\xi)\) is exactly that of \(K_{219,q}(\xi)\), not just the valuation of its square up to an unspecified unit. This includes the two infinite valuations. In fact the study coefficients of the Eisenstein–Kronecker element are in a finite unramified extension and \(\xi\mapsto\xi^{-1}\) is a valuation-preserving ramified-field automorphism over these coefficients. Formula (1) then proves the equality at once. R57.55 and R57.105 give
\[
 v_{\xi-1}(T_3(\xi))=2
       \quad\Longleftrightarrow\quad J_q(\mathcal B_q)\ne0\bmod p              \tag{2}
\]
for a faithful \(\xi\), and after projection for any nontrivial order in the packet. Here \(J\) is always the logarithm to the matching quotient. At a good ordinary study prime a nonzero first digit gives trivial full usual primary group by R57.55. Its inert first-digit assertion has the same implication.

For **all** the original good generic study primes, including inert study primes, (1) admits the signed refinement
\[
 \boxed{4H(X,X)=3S(X)T_3(X),\qquad
       3H(X,X^{-1})=P_{73}^{F}(X)P_{73}^{F}(X^{-1}).}                      \tag{3}
\]
Here \(P_{73}^{F}\) is the actual rational \(F=\mathbf Q(\sqrt{-3})\) period of R57.188/194. The proof uses one fixed ordinary *auxiliary vertical prime* 13. The study prime may be unrelated to its splitting type. We obtain the exact coefficients
\[
 [x y]H=2(a+2)[x^2]\Theta_{73}^{[1]},\quad
 [x^2]\Theta_{73}^{[1]}=3[x^2]T_3,\quad
 3[x^4]H(X,X^{-1})=([x^2]P_{73}^{F})^2
             \pmod{p^e}                                                       \tag{4}
\]
with \(X=1+x,Y=1+y\). The axes and both 73 marks are held fixed. The convention \([1]\) is one logarithm; doubling all orientations multiplies the corresponding quadratic coefficients by four. In particular the loss of half the precision in squaring a vanishing augmentation is avoided on both study types. One explicit fixed-conductor calculation controls the calibration at 13 and the local signs after transport to every other good study prime.

## The two physical Gaussian frames

Use \(B=(-1,-1)_{\mathbf Q}\), Hamilton units \(i_H,j_H,k_H=i_Hj_H\), and embed \(i\in K\) as \(k_H\). At split odd primes of \(K\), use the matrices
\[
 i_H=\operatorname{diag}(I,-I),\quad
 j_H=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad
 k_H=\begin{pmatrix}0&I\\I&0\end{pmatrix}.
\]
The eigenbasis of \(k_H\) consists of \((1,1),(1,-1)\), so the torus slope of an image line \(v=(v_0,v_1)\) is \((v_0+v_1)/(v_0-v_1)\). Count every open neighbor once, omit its two horizontal ends, and use the primitive Legendre character on the 72 slopes at 73 and \(X^{J(u)}\) on the \(q-1\) slopes at \(q\). Spherical vectors are used at these odd places before translation.

On the eight dyadic arguments of Tian–Yuan–Zhang, Theorems 2.4 and 2.6, use respectively
\[
 f_+=\tfrac12(f_{(i_H+j_H)/2}+f_{(i_H-j_H)/2}),\qquad
 f_-=\tfrac12(f_{(i_H+j_H)/2}-f_{(i_H-j_H)/2}).
\]
These are the primitive Gaussian lines for the two local characters on \(1+i\) of signs \(+,-\); the displayed standard embedding is the \(k_H\)-axis. Both are integer-valued. The projective norm character \(\chi_{-4}\circ\operatorname{nrd}\) interchanges the two unmixed functions, giving support on its positive and negative norm fibers for \(f_+,f_-\). At infinity use the constant weight. The first function uses no old translate at 3. For the second, keep the same \(\pi(E_1)\) and use the character \(\chi_{-3}\circ N_{K/\mathbf Q}\) on the torus, so the old prime 3 is active in precisely this period. At 3 the quadratic extension \(K_3/\mathbf Q_3\) is unramified, and the character on the four unit cosets of a neighboring vertex is its unique nontrivial quadratic character. Use the complete weighted sum of the four neighbors. In projective coordinates at 3 we choose
\[
 i_H=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\
 j_H=\begin{pmatrix}1&1\\1&-1\end{pmatrix},\
 k_H=\begin{pmatrix}1&-1\\-1&-1\end{pmatrix}.
\]
The matrix \(1+k_H\) carries \(\infty,1,2,0\) successively around this orbit. The signs in that ordering are \(+,-,+,-\). This fixes the choice of reference coset. The resulting \(q\)-angular polynomials with the marked 73 star are \(S,T_3\); here the \(q\) coefficients are precisely the group-ring monomials specified above. Denote their parallels without the 73 test by \(S_0,T_{3,0}\). Period sums are *unnormalized* compact sums, with projective probability before multiplying back by \(4,72,q-1\) at the appropriate places. There is one ordinary Gaussian class; unit multiplicities are the ones in these actual local sums, as in R57.188.

The reference 3 generators of norm three can be taken as \(u=i_H+c j_H+e k_H\), \(c,e=\pm1\). In the order \(++,+-,-+,--\) their image lines are \(1,0,\infty,2\) in the above chart. The value of \(f_-\) on the returned principal class is \((-1)^{(1+c)/2}\), exactly its 3-sign. Indeed \(u=i_H+cj_H+e k_H\) belongs to \(1+2\mathcal O_B\), as \((1+i_H+j_H+k_H)/2\) is Hurwitz-integral. In the original \(f_\delta(1+2x)=(-1)^{\operatorname{Trd}\delta x}\), take \(x=(u-1)/2\). Then \(f_{(i_H+j_H)/2}(u)=(-1)^{(1+c)/2}\) and the two \(f_\delta\) differ by sign on this norm-three fiber. This last calculation also applies to \(u^\dagger\) (the exponents differ by sign). Thus the returned 3 sum is \(4\); the empty first mark is \(f_+(1)=1\). For a primary row \(v=a+b i_H+c j_H+e k_H\) of norm \(73\) or \(q\) with \(a\equiv1\bmod4\) and \(b,c,e\) even, the factor on either old support is \((-1)^{(b+c)/2}\). The identity for \(1+2\mathcal O_B\) from TYZ, Lemma 2.5, makes these factors multiplicative after reduction to the eight-point quotient. Ordinary class reduction acts on all later image lines by the earlier prime's actual matrix. The script below retains those matrices, not only their signs. Class number one of the Hurwitz order and the real-one normalization give exactly one such primary row for each projective image line at these primes, as in R57.54.

At 73, quadratic weight corresponds to \(\nu_K=\chi_{73}\circ N_{K/\mathbf Q}\); at 3 this norm character is trivial, and at 2 so is \(\chi_{73}\). A \(p\)-primary anticyclotomic character on the Gaussian split ratio is trivial on \(K_3^\times/\mathbf Q_3^\times\) when unramified at 3. At 2 its value on the ramified uniformizer \(1+i\) is one, since the square of that class is a unit modulo rational ideles and \((1+i)/(1-i)=i\) in the compact ratio. More explicitly the ratio is a fourth root of unity, invisible to the odd-order angular logarithm. These statements hold for all the vertical split towers used below. At \(73,q\) the additional rational character \(\chi_{-3}\) is trivial locally because the primes are \(1\bmod3\). Thus no unlisted finite phase is being dropped from the compact readings.

The normalizer \(i_H\) realizes conjugation of \(K\), sends each Gaussian slope to its inverse, and preserves the first dyadic line. It negates \(f_-\) by interchanging the two dyadic chart characters. At 3 it interchanges the two quadratic cosets, since it sends \(\infty\) to \(0\), so this second minus sign cancels the first. No other local factor changes. Hence all four polynomials \(S,T_3,S_0,T_{3,0}\) have integral coefficients and are literally invariant under inversion. After the 73 mark has been inserted, but with both \(q\) stars still omitted, the values are \(16,0\). The sign \(+16\) is determined by the finite, enumerated 73 row; the second zero is also forced by \(L(E_{219},1)=0\). Both finite computations are included in the certificate. At the \(q\)-augmentation the two horizontal Gaussian translations on the marked source have sign \((73/q)=-1\); \((-3/q)=+1\) in the second source. As \(h(K)=1\),
\[
 S(1)=16(a+2),\quad T_3(1)=0,\quad S_0(1)=a-2,\quad T_{3,0}(1)=4(a-2).    \tag{5}
\]
This also proves \(S\) is a unit on the generic study packet.

## The absolute Katz reading in the two original Gaussian coordinates

Apply the complete toric period formula on the fixed rational representation \(\pi(E_1)^B\). In either Gaussian packet compare a primitive nontrivial \(\eta\) and the 73 test against the period of the same representation with neither test. At 2, at 3, and at infinity all nonspherical normalized factors in the selected packet stay fixed for the reasons just checked. Every other unchanged spherical normalized factor is one. The compact \(q\) and 73 masses are genuine local masses, since the angular characters on the unit quotients extend to the global torus character by Gaussian class number one and triviality on the finite units. At a split prime \(l\) with a nontrivial tame unit character, the off-axis translate of a spherical Whittaker function has normalized toric factor \(l/(l-1)^2\). This is exactly the one valuation-\(-1\) Gauss shell in R57.184, including its Kirillov norm and the split local Wald normalizer. If the tame character has smaller nontrivial \(p\)-power order at \(q\), it is still primitive of conductor exponent one. Thus each such added raw open star, after multiplying the period by \(l-1\), contributes \(l\) to its squared absolute value. This includes an arbitrary unramified character on the uniformizer, which only changes the single-shell phase. The spherical reference before translation has normalized factor one. We never compare the two dyadic norms \(f_+,f_-\) against one another in this calculation.

On \(K\) the base change of \(\pi(E_1)\) is \(\psi^u\boxplus\psi^{u,c}\). For the first marked packet the factor on the torus is \(\nu_K\eta\), and for the second it is \((\chi_{-3}\circ N_K)\nu_K\eta\). The two factors in their respective complete Rankin \(L\)-values are
\[
   L_K(\psi_j\eta,1)L_K(\psi_j\eta^{-1},1),
        \qquad j=73,\ 219,
\]
by conjugating the *ideals of \(K\)* in the second term. On \(K\), \(\chi_{-3}\circ N_K=\chi_3\circ N_K\) since \(\chi_{-4}\circ N_K=1\). Unitary to classical weight-two conversion is common and the references are \(L(E_b,1)^2\), \(b=1,3\). Consequently at \(\eta\ne1\)
\[
 P_{j,q}(\eta)^2
  =P_{b,\mathrm{old}}^2\,(73q)\,
       \frac{\Omega_j^2}{\Omega_b^2}
       \frac{K_{j,q}(\eta)K_{j,q}(\eta^{-1})}
            {(L(E_b,1)/\Omega_b)^2},\qquad
       (b,j,P_{b,\mathrm{old}})=(1,73,1),(3,219,4).                     \tag{6}
\]
Here \(P_{73,q}=S,P_{219,q}=T_3\) in (6) only. These are the new Gaussian periods. The older oscillator periods of R57.105, with different quadratic tori, occur below and are named separately. The real finite-chart normalizer proved above justifies using the ordinary square on the left of (6); on the right R57.55 gives the **complete central values divided by a single \(\Omega_j\)** at every nontrivial \(\eta\), with no extra Artin Gauss normalization in this CRT model. R57.105 gives \(L(E_1,1)/\Omega_1=1/4,\ L(E_3,1)/\Omega_3=1\). In either row \(\Omega_j^2/\Omega_b^2=1/73\). The common coefficient is exactly \(16q\).

At the trivial character \(K_{219,q}(1)=0\), whereas
\[
 K_{73,q}(1)=4(1+\pi^{-1})(1+\bar\pi^{-1})=
      4(q+1+a)/q .
\]
Indeed \(\pi\bar\pi=q,\pi+\bar\pi=a\), and the two punctures have sign \((73/q)=-1\). Subtracting the two augmentation squares of the first row and using (5) gives \(256(q-1)((a+1)^2-q)/q\). The only rational group-ring element vanishing on all nontrivial characters and having this augmentation is this number times \(N_X/m\). Its coefficients are study integral since \(m\mid q-1\). This proves the first two identities of (1). It also gives a direct relation to the **other** marked class vectors in R57.105. Write \(R=P^{\rm osc}_{219}/P^{\rm osc}_{73}\); the oscillator denominator and \(K_{73,q}\) are units on the generic ray. There
\(K_{219,q}/K_{73,q}=[3]^{-1}R^2\). Apply also the inversion involution, and recall that multiplication by the norm line kills every element with zero augmentation. We obtain exactly
\[
                    (T_3/S)^2=(R R^*)^2\quad\text{in }\mathcal O[C_m].       \tag{7}
\]
This comparison involves the actual split-oscillator sections attached to the varying Gaussian induction. We only use the equality of squares for them. Their vertical ordinary interpolation is not asserted. For (2), the augmentation of \(K_{219,q}\) is zero, the linear coefficient vanishes modulo \(m\), and R57.105 gives \(-N_1(q)[x^2]K_{219,q}=(J_q(\mathcal B_q)/12)^2\bmod m\). Equivalently use \(K_{219,q}=[3]^{-1}K_{73,q}R^2\) with \(R\in(X-1)\), whose first coefficient is a unit multiple of \(J_q(\mathcal B_q)\). At any nontrivial order the latter leading term is a uniformizer unit times \((\eta-1)\) exactly when that first coefficient survives mod \(p\); otherwise \(v_{\eta-1}(R(\eta))\ge2\). This proves the exact first-digit alternative for Gaussian \(T_3\) as well.

## The positive Hilbert diagonal and its sign

The norm \(N_{D/K}\) at the four split \(q\)-ideals restricts to an exponent \(\eta\) at both chosen positive places and \(\eta^{-1}\) at both negatives. Thus the \(D/T\)-character used on the positive diagonal is the pullback of \(\nu_K\eta\). The two global factors in quadratic base change over \(D/K\), with the unramified twist assembled at all rational primes, are the two \(K\)-period central factors of (6), since \(\chi_{D/K}=\chi_{-3}\circ N_{K/\mathbf Q}\). The same identity without 73 and without \(q\) gives two nonzero reference centers. On the Hilbert side use R57.184's unique dyadic test, norm-one compact convention, and \(f_T(1)=3\). The two Hilbert split \(q\)-shell factors agree with the two Gaussian split factors; so do the two 73-shell factors. At 2 the unramified Hilbert torus character has the same local component as the reference, since its local projective quotient is compact. All other changed rational old factors were paid within the two same-packet ratios above; the old \(\chi_{-3}\) comparison does not require equating a ramified split test with a spherical test. The complete Langlands central factors cancel after dividing by the *unmarked* old values \(3,1,4\). In particular
\[
             |4H(\eta,\eta)|=|3S(\eta)T_3(\eta)|.                            \tag{8}
\]
This includes zero marked periods by using the undivided equations. All three evaluations are real by their actual normalizers, so ordinary squares agree. At augmentation both sides are zero. Character separation proves the last identity of (1). With no 73 marks the same absolute comparison gives \(4E(X,X)=3S_0(X)T_{3,0}(X)\) unsquared, by the augmentation \(E(1,1)=3(a-2)^2,\ S_0(1)=a-2,\ T_{3,0}(1)=4(a-2)\): the reference product is a unit, and the local integral cyclic ring has no idempotents besides \(0,1\). This particular sign needs no vertical variation.


## One fixed vertical tower for both diagonals and every study prime

Take \(\ell=13\); here \(13\equiv1\bmod12\), so it splits in \(K,F,T,D\). It is distinct from any original \(q\) on this packet: if \(q=13\), no prime \(p>3\) divides \(q-1\). Let \(\alpha\) be the ordinary root of \(Z^2-a_{13}(E_1)Z+13\) in a fixed algebraic closure, with its unit 13-adic embedding. Work separately on the Gaussian and the \(F\) anticyclotomic split towers, and in each case pull the character back to \(D\) by the true relative norm. The former is the positive diagonal at the two 13-places of \(T\), the latter the inverse diagonal. For \(n\ge1\) take the full lattice packet generated by \((1,u)\) and \(13^n\mathbf Z_{13}^2\) in an integral split eigenbasis, \(u\in(\mathbf Z/13^n)^\times\). Reversing the coordinate convention just reverses the angular orientation. Normalize the value of a spherical vector there to
\[
 \alpha^{-n}\big(f(L_n(u))-\alpha^{-1} f(L_{n-1}(u))\big).                 \tag{9}
\]
At depth one \(L_0\) is the original vertex. The forward-neighbor relation is
\(\sum_{w\mapsto u}f(L_{n+1}(w))=a_{13} f(L_n(u))-f(L_{n-1}(u))\).
Since \(a_{13}-13/\alpha=\alpha\), these define compatible bounded measures on the pro-13 unit ratio \(\Gamma\simeq1+13\mathbf Z_{13}\) after summing the finite torsion fibers. On the Hilbert side use (9) at both places and push the two compact ratios forward with the appropriate signs. The two rational packets have the identical local \(\pi(E_1)_{13}\); \(\chi_{-3}(13)=1\) also if the second torus character is absorbed into a representation twist. The global finite unit orders at this split tower in \(K,F,D/T\) are prime to 13. The actual sums here retain all the local repetitions of their compact normalized periods, precisely as in R57.194. The toric character at 13 is specified by the split ratio, trivial on global unit ratios; the old 73 character remains the same norm character. No artificial choice of an independent character at one Hilbert place is necessary.

In each of the two diagonals there is a squared equality for the normalized measures. For the positive one this means the square of \(4\mathscr H_q\) equals the square of \(3\mathscr S_q\mathscr T_{3,q}\); for the inverse one use the square of \(3\mathscr H_q^-\) and of \(\mathscr P_q\mathscr P_q^*\), with star inverting the finite *and* the 13 variables. The same formulas hold without open \(q\) stars. In detail, at a primitive vertical character of conductor \(13^n,\ n\ge2\), the predecessor in (9) sums to zero, leaving the common factor \(\alpha^{-2n}\) on each side of the unsquared comparison. On the split torus, a character of exact conductor \(n\) in the spherical-translate toric functional leaves one Whittaker valuation shell. Each Hilbert factor equals its corresponding rational one, also when the compact character is reversed, as the spherical roots and compact absolute Gauss sums are identical. A change in the unramified character only changes that single-shell phase. These normalized contributions are compared with the same compact raw masses \((13-1)13^{n-1}\) for each place. All other moving and fixed factors are (8) for the positive and (188)(6) for the inverse comparison. Their complete central identities hold for products of the independent \(q\)- and 13-characters by the same relative norm and Artin factorization. The finite-level positive Gaussian evaluations and the two Hilbert evaluations are real before (9) by their simultaneous normalizers. The inverse rational pair has conjugate weights before (9); both receive the same algebraic normalization, so conjugating \(\alpha\) is unnecessary. At the unweighted \(q\)-augmentation the horizontal identity below applies directly. At any fixed finite \(q\)-character these squared equalities at all primitive vertical characters of unbounded conductor prove the identities of power series by bounded Weierstrass preparation. If \(p=13\), Fourier injectivity in the finite \(q\)-group reconstructs them over the full 13-adic group ring with that finite factor. If \(p\ne13\), this reasoning applies in any component after embedding its finite character values at 13.

At the vertical trivial character (9) multiplies each unshifted period by
\[
 (1-c/\alpha)(1-c^{-1}/\alpha)
   =\alpha^{-1}\big(a_{13}-c-c^{-1}-12/\alpha\big),                       \tag{10}
\]
where \(c\) is a horizontal translation evaluated on the remaining old and \(q\) character, possibly times the fixed old sign. Both \(K,F\) have class number one. The norm of each chosen horizontal \(D\)-prime over the appropriate underlying rational quadratic field gives its corresponding horizontal prime, or its conjugate on the reversed leg. The polynomials (10) are symmetric, so the Hilbert product matches its two rational factors. The extra \(-3\) character is trivial at 13. At every finite character \(c\) is a root of unity and (10) is nonzero in characteristic zero since the complex absolute value of \(\alpha\) is \(\sqrt{13}\).

Conversely, augmenting **only at \(q\)** leaves the 13-variable intact. Each of the two rational old marked periods is multiplied by
\[
       L_q(Z)=a+[\mathfrak v]+[\bar{\mathfrak v}],                           \tag{11}
\]
with \(\mathfrak v\bar{\mathfrak v}=q\) in the rational quadratic field of that diagonal. Both old 73 horizontal signs are \((73/q)=-1\), and \((-3/q)=1\) in the second Gaussian packet. The two ray symbols in the vertical group are inverse. Augmentation of the two Hilbert stars multiplies the \(q\)-free Hilbert measure by \(L_q^2\). This follows by removing both horizontal neighbors at each prime, via their principal ideals and the same norm-to-\(K\) or norm-to-\(F\) comparison, retaining every old 73 and 3 translate. These identities do not depend on whether \(p\) is ordinary.

### An explicit common vertical level

Fix the character \(\delta\) of order 13 given by \(\log_2(u)\bmod13\) on \((\mathbf Z/169)^\times\), with \(2\) primitive modulo 169. Choose a primitive complex thirteenth root to identify this logarithm with a character. We compute the **unregularized**, \(q\)-free, actual complete open sums at this fixed vertical depth, simultaneously for the two Gaussian old packets and for the \(F\)-source \(P_{73}^{F}\). The values with (9) at a nontrivial power of \(\delta\) are these values times \(\alpha^{-2}\) on each rational packet. Use the primitive norm-169 rows in the Hamilton order: as for a prime norm, the right ideal generators normalized by \(a\equiv1\bmod4\), \(b,c,e\) even select each primitive line in \(\mathbf P^1(\mathbf Z/169)\) once. To see this directly, the right kernel construction at 13 identifies primitive right ideals of norm \(13^2\) with cyclic quotients of order \(13^2\); their images modulo \(13^2\) are the rank-one direct summands. Every such right ideal is principal. A direct enumeration of the 182 primitive rows together with the pairwise distinct projective lines in the script proves bijectivity at the only composite modulus in use. The unique scalar norm-169 row \(13\) is omitted. There are \(13^2+13=182\) primitive lines and \(156\) open unit slopes. A nonzero valuation-one coordinate does not qualify as a unit. After earlier matrices act, read the transformed line using an actual unit minor in \(\mathbf Z/169\), omitting precisely the two horizontal cylinders.

For \(F\) the eigenbasis of \(r=i_H-j_H-k_H\) used in R57.188 is \((1+I,I-\sqrt{-3})\), \((1+I,I+\sqrt{-3})\); use the first roots in increasing order modulo each of 73 and 169. The dyadic 73 and 169 signs are taken in each of the three \(F\)-old chart characters **before** summing them, as in the inverse-diagonal script. For \(K\) use the Gaussian eigenbasis and the complete norm-3 phase times its old minus-vector, as above. In order of the 13 exponents \(0,\dots,12\) the three \(q\)-free bin lists are
\[
\begin{array}{c|rrrrrrrrrrrrr}
 S&-64&0&64&128&128&32&-32&-32&32&128&128&64&0\\
 T_3&-128&64&-64&-192&320&-128&64&64&-128&320&-192&-64&64\\
 P_{73}^{F}&-84&-12&72&-12&-84&84&-156&144&-12&-12&144&-156&84 .
\end{array}
\]
Their absolute integer norms at \(\delta\), by the determinant of multiplication on \(\mathbf Z[X]/\Phi_{13}\), are respectively
\[
        2^{60},\qquad 2^{72}13^2 53^2,\qquad 2^{24}3^{12}13^2 350429^2.     \tag{12}
\]
The script proves these exact factorizations and checks primality of 350429 as well as 53. The relevant norm of the ordinary root is 13, so its powers introduce no other bad study primes.

Work first with study prime \(p=13\). The local ramification degree for \(\mathbf Q_{13}(\delta)\) is 12; by (12) the uniformizer valuations of the three individual primitive evaluations before (9) are \(0,2,2\), and \(\alpha\) is a 13-unit. In particular none is divisible by 13. Thus the **three** separate \(q\)-free 13-adic measures are nonzero modulo 13. This also proves the needed nonzero product with its inverse orientation in the inverse-diagonal case. The reduced vertical ring is a domain. Localize \(A=\mathcal O_{13}[[\Gamma]][C_{13^e}]\) at \(\mathfrak p=(13,X-1)\). By (11), \(L_q\bmod(13,\Gamma-1)=a+2\ne0\) on this generic packet. Both marked rational factors on the selected diagonal therefore become units in \(A_{\mathfrak p}\). The quotient of the two sides of its squared comparison is a single sign in this local ring. Localization is injective: a denominator reduces to a polynomial with regular constant coefficient over \(k[[\Gamma]]\) in \(k[[\Gamma]][X-1]/(X-1)^{13^e}\), and 13-adic separatedness lifts regularity. The signed identity already holds in \(A\), with sign necessarily given by its \(q\)-free measure on augmenting \(X\), since the common \(L_q^2\) in (11) is nonzero. This proves auxiliary-\(q\) independence of the two signs at 13. The positive \(157,13\) table below and the inverse \(157,13\) table of R57.188 both give a positive sign. Each calibration has a nonconstant nonzero 13-bin right-hand product, hence a nonzero primitive evaluation. In particular the signed identities with both \(q\)-stars absent hold on the entire fixed 13-tower for each diagonal.

Finally take **any** other good study prime \(p>3\). Embed the same finite 13th roots into an unramified extension at \(p\). By (12) every \(S_\varnothing(\delta^r)\) is a unit for \(1\le r\le12\). Among the twelve \(T_{3,\varnothing}(\delta^r)\) at most two can fail this, since their product has \(p\)-valuation at most two, all are integral and valuation is unramified. The same bound holds for \(P^F_{73,\varnothing}(\delta^r)\); requiring also the inverse evaluation excludes at most four \(r\)'s. These bounds include the exceptional divisors of (12); no unverified assumption concerning their splitting is needed. For either rational quadratic field put \(c=\delta(\mathfrak v)\). If \(c=1\) then all \(L_q(\delta^r)\) are the unit \(a+2\). Otherwise \(c\) has exact order 13 even after reduction at \(p\), so \(a+c^r+c^{-r}=0\bmod p\) excludes at most two \(r\)'s by the quadratic polynomial in \(c^r\). Pick one \(r\) outside the forbidden list for the diagonal under consideration. There are at least six choices in the inverse case, eight in the positive case. This choice may depend on \(q,p\); the 12-character calibration level is fixed.

Now evaluate vertically at \(\delta^r\) and keep the whole finite \(q\)-group. At this fixed depth the physical coefficients, and their ordinary normalization, are integral at \(p\). By (11) their rational product has unit augmentation. In the local group ring \(\mathcal O_p(\delta,\alpha)[C_m]\) the square identity thus has a *single sign over the complete group*. At \(X=1\) the common \(L_q(\delta^r)^2\) and the **already positive \(q\)-free 13-tower** fix that sign to be positive. In particular at every finite \(q\)-character \(\eta\) the rational product at \(\delta^r\) is nonzero in characteristic zero. Holding that \(\eta\) fixed, ordinarily interpolate again at 13. The coefficient ring of this one remaining power series, now over a single 13-adic embedding of the finite \(q\)-character, is a domain. Its two sides square identically, and the positive identity at the one nonzero point \(\delta^r\) fixes the sign at all vertical values. This argument uses the same finite algebraic sums over \(\overline{\mathbf Q}\) and the same algebraic \(\alpha\) under the two embeddings; its sign lies in \(\mathbf Q\). Putting the vertical variable equal to one and cancelling the common nonzero (10) gives (3) at \(\eta\). Fourier injectivity proves (3) in the entire \(p\)-power group ring for both study splitting types. In this argument only the prime 13 served as an ordinary interpolation variable. It both calibrates the \(q\)-free signs and transports them to arbitrary good study primes. There is no use of ordinary interpolation at an inert study place, or of a period of the varying oscillator representation at 13.

## Complete coefficients and normalization check

At \(q=157,p=13\), with \(5\) as the generator modulo 157, the complete marked Gaussian bins in the order \(0,\ldots,12\) are
\[
\begin{split}
 S &= (128,-24,64,-16,40,16,48,48,16,40,-16,64,-24),\\
 T_3 &= (320,-176,448,-304,16,-240,96,96,-240,16,-304,448,-176).
\end{split}
\]
The product has first bin \(119296\), while \(H(X,X)\) has first bin \(89472\). All 13 bins satisfy (3) exactly, using the actual positive projection of the full independent 126157824-row enumerator in R57.188.

By (188)(2) the two pure quadratic coefficients of \(H(1+x,1+y)\) are each \(A=(a+2)[x^2]\Theta_{73}^{[1]}\) modulo \(m\), with zero constant and linear terms. The inverse rational period has augmentation zero and its ratio to the study-unit reference is inversion invariant; hence it belongs to \((X-1)^2\) over the integral cyclic ring as in R57.188. The inverse-diagonal part of (3) has zero quadratic term, making the mixed coefficient exactly \(2A\). Comparison to degree four gives \(3[x^4]H(X,X^{-1})=([x^2]P_{73}^{F})^2\). These comparisons are well-defined modulo \(m\), since the first four binomial coefficients in \((1+x)^{p^e}-1\) are divisible by \(p^e\) for \(p>3\). On the positive diagonal the quadratic term of \(H\) is now \(4A\). The right of \(4H=3ST_3\) has quadratic coefficient \(3\cdot16(a+2)[x^2]T_3\), by (5) and the even Gaussian \(T_3\) with zero augmentation. Cancelling \(16(a+2)\) proves the middle identity of (4) at the original depth. At the calibration it reads \(7=3\cdot11\bmod13\).

Multiplying the first two formulas of (1), the norm-line term drops because \(K_{219,q}(1)=0\). This gives across the full generic study range the exact identity
\[
 H(X,X)^2=(12q)^2
       (K_{73,q}K_{219,q})(K_{73,q}K_{219,q})^*.                           \tag{13}
\]
It includes the two true Gaussian CRT elements, the same four Hilbert stars and all \(q\)-Euler factors without an unspecified angular unit. The signed comparison in (3) is between periods of fixed rational representations. Equation (7) concerns a different, varying representation and remains a comparison of squares. The supply of unboundedly many studies with a nonzero complete \(219\) coefficient at trivial finite angle remains open.

Sources and verification. Tian–Yuan–Zhang, *Genus periods, genus points and congruent number problem*, Asian J. Math. 21 (2017), Theorem 2.4, Lemma 2.5 and the local construction in Theorem 2.6, printed pp.727–731, supply the eight-point dyadic functions. The complete toric formulas, including the spherical norm and the compact split Gauss shell, are used with the normalizations in R57.184 and R57.188. R57.55 and R57.105 fix the integral CRT values, Euler deletions, periods and old oscillator sums. R57.194 gives the full ordinary split-packet recurrence and its local group-ring argument. The explicit norm-169 step here supplies all the required calibrating unit statements without appealing to a mod-\(p\) central-value nonvanishing theorem. The included certificate enumerates the norm-three neighbor orbit (of four lines), the actual 73, 157 and 169 stars with matrix transport, both Gaussian frames and the \(F\)-frame at 169. The positive Hilbert 157 projection is computed independently in R57.188.


**Independent verification.** Root read the complete proof. The global reviewer independently checked both the proof and the finite certificate, including every new norm-169 bin and the three exact cyclotomic resultants using an independent Bareiss computation. Root did not repeat that already completed enumeration. The new certificate is used to connect signs through the fixed 13-adic tower; it is not a numerical substitute for the original infinite-prime question. The audit retained the true minus dyadic line and the additional minus sign at three, the absolute factor 16q, the S norm-line correction, all twelve primitive 13th roots and the precise bounds on excluded roots, as well as the same algebraic normalization in the finite p-group and the vertical 13-series. The full-depth Hessian identities apply to both original study splitting types under the stated generic conditions; the desired nonzero original coefficient at unbounded study primes remains open.

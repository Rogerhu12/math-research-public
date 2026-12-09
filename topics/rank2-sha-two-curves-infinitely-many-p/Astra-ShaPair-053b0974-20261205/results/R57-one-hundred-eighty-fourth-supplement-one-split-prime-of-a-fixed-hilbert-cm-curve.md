# A single split prime of the fixed Hilbert CM curve and the quadratic moment for the original coefficient

Put $T=\mathbf Q(\sqrt3)$, $D=T(i)=\mathbf Q(\zeta_{12})$, $F=\mathbf Q(\sqrt{-3})$, $K=\mathbf Q(i)$ and $\Pi_T=\mathrm{BC}_{T/\mathbf Q}\pi(E_1)$ in unitary normalization. The algebraic Hecke eigenvalues of its unramified weight-two normalization at degree-one primes are $a_\ell(E_1)$. Use the generic original auxiliary ray of R57.181, with $q\equiv13\pmod{24}$, $(73/q)=-1$, $p>3$ sufficiently large, $p^e\parallel q-1$, and the ordinary residue $\lambda$ of order not dividing $2,3,4$. The prime $q$ splits completely in $D$. Fix a compatible orientation at the primes over $q$ in $F,K$ as in the horizontal torus construction; let $\mathfrak q$ be the active prime of $T$ specified below. Let $\mathfrak l_+,\mathfrak l_-$ be the two primes above 73. Use a common angular quotient $C_m$ of $\mathbf F_q^\times$, $m=p^e$. Take a generator $X$ of $C_m$ and its logarithm $J=J_q$; write $t=X-1$ and $U=J(\mathcal B_q)/3$. The family of automorphic functions used below has a single member: it is a fixed definite transfer of $\Pi_T$, with fixed dyadic test and spherical components at all odd primes. All tame changes take place in an anticyclotomic character and in its marked torus cosets.

Take $j^2=-1$, $j x=\bar x j$ for $x\in D$ and put $B=D+D j$, $\mathcal O=\mathcal O_D+\mathcal O_D j$. At a split place of $D/T$ use the matrix
$$
 z+w j\longmapsto\begin{pmatrix}z^+&w^+\\-w^-&z^-\end{pmatrix}.
$$
A neighbor of the standard vertex has a projective image line; its slope $u$ is the first coordinate divided by the second in this matrix. At $\mathfrak q$ sum the off-apartment neighbors $g_\mathfrak q(u)$, $u\in\mathbf F_q^\times$. At the two $\mathfrak l$ take the ordinary vertices for the reference and, for the testing sum, take all $72^2$ pairs of off-apartment neighbors with quadratic signs on both slopes. If $f$ is the fixed form normalized below, define integral group-ring elements
$$
 \begin{split}
 \Theta_0(X)&=\sum_{u\ne0} f(g_\mathfrak q(u))X^{2J(u)},\\
 \Theta_{73}(X)&=\sum_{u\ne0}\sum_{r,s\in\mathbf F_{73}^\times}
   \left(\frac{rs}{73}\right)
   f(g_{\mathfrak l_+}(r)g_{\mathfrak l_-}(s)g_\mathfrak q(u))X^{2J(u)} .
 \end{split}                                                                   \tag{1}
$$
Only the indicated finite components move. The choice of inverse orientation changes the sign of every exponent. Equivalently use $X^{J(u)}$ in both elements and replace the original character by its square. Since $p$ is odd, this scales the quadratic term by the unit four. We use the latter convention for the finite table. The signed sum has zero augmentation and is invariant under $X\mapsto X^{-1}$. At a faithful specialization with $v(X-1)=1$ one has
$$
 U\ne0\bmod p\quad\Longleftrightarrow\quad v(\Theta_{73})=2
 \quad\Longleftrightarrow\quad [t^2]\Theta_{73}\ne0\bmod p.                     \tag{2}
$$
If $U=0$ the valuation is at least four, including possible zero. The reference $\Theta_0$ is a unit. We give a finite table for all values of $f$ that occur on the right of (1), so that (1) involves no auxiliary-prime eigenvector or uncomputed cuspidal basis.

R57.110 used the same real base but a different CM field $\mathbf Q(\sqrt{-219},\sqrt{-73})$, ramified at the two primes over 73, with ordinary class number eight. Its two coherent binary Hilbert Eisenstein genera give a first angular coefficient on a trace-$q$ shell. Here $D/T$ is unramified at every finite place, has class number one and is the inducing field of the fixed cuspidal weight-two representation itself. The character in (1) is a genuine anticyclotomic ring-class character at only one prime over $q$.

## From two conjugate angular parameters to one split ring-class character

Let $\psi^u$ be the unitary Hecke character of $E_1/K$, $\eta_\xi$ the oriented Gaussian character at $q$, and $\theta_\xi$ the horizontal character of $F$ in R57.181. Define
$$
 \Omega_\xi=(\eta_\xi\circ N_{D/K})(\theta_\xi\circ N_{D/F}),\qquad
 \nu=\chi_{73}\circ N_{D/\mathbf Q}.
$$
These are trivial on $\mathbf A_T^\times$: both norms to $K,F$ of a $T$-idele are extended rational norms. Complex conjugation in $D/T$ inverts $\Omega_\xi$, and $\nu=\nu^{-1}$. Index the four split $q$-primes of $D$ by the two inducing signs in $K,F$. The exponents of $\Omega_\xi$ are their signed sum; thus they are $2,-2,0,0$ in the paired order. The first two form the pair over ONE prime $\mathfrak q$ of the real field. Hence $\Omega_\xi$ is ramified at neither of the two primes over the other real prime, while its fibre on the active split residue ratio is $\xi^{\pm2}$. The unramified Frobenius values at the inactive prime need not be one. They are retained in all complete $L$-functions. The relative discriminant of $D/T$ is one because $|\mathrm{disc}(D)|=144=\mathrm{disc}(T)^2$. Its class number is one by the Minkowski bound $(4/\pi)^2(4!/4^4)\,12<2$. Its relative units modulo $\mathcal O_T^\times$ inject via $u/\bar u$ into $\mu_{12}$; in particular they do not consume any of the $p$-part of the active residue ratio. This directly pays the unit condition at $2+\sqrt3$. The two old quadratic factors at 73 are trivial on these global units as well (the local ratios have order dividing twelve, which divides $72/2$). In fact $\nu$ is the specified global norm character.

Set $\rho=(\psi^u\circ N_{D/K})$. In the horizontal Artin identities of R57.181 the two rational periods for a fixed input $\xi$ correspond to $L_D(1/2,\rho\Omega_\xi)$ and $L_D(1/2,\rho\Omega_\xi\nu)$. Repeat on the same oriented Gaussian branch with the input $\xi^{-1}$, which reverses both tame characters. Since the base change of $\Pi_T$ to $D$ is $\rho\boxplus\rho^c$, complex conjugation of the **places of $D$** gives the exact complete identities
$$
 \begin{split}
 L(1/2,\Pi_T/D,\Omega_\xi)&=
    L_D(1/2,\rho\Omega_\xi)L_D(1/2,\rho\Omega_\xi^{-1}),\\
 L(1/2,\Pi_T/D,\Omega_\xi\nu)&=
    L_D(1/2,\rho\Omega_\xi\nu)L_D(1/2,\rho\Omega_\xi^{-1}\nu).
 \end{split}                                                                   \tag{3}
$$
Twisting by $\nu$ preserves the pairing of the two factors. In (3) the automorphic representation is independent of both $q$ and $p$.

We verify the toric test for this fixed representation. The algebra $B$ is Hamiltonian at both real places. At every finite place $D/T$ is étale unramified (or split), and $-1$ is the norm of a local unit. The crossed product is thus split and its indicated order is maximal: in the unramified case its trace pairing has unit discriminant by étaleness of $\mathcal O_D$ and the unit parameter $-1$; at a split place the matrix above gives the full matrix ring. The elliptic representation is unramified outside the unique dyadic prime, and at its real places has weight two. It admits definite Jacquet–Langlands transfer to $B$. At two the local conductor exponent is six. Indeed $D_w/K_2$ is unramified quadratic, so norm pullback preserves the conductor-three Gaussian Hecke character (surjective norm on consecutive unit quotients). The extension $D_w/T_w$ is also unramified quadratic, and induction doubles the conductor; the two inducing characters are distinct, since the pulled-back order-four character on units is not its inverse. The local torus character at two is trivial for both tests: $D_w^\times/T_w^\times$ is compact unramified, and the global characters are unramified there. The toric line is the unique $\mathcal O_{D,w}^\times$-invariant line. More precisely Cai–Shu–Tian, Lemmas 3.1(4), 3.4 and Propositions 3.7–3.8, give for $c=0,n=6$ the split algebra and the one-dimensional test line fixed by
$$
 R_w^\times,\qquad R_w=\mathcal O_{D,w}+\varpi_w^3\mathcal O_w .
$$
The even-conductor assertion in Proposition 3.8 includes residual characteristic two. At all other places the fixed vector is initially spherical (trivial projective weight at infinity). For the trivial character its toric integral is nonzero, since the central value in (3) at $\xi=1$ is $(L(E_1,1)L(E_{-3},1))^2$ in classical normalization and both factors are nonzero. Local spherical, dyadic and archimedean test factors are nonzero. The class number one of $D$ implies that this complete old period is $f(1)$, up to the fixed probability/volume convention. Choose $f(1)=3$. For $\nu$ at $\xi=1$ the corresponding complete central value is $(L(E_{73},1)L(E_{-219},1))^2=0$. The two $73$ translations are the genuine off-axis neighbors: the primitive quadratic compact character on each split torus has nonzero period on this translate by the single $v=-1$ Whittaker Gauss shell. All other fixed local factors agree where appropriate. Thus the $73$-weighted double neighbor sum at conductor one of the variable prime is zero.

## Exact comparison and the cyclic convolution

Use probability on each local unit quotient and mass one per CM ideal class. All displayed toric periods share their same-field normalizations. The $D$-period of the spherical test translated to the active off-apartment neighbor, with character $\Omega_\xi$, is $\Theta_0(\xi)/(q-1)$. Indeed there is one $D$ ideal class and the split compact ratio acts on precisely the $q-1$ unit slopes; division here is a complex period normalization only. The corresponding period for $\Omega_\xi\nu$, with the two $73$ translates, is $\Theta_{73}(\xi)/((q-1)72^2)$. The inactive $q$-place is spherical. An unramified value of $\Omega_\xi$ on its uniformizer belongs in the Euler factor, not as an extra weight on a compact unit in (1). At augmentation, the sum of all $\mathfrak q$ neighbors on the old $D$-mark is $a_q(E_1) f(1)$; both horizontal neighbors are principal in $D$ and return the same mark, so
$$
 \Theta_0(1)=3(a_q(E_1)-2).
$$
This is a study unit. For the $73$-weighted marked sum the same two horizontal translates preserve the complete old $\nu$-period up to its idele character values. The old period is zero; hence both translates are zero, and the full Hecke sum on it is zero. This gives $\Theta_{73}(1)=0$ over the integers.

Let $\mathcal R(X)=H_{73}(X)/H_F(X)$ use the **same** branch and the rational $F$-periods of R57.181 with the $72$-neighbor average. This is an element of the integral cyclic group ring since $H_F$ is a unit. In the following display use $\Theta^{[1]}$ for (1) with exponent $J(u)$, so $\Theta^{[1]}(X^2)=\Theta(X)$. There is an equality throughout $\Lambda$:
$$
 \boxed{\left(\frac{\Theta^{[1]}_{73}(X^2)}
                         {72^2\Theta^{[1]}_0(X^2)}\right)^2
                 =\bigl(\mathcal R(X)\mathcal R(X^{-1})\bigr)^2.}                \tag{4}
$$
At depth one ($C_p$), the two unsquared elements themselves agree up to ONE sign for the whole group ring. At arbitrary depth they agree up to one sign on each exact-conductor component, with no assertion here that these signs agree across conductors.

We prove (4) with the local constants. Compare the two Waldspurger formulas for each rational input $\xi,\xi^{-1}$ within its own representation on $F$, and compare the two fixed $\Pi_T$ periods with each other. Within each of the three ratios the underlying automorphic representation, torus including its global volume, and global adjoint factor are identical. The two $73$ versions differ from their own references by actual group translations of spherical vectors, preserving their global norms. The complete central ratios cancel across (3). At every unramified spherical place the normalized factors are one. At the places over $2$ the two torus characters in each pair are identical, as are the vectors. The same applies at all fixed places unaffected by the $73$ test when a nonspherical local comparison is needed. At the rational moving split place, the R57.181 $\delta_\infty$ integral, for primitive compact match, is
$$
 \frac{q-1}{q(q+1)}L_q(1/2,\Pi/F,\theta_\xi)
$$
in the compact pairing and unit-volume multiplicative measure. In fact the two unramified Euler factors are exactly the two shell denominators $1-z,1-z'$ of R57.181; the other two inducing factors are ramified. Changing $\theta_\xi$ by the unramified quadratic value at $q$ changes precisely those same two denominators. Thus the normalized local factor is exactly the same, including for every smaller nontrivial order. No residue denominator remains.

For the fixed representation at the active $\mathfrak q$ both characters use the same primitive ramified unit character and the same spherical translate. The extra quadratic twist is unramified there. Its only effect on the single shell of the split Whittaker toric functional is a unitary phase, and both ramified local central products are one. At the inactive $\bar{\mathfrak q}$ the normalized spherical factors are one, irrespective of its unramified character. At 73, in EACH of the two rational comparisons and at EACH of the two places of $T$, the normalized local factor at the quadratic off-apartment neighbor is exactly $73/72^2$, whereas the reference spherical factor is one. Here are the constants for residual size $l$. Normalize a spherical Whittaker vector $W(1)=1$ and $d^\times a$ to give local units volume one. For the standard shift $n(1)\operatorname{diag}(l,1)$ the integral of $W(\operatorname{diag}(a,1)g)$ against the ramified tame character is supported only on $v(a)=-1$, by additive orthogonality. It has absolute square $l/(l-1)^2$. If $u,u^{-1}$ are the unitary spherical Satake roots, the Kirillov squared norm is
$$
 \sum_{h\ge0} l^{-h}\left|\sum_{j=0}^h u^{h-2j}\right|^2
        =(1+l^{-1})L_l(1,\mathrm{Ad}).
$$
The identity includes a repeated Satake root by polynomial continuity. The split raw matrix-coefficient toric integral is the squared Whittaker toric functional divided by this norm: in the Kirillov pairing split torus action translates the multiplicative argument, and integration in the two multiplicative variables factors. Multiplication by the Wald normalizer $L_l(1,1)L_l(1,\mathrm{Ad})/\zeta_l(2)$ cancels the norm since $L_l(1,1)/\zeta_l(2)=1+l^{-1}$. The ramified central product is one. This gives the claimed constant independently of the unramified Satake values and the character on the uniformizer. Thus the two factors at 73 on either side match exactly. The same calculation at the active $\mathfrak q$ verifies its phase assertion. All archimedean pairs have identical test and torus within the ratio. We have proved precisely
$$
  \left|\frac{\Theta_{73}^{[1]}(\xi^2)}
                   {72^2\Theta_0^{[1]}(\xi^2)}\right|^2
                  =|\mathcal R(\xi)\mathcal R(\xi^{-1})|^2.                      \tag{5}
$$
An everywhere nonzero denominator on the left follows from its study-unit augmentation. The equality also holds when a numerator vanishes, by multiplying the period identities before cancellation of any central numerator.

The fixed form can be chosen real in its finite class model (the explicit table below also shows this on every relevant argument). Normalize $j$ at every split prime by its displayed matrix. Its action on the neighbors is $u\mapsto-1/u$. At the unique dyadic place the normalizer $j$ fixes the invariant line with eigenvalue $+1$: its square is central, left translation by the principal $j$ and its old-unit components at every other place fix the nonzero $f(1)$. At both places over $73$ the quadratic mark is unchanged under $r\mapsto-1/r$ since $(-1/73)=1$. Thus the polynomials in (1) are literally invariant under inversion of the cyclic coordinate. They take real values at every finite complex character.

On the rational side, with the R57.181 eigenbasis at $q$, use the Atkin element $w_q$ exchanging the horizontal ends, with determinant of valuation one. As shown there, complex conjugation on the ordinary section in its self-dual representation is a scalar times its translate by $w_q$; the scalar is common to the two rational marks (the old $73$ translate commutes with it). Write $w_q=t_q u_H$ modulo center with $u_H=i+j_{\rm H}$ the rational normalizer of $F$. In the quotient of the two periods the common scalar and the reciprocal $\theta_\xi$ phases cancel. The unramified quadratic multiplier at $q$ on $t_q$ is $-1$, since $u_H$ has unit norm there. At $73$ the same rational normalizer has off-diagonal entries $A,B$ with $AB=-2$ in an integral split eigenbasis; it sends the slope-one neighbor to $A/B$. Its quadratic residue is $(-2/73)=1$. Outside these places the old toric and spherical tests agree in the two terms; any dyadic normalizer eigenvalue is the same. Consequently $\overline{\mathcal R(\xi)}=-\mathcal R(\xi)$ in the complex realization. In particular the product at $\xi,\xi^{-1}$ is real. This computation only uses complex conjugation before embedding the algebraic ratios at the study place. Equation (5) is therefore the equality of the ordinary squares in (4) at each nontrivial character. At augmentation both numerators vanish, so all characters separate the asserted integral identity. For the sign statement reduce to the quotient at each cyclotomic polynomial: over the unramified study coefficient field the $p$-power cyclotomic polynomials are irreducible, hence one sign suffices at each order. If the value is zero either sign works there. On $C_p$ there is only one nontrivial order; augmentation equality completes its integral group-ring identity.

The exact univariate valuation is
$$
 v(\Theta_{73}(\xi))=v(\mathcal R(\xi))+v(\mathcal R(\xi^{-1})).
$$
All phases and integers already separated are study units. Since $H_{73}(1)=0$, $H_F$ is a unit, and inversion negates the same first coefficient on the chosen branch, R57.181 gives (2) including the lower bound four when that coefficient vanishes. The coefficient comparison in (4) moreover yields
$$
 \left(\frac{4[t^2]\Theta_{73}^{[1]}}{72^2\Theta_0(1)}\right)^2
                      =([t]\mathcal R)^4 \quad\bmod p.                          \tag{6}
$$
Indeed self-reciprocity with zero augmentation gives divisibility by $(X-1)^2$ over $\mathcal O[C_m]$: each inversion pair is a polynomial in $X+X^{-1}$, and $X+X^{-1}-2=(X-1)^2/X$. Since $m\ge p>3$, comparison to degree four in the reduced cyclic group ring loses no coefficient. In particular (6) retains the explicit angular doubling from the one-sided character.

## The principal norm shell and its four dyadic values

We identify every global evaluation in (1). The right ideal classes of the displayed maximal order map onto $\mathrm{Cl}^+(T)$ by reduced norm (local norm surjectivity and positivity at both real places). Here $h(T)=1$ by Minkowski and there is no negative-norm unit, by the equation $a^2-3b^2=-1\bmod3$. Thus there are at least two classes. The Eichler mass is exactly
$$
 \sum_{[I]}[\mathcal O_L(I)^\times:\mathcal O_T^\times]^{-1}
   =2^{1-2}h(T)|\zeta_T(-1)|=1/12.
$$
Indeed $B$ is unramified at finite places and $\zeta_T(-1)=\zeta(-1)L(-1,\chi_{12})=1/6$, with $B_{2,\chi_{12}}=4$. Every projective stabilizer has at most 24 elements. It embeds into $\mathrm{SO}_3(\mathbf R)$ and rotation traces belong to $T$ by the adjoint action on the pure quaternions. Therefore the possible element orders are $1,2,3,4,6,12$, since $\zeta_n+\zeta_n^{-1}\in T$. The classification of finite rotation groups then excludes $A_5$ and bounds cyclic and dihedral groups as claimed. The mass forces exactly two classes, one for each narrow class, with projective stabilizers of order 24. Since $D/T$ is a CM unramified quadratic extension and $h^+(T)=2$, it is the narrow Hilbert class field. Each of the three norm prime ideals in (1) splits in $D$, hence is generated by a totally positive element. This proves that the entire table of marked neighbors lies in the principal maximal-order class.

Here are the actual units there. With $\zeta=\zeta_{12}$ in the embedding satisfying $\zeta+\bar\zeta=\sqrt3$, $1-\zeta$ has norm $2-\sqrt3$, the inverse of the fundamental positive unit. Its projective order is twelve since $(1-\zeta)/(1-\bar\zeta)=-\zeta$. Together with $j$ it generates the entire projective stabilizer, a dihedral group of order 24. Any element generating a given right ideal of positive norm ideal $(\beta)$ may have its reduced norm set equal to $\beta$ by multiplying by a power of this unit; here $\beta$ is the chosen totally positive generator. The resulting right multiplicity is exactly 24 for the **norm-one** units $\mu_{12}\sqcup\mu_{12}j$. Indeed for two nonzero entries $z,w\in\mathcal O_D$ the rational norm of $N_{D/T}z+N_{D/T}w$ is at least $(\sqrt{|N_{D/\mathbf Q}z|}+\sqrt{|N_{D/\mathbf Q}w|})^2\ge4$. A unit of reduced norm one must therefore have only one entry, a relative norm-one unit, which is a root of unity by all its archimedean absolute values. Thus the actual rows at a narrow-principal prime are given by
$$
                 N_{D/T}z+N_{D/T}w=\beta,\qquad (z,w)\in\mathcal O_D^2,
                                                                                \tag{7}
$$
modulo the 24 norm-one right units. Their image modulo the prime is a bijection to the full projective line: the index-$N\mathfrak l$ right ideal is specified by that image and all these ideals are principal. The reduced norm $\beta$ of each resulting row is a dyadic unit, so the row is invertible at the dyadic place. Products of the independent sets of representatives, in any one fixed order of the three distinct primes, enumerate every joint ideal once. At the primes to the right in such a product the preceding factors move the projective image by their actual invertible matrices; this action must be retained in computing the signs and logarithm.

At $w\mid2$ put $\varpi=1+\sqrt3$. The finite group acting on the dyadic table is
$$
 G=\mathrm{PGL}_2(R),\quad R=\mathcal O_T/\varpi^3
       =(\mathbf Z/4)[t]/(t^2-2,2t),\qquad \sqrt3=t-1 .
$$
Its order is $6\cdot2^6=384$. Use $S=R[\zeta]/(\zeta^2-(t-1)\zeta+1)$, the unramified quadratic algebra. The nonsplit projective torus has order $(3\cdot 4^2)/(1\cdot 2^2)=12$. The global unit $1-\zeta$ generates this whole local quotient: the residue of the ratio $-\zeta$ still has order twelve modulo $\varpi^3$ (its cubic and quartic parts reduce to an order-four Gaussian unit and a primitive cubic unit; $-1\ne1\bmod\varpi^3$). Thus the global projective stabilizer maps onto the local normalizer $N$, of order 24. On the principal maximal-order class the fixed form is a function of $N\backslash G/N$. Left invariance follows from rational left invariance and the other spherical places; right invariance under the full torus and the principal kernel is the actual CST order just checked. Right $j$-invariance is the sign $+1$ proved by evaluation at $f(1)\ne0$. This conclusion does not assume that the other ideal class carries the same function.

For transparent finite indexing write $a+b t\in R$ as $a+4b$ with $0\le a<4,0\le b<2$. Encode $A+B\zeta$ by $A+8B$ and $z+w j$ by $z+64w$. Take the least encoding under scalar units for elements of $G$, and then the least representative of each $N$ double coset. Direct multiplication gives
$$
 \begin{array}{c|rrrr}
 \text{representative}&1&66&68&84\\\hline
 \#\text{ elements}&24&72&144&144\\
 f&3&-1&1&-1 .
 \end{array}                                                                   \tag{8}
$$
The sizes and the last line are certified independently as follows. Enumerate the 4096 pairs of entries over $S$, retain those with invertible reduced norm, and divide by the four scalar units. For the narrow-principal prime $(4+\sqrt3)$ of norm 13 use (7) with $\beta=4+\sqrt3$. On a dyadic argument $x$ the spherical Hecke sum is $24^{-1}\sum_\gamma f(\bar\gamma x)$ over the complete norm shell; the adjugate equals the inverse projectively at two. Counting by the four double cosets gives the integer matrix
$$
 \begin{pmatrix}2&0&12&0\\0&2&4&8\\2&2&6&4\\0&4&4&6\end{pmatrix}.
$$
Its $a_{13}(E_1)=6$ eigenspace is one-dimensional: $f_1=-3f_4$, $f_2=f_4$, $f_3=-f_4$. The known nonzero value at the identity fixes the last line of (8). The permitted old eigenfunction therefore requires no choice in this finite table. The attached program checks also the three operators of degrees $37,73,157$ with eigenvalues $-2,-6,22$. The factor 24 in the shell formula differs from the projective count used in the mass formula, even though in this order their numerical orders agree; the first counts right generators of a prescribed norm and the second includes unit classes of all positive unit norms.

To compute (1), take the three prime shells for $\mathfrak l_+,\mathfrak l_-,\mathfrak q$, one representative per image line. For their product $\gamma=\gamma_+\gamma_-\gamma_q$, read the two quadratic characters on its respective image lines over 73 and the angular character on its image line over $q$. Omit each occurrence of an axis. The value of the spherical form is the entry of (8) at $\bar\gamma_w$. Indeed right multiplication at the three distinct places creates the ideal with these images; left multiplication by $\gamma^{-1}$ returns it to the standard representative and changes its dyadic argument to $\gamma^{-1}$. At all three odd places the remaining integral units fix the underlying spherical vector. This proves the fixed, finite-state formula for both whole group-ring elements.

For the sample $q=157,p=13$, choose $\mathfrak q=(13+2\sqrt3)$, the two 73 primes $(10\pm3\sqrt3)$, and the least roots of $-1$ modulo these rational primes. Use $J(5)=1$ and the un-doubled convention of $\Theta^{[1]}$. There are $156\cdot72^2=808704$ genuine included triples. Their integer coefficients in the group basis, in order $0,\ldots,12$, are
$$
 (-48,456,-48,-1320,816,1368,-1248,-1248,1368,816,-1320,-48,456).
$$
The reference augmentation is 60. The testing augmentation is zero, its first coefficient is zero modulo 13 and its second coefficient is 7 modulo 13. Independently, R57.181 gives the rational cleared horizontal first readings 1 and 6 for the two ordinary eigenvalues; with the true $1/72$ and reference $3(\lambda^{-1}-1)$ both ratios have first coefficient 5 modulo 13, agreeing with (6). The period enumeration here uses neither the rational ordinary matrix nor the original four-colour value. Bounds on (7) in the program follow from $4N(A+B\zeta)=(2A+\sqrt3B)^2+B^2$ and the symmetric formula with $A,B$ exchanged; total positivity comparisons are by integer squaring.

Thus the outstanding nonvanishing question may be tested on the quadratic angular moment of (8) with the two actual old quadratic marks and a single split ring-class prime. The nonzero fixed old reference and the complete finite computation at one pair of primes do not establish this second-order condition for unbounded study primes.

Sources. R57.110, commit a98e448a9d6fe594845cfc32bd9a5a3795134f57 (the two weight-one coherent genera). R57.161/163/164/171/181 (the rational old data, horizontal family and complete period comparison). Tian–Yuan–Zhang, *Genus periods, genus points and congruent number problem*, Appendix A, Theorem A.3 (complete toric normalization). Cai–Shu–Tian, *Explicit Gross–Zagier and Waldspurger formulae*, Algebra Number Theory 8 (2014), 2523–2572, Lemmas 3.1, 3.4, Propositions 3.7, 3.8 (the dyadic test and admissible order). https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf . John Voight, *Quaternion Algebras*, Main Theorem 26.1.5 and its functional-equation form (the maximal-order mass), https://link.springer.com/chapter/10.1007/978-3-030-56694-4_26 .

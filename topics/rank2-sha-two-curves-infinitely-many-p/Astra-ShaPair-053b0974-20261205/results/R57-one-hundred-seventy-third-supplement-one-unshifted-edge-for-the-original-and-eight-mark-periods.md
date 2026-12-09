# One unshifted rational edge test for the original period and the primitive eight-mark period

Use the notation, actual root of the Gaussian polynomial, tame character $\xi\ne1$, generic ray, places and Haar measures of R57.171. In particular $F_0=\mathbf Q(t)$, $t^2=73$, $F=\mathbf Q(\sqrt{-3})$, $k=\mathbf Q(\sqrt{-219})$, $L=F_0F$, $K_-=\mathbf Q(\sqrt{-2})$, $K'=\mathbf Q(\sqrt{-146})$, $M=F_0K_-$, and $d=219$. The two rational period functionals $I_F,I_{K'}$ integrate on the *same* rational Hamilton group $H_2$. In R57.171 the first also required a right translate at the split Hilbert prime over $5$. Here both functionals can be applied unshifted to one vector. We use the actual common edge at the rational prime $3$ and compute the complete fixed-prime behavior at $5$ separately.

Let $v,v'$ be the two old spherical vertex vectors at $3$ defined below in the frame $H_2$. The two completions of $F_0$ here are both $\mathbf Q_3$. In $f^\sharp$ retain all other local factors and replace the two factors at $3$ by the joint tensor
$$
 E^+=(v+v')\otimes(v+v').
$$
Denote the resulting function by $f^+$. With the same eight values $D_j$, $P_M=\sum_j D_j$ and the original two values $A,B$ as before, one has
$$
 \boxed{\displaystyle
 \frac{I_F(f^+)}{I_{K'}(f^+)}
       =\frac{\xi(-2/3)}{12}\,\frac{A+B}{P_M}.}                             \tag{1}
$$
In particular the denominator is nonzero, $P_M/(A-B)$ is a study unit, and the left hand side has valuation one, in the R57.164 primitive tame normalization, if and only if the original $J(B_q)/3$ is nonzero modulo $p$. These are periods of the same single function. The joint tensor is fixed by the rational full edge stabilizer at $3$, including edge reversal. Neither this invariance nor (1) by itself gives the required nonzero coefficients for unbounded study primes.

## The rational frame and the two endpoints

Use $r=i-j-k_{\rm H}$, $s=-5i+5j-13k_{\rm H}$, $u=i+j$, $h=1+t-6u$, $b=h z_*$, $H_2=b^{-1}H b$, $H_3=y H y^{-1}$, as in R57.169/171. To use the standard rational $H$ coordinates conjugate $H_2$ by $b$. The embeddings with generators $s/t$ and $w$ become $r$ and $w_2$ in these coordinates. The complete old right translate from the original spherical $r,u$ frame is
$$
 a=b y h^{-1}
   =\{265+31t-(299+35t)r\}/2,\qquad w_2=-(5+4r)u.                       \tag{2}
$$
Indeed $y=(10+t-3s/t)/10$. Multiply by the R57.169 formula for $z_*$ and conjugate by $h$. One gets $t\,a/\bar a=-5-4r$, where the bar on $F_0(r)$ is CM conjugation. This gives $w_2$ as $t a u a^{-1}$; its square is $-146$ since $N(5+4r)=73$. The common rational quadratic subfield for $H_2$ and $H_3$ has generator $(s/t)w$, represented by $r w_2=(12-5r)u$ in standard coordinates. Its square is $-438$. The descent can also be checked from $y^{-1}b^{-1}\sigma(b y)$, projectively proportional to $us$, since $(1-c)/(1+c)=3s/(10t+73)$ for $y=1+c$. Thus the relative fixed flags of the two rational forms are the eigenlines of the actual product generator.

The old odd vertices in (2) are unchanged away from $3,73$. Indeed $a$ is integral there and $|N_{L/\mathbf Q} a|=27\cdot73$. At $3$, $z_*$ is a unit and $N_{L/F_0}y=(10t+73)/(5t)$. Since the norm of $10t+73$ is $-27\cdot73$, the valuations of $y$ in the ramified quadratic field $F_3$ are $0,3$, respectively at $t=+1,-1\bmod3$. The matrix $h$ is a projective unit at $3$; the computation may equivalently be made directly for $a$. Multiplication by a local uniformizer $r$ of $F_3$ exchanges the endpoints of its unique fixed unoriented edge in the split $\mathrm{PGL}_2(\mathbf Q_3)$ tree, and its square is central. The standard vertex $v$ is one endpoint: its lattice is a free rank-one $\mathcal O_{F,3}$ module, and the ideal $(r)$ gives its unique other stable neighbor $v'$. Consequently the actual tensor for $f^\sharp$, in this order of places, is $v\otimes v'$. The normalization of each translate is literal: spherical vectors are fixed by the compact stabilizer and the central character is trivial.

In the same tree $K'_3$ splits. Its two eigenlines are the eigenlines of $w_2$. Its integers fix $v$: the eigenvalues of $w_2$ are distinct units modulo $3$, so the lattice is the direct sum of its intersections with the two lines. The uniformizer $r$ exchanges the two eigenlines and has odd determinant valuation, hence preserves their apartment and sends $v$ to $v'$. In particular this is an actual horizontal edge for the $K'$ torus. Either orientation is a translate by one of its two prime ideles. Class field reciprocity keeps its order: the prime $\mathfrak l'$ of $K'$ over $3$ has order eight. Its class is even in $\mathrm{Cl}(K')=C_{16}$ because it splits in $M/K'$. No fourth power is principal since $3^4<146$ and an element of norm $3^4$ with nonzero $\sqrt{-146}$ coefficient is impossible; a rational generator cannot have support on one prime only. Conversely $65^2+146\cdot4^2=3^8$, and the two conjugate factors have disjoint support over $3$. Each of the two primes over $\mathfrak l'$ in $M$ has the same Frobenius of order eight in $H_M=H_{K'}$ since the latter field is abelian over $K'$ and the residue degree is one. In particular both give the same generator $g$ in the R57.171 $\mathbf Z/8$ class coordinates (up to choosing the edge orientation).

For the $F$ period, at either one of the two places the idele $r$ defines the nonprincipal class of $L$ by R57.166. The determinant factor of the quadratic $q$ companion on it is $(3/q)=1$. Applying $r$ to both factors simultaneously is also a genuine diagonal rational $F_3$ translation and leaves $I_F$ invariant. Thus the original tensors $v\otimes v'$ and $v'\otimes v$ both give the principal mark $A$ in the untwisted full local projection, while $v\otimes v$ and $v'\otimes v'$ both give $B$. The analogous statement holds for the quadratic companion. Recall the two local coefficients $c_D,c_D^\natural$ of R57.171(3), $D=d,2$. Its quadratic $L$ and $M$ companion sums vanish and the dyadic scalar on the $F$ side is $1/3$. This gives
$$
 I_F(f^+)=\tfrac23\xi(-73)c_d(A+B).
$$
For the $K'$ data the four tensors in $E^+$ give the convolution $D_{j-g}+2D_j+D_{j+g}$ at the class $j$, before the common $q$ factor is applied. The same convolution holds for $D^\natural$, again by $(3/q)=1$. This proves $I_{K'}(f^+)=8c_2P_M$ including the twice-through sixteen rational classes, hence (1). With $E^-=(v-v')\otimes(v-v')$ the convolution becomes $D_{j-g}-2D_j+D_{j+g}$, and the complete $K'$ period is zero. The $F$ values are $2(B-A)$ and $2(B^\natural-A^\natural)$ with their respective coefficients; the latter cannot be removed by the vanishing of the *trivial* companion period. At $3$ the Hilbert representation on either single factor has adjacency trace zero, since $3$ is inert in the Gaussian field. Averaging $E^+$ or $E^-$ over the rational hyperspecial stabilizer of $v$ therefore gives exactly the same vector $(1+T_3^{\mathrm{diag}}/4)(v\otimes v)$, where $T_3^{\mathrm{diag}}$ is the actual four-neighbor simultaneous translate. This operator has not been replaced by a rational scalar.

## The exact Gaussian self-twist and the rational dyadic components

Use standard $H_2$ coordinates throughout this section. Here the mixed dyadic tensor in R57.171 is exactly
$$
 D_0=f_r\otimes d_1,\qquad f_r=d_1+d_2+d_5,
$$
where $d_j=f_{\Delta_j}$ is the zero-based ordered TYZ basis of R57.166. In fact $a$ from (2) lies in the unramified $r$ torus at both dyadic places, so fixes $f_r$. The $w_2$-unit line is the same as the $u$-unit line, since $w_2=-(5+4r)u\equiv-u\bmod4$ in the original integer order. As $\mathcal O_{\mathbf Q_2(w_2)}=\mathbf Z_2[w_2]$, all unit actions agree as sets modulo the deep subgroup, as does the uniformizer action. Hence $R(a)d_1$ is proportional to $d_1$. Its sign is plus at both places: the two dyadic embeddings have $t=\pm3\bmod8$, and evaluating $d_1$ at (2) with these residues gives one in each case. The R57.166 finite trace model, or the certificate, checks these signs. The R57.171 mixed projector thus gives
$$
 P_{F,2}D_0=\tfrac13 f_r\otimes f_r,\qquad P_{K',2}D_0=d_1\otimes d_1.
$$

Write $\chi=\chi_{-4}$. Multiplication by $\chi(N_{F_0/\mathbf Q}\operatorname{nrd}g)$ preserves the Hilbert representation, which is induced from the base-changed Gaussian character. Denote this *literal* global operator by $\mathcal J$. On $H_2(\mathbf A_\mathbf Q)$ its multiplying character is identically one. Localize as follows. On the two dyadic models take $J$ equal to multiplication by $\chi_2(\operatorname{nrd})$ on the eight points (here $\chi_2$ means the dyadic component of $\chi_{-4}$ in this paragraph). On $v=(1+k,2i+k,2j+k,k)$, with $i,j,k=0,1$, this factor is $(-1)^k$. It exchanges $d_0,d_1$, $d_2,d_3$, and $d_4,d_5$. At a good inert place normalize the unramified self-intertwiner $J_v$ to fix the spherical vector. At a split place the character is trivial and use the identity; this includes $q$. Each choice is an involution, and at each archimedean place the character on the positive reduced norm is one. Their restricted tensor product and $\mathcal J$ differ by a scalar $\pm1$ by irreducibility.

The scalar is plus. Indeed the genuine trivial Hilbert period on $F_0(i)$ has full central value
$$
 L(1/2,\Pi)^2 L(1/2,\Pi\otimes\chi_{73})^2\ne0
$$
by the two nonzero rational reference products of R57.171 and Gaussian self-twisting. At $2$ use $d_2+d_3$: the eight Gaussian units $a+bi\bmod4$, $a+b$ odd, leave these two components after compact averaging, and the uniformizer $1+i$ exchanges them with positive signs. This is a nonzero full toric test fixed by $J$. At $q$ use the split primitive toric test, and elsewhere take spherical vectors, fixed by the local intertwiners. These tests have nonzero local toric factors, so Waldspurger makes their full period nonzero. The global multiplier restricts to one on this embedded torus because every local determinant is a norm from $F_0(i)/F_0$. Applying it to this period fixes it. The product of the chosen local intertwiners fixes the test vector, which determines the scalar as asserted. This calibration uses R57.171 for each nontrivial tame specialization.

At each $3$-factor $J_3$ fixes $v$ and sends $v'$ to $-v'$ because the edge translate has odd determinant valuation. At $73$ the Gaussian character is locally trivial, including on the midpoint test. At all remaining odd places in (2) the original spherical vector is fixed, and at $q$ every test is fixed. Thus, for any dyadic tensor $D$ with the other factors as above,
$$
 (E^+,D)|_{H_2}=(E^-,(J\otimes J)D)|_{H_2}.                              \tag{3}
$$
This equality is pointwise on the entire rational group. More precisely the restriction with the original mixed $3$ endpoints $v\otimes v'$ is zero on the self-twist-even dyadic subspace; the restriction with the equal endpoints $v\otimes v$ is zero on the self-twist-odd subspace. These follow by applying the calibrated $\mathcal J$ to those particular tensors. Consequently the principal and the single-$3$ translated rational $F$ readings in (1) have, respectively, purely odd and purely even dyadic support. The equality of the $5$-translated and the $3$-translated *periods* in this comparison does not assert equality of the two functions on the rational group.

The relevant rational dyadic spectra can be given in full. Let $N\simeq(\mathbf F_2)^3$ be the normal group of translations of the eight TYZ arguments. Its dual has a distinguished nonzero point $e$ for the determinant character. The six other nonzero characters form the labels of $V=\pi_2$, with $d_j$ a unit-norm character after common normalization. The rational group acts by signs under $N$ and by permutations of the six labels under the stabilizer of the identity argument. The latter action is the full stabilizer of $e$ in $\mathrm{GL}_3(\mathbf F_2)$: the projective Hurwitz units and $1+i$ give the proper signed permutations on the three quaternion axes, of order $24$, acting faithfully on the six unoriented pairs $\pm i\pm j,\ldots$ modulo their common inversion. They fix the determinant character, whose stabilizer also has order $24$. The diagonal action on a pair $d_\delta\otimes d_\eta$ therefore has $N$ character $\delta+\eta$. Put $D^{\pm}=(D_0\pm (J\otimes J)D_0)/2$. Although a single $J$ changes the character of the rational torus units, $J\otimes J$ commutes with their diagonal action. Hence the full compact projections are
$$
 \begin{split}
 P_{F,2}D^\pm&=(f_r^{\otimes2}\pm (J f_r)^{\otimes2})/6,\\
 P_{K',2}D^\pm&=(d_1^{\otimes2}\pm d_0^{\otimes2})/2 .
 \end{split}                                                               \tag{4}
$$
In particular the first of the even vectors in (4) lies in precisely the sum of the trivial type and a copy of the original six-dimensional $V$. The second even vector has just the trivial and the two-dimensional permutations of the three opposite pairs modulo constants, and has zero $V$ projection. In the odd sector the second vector generates the three-dimensional space of differences of opposite diagonal labels. The first generates this same three-dimensional type and a different six-dimensional type. Thus the untwisted primitive reference on an individual endpoint configuration does not by itself read the original $V$ projection of the other period.

Here is an explicit decomposition proving these assertions. In $\operatorname{Sym}^2 V$ the six diagonal basis tensors span the permutation representation of the six labels; $J\otimes J$ pairs the opposite labels $\delta,\delta+e$. The even part is the permutation representation on their three pairs. The odd part is irreducible: the kernel of the permutation on the three pairs makes the three nontrivial sign characters on their differences, permuted transitively by the remaining group. The subspace with $N$-character $e$ comes from the three unordered pairs of opposite labels and does not occur in (4). The twelve remaining unordered distinct pairs split into six fibers of size two, indexed by the nonexceptional sum $\delta+\eta$. In each fiber the paired terms are complementary in both entries. Their symmetric sums give exactly $V$ via pointwise multiplication of characters, and their differences give an inequivalent irreducible of dimension six: the stabilizer of each sum contains the map adding $e$ times a linear functional vanishing on the sum and on $e$, but taking value one on its first summand. This swaps the two pairs; transitivity and the distinct $N$-weights then prove the assertion. The three characters in $f_r$ are the nonzero elements of a plane not containing $e$ (equivalently $d_1d_2=d_5$). Their three complement characters occur in $J f_r$. For the plus sign the diagonal terms in the $F$ vector are therefore uniform on all six, and the off-diagonals are precisely the even fiber sums on three weights. For the minus sign they are the three oriented diagonal differences and the odd fiber differences. This proves the claimed supports with both of their indicated components nonzero. The pointwise product provides a normalization check, since $f_r^2=3+2f_r$ and $d_1^2=1$. Neither a single dyadic projection on one Hilbert leg nor equality of two Hecke eigenvalues suffices to obtain (3)–(4).

## The six old neighbors and the double quadratic companion

This computation concerns an actual fixed Hecke translate, not an eigenvalue assumption for restriction to a rational group. At $5$ the common Hilbert lattice is the standard vertex in $H_2$ coordinates and is also a rational vertex for $H_3$, by (2) and $h$ being a unit. Write $v_0$ for its vector, $v_\ell$ for the neighbor with image line $\ell$ in $\mathbf P^1(\mathbf F_{25})$, and $X_3=\sum_{\ell\in C_3}v_\ell$ where $C_3$ is the six-element circle of rational $H_3$ directions. Denote by $\mathcal T$ the operation on our specified starting tensors of replacing $v_0$ by this sum. It is a genuine $H_3$-Hecke sum, even though the period group is $H_2$. Only the *full* twenty-six-neighbor sum has the Hilbert eigenvalue $a_{25}=a_5(\Pi)^2-10$. The two rational circles $C_2,C_3$ are disjoint because $-438$ is nonsquare modulo $5$. These are the relative rational flags of the two groups by (2) and the descent. The other locations needed here also follow from the fields themselves: at $5$ the $F$ torus in $H_2$ is nonsplit while the $k$ torus in $H_3$ is split, and the $K'$ torus in $H_2$ is split while the $K_-$ torus in $H_3$ is nonsplit.

Write $V_L,V_M$ for the sum of the two neighbor vectors on the axes of the corresponding split Hilbert torus. For $L$ take its two eigenvectors rational in the $H_3$ frame, and for $M$ take the mutually Frobenius-conjugate eigenvectors in that frame. With slope $x$ in the appropriate basis let
$$
 C_T=\sum_{x\in\mathbf F_{25}^\times}(Nx/5)\,v_x,\qquad T=L,M.
$$
Changing the rational basis vectors in the first case or conjugately rescaling them in the second leaves the sign unchanged. In the latter notation $Nx$ is the norm to $\mathbf F_5$. The two *rational compact* averages of $X_3$ in the period group are exactly
$$
 P_{F,5}X_3=\{a_{25}v_0+5V_L+C_L\}/6,\qquad
 P_{K',5}X_3=\{a_{25}v_0-V_M+C_M\}/4.                                    \tag{5}
$$
For $L$, $C_3$ contains the two axes and the four nonzero rational slopes. Its mean along the six norm-one units is one on the axes and $(1+(Nx/5))/6$ on the other flags. For $M$ the entire six-point circle has $Nx=1$ and avoids its axes. Its mean under $\mathbf F_5^\times$ is $(1+(Nx/5))/4$ away from the axes. These are all the neighbor coefficients. In particular the two marked $L$ branches stay visible in (5).

The sign vector $C_T$ transforms on the split toric units by the local quadratic determinant character of the rational character $\chi_5$ lifted to $F_0$. After this determinant twist it is a full unit-invariant toric vector. Keep the actual component $C_T$ before twisting, with no division by its norm. For $\theta=0,1$ use at $q$, respectively, the unit-invariant $W$ section of R57.171 and its ratio-norm sign companion; transport and $W$-normalizations are as there, with the common $s$ factor $\xi(-73)$ kept outside. Denote by $Z_{T,5q^\theta}(\delta)$ the resulting full class period with character $\delta$ after twisting the automorphic function pointwise by $\chi_5\chi_q^\theta$ of the absolute reduced norm. Its other components use the physical projected toric vectors of R57.171, including its original $v\otimes v'$ at $3$. In the $L$ notation the $q$ component uses the normalized $s$ test as in R57.171 (so its $(\xi\circ N)W_s$ expansion has the factor $\xi(-73)$ outside). We write $Z_{T,5}$ or $Z_{T,5q}$ accordingly. The quadratic twists are one on the rational determinant from $H_2$. An $L$ representative at $b_5$ also has twist value one since its absolute norm is $25$; a single prime above $3$ instead has $\chi_5(3)=-1$ and $\chi_q(3)=+1$. This distinction matters.

For the original two separate $F$ integrals of R57.171, still using $b_5$, (5) gives
$$
\begin{split}
 (I_F+I_{F,b})(\mathcal T f^\sharp)
   &=\frac{a_{25}+10}{6}(I_F+I_{F,b})(f^\sharp)
        +\frac{\xi(-73)c_d^\natural}{18} Z_{L,5q}(1),\\
 I_{K'}(\mathcal T f^\sharp)
   &=\frac{a_{25}-2}{4} I_{K'}(f^\sharp)
        +\frac{c_2^\natural}{2} Z_{M,5q}(1).                              \tag{6}
\end{split}
$$
Indeed on the full untwisted class sum either horizontal $L$ branch contributes the same sum, and similarly on $M$. The single $q$ companion vanishes as in R57.169. The single $5$ companion vanishes in both *trivial* class channels: its primitive value has the rational factor $L(1/2,\Pi\otimes\chi_5)=0$. The self-dual rational sign is minus. At $2$ the unramified twist changes the sign by $\chi_5(2)^5=-1$, at $5$ the inverse pair of quadratic angular characters has epsilon product $( -1/5)=1$, and at $q$ the unramified twist leaves the sign unchanged (even conductor, or spherical at the trivial specialization). The double twist has rational sign plus, since at $2$ both changes are present and the two inverse-pair signs at $5,q$ are plus. Its periods have therefore been retained, without any assumption that plus sign suffices for nonvanishing. At the trivial tame character the rational base representation underlying that double twist is $E_{5q}$; the full trivial $L$ factorization has twists indexed by $5q,15q,365q,1095q$, and the $M$ factorization by $5q,10q,365q,730q$. These specify central values only, not units or a first-order coefficient of $E_{5q}$. Formula (6) uses nontrivial tame characters as stipulated. At augmentation the actual spherical section and the separate open section differ on the two axes. Even for the open choice the untwisted $H_3$-spherical indicator in R57.171 has additional axis values after the split average. No substitution in (6) suppresses these contributions.

There is a different output on the common edge test of (1):
$$
\begin{split}
 I_F(\mathcal T f^+)
  &=\frac{a_{25}+10}{6}I_F(f^+)
    +\frac{\xi(-73)}9\{c_d Z_{L,5}(\epsilon)+c_d^\natural Z_{L,5q}(\epsilon)\},\\
 I_{K'}(\mathcal T f^+)&=\frac{a_{25}-2}{4} I_{K'}(f^+).                 \tag{7}
\end{split}
$$
For the $C_L$ part of (5), the two off-diagonal $3$ endpoints give the principal value and the two equal endpoints give *minus* the nonprincipal value because of $\chi_5(3)$. This produces twice the nontrivial class-character sum, for both $\theta$. For $C_M$ the individual four-end response on the twisted $M$ values is $2D_j'-D_{j+g}'-D_{j-g}'$, using primes for these new marked values. Its sum on all the classes is zero for either $\theta$. This removes the *entire* double-companion term here, independently of a root number. The untwisted factor $(a_{25}+10)/6=a_5(\Pi)^2/6$ and the corresponding $M$ factor have only been deduced after the complete indicated periods.

## A fixed conductor-five quartic reference and a two-place trace

The single-$5$ genus term in (7) is primitive relative to $A-B$ for all the nontrivial specializations here. We give the old integral supporting the assertion. In the rational $k$ torus of R57.161 use $\omega\,(\chi_5\circ N_{k/\mathbf Q})$. At the split place $5$ take the off-apartment neighbor $\operatorname{diag}(5,1)n(1/5)$ in the $s$ eigenbasis. At $2$ the new character is one on $k_2^\times$; use the actual value-three vector $f_s^0$ as above. At augmentation the ordered $11$-power representatives of the four classes may be taken to have quaternion coordinates
$$
 (1,0,0,0),\quad(-3,0,1,1),\quad(10,4,-1,-2),\quad(-27,-24,-5,1).
$$
Their successive right quotients are integral of norm $11$; the product $\gamma_j$ is primitive of norm $11^j$ and $\bar\gamma_j s\gamma_j/11^j$ is integral. Thus they follow one split eigenline at $11$ (a nonbacktracking chain of $s$-stable lattices); R57.166 gives order four of either prime there. The new determinant character at these representatives is one since $(11/5)=1$. Over $\mathbf F_5$ take $i=\operatorname{diag}(2,-2)$, $j$ as in R57.171, and eigenvectors $e_+=(4,1)^t$, $e_-=(1,1)^t$ for $s$ with eigenvalues $1,-1$. For $t_0=1,2,3,4$, move $\gamma_j^{-1}(t_0 e_++e_-)$ to the integral norm-five generator $\beta$ with that image line, real part $1\bmod4$ and even imaginary parts. The dyadic argument is $\bar\beta\bar\gamma_j$ up to a central unit. The rows of actual old function values multiplied by $(t_0/5)$ are
$$
 \begin{pmatrix}-1&1&1&-1\\-1&1&-3&-1\\-1&1&-3&3\\-1&1&1&3\end{pmatrix}.
$$
Their sums are $(0,-4,0,4)$, and for the orientation $\omega(\mathfrak l')=\sqrt{-1}$ (here $\mathfrak l'$ denotes this rational $k$ prime over $11$ only), the normalized integral is $-2\sqrt{-1}$. The reciprocal orientation gives its conjugate.

This rational reference is a unit through the entire R57.163/164 opposite ordinary line. The additional $5$ test and the old class/finite character sum are integral with fixed denominators. At $q$ the rational torus is the original nonsplit one and the local character is trivial. The closed-point auxiliary stabilization is therefore the same common unit relative to the old primitive period as in R57.164/171. The nonzero fixed reading just computed proves the unit specialization claim. By the R57.164 induction identity the complete $L$ genus value for the $\chi_5$ twist is the square of the corresponding rational quartic central value. Comparing Waldspurger formulas just as in R57.171 gives that $Z_{L,5}(\epsilon)/(A-B)$ is a study unit. For the additional Hilbert local factor in this comparison, $C_L$ is literally $24$ times the ramified character projection of one off-apartment neighbor, with the sign fixed by the slope convention. In the split torus matrix integration against the ramified character all nonzero valuation strata vanish as in R57.171; the valuation-zero angular integral is $(1-\varphi_{25}(2))/24$, with $\varphi_{25}$ the normalized spherical function. It has nonzero fixed augmentation by temperedness. The unramified class sign at the uniformizer cannot change this. At $q$, $\chi_5$ is trivial after unramified quadratic base change, so the two split local tests and factors coincide. The other fixed old factors, global algebraic measure ratios, and passage from absolute squares using real structures are the same as in R57.164/171; the only new vector is the real signed neighbor sum. Thus no $q-1$ denominator is asserted to be a unit. The moving double twist enjoys no such fixed augmentation argument.

One may separate the double companion on the $F$ side while keeping all its information in the unsymmetrized formula. For a vector $f$ on this row set
$$
 \mathcal A I_F(f)=\tfrac12\bigl(I_F(f)+I_F(R(z_{*,q})f)\bigr).
$$
The oriented $q$ component $z_{*,q}$ of the fixed element of R57.169 is a compact unit with odd ratio norm, so the full $L$-invariant $q$ sector is unchanged and the $q$-quadratic sector changes sign. A global move replaces this shift by a fixed old one: since $z_*\in L^\times$ commutes with $F$, its component at $q$ in the integral has exactly the action of the inverse away-from-$q$ components. Away from $5,73$ these are torus units and fix the old vector after the rational local unit averages, including the two $3$ edge directions and the projected dyadic tensor. Thus on the displayed period $\mathcal A I_F$ is equivalently the mean of the unshifted integral and its inverse-$z_*$ right shift at the two fixed old places $5,73$. This equality uses rational left invariance in the Hilbert quaternion algebra before restriction. At $5$ keep the shifted six neighbors themselves; a displacement of two steps really occurs on off-axis branches. Equations (1) and (7) now give the affine identity
$$
 \mathcal A I_F(\mathcal T f^+)-\frac{a_5(\Pi)^2}{6} I_F(f^+)
       =\frac{\xi(-73)c_d}{9}\,Z_{L,5}(\epsilon).                            \tag{8}
$$
In particular the right hand side divided by $\xi(-73)c_d(A-B)$ is a study unit, with a fixed old normalization and no double-twist hypothesis. The comparison in (8) is between a complete six-neighbor trace on the indicated vectors and an original period with the primitive eight-term denominator of (1). An arithmetic constraint on the trace itself, or on the order of the original value, is still required to obtain nonvanishing for unbounded study primes.

Sources: R57.161, 163, 164, 166, 169 and 171, especially the period normalizations in 171 (48e0486ce4676753ad23c9e3562d1a988eeb7819). Tian–Yuan–Zhang, *Genus periods, genus points and congruent number problem*, Asian J. Math. 21 (2017), Theorem 2.4, Lemma 2.5 and Appendix A, for the dyadic permutation model and the factored toric period formula.


## Independent root verification

The root read the whole proof, checked the complete edge convolutions and the distinction between trivial and genus companion characters, and ran the accompanying exact script on 2026-12-09 06:31:07 UTC. The script verifies the support norm 1971, the order-eight prime calculation, every coefficient of the two 26-neighbor averages, all eight dyadic states with all six character labels, the actual old dyadic signs, and the four conductor-five rows with sums (0,-4,0,4). These are finite checks of the displayed local calculations; they make no assertion of nonvanishing for infinitely many study primes. The global assertions are proved above using the registered period formulas and the explicitly calibrated Gaussian self-twist.

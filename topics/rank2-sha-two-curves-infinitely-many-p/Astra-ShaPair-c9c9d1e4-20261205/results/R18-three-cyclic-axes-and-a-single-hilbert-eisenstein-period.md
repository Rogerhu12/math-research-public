# R18. The three cyclic axes of the original 219 product and a single Eisenstein period

**Status. Proved intermediate result.** This derives an exact cube in the residue field, its primitive class-number-one divisor formula, and a single characteristic-zero Hilbert Eisenstein diagonal whose CM Petersson coefficient has precisely the original first residue. Use the notation of [R3](R3-the-four-colours-and-original-219-brandt-product.md), [R11](R11-gaussian-divisor-sums-for-the-original-219-product.md), [R15](R15-a-one-sided-hilbert-diagonal-on-the-conductor-32-hecke-line.md), and the genuine simple-eigenspace CM Petersson projection [R16](R16-the-original-219-coefficient-as-a-cm-petersson-first-residue.md). A choice $p>3$ makes division by three harmless.

## The cube before taking a discrete logarithm

For $t$ odd prime to $Q$ write $\mathcal J_t$ for the triples with squared length $219t^2$. For $X=A i+B j+C k$, integral and odd in all coordinates at 2, let
$$
 w_1(X/t)=-\chi_8(A/t),\qquad w_2(X/t)=-\chi_8(B/t),\qquad
 w_3(X/t)=-\chi_8(C/t).
$$
For each point on $\mathcal J_t$, $w=w_1+w_2+w_3$. Indeed every odd square is $1$ or $9\bmod16$ according as its coordinate is $\pm1$ or $\pm3\bmod8$. The normalized squared length is $219=11\bmod16$, so the number of coordinates of the second kind is one or three. The colour is zero precisely when it is three (R11). Each separate $w_i$ has total zero on the sphere, since coordinate permutations make the three totals equal and R15 proves that their sum is zero. Transport by a normalized $\beta$ preserves this assertion. More explicitly the three $w_i$ are exactly the three nontrivial characters of the four colours, with value $+1$ at colour zero: for a nonzero colour the sole coordinate $\pm3\bmod8$ specifies its axis. For the old sphere this follows directly from R3's dyadic flag test; for any normalized $X/t$ it follows by the same residue test modulo eight. In particular translation by $h(\beta)$ multiplies each $w_i$ by its character at $h(\beta)$.

Define $C_{i,t,Q}$ by using only $w_i(\beta^{-1}(J/t)\beta)$ in the original angular product over norm-$Q$ generators and $\mathcal J_t/\{\pm1\}$. Use the orientations $A>0$ and the same quadratics $F_J$ and rows $x_\beta$ as R3. Then
$$
         C_{1,t,Q}=C_{2,t,Q}=C_{3,t,Q}\quad\text{in }\mathbf F_Q^\times.
$$
Conjugation by the Hurwitz unit $u=(1+i+j+k)/2$ cyclically permutes $i,j,k$, preserves the positive-norm generator set ($a=1\bmod4$, all three other coordinates even), and sends the projective row $x_\beta$ to $x_\beta u^{-1}$ up to a scalar. In the matrix convention $F_J(x)$ is a fixed alternating pairing of $xJ$ and $x$, hence $F_{uJu^{-1}}(xu^{-1})=F_J(x)$ as $\det u=1$. A row renormalization multiplies every quadratic at the same generator by a common scalar; its exponent vanishes by the separate zero mark sum. Changing the new orientation back to $A>0$ flips half of the $A>0$ marks, since changing the sign of the coordinate cycled into $A$ pairs the two halves. This number is even: with $A>0$, every positive choice of $|B|,|C|$ has four independent sign choices. Every exponent $w_i$ is odd, so the orientation change has total sign $+1$. This proves the assertion on actual products. In particular
$$
                          \mathcal B_Q=C_{2,1,Q}^3 .                     \tag{1}
$$

The formula for this single factor uses only the elementary divisor sum $A(m)=\sum_{d\mid m}\chi_{-4}(d)$. For $b>0$ odd, $m=(219t^2-b^2)/2$ and $b^2<219t^2$, the number of marks with $B=b$ is $4A(m)$. Multiplying by $-\chi_8(b/t)$ gives the single-axis exponent
$$
                    E^j_{t,b}=4\chi_8(m)A(m).                            \tag{2}
$$
Here $\chi_8(m)=-\chi_8(b/t)$ follows by reducing the squared coordinates modulo 16. Define $T_t^j=\prod_{b>0}(219t^2-b^2)^{E^j_{t,b}}$, restricted to the same odd $b$. The two $j$-exceptional rows in R11 give exactly this seed. The sign argument relating the remaining angular factors to the positive $B'$-coordinates uses only odd exponents and the vanishing of their mark sum at every generator, which both hold for $w_j$. Thus
$$
 C_{2,1,Q}=T_1^j\prod_{\substack{0<b<\sqrt{219}Q\\b\ {\rm odd},\,Q\nmid b}}
         b^{\,4\chi_8(m_{Q,b})A(m_{Q,b})},\qquad
 T_1^j=50^{12}98^4\,170^{-16}194^8\,218^{-8}                         \tag{3}
$$
in $\mathbf F_Q^\times$.

## The one-axis cusp form

Use $\mathfrak c$, $\chi=\chi_8\circ N_{F/\mathbf Q}$, $\Delta$, $\theta$ and the odd-index projection from R15. Write
$$
       h_{\nu,j}=(\Delta\,\chi g(\theta))^{(2)} .
$$
For $\nu=1$ its odd coefficients are zero separately: the normalized divisor decomposition (1) of R15, with central character $\chi_{-4}$, writes each as a fixed multiple of a divisor convolution of the separate $w_j$-sphere totals from above. Hence the true one-sided $Q$-Euler factor also gives zero after reducing the entire diagonal modulo $\varpi$, and $G_{Q,j}=h_{\nu,j}/\varpi\bmod\varpi$ is a scalar-valued weight-two cusp form.

We detail why the single character gives the full one-sided Hecke identity rather than only its $a_1,a_Q$ readings. In the unramified-swapping proof at a prime $l\ne2,Q$, summing over all $24(l+1)$ generators was applied to the translate of one of the nontrivial functions on the dyadic colours. For the single character $w_j$, left Hurwitz units in this sum can permute the three nontrivial dyadic characters; the whole angular sum for each of the three is already equal by the cyclic unit proof. Equivalently first symmetrize the three by simultaneous cyclic conjugation, obtaining one third of the full swap of R15. Thus $b^j_{t,Q}=\operatorname{ind}_Q(C_{2,t,Q})=b_{t,Q}/3$ and its full divisor-convolution identity follows immediately from (6) of R15. For the $Q$-power induction, the dyadic character on each individual path multiplies, its one-step sum is $a_Q(E_1)$ on each nontrivial character, and $w_j$ is one of those characters. The two exceptional path endpoints have trivial label. The all-directions angular product of a fixed $F_J$ is constant in $J$ (up to a sign of zero odd-prime index), hence disappears by the separate zero mark sum. Therefore the signed nonbacktracking-path recurrence in R15, with the same generating function $D(X)$ there, gives
$$
 P^j_r(t)=d_r b^j_{t,Q}+(-1)^r\operatorname{ind}_Q T_t^j .
$$
The prime-to-$Q$ coefficient of $G_{Q,j}$ is $\frac14\sum_{c\mid n}\chi_{-219}(c)\operatorname{ind}_QT_{n/c}^j$ by the same conjugate-pair identity for Gaussian ideals, now using (2) alone. The coefficients at $Q^rn$ are then precisely the recurrence of R15 with $P_r^j,T_t^j$ substituted; all the fixed seed coefficients cancel in $2(1+U_Q)$. We obtain the full modular-form equality
$$
                    2(1+U_Q)G_{Q,j}
                         =\tfrac13\operatorname{ind}_Q(\mathcal B_Q) f_{E_1}.
                                                                            \tag{4}
$$

## One Hilbert Eisenstein input

Let $\omega=\chi_{-4}\circ N_{F/\mathbf Q}$ and $\nu_F=\nu\circ N_{F/\mathbf Q}$. Take the Hilbert Eisenstein series $E_1(1,\omega\nu_F)$ of parallel weight one, normalized at positive ideals by
$$
          a_\nu(I)=\sum_{\mathfrak d\mid I}\omega(\mathfrak d)\nu_F(\mathfrak d),
$$
where a character vanishes on ideals not prime to its conductor. This is the ordinary coherent holomorphic weight-one Eisenstein series of the two indicated narrow ray characters, as in Dasgupta–Darmon–Pollack, §2.2. Its rational restricted central character after the fixed Hilbert $\chi$-twist is again $\nu^2$. Its level at $\mathfrak Q$ has exponent one, as the second character alone is ramified. Define the classical form
$$
                   e_\nu=(\Delta\,\chi E_1(1,\omega\nu_F))^{(2)} .
$$
This fixed dyadic level times $Q$ form is holomorphic in characteristic zero and may have Eisenstein constant terms at other elliptic cusps. Its indicated coefficient expansion at infinity has constant term zero by odd projection.

For actual odd $I=I_{n,b}$ prime to $\mathfrak Q$, one has $N(I)\equiv1\bmod4$. In the divisor involution $\mathfrak d\leftrightarrow I/\mathfrak d$, the two $\omega$ values thus agree. Consequently the first residue of the difference of $a_\nu(I)$ from its $\nu=1$ value is
$$
           \frac12 a_1(I)\operatorname{ind}_Q N(I).
$$
Here $a_1(I)=\sum_{\mathfrak d\mid I}\omega(\mathfrak d)$ designates the untwisted ideal coefficient. It is the number of $L/F$ ideals of norm $I$ by the quadratic zeta factorization. Pairing each such ideal with its conjugate over $F$ gives exactly the same first residue for $g(\theta)(I)$: the two Gaussian norms multiply to the rational ideal $N(I)$, with unit ambiguity killed by $\nu$. For the fixed $\chi$-twists these identities are multiplied by the same $\chi(I)$.

If an actual ideal is divisible by $\mathfrak Q^d$ put $d=\min(v_Q(n),v_Q(b))$. Then $I=(Q)^d I_{n/Q^d,b/Q^d}$, because $Q$ is inert in $F$ and the basis $1,\sqrt{219}$ is unramified at $Q$. The new Eisenstein Euler coefficient at $\mathfrak Q^d$ is 1, whereas the new Gaussian theta coefficient is $\alpha_\nu^d$ with $\alpha_\nu=\theta(\bar\pi^2)\equiv1\bmod\varpi$. The resulting discrepancy at first order is $d\cdot((\alpha_\nu-1)/\varpi)\bmod\varpi$ times the old prime-to-$Q$ summand. For a fixed $n$ and fixed exact $d$, the total of the old $\mathfrak Q$-primitive summands is zero: since both old Satake parameters at $\mathfrak Q$ equal 1, the prime-to-$\mathfrak Q$ diagonal coefficients are those of $(1-V_Q)^2(\Delta\,\chi g(1))^{(2)}=0$. To see this directly, removing from the local generating series $(1-X)^{-2}$ its positive powers changes it to 1, and multiplication of an index ideal by $(Q)$ scales the elliptic trace by $Q$. This proves
$$
             e_\nu\equiv h_{\nu,j}\pmod{\varpi^2}
$$
at all Fourier coefficients at infinity. By the integral $q$-expansion principle used in R15, $e_\nu/\varpi$ is integral and its reduction equals the cuspidal form $G_{Q,j}$, although the characteristic-zero input was Eisenstein. [Dasgupta–Darmon–Pollack, §2.2](https://doi.org/10.4007/annals.2011.174.1.12)

For the CM cusp projection at the simple residue root $r=\lambda(\bar\pi)\bmod\varpi$, use the cuspidal Petersson product of $e_\nu$ against $F_\theta=\operatorname{AI}_K(\lambda\theta^2)$. It converges because its second entry is cuspidal. The simple-eigenspace proof for cuspidal inputs needs one extra check: an Eisenstein component at an elliptic cusp in characteristic zero might have $U_Q$-root $r$. Work throughout also in the non-Eisenstein localization of the prime-to-$2pQ$ Hecke algebra belonging to $f_{E_1}\bmod p$. Its Galois representation is absolutely irreducible for all but finitely many $p$, by the induced CM description. One may explicitly take $l=5$: direct point counting gives $a_5(E_1)=-2$, and the two Gaussian Frobenius values are $-1+2i$ and $-1-2i$. Their difference is $4i$. Thus for every $p\ge7$ the two characters in the restriction to $G_K$ differ, and the induced two-dimensional representation is absolutely irreducible. This fixed witness is independent of $Q$. The auxiliary primes used to distinguish its traces from a proposed reducible Eisenstein system may depend on $Q,p$; this does not enlarge the excluded set of study primes. Every holomorphic Eisenstein eigenpacket gives a reducible residual pseudocharacter, distinct by Chebotarev and Brauer–Nesbitt. The same holds for the Hecke eigenpackets on the integral boundary: the constant-term map from weight-two forms is the residue map for differentials with at most simple poles at cusps. On its target the Hecke correspondences act through the two Eisenstein characters given by diamond operators on cusps with the cyclotomic factor on one of them (or base change the finite free residue lattice; its characteristic-zero Hecke constituents are Eisenstein). Localizing at the non-Eisenstein system therefore kills the entire boundary, integrally and modulo $\varpi$. Equivalently take the integral prime-to-level Hecke idempotent on the space of weight-two forms whose residue is this maximal ideal. It kills the characteristic-zero Eisenstein subspace and sends the integral $e_\nu/\varpi$ into the cusp lattice; it acts as identity on the $r$-projection in (4). The proof for the cusp input now applies with (4) in place of the full three-axis relation. Thus, with normalized trace understood as in the CM projection note,
$$
       \frac{1}{\varpi}
       \frac{\langle e_\nu,F_\theta\rangle}{\langle F_\theta,F_\theta\rangle}
       \equiv
       \frac{r}{6(1+r)(r-s)}\operatorname{ind}_Q(\mathcal B_Q)
                      \pmod{\varpi}.                                   \tag{5}
$$
The idempotent and this ratio agree because every Eisenstein series is Petersson-orthogonal to cusp forms, and distinct cuspidal eigenpackets are orthogonal. The residual $r,s$ here satisfy the same regularity and non-sign assumptions as in the simple-eigenspace theorem. Formula (5) retains one Hilbert Eisenstein source and one genuine level-$32Q$ CM cusp test. It removes the interference between the two theta-character contributions. It gives no unconditional nonvanishing of the first residue as the admissible primes vary.


The full coefficient recurrence in (4) avoids a Fricke-sign assumption. The independently checked Fricke sign and its precise limitation are recorded in [the sign audit](../notes/auxiliary-one-sided-fricke-sign.md).

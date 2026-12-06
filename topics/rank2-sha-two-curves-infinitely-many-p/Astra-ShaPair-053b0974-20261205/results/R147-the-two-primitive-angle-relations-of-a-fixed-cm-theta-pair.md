# The two original angles are the full relation space of one pair of CM theta series

Let $K=\mathbf Q(i)$, $\mathcal O=\mathbf Z[i]$, $\delta=11-4i$, and let $G_Q=\mathbf F_Q^\times/\mu _4$ for a prime $Q\equiv1\bmod8$, $Q\ne137$. Fix the [primitive R108 vector and its chart](R108-supplement-the-primitive-gaussian-brandt-vector-and-exact-calibration.md). Write $i_Q$ for its choice of square root of $-1$, and $\bar\pi$ for the corresponding prime of $K$. Let $w_j(x)$ be the real or imaginary component of its old value on the angle $x\in G_Q$, so $H_{Q,j}(x)=2w_j(x)$ and $B_{j,Q}=\prod_{x\in G_Q}x^{2w_j(x)}$ in $G_Q$. Thus $B_{j,Q}^4$ has an unambiguous value in $\mathbf F_Q^\times$. The two scalar relations below pertain to the two components of this same $137\times1$ source.

## The fixed characters and their two relations

Identify $\mathcal O/\bar\delta$ with $\mathbf F_{137}$ by $i\mapsto-37$. Let $\chi$ be the Legendre character of this field. Put $L=\mathbf Q(\zeta)$ for $\zeta=\zeta_{17}$ and take the character $\omega$ satisfying $\omega(3)=\zeta$. Both $\eta_1=\chi\omega^{-1}$ and $\eta_2=\omega$ are trivial on Gaussian units, and so give ideal characters of $K$. Extend each by zero on ideals divisible by $\bar\delta$. Define

$$
\begin{split}
 a_{\rm Re}&=(-2,-3,-1,0,1,2,0,-1,4,2,1,2,0,-3,0,-1,-1),\\
 a_{\rm Im}&=(0,2,-4,0,0,-2,-2,0,0,0,0,2,2,0,4,0,-2),\\
 \beta_j&=\frac{1}{34}\sum_{k=0}^{16}a_{j,k}\zeta^{-k}.
\end{split}
\tag{1}
$$

Write $\theta_\eta(z)=\tfrac14\sum_{A\in\mathcal O\setminus\{0\}}\eta(A)q^{NA}$, $q=e^{2\pi iz}$. A superscript $\circ$ twists its coefficients by the Dirichlet character $\chi_8(n)=(2/n)$ (zero for even $n$). Form the single $L$-valued weight-two modular form

$$
\mathcal K(z)=\eta_2(2)\theta_{\eta_1}^{\circ}(z)\theta_{\eta_2}(4z)
              +\eta_1(2)\theta_{\eta_1}(4z)\theta_{\eta_2}^{\circ}(z).
\tag{2}
$$

The space of $\beta\in L$ such that $\operatorname {Tr}_{L/\mathbf Q}(\beta\mathcal K)=0$ is **exactly** $\mathbf Q\beta_{\rm Re}\oplus\mathbf Q\beta_{\rm Im}$. These are fixed quadratic relations among the Galois conjugates of the weight-one forms. The coefficients of $\mathcal K$ span a $14$-dimensional subspace of $L$.

Here and below the [finite certificate](../scripts/brandt137-ray-theta.mjs) uses the original [R108 integer matrix computation](../scripts/brandt137-certificate.mjs). It first verifies the 142-dimensional signed quotient, the consecutive Hecke nullities $2,1$, the integral Gaussian eigenvector and all the original exact Hecke residuals. For an integer quaternion $h=A+Bj$ of odd norm $Q\equiv1\bmod8$, the first column of $\bar h$ is $(a,b)=(A\bmod\bar\delta,B\bmod\bar\delta)$ in the R108 first-diagonal convention. The move is by $h^{-1}$; the determinant divided by the raw first-column scale of this inverse gives precisely $\chi(a)$ for $\bar h$ when $a\ne0$. At $a=0$ the signed infinity state is zero. At $b=0$ the zero state is zero.

In the order $(NA,NB)\bmod8=(0,1),(1,0),(4,5),(5,4)$ the four R108 dyadic states of $\bar h$ are $0,1,5,2$. For each of the 138 lines the two components in these four tables are $(+,+,-,-)$ times the corresponding components of state zero. These statements can be checked by enumerating the four integral quaternion coordinates modulo $4$ and applying the signed action. Equivalently the multiplier is $\chi_8(N C)$ for the odd-norm leg $C$ of $A,B$. Set $\varphi_j(r)=(\Phi_j)_{(0,r)}$ for that base state. The following is the full old table, for every $k\bmod136$:

$$
 2\varphi_j(3^k)=a_{j,k\bmod17}+(-1)^k a_{j,-k\bmod17}.
\tag{3}
$$

For reproducibility, compute the original vector by its signed orbit and integer eigenvalue equations, generate all powers of $3\bmod137$ and compare (3) for each power and each component. The two axes are tested separately. This establishes a finite equality on the entire old state set used here. The two terms of (3) have Fourier support at the primitive orders 17 and 34, respectively. Indeed $a_j$ sums to zero and is nonzero, so its transform at a primitive seventeenth root is nonzero, as are its Galois conjugates. Since $\operatorname{Tr}(\beta_j\zeta^k)=a_{j,k}/2$, the physical old weight of $h$ is

$$
 w_j(h)=\chi_8(N C)\operatorname{Tr}\!\left(\beta_j
 [\eta_1(A)\eta_2(B)+\eta_2(A)\eta_1(B)]\right).
\tag{4}
$$

For the fixed relation, Hecke's weight-one ideal theta theorem gives level $4\cdot137$ for $\theta_{\eta_i}$ and character $\chi_{-4}\eta_i|_{\mathbf Z}$. Twisting by $\chi_8$ corresponds to the ideal character $\chi_8\circ N$. Its dyadic conductor is $(1+i)^4$: $N(1+4u)\equiv1\bmod 8$, while $1+(1+i)^3$ has norm $5$. Its restriction to odd rational integers through the norm is trivial. Thus (2) and all its Galois conjugates are in $S_2(\Gamma_0(8768),\chi_{137})$, since the degeneracy $z\mapsto4z$ has level dividing $2192$. In particular the nebentypus of the product is rational throughout the trace. The weight-one theorem applies to the non-invariant finite characters here (their ramification at $\bar\delta$ is absent at $\delta$). The ideal-series normalization, conductor and central character are also given in [Stubley, §2.3](https://www.numdam.org/item/10.5802/jtnb.1242.pdf#page=9), following Ribet, *Galois representations attached to eigenforms with Nebentypus*, §3. The weight-two valence bound is $[\mathrm{SL}_2(\mathbf Z):\Gamma_0(8768)]/6=2208$. It also holds with the quadratic character by squaring the form and using the usual weight-four bound.

The certificate constructs the $\eta$ coefficients by counting Gaussian integers by norm and by their residues in the cyclic quotient of order 34, dividing each unit orbit by four. It forms every coefficient through 2208 of (2) in $\mathbf Z[X]/(X^{17}-1)$. For both rows (1) the dot products with all these coefficient vectors vanish exactly, including the coefficients at the bad primes and all composite indices. The constant is zero. This proves the two relations by the valence bound. For the reverse inclusion, pass to the basis $1,\zeta,\ldots,\zeta^{15}$ by subtracting the coefficient of $\zeta^{16}$ from each of the first 16 coefficients. Reduction modulo 65537 gives independent coefficient vectors at
$$
 5,9,13,17,21,25,29,33,37,41,49,61,69,77 .
$$
This is a rank lower bound 14 in characteristic zero. The two nonproportional rows (1) give the opposite bound by nondegeneracy of the trace pairing, proving the assertion. In particular $[q^5]\mathcal K=\zeta^{10}+\zeta^{-10}$ is nonzero.

The stabilizer of this relation plane in $\operatorname{Gal}(L/\mathbf Q)$ is trivial. In the sum-zero coordinates (1) an automorphism permutes indices $k\mapsto uk$ for $u\in\mathbf F_{17}^\times$. The entries at $k=0,1$ of the two rows have determinant $-4$. They determine the putative image matrix for each $u$. Testing its remaining 15 entries in the two rows leaves only $u=1$. This finite test is included in the certificate.

## The same two functionals on the full angular ray

Define the ideal character $\Psi_Q((A))=[A/\bar A\bmod\bar\pi]$ with values in the group elements of $\mathbf Z[G_Q]$, for $(A,Q)=1$. It is independent of the choice of generator, trivial on the modulus $(Q)$ ray, and conjugation sends it to its inverse. Let $\mathcal K_Q$ denote (2) with both ideal characters multiplied by $\Psi_Q$ and extended by zero on ideals meeting $(Q)$. The constants $\eta_i(2)$ stay unchanged. Each character specialization is an ideal theta pair, with both $Q$-Euler factors omitted as prescribed. For imprimitive specializations this is the depleted theta series. The Galois trace on $L$ acts only on the coefficients of the old characters. We claim the entire coefficient identity
$$
 [q^Q]\operatorname{Tr}(\beta_j\mathcal K_Q)
       =\sum_{x\in G_Q} w_j(x)[x^2]\quad\text{in }\mathbf Z[G_Q].
\tag{5}
$$
Thus either original multiplicative angle is the product of group elements with the coefficient multiplicities on the left. In particular for any homomorphism $J:G_Q\to \mathbf Z/m$, its homomorphic first moment is exactly $J(B_{j,Q})$. Formula (5) is integral before applying $J$, including when $m$ shares a prime with 34. Away from 34 one may equivalently substitute $[g]\mapsto1+\epsilon J(g)$, $\epsilon^2=0$, before the trace and read the $\epsilon$ coefficient.

To prove (5), for each off-axis neighbor take an integer quaternion $A+Bj$ of norm $Q$. These cover all the lines with multiplicity eight, the eight right integer units. This follows from the $8(Q+1)$ integer representations by four squares and the right Hurwitz unit fibers of R108. A half-integral right unit takes an integral prime-odd-norm generator to a half-integral one. In the split matrix with first column $(A,-\bar B)$ at $\bar\pi$, the slope is $r=-\bar B/A$ and the angular coordinate is $x=i_Q/r$. Since $A\bar A+B\bar B=0$ in the residue field, one has
$$
 x^2=\frac{AB}{\overline{AB}}\pmod{\bar\pi}.
\tag{6}
$$
The axes have $A=0$ or $B=0$ up to right units and give zero old weight. In all remaining terms $0<NA,NB<Q$. Consequently both legs are prime to $Q$ and (6) supplies precisely $\Psi_Q(A)\Psi_Q(B)$. When the odd norm is prescribed, the other leg in (2) is twice an integer Gaussian leg. Indeed $Q\equiv1\bmod8$ and the even norm here is $0$ or $4\bmod8$. The factor $\eta_i(2)$ restores its true old label. Each ordered pair contributes $1/16$ from the two ideal theta normalizations. Summing the single term with $\eta_1$ on $A$ and $\eta_2$ on $B$ gives half the symmetric sum (4), since both the norm equation and the ray label are symmetric. This gives $1/32$ times the full ordered, integral quaternion sum with weight $w_j$. Each physical angle has four slopes and each slope has eight generators with the same coefficient. This proves (5).

## An exact Gaussian Euler product before auxiliary reduction

For each split rational prime $\ell<Q$ choose a primary Gaussian generator $\lambda$ of one prime above it. Define $\partial_\lambda$ on (2) by infinitesimally multiplying each ideal character by
$$
 1+\epsilon\bigl(v_\lambda-v_{\bar\lambda}\bigr),\qquad\epsilon^2=0,
$$
and taking the coefficient of $\epsilon$. This is a single Euler-factor calculation on the defining series. Write
$$
 m_{j,\lambda}(Q)=[q^Q]\operatorname{Tr}(\beta_j\partial_\lambda\mathcal K).
$$
The following identity is in $\mathbf F_Q^\times$:
$$
 B_{j,Q}^{\,4}=
 \prod_{\substack{\ell<Q\\\ell\equiv1\bmod4}}
 \left(\frac{\lambda}{\bar\lambda}\bmod\bar\pi\right)^{4m_{j,\lambda}(Q)} .
\tag{7}
$$
All $m_{j,\lambda}(Q)$ are integers. This includes $\ell=137$ when $\ell<Q$; one old Euler root there is zero. The Gaussian value on the right before reduction is canonical, independent of the choice of conjugate prime. To check the exponents, $v_\lambda(AB)-v_{\bar\lambda}(AB)$ is invariant under the right units and the four angular lifts. The latter are realized by conjugating $A+Bj$ by $1+i$, sending $B$ to $iB$. Consequently the same count as for (5) gives $m_{j,\lambda}(Q)=\sum_{x\in G_Q}w_j(x)(v_\lambda(AB)-v_{\bar\lambda}(AB))$. For every angle take one lift $h=A+Bj$ and form $(AB/\overline{AB})^{4w_j(x)}$. Its value is independent of all such choices, as the change is a Gaussian unit annihilated by the fourth power. Unique factorization now gives exactly the characteristic-zero product in (7). Rational and inert primes contribute nothing; the ratio for $1+i$ is $i$, whose fourth power is one. Formula (6) reduces this product to $\prod_x x^{8w_j(x)}$. In particular $\lambda/\bar\lambda\bmod\bar\delta\in\mu_4$ (where both are units) forces the corresponding Euler derivative to vanish. Indeed the two local character values coincide for each factor and their infinitesimal exponents are opposite.

For example, choosing the positive even imaginary part in a primary generator and the smaller $i_Q$, the real component at $Q=41$ gives $m_5=-1,m_{37}=1$ and $B_{\rm Re,41}^4=37\bmod41$. At $Q=89$ it gives $m_5=-3,m_{17}=4,m_{53}=-1,m_{73}=-2$ and $B_{\rm Re,89}^4=78\bmod89$. The certificate recomputes both components at seven auxiliaries via all three formulas, and checks (5) coefficient by coefficient. The finite checks do not assume either Miller comparison. Establishing the conjectural equality of (7) in the negative branch with the marked toric value $V_Q^\xi$ of R364 still requires a comparison of this ray-deformed product with the generalized Jacobian class. The fixed relations prove the vanishing of the undeformed scalar forms, whereas (5) specifies exactly which deformation coefficient would enter that comparison.


## Verification record

The original R108 vector, all 2208 exact coefficient equations, the rank-14 lower bound, the trivial Galois stabilizer, all angular bins and both Euler products at the seven displayed auxiliaries were checked independently by root and global review. The native checker has Git blob `e0f3c1548a6659106aa9ba9379ce792b334bb3f7`; it uses exact integer arithmetic in the bounded ranges stated. Stubley §2.3 was read in the published primary text for the ideal-theta level and character formula. No infinite auxiliary nonvanishing assertion is inferred from the finite sample.

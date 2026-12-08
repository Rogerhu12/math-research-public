# The two coherent Hilbert genus averages for the original four-colour coefficient

Use the Hamilton order, the forty-eight unoriented marks and the generator conventions of [R3](../../Astra-ShaPair-c9c9d1e4-20261205/results/R3-the-four-colours-and-original-219-brandt-product.md). Put $k=\mathbb Q(\sqrt{-219})$, $k'=\mathbb Q(\sqrt{-73})$, $F=\mathbb Q(\sqrt3)$ and $M=kk'$. Fix $J=13i+7j+k_H$, $J'=8i+3j$ in the Hurwitz order $O_H$, writing $k_H=ij$ for the quaternion unit. Thus the letter $J$ in the fixed space below specifies one of the original marks. The finite sum over all transported marks is retained. Take $q=1\bmod4$ prime, $(3/q)=1$, $(219/q)=-1$, away from $2,3,73$, and take the original odd-order angular coordinate $j_q$ with values in $\mathbb Z/m$, $m=p^a\mid q-1$, $p>3$. Choose either prime of $F$ over $q$. All denominators in the displayed finite coefficient readings are powers of two or three.

For every positive odd integer $b<73\sqrt3 q$ prime to $q$, put
$$
 L_b=3(73q)^2-b^2,\qquad d_b=L_b/(2\cdot73^{v_{73}(L_b)}),\qquad
 H(d_b)=\sum_{e\mid d_b}\left({-292\over e}\right).
$$
Here $v_2(L_b)=1$. Set $s_b=1$ if $73\nmid b$. When $73\mid b$, set $s_b=2$ if the $73$-adic unit part of $L_b$ is a square modulo $73$, and $s_b=0$ otherwise. With $\chi_8=(2/\cdot)$ one has the integral identities
$$
 w_b=\chi_8(qb)s_b H(d_b),\qquad
 \sum_b w_b=0,\qquad
 \boxed{\quad j_q(\mathcal B_q)=3\sum_b w_b j_q(b)\quad\bmod m.}                 \tag{1}
$$
The middle equality is over the integers. In particular the cube of $\prod_b b^{w_b}$ has the same indicated angular coordinate as the full original product. The formula uses the ordinary rational divisor sum for one fixed primitive quadratic character. The fixed Hilbert form below reads $j_q(\mathcal B_q)/12$ before the opposite Fourier indices are combined. The earlier [Gaussian divisor sums](../../Astra-ShaPair-c9c9d1e4-20261205/results/R11-gaussian-divisor-sums-for-the-original-219-product.md) use the split second mark and the norm polynomial $219q^2-b^2$. They include two exceptional Gaussian rows and a fixed secondary Gaussian ideal character. The two nonsplit tori here give a different norm polynomial and no exceptional row.

## The two actual class vectors and the factor twelve

In the eight-argument realization of Tian–Yuan–Zhang and R3, put $V=O_{H,2}/(\mathbb Z_2+2O_{H,2})$, with trace-zero fibre $V_0=\{0,i,j,k_H\}$ and the other fibre $V_1$. Equip the real model with $\langle u,v\rangle=\frac14\sum_{e\in V}u(e)v(e)$. The representation is denoted $\tau$. Every old vector has sum zero on each fibre. Let $w,w'$ be the primitive invariant vectors of the two marked tori, with the signs in the absolute factor-twelve calculation. On each fibre $w$ takes $3,-1,-1,-1$, with the value $3$ at the unique fixed point of the order-three unit. For $w'$ the values on $(0,i,j,k_H)$ are $(1,-1,1,-1)$ and the other fibre is zero. Indeed the standard $k_H$-axis invariant is positive at $0,k_H$ and negative at $i,j$. For $v^2=73$, $v=3\bmod32$, $J'/v+k_H$ carries that axis to $J'/v$ and is congruent to $j+k_H$ up to a principal dyadic unit acting trivially in the model. The sum of $w'$ over the four actual ordinary ideal classes of $k'$ is 2 as in the absolute calibration. The two classes of norm seven contribute zero at the identity.

For a class $C$ of $k$ take a finite ideal idèle $t$ and a rational quaternion $a$ with $at\in\widehat O_H^\times$, using the right ideal class number one of $O_H$. Transport to $J_C=aJa^{-1}$ and $w_C=\tau(a_2)w$. Use the same rule for $k'$ and $w'_{C'}$, keeping repeated embeddings with their multiplicities. The group $\Gamma$ of R3 has projective order 24. On its conjugates on the left there are $4\cdot24=96$ oriented marks. R3 proves that the sum of their vectors vanishes on all eight arguments. Passing to the forty-eight unoriented marks divides their contribution by two, since $j_q(-1)=0$. The right complete vector
$$
 W'=\sum_{C',g'\in\Gamma}\tau(g')w'_{C'}
$$
has value $48=24\cdot2$ at zero, is constant $-16$ on the other three elements of $V_0$, and vanishes on $V_1$. Indeed $\Gamma$ fixes zero, permutes the three nonzero elements of $V_0$ transitively, and is transitive on $V_1$: conjugating $(1+i+j+k_H)/2$ by $i,j,k_H$ reaches its other three translates. Both fibre sums vanish. Consequently $\langle\tau(h)W',w_C\rangle=16w_C(h)$ for $h\in V_0$.

Write $B_{A,D}(\gamma)=-\frac12\operatorname{Trd}(\bar\gamma A\gamma D)$ for two marked pure quaternions. If $\gamma$ has rank one modulo $q$, its value factors as $F_A(x_\gamma)$ times a nonzero scalar depending on $\gamma,D$, by the rank-one matrix identity of [R57.82](R57-eighty-second-supplement-a-fixed-quaternionic-theta-coefficient-for-the-complete-219-four-colour-index.md). Neither marked torus has an eigenline over $\mathbb F_q$. When $D$ and its true right vector are fixed, the logarithm of the extra scalar cancels on summing the left vectors, even on the second dyadic fibre. For $qn=1\bmod4$, sum over the R3 normalized quaternions of norm $qn$ and rank one modulo $q$. Insert $\langle\tau(\gamma)w'_{g'C'},w_{gC}\rangle j_q(B_{J_{gC},J'_{g'C'}}(\gamma))$ and sum over both ordinary class sets and both groups $\Gamma$. The action of a normalized $\gamma$ on the two fibres is translation by its old argument. Hence the answer is exactly $32 a_n(E_1)j_q(\mathcal B_q)$ by R57.82, using the factor sixteen and the two orientations.

One can remove the two rotations before evaluating the new sum. Put $U=O_H^\times/\{\pm1\}$ and $s=1+i$, so $|U|=12$, $\Gamma=U\sqcup U s$. Multiplying the right class representative by the idèle of the ramified dyadic prime $\mathfrak p'_2$ replaces $a'$ by $s^{-1}a'$: it still principalizes the right lattice, and the local torus uniformizer fixes $w'$. Thus a right rotation by $s$ permutes those four class terms up to $U$. A left rotation by $s$ is first moved simultaneously to the right by conjugating the whole summation. Conjugation by $s$ preserves the set of normalized quaternions and its markings. The two extra cosets each supply a factor two. For $u,v\in U$ transfer the rotations into $u^{-1}\gamma v$. The twelve right translates of all normalized generators give the whole Hurwitz norm shell modulo sign: the index of the integral-coordinate units in the Hurwitz units is three, as seen on $O_H/\mathfrak P_H=\mathbb F_4$, and an integral generator of norm one modulo four has exactly one odd coordinate, which signed right basis units put in the prescribed position. The twelve left translates then repeat this shell. Thus the full two-rotation sum is $4\cdot12/2=24$ times the sum over the sixteen pairs of classes and the whole Hurwitz shell with both signs, keeping the dyadic matrix coefficient. The class average with probability $1/16$ reads $a_n(E_1) j_q(\mathcal B_q)/12$. The same computation with the angular weight replaced by one gives zero on the rank-one shell since the complete left vector is zero.

## Two coherent Hilbert Eisenstein series with fixed finite tests

View the quaternion space as the $F$-quadratic line over $M$ by left multiplication by $J$ and right multiplication by $J'$. The chosen action of $\sqrt3$ is $T/73$, $T(x)=JxJ'$. Write
$$
 A_0(x)=\tfrac12\bigl(\operatorname{Nrd}x-B_{J,J'}(x)/(73\sqrt3)\bigr),\qquad
 C_0=A_0(1)=\tfrac12\bigl(1-125/(73\sqrt3)\bigr).
$$
The action of the field $k\otimes k'=M$ is faithful, and any nonzero vector is a basis over $M$. In the basis $1$, $A_0(x)=C_0 N_{M/F}(x)$. Indeed $T$ is self-adjoint for the determinant polarization, $T^2=3\cdot73^2$, and $-B(x)$ is the reduced inner product of $x,Tx$. These identities make the polarization of $A_0$ $F$-bilinear and make $J,J'$ anti-self-adjoint; thus it is the form of a Hermitian line with the stated value on $1$. Both real components are positive, and $\mathrm{Tr}_F A_0(x)=\operatorname{Nrd}x$.

Take the finite Schwartz function $\Phi$ on the quaternion space equal to $\mathbf1_{O_{H,l}}$ at every odd place and
$$
             \Phi_2(x)=\mathbf1_{O_{H,2}^\times}(x)
                         \langle\tau(x)w',w\rangle
$$
at two. For the above idèles $t,t'$ put $\delta=\operatorname{Nrd}a/\operatorname{Nrd}a'>0$. This is the quotient of the positive absolute ideal norms of $t'$ and $t$. Define the fixed Hilbert theta series
$$
 \Theta(t,t';z)=\sum_{x\in O_H\otimes\mathbb Q}
         \Phi(t^{-1}xt')\,\exp(2\pi i\mathrm{Tr}_{F/\mathbb Q}(\delta A_0(x)z)).
$$
Put $\mathcal E=\frac1{16}\sum_{C,C'}\Theta(t,t';z)$ and denote its Fourier coefficient at $A$ by $c(A)$. In the sum for a pair of classes change variable to $\gamma=ax(a')^{-1}$. The integral support and the dyadic matrix coefficient become precisely the whole shell and its two class vectors in the preceding section. Local integral torus units fix the tests, and principal changes of representatives cancel between the change of variables and $\delta$. At a prime of $F$ above $q$ the coefficient index on the shell of trace $qn$ is a common nonzero multiple of $B_{J_C,J'_{C'}}(\gamma)$ modulo $q$. The rank-one part is precisely the subset on which this index is a unit. Consequently
$$
 \sum_{\mathrm{Tr}A=qn,\ A_{\mathfrak q}\ {\mathrm{unit}}}
              c(A)j_q(A_{\mathfrak q})=a_n(E_1)j_q(\mathcal B_q)/12,\qquad
 \sum_{\mathrm{Tr}A=qn,\ A_{\mathfrak q}\ {\mathrm{unit}}}c(A)=0.                    \tag{2}
$$
Only $qn=1\bmod4$ is used here. A projector onto residues at one prime in this formula is just a finite additive Fourier combination of upper-unipotent translates of a fixed Hilbert form. It requires no global one-sided multiplicative Hecke character. The two conjugate residues have opposite signs and identical odd angular coordinates.

One can compute all the $c(A)$ by a genus integral. The equal-norm torus
$$
 H=\{(u,v)\in\mathrm{Res}_{k/\mathbb Q}\mathbb G_m\times
          \mathrm{Res}_{k'/\mathbb Q}\mathbb G_m:N_k u=N_{k'}v\}/\mathbb G_m
      \simeq\mathrm{Res}_{F/\mathbb Q}M^1
$$
acts by left and inverse right multiplication. The two independent geometric coordinates are $u_1/v_1,u_1/v_2$ after imposing $u_1u_2=v_1v_2$ and dividing by simultaneous scalars. Hilbert 90 for the scalar group gives actual equal-norm representatives locally and rationally, and integral choices exist almost everywhere. On the compact adelic quotients use probability Haar. Translating $t,t'$ by a matched pair preserves $\delta$ before changing representatives and acts on $x$ by the corresponding norm-one translation. Thus insertion of the probability Haar integral of $[H]$ into the full class average leaves that average unchanged.

Its image in the two ordinary class sets consists of exactly the eight pairs with equal $\chi_{73}$ genus characters. Equal norm gives necessity. Each imaginary class group is cyclic of order four by the reduced forms and their unique nontrivial quadratic genus character. The two Hilbert class fields over $\mathbb Q$ therefore have Galois group dihedral of order eight. Their maximal abelian fields are $\mathbb Q(\sqrt{-3},\sqrt{73})$ and $\mathbb Q(i,\sqrt{73})$ by genus theory, so they do not coincide. Every proper quotient of this dihedral group is abelian, and their intersection is $\mathbb Q(\sqrt{73})$. For any compatible pair of rotations, Chebotarev in the compositum produces a simultaneous rational split prime and primes of both quadratic fields in the two prescribed classes. Uniformizers at the selected factors give exactly the same rational norm idèle. This proves sufficiency. Representatives for the two $H$ orbits are $(1,1)$ and $(1,\mathfrak p'_7)$, taking one of the two split primes in $k'$, since $(7/73)=-1$. In the latter representative $\delta=7$. Therefore
$$
 \mathcal E=\tfrac12(\mathcal E_1+\mathcal E_7)
$$
where the summands are the two probability genus averages with spaces $C_0 N_{M/F}$ and $7C_0 N_{M/F}$ and the tests just specified. They are coherent parallel weight-one Hilbert Eisenstein series. In the convention $E(g,0,\lambda(\Phi))$ of the classical binary Siegel–Weil formula each probability average is one half of that standard Eisenstein series. This normalization follows directly from the $[SO]$ probability identity in the proof of Bruinier–Yang, *CM values of automorphic Green functions on orthogonal groups over totally real fields*, §4.3, Lemma 4.3, with $\dim_F V=2$ and the positive Gaussians at both real places. [Authors' text](https://people.math.wisc.edu/~tonghaiyang/Bruinier-YangFinal.pdf)

## The integral local factors

For positive $A$ represented by one of these rational spaces, unfold the norm-one integral along the rational solutions, which are one free $M^1(F)$-orbit. Normalize the finite maximal compact subgroups to have volume one and the compact infinite torus to have volume one. The coefficient of the probability genus integral is then $2/h_T$ times the finite orbital integral, where $h_T$ is the maximal-compact class number of $T=M^1$ and the two norm-one integral units are $\pm1$. Local representability implies rational representability by the quadratic Hasse norm theorem.

Here $h_T=4$. Indeed $h(F)=1$ by the Minkowski bound. Its full unit group is generated by $-1$ and $\epsilon=2+\sqrt3$. The quartic CM field has roots of unity $\{\pm1\}$ and CM unit index one. Otherwise a nonreal unit has quotient $-1$ by its conjugate and its square is $-\epsilon^j$. For even $j$ this would put $i$ in $M$; for odd $j$ it would put $\sqrt{-2}$ in $M$ since $\epsilon=(1+\sqrt3)^2/2$. Neither imaginary field is a subfield. The identity $\zeta_M=\zeta_k\zeta_{k'}\zeta_F/\zeta_{\mathbb Q}^2$ at zero, with $R_M=2R_F$ and $h(k)=h(k')=4$, gives $h(M)=8$. Under $x\mapsto x/\bar x$, the maximal-compact torus class group is the quotient of $\mathrm{Cl}(M)$ by the extended ideals of $F$ and the ramified prime ideals: locally the preimage of the maximal compact means that the two ideal valuations at a split prime agree, with no condition at an inert or ramified prime. Only the two primes above 73 ramify in $M/F$ at finite places, by the three quadratic discriminants. Their product is $(\sqrt{-73})$. Each has order dividing two since its square comes from $F$, and each is nonprincipal because its norm to $k$ is the ramified prime above 73, also the class of the nonprincipal ramified prime above 3. This proves the claim. In $\mathcal E$ the outside coefficient factor for each representing class of spaces is therefore $\frac12(2/4)=1/4$.

At each rational odd $l\ne73$, the two maximal quadratic integer orders tensor to the maximal order of $M$ locally, since at most one quadratic extension ramifies. Both orders act integrally on $O_{H,l}$, making it an invertible local $O_M$-ideal $I$ in the chosen basis. The determinant bilinear form $\operatorname{Trd}(\bar x y)$ on $M_2(\mathbb Z_l)$ is unimodular. Expressing it as a field trace gives
$$
             C_0 I\bar I=\mathfrak d_F^{-1}O_{M,l},
$$
since the relative different of $M/F$ is a unit here. On the other space the change by the local prime above seven in the test changes the ideal by its inverse, and $\delta$ changes by seven. Their norm ideals cancel, including at seven. At a place $v$ of $F$ with $l\ne2,73$, write $h=v(A\mathfrak d_F)$. Negative $h$ gives zero. An unramified inert place requires even $h$ and then gives one. A split place gives $h+1$, since the two integer valuations summing to $h$ give that many cosets of the maximal compact in $F_v^\times$. These statements include the place over 3.

At 73 choose $s^2=3$ in $\mathbb Z_{73}^\times$ and set $L=\mathbb Q_{73}(\theta)$, $\theta^2=-73$. In two integral bases $J/s$ and $J'$ both act by multiplication by $\theta$. Thus every rational matrix is $z\mapsto c z+d\bar z$ on $L$, and it is integral exactly when
$$
                  c+d\in O_L,\qquad \theta(c-d)\in O_L .
$$
The two components of its Hilbert norm are a common fixed unit times $(N c,-N d)$ in the specified bases, up to their order; the other genus multiplies both by seven. Integral $c,d$ give orbital factor one. The only remaining possibility is that both have $L$-valuation $-1$ with the two residues of $\theta c,\theta d$ opposite. On the integral-trace shell the squares of these residues coincide already, by the determinant formula. Each $L^1$ reduces onto exactly $\{\pm1\}$, and the two local norm-one signs vary independently. The coupled orbital factor is consequently $1/2$. Deeper negative valuations give zero.

At two let $v^2=73$, $v=3\bmod32$, and put $o=(-1+J/v)/2$, $i'=J'/v$ in their left and right actions. Then $O_{M,2}=\mathbb Z_2[o,i']$, $o^2+o+1=0$, $(i')^2=-1$, and $\sqrt3=(2o+1)i'$. The map from this order to $O_{H,2}$ obtained by applying it to $1$ is a lattice isomorphism. Indeed $1+i'$ is a uniformizer acting on the right with image the maximal quaternion ideal, and the left unramified $o$ generates its residue field of order four. Nakayama's lemma gives the assertion and both ranks are four. In particular the test is supported on the units in this field coordinate.

For $y$ in that unit group write $N_{M/F}(y)=r+s\sqrt3$. The actual dyadic matrix coefficient depends on $(r,s)$ modulo four as follows:
$$
 \begin{array}{c|rrrrrrrr}
 (r,s)&(1,0)&(3,0)&(2,3)&(2,1)&(0,3)&(1,2)&(0,1)&(3,2)\\\hline
 \Phi_2(y)&-1&-1&-1&-1&1&1&1&1 .
 \end{array}
$$
Here is a finite enumeration using only Hurwitz multiplication, also specifying how to reproduce the signs. Write $V$ in the order $(0,i,j,k_H,e,e+i,e+j,e+k_H)$, $e=(1+i+j+k_H)/2$, and put $b_t=1+2t$. For a unit $x$, define $p_x(t)$ by testing the eight $u$ for $b_t x\bar b_u\equiv h\pmod{4O_H}$ for some one of the 24 Hurwitz units $h$. Central odd units in this congruence are already accounted for by the two signs. Exactly one $u$ works. In zero-based indexing $p_o=(3,1,0,2,6,4,5,7)$, so the marked entries of $w$ are $1,7$. For $a,b,c,d=0,1,2,3$ form $y=a+bo+ci'+do i'$ and $x=a+bo_H+ci'_H+do_Hi'_H$ in the quaternion realization. Discard $y$ of nonunit norm, and tally $\frac14\sum_t w(t)w'(p_x(t))$ by $N_{M/F}y\bmod4$. For the doubled quaternion coordinates of $o_H,i'_H$ one may use $(-1,143,77,11)$ and $(0,176,66,0)$ respectively, representing $1/v$ by $11\bmod32$. Each column above contains 24 units all with the indicated entry. Equivalently, for $P=a+bo$, $Q=c+do$ the norm is $P\bar P+Q\bar Q+(Q\bar P-P\bar Q)i'$. Reduction modulo four suffices since the lattice map is integral and the old functions are fixed by $1+4O_{H,2}$.

The table is exactly $-\chi_8(r^2-3s^2)$. Since $2N_F C_0=181/15987=7\bmod8$, the two-adic contribution for a represented coefficient $A$ is
$$
        -\chi_8(2N_F A)\,\mathbf1_{v_{(1+\sqrt3)}(A)=-1}.
$$
The factor seven on the other genus contributes its odd square inside the rational norm.

## The rational divisor sum on the trace-$q$ shell

Write
$$
 A_b=(73q\sqrt3+b)/(146\sqrt3),\qquad L=3(73q)^2-b^2 .
$$
The realized Fourier indices have this form with $b$ integral, by the integral pure-quaternion trace pairing, or by the local lattice conditions. Total positivity gives $|b|<73\sqrt3 q$. The dyadic support forces $b$ odd, and its signed factor becomes $+\chi_8(L/2)=\chi_8(qb)$: $2N_F A_b=L/(6\cdot73^2)$, while for odd $x,y$ the Kronecker character of $(3x^2-y^2)/2$ is $\chi_8(xy)$. The latter equality follows by reducing the squares modulo sixteen. If $q\mid b$, $A_b$ has positive valuations at both primes over $q$ and one of them has valuation one since the trace is $q$. Both primes are inert in $M/F$, so that coefficient is zero. Equivalently no Hurwitz element of determinant $q$ can vanish as a matrix modulo $q$.

Away from $2,73$ the relevant integral ideal has the same valuations as $73\mathfrak d_F A_b=(73q\sqrt3+b)$. Any odd prime $l\ne3,73$ of $L$ has $(3/l)=1$ because $q\nmid b$ and $l\nmid73q$. It consequently contributes at just one of the two primes of $F$ above $l$. Splitting there in $M/F$ is given by $(-292/l)$. The same character is $-1$ at $3$, where the rational norm valuation is the single $F$-valuation. Thus the product of all the good orbital factors, with their representability conditions, is exactly $H(d_b)$.

At $73$ the two original spaces have different norm classes at both places because seven is a nonsquare. In the coordinate $y$ the test for a class $\delta$ is that the unit parts of
$$
  {b\pm73q s\over \delta(-125\pm73s)}
$$
are both squares modulo 73: in the ramified local field the norm of the uniformizer is $73$ itself. For $73\nmid b$ the two residue tests agree, exactly one space is selected, and the common simple-pole orbital factor is $1/2$. For $73\mid b$ both branch coordinates are integral. The two residue signs agree exactly when the unit part of $L$ is a square. Indeed the denominator product has square unit residue $125^2$ and $-1$ is a square at 73. In this case exactly one space contributes with integral orbital factor one; otherwise neither does. Together with the global factor $1/4$ we obtain, for each permitted signed $b$,
$$
                         8c(A_b)=\chi_8(qb)s_b H(d_b)=w_{|b|}.
$$
Opposite $b$ give the same coefficient and $j_q(-b)=j_q(b)$. At the chosen prime of $F$ the residue of $A_b$ is $b/(146\sqrt3)$, and the common additive correction drops out by the exact zero sum in (2). Formula (1) follows.


## A formula in the full residue multiplicative group

The local expression can be simplified without a valuation test. For every permitted $b$ put
$
 N_b=(3(73q)^2-b^2)/2,\qquad
 H(N)=\sum_{e\mid N}(-292/e).
$
Then exactly
$
                    w_b=\chi_8(qb)(1+\mathbf1_{73\mid b})H(N_b).     \tag{3}
$
Indeed $d_b\equiv1\bmod4$ and is prime to $292$. If $H(d_b)\ne0$, all inert prime exponents in $d_b$ are even, so $(-292/d_b)=1$. Quadratic reciprocity and $d_b\equiv1\bmod4$ imply $(d_b/73)=1$. Since $(2/73)=1$, the unit-part square condition at $73$ is then automatic whenever $73\mid b$. If $H(d_b)=0$, changing that factor has no effect. Finally $(-292/73)=0$, so adjoining powers of $73$ to the divisor-sum argument leaves it unchanged. This proves (3), including the vanishing cases. The exclusion $q\nmid b$ remains part of the formula.

Set $T_q=\prod_b b^{3w_b}\in\mathbf F_q^\times$. One has an equality in the full group, not only its large odd quotients:
$
                              \mathcal B_q^{64}=T_q^{64}.            \tag{4}
$
Here is an integral version of the rotation computation. Choose a full discrete logarithm $\ell_q:\mathbf F_q^\times\to\mathbf Z/(q-1)$. Start the oriented double-class sum with $\ell_q(B_{A,D}(\gamma)^2)$ in place of $j_q(B_{A,D}(\gamma))$. The square removes every change of sign when passing from the 96 oriented marks to the 48 original marks; the rank-one scalar still cancels by the complete zero sum of the left class vectors. The original double-rotation sum is therefore $64\ell_q(\mathcal B_q)$. Removing the two rotations gives $24$ times the full class-shell sum, and replacing the latter by the probability class average gives the integer factor $24\cdot16=384$. These operations are performed on the integer weighted sums before reduction; no denominator is inverted in $\mathbf Z/(q-1)$.

At opposite Fourier indices the square has the same logarithm, and $8c(A_b)=w_b$. Thus the same double sum is
$
 384\sum_b^{\mathrm{signed}}c(A_b)\ell_q(A_{\mathfrak q}^2)
       =192\sum_{b>0}w_b\ell_q(b)
       =64\ell_q(T_q).
$
The common residue factor $146\sqrt3$ drops out by the integer equality $\sum_b w_b=0$. This proves (4). In particular
$
 \operatorname{ord}(T_q)\le64\,\operatorname{ord}(\mathcal B_q),
 \qquad
 \operatorname{ord}(\mathcal B_q)\le64\,\operatorname{ord}(T_q).
$
The complete-order criteria of R57.109 may therefore be tested on this explicitly given integer divisor product, with a fixed factor 64 in any numerical threshold. No growth assertion follows merely from (3) or (4).


For independent finite checks, the positive-$b$ product $\prod b^{3w_b}$ is $720\bmod1069$ and $2231\bmod2293$, in agreement with the entire four-colour products at these samples. At $q=1321$ it is $636=-685\bmod1321$, which gives the same odd angular coordinates as the original $685$. These congruences do not assert an equality of the unrestricted even components. The new rational divisor formula still contains a signed sum depending on $q$. An unbounded supply of nonzero original angular coordinates, or an equality with the marked elliptic Miller evaluation, requires further arithmetic input.


## Review of the actual normalization

The root read the entire double-class transport and the local calculations above, and checked the probability normalization against the authors' published Siegel--Weil proof in Bruinier--Yang, Lemma 4.3, pages 16--17. Independent trial factorization of (3), compared against direct enumeration of all original quaternionic rows and all 48 marks, gave $(q,\mathcal B_q,T_q)=(13,1,1),(157,75,75),(229,44,44)$ with zero integer sum of the weights in each case. These finite checks only verify normalization. The proof of the infinite family of identities is the complete class transport and local orbital calculation; the original nonvanishing requirement remains open.

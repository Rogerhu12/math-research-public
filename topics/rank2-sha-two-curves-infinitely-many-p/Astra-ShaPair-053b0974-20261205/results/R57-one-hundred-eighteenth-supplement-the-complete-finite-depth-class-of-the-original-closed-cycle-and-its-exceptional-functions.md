# The complete finite-depth class of the original closed cycle and its four exceptional functions

Let $k=\mathbf F_q$ at a good split Gaussian auxiliary prime for the model of R57.103. Fix the indicated square root of $-1$ and the primary Gaussian prime $\pi$ with $q=\pi\bar\pi$ and geometric Frobenius eigenvalues $-\pi,-\bar\pi$ on $H^1(\bar E)$. Here $E=E_{219}$, $A=E^2$, and $d=219$. Use a study prime $p>2$, $m=p^a$ with $a\ge1$ and $m\mid q-1$. Impose the generic condition that the reduction of $\pi$ at a chosen $p$-adic Gaussian place is different from both $1$ and $-1$. This condition is the same at the conjugate place. Write $R=\mathbf Z/m$ and $U_m=k^\times/(k^\times)^m$, an $R$-module written multiplicatively. All four marked points below are distinct and smooth; as in the source, fixed bad reductions of the physical data are omitted.

Put $D_1=h_{1,0}^*(O)$, $D_2=h_{0,1}^*(O)$ and
$$
 C=h_{1,1}^*(O)-D_1-D_2,\qquad D=h_{1,i}^*(O)-D_1-D_2,
 \qquad h_{u,v}(z,y)=uz+vy .
$$
Divisor times constant unit, using the natural product in higher Chow groups, gives a canonical isomorphism
$$
 \operatorname{NS}(A)\otimes U_m
       \ \xrightarrow{\ \sim\ }\ \operatorname{CH}^2(A,1)/m
       \ \xrightarrow{\ \sim\ }\ H^3_{\mathrm{et}}(A,\mu_m^{\otimes2}).       \tag{1}
$$
The four displayed divisor classes have specified representatives over $k$. In the ordered basis $D_1,D_2,C,D$, the coordinates of the actual specialization of the closed cycle $\Xi$ of R57.103 are
$$
             (2^{-1},\ (2d)^{-2},\ 2d^2,\ 2d^2)\quad\text{in }U_m^4.
                                                                         \tag{2}
$$
In particular its order is exactly $\operatorname{lcm}(\operatorname{ord}_{U_m}2,\operatorname{ord}_{U_m}219)$. These are orders in the indicated quotient at the specified tame depth.

## The absolute group at every tame depth

We use the finite-coefficient comparison in Voevodsky, *On motivic cohomology with $\mathbf Z/l$-coefficients*, Annals of Mathematics 174 (2011), p. 437, Theorem 6.17. For a smooth scheme, apply the pointed statement to the scheme with a disjoint basepoint. In cohomological degree one greater than the weight the comparison with étale motivic cohomology is injective, for every finite modulus. The identification of the étale complex $\mathbf Z/m(2)$ with $\mu_m^{\otimes2}$ for $m$ invertible in the field is Theorem 10.3 in Mazza, Voevodsky and Weibel, *Lecture Notes on Motivic Cohomology*, Clay Mathematics Monographs 2. The coefficient triangle first injects $H^3_M(A,\mathbf Z(2))/m$ into $H^3_M(A,\mathbf Z/m(2))$. For smooth varieties, $H^3_M(A,\mathbf Z(2))=\operatorname{CH}^2(A,1)$. Thus the second arrow in (1) is injective before making any computation on this surface. [Voevodsky, Theorems 6.16–6.18](https://annals.math.princeton.edu/2011/174-1/p11) and [Mazza–Voevodsky–Weibel, Lecture 10](https://www.claymath.org/resource/lecture-notes-on-motivic-cohomology/).

We compute its target integrally modulo $m$. One may extend coefficients faithfully and unramifiedly to contain $i$. Put $z=\pi\bmod p$. As $q\equiv1\bmod m$, the two reductions $z,z^{-1}$ differ. The two Gaussian eigenspaces, each of rank two on $A$, therefore split over the extended integer coefficients by the Frobenius projectors. Exterior powers give on $H^2(\bar A,R(2))$ the eigenvalues
$$
   \pi^2/q^2,\qquad q^{-1}\ \text{with multiplicity four},\qquad \bar\pi^2/q^2.
$$
On $H^3(\bar A,R(2))$ they are $-\pi/q$ and $-\bar\pi/q$, each twice. We use geometric Frobenius for these eigenvalues. The same invariant and coinvariant computations result with its inverse. There are no invariants in the latter group. In the former group Frobenius minus one is invertible off the middle summand, and is zero on it modulo $m$. The finite field has $p$-cohomological dimension one. Consequently Hochschild–Serre identifies $H^3_{\mathrm{et}}(A,R(2))$ with $H^1(k,H^2(\bar A,R(2)))$, of rank four over $R$.

Here is the identification with specific integral classes. The geometric endomorphism ring of this ordinary Gaussian elliptic curve is $\mathbf Z[i]$: it contains that maximal quadratic order and its geometric endomorphism algebra is imaginary quadratic. The Gaussian endomorphisms are defined over $k$. The product principal polarization identifies the geometric Néron–Severi lattice with integral Hermitian matrices of size two over $\mathbf Z[i]$. Equivalently the two coordinate classes and the real and imaginary mixed classes above have intersection Gram matrix
$$
         \begin{pmatrix}0&1\\1&0\end{pmatrix}\ \oplus\
          \begin{pmatrix}-2&0\\0&-2\end{pmatrix}.
$$
The intersections can also be computed directly: the degree of the common kernel of two independent Gaussian rows is the norm of their determinant, and each individual fibre has self-intersection zero. The Gram determinant is $-4$. Thus the Chern classes of these four rational divisors span a direct summand integrally at every odd study prime, of the full rank of the middle Frobenius summand. As the intersection pairing is invertible there, they span it at every depth. Cup product of these classes with $H^1(k,\mu_m)=U_m$ fills $H^1(k,H^2(\bar A,R(2)))$. These products are the cycle classes of the four divisors times constant units. The argument descends from the unramified coefficient extension. A divisor algebraically equivalent to zero contributes zero here: its geometric Chern class is zero modulo $m$ and its remaining class is in Hochschild–Serre filtration one; cupping with a field unit puts the result in the zero filtration two. This proves (1), including independence from the representatives. The proof uses only this finite coefficient range.

Intersect a divisor-times-unit with a second divisor and push down to $k$. This raises the unit to the intersection number. The same proper evaluation on $\Xi$ is the signed product of functions in the defining chain. R57.103, equations (1)–(3), computes the evaluations on $D_1,D_2,h_{1,1}^*(O),h_{1,i}^*(O)$ of proper representatives as
$$
 c_{1,0}=-1/(4d^2),\quad c_{0,1}=-1/2,\quad
 c_{1,1}=c_{1,i}=-1/(32d^6).
$$
The evaluations on both $C,D$ are $c_*=-1/(4d^4)$. Inverting the Gram matrix gives the coordinates $(c_{0,1},c_{1,0},c_*^{-1/2},c_*^{-1/2})$, where division by two is the unique such operation in $U_m$. The signs are trivial in this odd-order group, giving (2). Its first two entries generate the same subgroup of $U_m$ as $2,d$, since $2$ is invertible as an exponent. The other two entries belong to that subgroup. This proves the order assertion.

## The four marked blowups

Use the functions and parametrizations of the exact chain
$$
 \Xi=(X,x(z))-(j_0E,x(T)-d)-((0,R_0)+j_0E,x(T)-d),\qquad
       j_0(T)=((1+i)T,T),\quad R_0=T_0-Q .
$$
The four centers are $x_1=(O,O)$, $x_2=(O,R_0)$, $x_3=g_0=(T_0,T_+)$, $x_4=g_0+(O,R_0)$. Write $\rho:\widetilde A\to A$ for their blowup and $E_i$ for its exceptional lines. Then
$$
 \operatorname{CH}^2(\widetilde A,1)/m=
       \rho^*\operatorname{CH}^2(A,1)/m\ \oplus\
       \bigoplus_{i=1}^4 (E_i,U_m).                                \tag{3}
$$
For example, this follows with the same finite-coefficient proof. Proper base change for the blowup adds one copy of $R(1)$ in geometric cohomological degree two at each rational center after twisting by two. The exceptional divisor maps split these copies: its own normal bundle on each $\mathbf P^1$ is $\mathcal O(-1)$. This adds precisely the four field-unit summands to degree three over $k$, and all four are represented by the exceptional divisor times its constant. The same comparison injection and the decomposable lifts prove (3). The pullback $\rho^*\Xi$ has zero exceptional components. Its proper evaluation against $E_i$ is $1$ by the projection formula. Equivalently its restriction factors through $\operatorname{CH}^2(\operatorname{Spec}k,1)=0$. All statements so far are absolute.

There is also a concrete representative of that very pullback. Use Néron parameters $u,v$ on the two elliptic factors centered at the endpoint, both with differential one in the chosen invariant coordinates. On its exceptional line put $t=v/u$. The slope of the appropriate $j_0E$ branch is $s_J=(1+i)^{-1}$. The $X$ slopes in order are
$$
    s_1=-5/13,\qquad s_2=5/13,\qquad s_3=-5/13,\qquad s_4=5/13.
$$
Indeed the first is the differential ratio of R57.103, the deck transformation over the first coordinate sends $y$ to $R_0-y$, and translation by $g_0$ preserves both invariant differentials. We use the displayed affine coordinates when $q\ne13$, and omit any fixed bad specialization of the data. The orders of both unsigned functions on the two branches at $x_i$ are $n_i=(-2,-2,2,2)_i$. The strict transform of the signed chain has boundary $n_i([s_i]-[s_J])$ on $E_i$. The following function gives its canonical correction, with this choice of coordinates:
$$
       h_i(t)=c_i\left(\frac{t-s_J}{t-s_i}\right)^{n_i},
       \qquad (c_1,c_2,c_3,c_4)=
       \left(\frac1{2i},\frac1{2i},-i,-i\right).                  \tag{4}
$$
Adding $(E_i,h_i)$ for every $i$ therefore gives a closed chain.

To verify the constant, write the expansions of the two unsigned functions on their branches as $\alpha_Xu^{n_i}(1+O(u))$ and $\alpha_Ju^{n_i}(1+O(u))$. Choose a sufficiently ample divisor with a smooth branch at $x_i$ of slope $t=a$ different from the two branch slopes, avoiding all other centers and intersections with any other zero or pole. Such conditions can be imposed over an infinite purely transcendental extension of $k$; alternatively choose a large finite extension of degree prime to $p$ and use restriction and norm for the finite-depth assertion. Vary it in a pencil whose local equation to first order is $v-au=\epsilon$ at the center. At the two intersections tending to $x_i$ one has respectively $u=\epsilon/(s_i-a)+O(\epsilon^2)$ and $u=\epsilon/(s_J-a)+O(\epsilon^2)$. The limit of the signed product on the moving divisor is
$$
           (\alpha_X/\alpha_J)\bigl((a-s_J)/(a-s_i)\bigr)^{n_i}.
$$
All other proper intersections specialize with their usual norm multiplicities. On $\widetilde A$ the special total transform is the strict transform of the divisor plus $E_i$. The strict transform meets $E_i$ at $a$ and avoids the two branch points. Hence its evaluation on the corrected chain contributes $h_i(a)$ at this endpoint. The required equality to the moving evaluation is exactly the normalization of zero intersection with $E_i$. Starting with any closing function, multiplication by a constant $c$ changes the class by $(E_i,c)$ and changes the evaluation on $E_i$ by $c^{-1}$. There is also integral uniqueness for this specified strict chain. Its completed lift and $\rho^*\Xi$ agree away from the exceptional lines. Higher Chow localization shows that their difference is in the image of $\bigoplus_i\operatorname{CH}^1(E_i,1)=\bigoplus_i k^\times$. Intersection with each $E_i$ reads the inverse of that constant. Thus the moving calculation fixes $c_i=\alpha_X/\alpha_J$ already in $k^\times$. If the pencil was taken over a purely transcendental extension, equality of two constants descends by the injectivity of its map on units.

At a pole $x(z)\sim u^{-2}$. The parameter $w$ on the $j_0$ branch satisfies $u=(1+i)w+O(w^2)$, giving the ratio $(1+i)^{-2}=1/(2i)$. At the zeros use the exact elliptic identities $x(T_0+Z)=-d^2/x(Z)$ and $x(T_++W)-d=2d^2/(x(W)-d)$. Their leading coefficients in $u$ are $-d^2$ and $2d^2/(1+i)^2$, with ratio $-i$. This proves (4).

For two distinct directions avoiding the divisor of $h_i$, its ratio is the $n_i$-th power of the cross ratio with $s_J,s_i$. This ratio survives the zero absolute exceptional coordinate. Equality $s_i=s_J$ can occur in these affine charts only above $89$ or $349$, by taking the Gaussian norms of $13(1-i)\mp10$ away from two. In a first blowup with coincident slopes (4) is the displayed constant; a calculation along their common direction requires the higher jets at that infinitely near point, beginning with a further blowup if the two branches must be separated. In the translated additive coordinates through degree two, $du/dr=-3r/(2d s)$ and $dv/du=-1/r$ at $R_*$. Thus the quadratic coefficient of $v(u)$ is $-d s/(3r^3)=-219\cdot132/13^3$, with the opposite sign on the deck branch. It is a unit at both $89,349$, while the $j_0$ branch is linear in these coordinates. At an actual coincident embedding the contact order is exactly two, so a second blowup separates the branches. The auxiliary primes and directions in any actual application retain the earlier good-reduction assumptions. R57.104 treats the full signed punctured fibres at the other old marks and retains their factors $k_\beta+t_{\rm old}l_\beta$. Identifying the product of the resulting marked ratios with $C_q^{12}$, or proving the required growth of $\mathcal B_q$, still requires the evaluation of those particular moving directions.

## Reading the complete original product on the exceptional lines

The same integral calculation applies to the finite list of physical old curves in R57.104. For a root $r$ of the binary form $F_M(1,r)$ fix either old point $R=(r,s)$ above it and put $X^{(R)}=C'-X_R$, with $\psi X_R=jR$. Write $K_R=T_0-\phi_2(R)$. The choice of the lift $X_R$ leaves this curve unchanged. Its first projection has degree two. Over $z=O$ the points are $(O,O),(O,K_R)$ by the second-coordinate involution, and translation by $g_0$ gives the two points over $z=T_0$. They are distinct by the old-point conditions of R57.104. Thus
$$
 \Xi_R=(X^{(R)},x(z))-(j_0E,x(T)-d)-((O,K_R)+j_0E,x(T)-d)
$$
is a closed chain over the fixed field of definition of the marks. The local calculation of (4) applies over that field and after each indicated good reduction. It is independent of any Frobenius hypothesis over the field of all the old marks.

At the origin the slope of $X^{(R)}$ is $-1/r$ by the two invariant differentials of R57.104. Therefore the normalized exceptional function has a unique rational square root whose value on the horizontal line is one. In homogeneous tangent coordinates $(k,l)$ it is
$$
 g_R(k,l)=\frac{k+r l}{k-(1+i)l},\qquad
 g_R(k,l)^2=\frac{h_{R,O}(l/k)}{h_{R,O}(0)}.                  \tag{5}
$$
The formula on $\mathbf P^1$ covers $k=0$ as well. Both hyperelliptic lifts give the same square root. It is equivariant under conjugation of the quadratic roots. A coincident zero and pole in a rational expression are canceled first.

Write $w_{hM}=4\mathbf1_{c(M)=h}-1$. For each actual colour $h$ there are twelve labels of that colour among the 48, hence $\sum_M w_{hM}=0$. The old binary factorization gives the following identity of rational functions of the tangent:
$$
 \prod_M\prod_{F_M(1,r)=0}g_R(k,l)^{w_{hM}}
      =\frac{R_h(-l,k)}{R_h(0,1)}.                              \tag{6}
$$
Indeed $F_M(-l,k)/F_M(0,1)=\prod_r(k+r l)$. All identical denominator factors in (5) disappear from (6). In particular a column on the line $k=(1+i)l$ is evaluated on the regular combined expression. Since the old forms are anisotropic on the original auxiliary ray, (6) is regular and nonzero on every required rational direction. Forming the displayed product over the two roots separately for each $M$ descends it to $\mathbf F_q$.

For each normalized quaternion $\beta$ use its actual first-column direction $(k_\beta,l_\beta)$ after reduction. For the single Gaussian first column that reduces to zero, use the horizontal direction $(1,0)$ prescribed by the inseparable pullback in R57.102. There $R_h(1,0)=R_h(0,1)$ for every colour. Multiplying (6) over all the columns yields exactly
$$
 \mathcal B_q=R_0(0,1)^{2a}\prod_\beta
   \left(\prod_M\prod_{F_M(1,r)=0}g_R(k_\beta,l_\beta)^{w_{h(\beta)M}}\right),
      \qquad \pi=a+bi .                                         \tag{7}
$$
The constant uses the integer $a=\Re\pi$ in this formula; the depth of (1) may be any power of $p$ allowed there. Indeed the three nonzero colour counts coincide, the zero count exceeds each by $2a$, and $\prod_hR_h(0,1)=1$. Thus the fixed family of canonical exceptional functions with its horizontal normalization reads the entire marked product in the full multiplicative group. Equation (7) retains the quaternion colour of each moving direction. The absolute class of $\Xi$ in (2) and its two fixed units give no removal of those weights.

# Three fixed horizontal shells and a two-coefficient holomorphic reading of the original definite sphere

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\mathcal O_K=\mathbf Z[\omega]$, and $B=K+jK$ with $j^2=-1$, $ja=\bar a j$. Take the rational weight-two target vector $f=f_T$ of the [definite CM comparison](2026-12-09-a-definite-cm-point-and-the-quadratic-ordinary-coefficient-on-its-two-marked-sphere-sectors.md). Its character on the indicated $K^\times$ line is trivial at all old places $2,3,5$. For a split study prime $p$ use the marking $\pi\mid p$ and $\log_p p=0$. In the [rotary symmetry calculation](2026-12-09-the-rotary-symmetry-and-the-single-horizontal-sphere-for-the-definite-quadratic-coefficient.md), the original degree-two horizontal coefficient reduces, after multiplication by the unit $2\alpha^2 M_R$, to
$$
 S_{p,2}=\sum_{u\in(\mathbf Z/p^2)^\times}q_p(u)^2 f(v_{2,u}),
 \qquad q_p(u)=(u^{p-1}-1)/p\bmod p .
$$
Here $\alpha$ is the ordinary root and $M_R$ the complete rank-zero reference mass. This applies at every sufficiently large split prime with $a_p(E_{225})\ne-1$. A nonzero $S_{p,2}$ implies finiteness of the usual $p$-primary Tate–Shafarevich group of $E_{225}:y^2=x^3+225$.

On a fixed full old ray $S_{p,2}$ is the sum of two ordinary-prime Fourier coefficients of a holomorphic cusp form of weight $4p-2$ at fixed level. Both come from the same finite table. For this table there are also three fixed good shell indices and three fixed finite readings whose second difference is a nonzero multiple of $\log_p(2)^2$ for every sufficiently large split prime. We construct them using fixed polynomial insertions and, separately, two line markings at one auxiliary prime. We compute the effect of forgetting the markings.

## The finite function on a maximal order

The order $\mathcal O=\mathcal O_K+j\mathcal O_K$ has reduced discriminant three: the two trace-pairing blocks are orthogonal and have determinants of absolute value three. The algebra is ramified at three and infinity, so this order is maximal. It is norm Euclidean on both sides: approximate each complex coordinate by its nearest hexagonal lattice point, with squared error at most $1/3$ per coordinate. Division of a rational quaternion on either side gives a remainder of smaller norm. Thus every right ideal is principal. The norm is $Na+Nb$ for $q=a+jb$, and the twelve units are $\mu_6$ and $j\mu_6$.

Define $W(a,b)=f(q_{\rm old}^{-1})$ if the reduced norm is a unit at two, three and five, and put $W=0$ otherwise. Only the three old components are inserted. This is a function on the residues of $a,b$ modulo one fixed integer $D$ supported on $2,3,5$: the unit locus is clopen, inversion there is continuous and fixed normal congruences preserve the evaluation. The finitely many rational values have fixed denominators. At two the centered target transforms on the maximal compact by the sign of reduction in $\mathrm{GL}_2(\mathbf F_2)$. Thus the dependence on a unit matrix there is already through its reduction modulo two.

The table is invariant under independent rotations $(a,b)\mapsto(ua,vb)$, $u,v\in\mu_6$, simultaneous conjugation, and interchange. Left and right multiplication by a rational unit of $K$ give rotations $(u,\bar u)$ and $(u,u)$. In the old argument one action uses the trivial right target character, and the other uses rational left invariance, sphericality at the other finite places and the weight-two trivial infinity component. These rotations generate the subgroup $u/v\in\mu_3$. Conjugation by the rational $\delta$ gives $(a,b)\mapsto(a,-b)$. Its right torus character is one also on the ramified uniformizer at three, and it is a unit away from the old places. Thus it supplies the missing coset. Conjugation and multiplication by $j$ give the other symmetries: the global right old normalizer eigenvalue of $f$ is $+1$ by the rotary symmetry calculation.

At the split study prime identify $\mathcal O_p=M_2(\mathbf Z_p)$ in torus coordinates by
$$
             q\longmapsto\begin{pmatrix}a&-\bar b\\ b&\bar a\end{pmatrix}.
$$
Every primitive cyclic lattice of index $p^h$ in $\mathbf Z_p^2$ is the image of one such generator of reduced norm $p^h$, unique up to a right unit. Indeed, take the right ideal prescribed by the image lattice at $p$ and the full order elsewhere, then apply principality. Rational left invariance evaluates the original $f$ on its lattice by $W(a,b)$. This fixes the direction of the matrix and the factor twelve below.

## The holomorphic reading at the study prime

For this formula take a split prime $p=\pi\bar\pi$ with generator $\pi\equiv1\bmod D$, increased to cover all old normal congruences if necessary. These degree-one prime ideals form a positive-density ray; one can also include the CM conductor so that the rational Frobenius trace is $2$ modulo a fixed old divisor larger than three, ensuring $a_p\ne-1$. Set $k=p-1$. For $l\ge0$ put
$$
 \begin{split}
 P_k(a,b)&=a^k b^k(a^k-b^k)^2,\\
 F_{p,l}(Q)&=p^{-2}\sum_{a,b\in\mathcal O_K}
                W(a,b)(ab)^{6l}P_k(a,b)Q^{Na+Nb}.
 \end{split}                                                        \tag{1}
$$
The degree-one coefficient is zero. These are holomorphic harmonic polynomials in two complex coordinates of degree $4k+12l$. Their quaternary theta series are cusp forms of weight $2+4k+12l$ on a congruence group of fixed level. Indeed, separate the residue classes of the fixed lattice. Poisson summation at inversion transforms the Gaussian times a harmonic polynomial into the Gaussian times that polynomial with the factor of its degree. Translation acts by the quadratic form on the finite dual lattice quotient. The resulting discriminant-form action is trivial on a fixed principal group, independently of $k,l$. Every transformed coset combination has zero constant term since the harmonic polynomial has positive degree. See the [weighted theta transformation](https://people.math.harvard.edu/~elkies/M272.19/oct16.pdf). Equivalently, use the product of two binary CM theta series with exponents $(3k+6l,k+6l),(2k+6l,2k+6l),(k+6l,3k+6l)$, coefficients $1,-2,1$, and exactly the same residue matrix $W$ in all three products.

The coefficients of (1) are integral at both markings above $p$. At the chosen marking, if $a,b$ are units then each $k$th power is one modulo $p$, and the difference square supplies the two factors. If either is a nonunit its prefactor supplies at least $k$ factors. The other marking follows by conjugation. On two units, $P_k/p^2$ reduces to $(q_p(a)-q_p(b))^2$.

The original sphere satisfies
$$
             12 S_{p,2}\equiv [Q^{p^2}]F_{p,0}+[Q^p]F_{p,0}\pmod p .   \tag{2}
$$
In the norm-$p^2$ shell a multiple of the rational $p$ contributes zero. If the first column is primitive, it generates the image line modulo $p^2$. The divided polynomial evaluates its squared logarithmic residue on a unit slope and gives zero on either axial reduction. The missing case has first column zero modulo $p$. These generators are precisely $q=q'\pi$ with $q'\in\mathcal O$ of norm $p$, since the same $\pi$ divides both $a,b$. The second column is now $\bar\pi(-\bar b',\bar a')$; the common factor is a unit. Its squared logarithmic residue, including the mask, is $P_k(\bar a',\bar b')/p^2\bmod p$. If both columns had vanished, this lower reading is zero as required. The full ray ensures $W(q'\pi)=W(q')$. Simultaneous conjugation of the lower shell gives the second Fourier coefficient of (2). If desired take $p$ trivial on the finite coefficient level as well. In the usual good Hecke normalization, the right side is $[Q^1]T_p(T_p+1)F_{p,0}$, since the extra $p^{4k+1}[Q^1]F_{p,0}$ vanishes.

## Isolating a primitive coordinate product on three fixed shells

There is an old unit residue pair with $W\ne0$. To see this for the target even though $f(1)=0$, fix one sufficiently large ordinary prime of the preceding ray. The horizontal ratio squared is the product of two nonzero vertical measures in opposite directions by the rotary symmetry comparison. The vertical nonvanishing follows from positive arithmetic specialization there. Hence $f$ has a nonzero value on some finite unit-sphere vertex or a parent. Its generator has old-unit norm. Exactly one of its coordinates is even, as the norm of a nonzero residue in $\mathbf F_4$ equals one in $\mathbf F_2$. After interchange choose the first coordinate even.

Fix a nonzero element $b$ realizing the second old residue. Prescribe a finite valuation of the first coordinate at each old place consistent with its residue. Put $A=2^{d_2}\delta^{d_3}5^{d_5}$ with these valuations, $d_2>0$. Choose $a=A\lambda$ with $\lambda$ a principal generator of arbitrarily large prime norm so as to attain the prescribed first residue. Indeed, wherever it is nonzero modulo the relevant prime power, dividing the congruence by $A$ prescribes an invertible class of $\lambda$ at the remaining precision. In a zero class choose the valuation of $A$ at least the required depth. Apply the prime theorem in ray classes with class number one, excluding divisors of $2A b$. Degree-two primes have density zero. Every element of norm $NA$ is associated to $A$, because two, three and five have only one prime above them in $K$.

Take $h>0$ with $2^h\equiv1$ on the old congruences at three and five. Set
$$
 a_i=2^{hi}a,\qquad n_i=Na_i+Nb,\qquad w_*=W(a,b)\ne0,\qquad 0\le i\le2.
$$
All first coordinates remain even, so the three dyadic reductions are identical. It follows that $W(a_i,b)=w_*$ and the $n_i$ are prime to $30$. Take $N\lambda>Nb$ and $Na_i>Nb$ for all $i$.

On the shell of reduced norm $n_i$ the equation
$$
                      (a'b')^6=(a_i b)^6                             \tag{3}
$$
has precisely 72 solutions: the independent unit rotations of $(a_i,b)$ and their interchanges. Indeed (3) fixes $Na'Nb'$ and the shell fixes $Na'+Nb'$, so the two norms are the given unordered pair. Order them with the larger one first. The prime $\lambda$ dividing $a'b'$ cannot divide $b'$ of norm $Nb<N\lambda$. Then $a'/\lambda$ has norm $N(2^{hi}A)$ and is associated to $2^{hi}A$. Equation (3) implies that $b'$ is associated to $b$. All 72 solutions have the same $W$ and the two large-coordinate choices are disjoint.

Choose the fixed Lagrange polynomial $U_i(X)\in K[X]$ equal to one at $(a_i b)^6$ and zero at all other distinct values of $(a'b')^6$ on that shell. Write $F_{p,U}=\sum_l u_l F_{p,l}$ for $U=\sum_l u_l X^l$. Its terms have the explicit weights $2+4k+12l$ and fixed level. For all sufficiently large split primes, away from the fixed denominators, (3) gives
$$
   [Q^{n_i}]F_{p,U_i}=72w_* P_k(a_i,b)/p^2
                         \equiv72w_* q_p(a_i/b)^2\pmod p .             \tag{4}
$$
The equality is exact in characteristic zero by $6\mid k$ and interchange symmetry. With $\Delta_i^2 c_i=c_2-2c_1+c_0$ this gives
$$
      (72w_*)^{-1}\Delta_i^2[Q^{n_i}]F_{p,U_i}
                  \equiv2h^2q_p(2)^2\bmod p .                        \tag{5}
$$
The ray restriction was needed in (2) and is unnecessary in (4) and (5).

There is an exact logarithmic reading at every sufficiently large split $p$. In the $n_i$ shell take the second derivative at zero in $s$ of the finite sum of $\langle a'/b'\rangle^s$ on the two $\pi$-unit coordinates with weight $W(a',b')U_i((a'b')^6)$. Denote it by $L_{p,i}$. This uses the physical split embedding; changing the order of the two entries negates their logarithm and therefore fixes its square. The rotations have zero logarithm. Thus
$$
  L_{p,i}=72w_*\log_p(a_i/b)^2,\qquad
     (72w_*)^{-1}\Delta_i^2 L_{p,i}=2h^2\log_p(2)^2\ne0 .             \tag{6}
$$
The exact nonzero assertion uses that two is a $p$-adic unit of infinite multiplicative order. The residue of $(p-1)\log_p(t)/p$ is $q_p(t)$ on units. No assertion about the simultaneous residue of (5) and the splitting of $p$ is needed in (6).

## Fixed auxiliary markings in weight two

One can also extract the terms of (6) at weight two without any radial polynomial insertion. Choose a sufficiently large good auxiliary rational prime $\ell$ outside $n_0 n_1 n_2$, with an integral splitting $\mathcal O_\ell=M_2(\mathbf Z_\ell)$. Two matrices on the same shell acting identically in the projective group in characteristic zero differ only by sign: their ratio is central and rational, with reduced norm one. Exclude finitely many primes so that projectively distinct matrices on each shell remain distinct modulo $\ell$. Any pair then agrees at at most two points of $\mathbf P^1(\mathbf F_\ell)$. Choose one $x$ outside all these finite sets on the three shells, taking $\ell$ sufficiently large in advance. With $q_i=a_i+jb$ and $y_i=q_i x$, the incidence function
$$
       M_i(q)=\mathbf1_{q x=y_i\ {\rm in}\ \mathbf P^1(\mathbf F_\ell)}
$$
equals one precisely on the two generators $\pm q_i$ of its shell. Thus the complete shell sum with weight $W M_i$ has second principal logarithmic derivative $2w_*\log_p(a_i/b)^2$. Its second difference divided by $2w_*$ gives the right side of (6). These evaluations count generators, retaining the markings on both sides; division by twelve appropriate for the unmarked vertex sum of (2) is not used.

The masks occur in the actual unramified local representation $\pi_{225,\ell}$. In the compact model of its unitary principal series the level-one principal-congruence invariants on the maximal compact form the permutation space on $\mathbf P^1(\mathbf F_\ell)$. Use the probability inner product. For characteristic vectors $e_x,e_y$ of the two lines and $q$ of $\ell$-unit determinant,
$$
          (\ell+1)\langle\pi_{225,\ell}(q)e_x,e_y\rangle
                  =\mathbf1_{q x=y}.
$$
Use the permutation action in the same direction as the lattice image above, or equivalently the dual coefficient in the right-function convention. On forgetting either flag, decompose $e_x=(\ell+1)^{-1}\mathbf1+e_x^0$. Orthogonality gives the exact identity
$$
         \mathbf1_{q x=y}=(\ell+1)^{-1}
                 +(\ell+1)\langle\pi_{225,\ell}(q)e_x^0,e_y^0\rangle .
$$
The latter term belongs to the finite Steinberg summand and its mean in either flag is zero. Thus the independent nonzero (6) is now obtained at the cost of just one fixed auxiliary level and two markings. Its forgetful projection, and the original unmarked Fourier evaluation (2), retain different information. In particular membership of a kernel in a local representation does not assert that multiplying the complete quaternion sum by that kernel preserves its global $\pi_{225}$-isotypic projection. A nonvanishing transfer through that projection and the two moving indices in (2) remains open.

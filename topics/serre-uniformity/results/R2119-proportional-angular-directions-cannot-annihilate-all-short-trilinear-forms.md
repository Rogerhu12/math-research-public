# Short trilinear forms cannot all vanish along proportional angular directions

Let $K$ be imaginary quadratic of fundamental discriminant $-D$, $D\to\infty$, with class group $G$ of size $h=D^{1/2+o(1)}$. Consider distinct classes $c_i$ and balanced integral ideals $a_i$ of classes $c_i^{-1}$ with bases $(\xi_i,\eta_i)$, where $Na_i=D^{1/2+o(1)}$ and both basis lengths are at most $D^{1/2+o(1)}$. Thus the real-linear maps
$$
                  l_i:(x,y)\longmapsto \xi_i x+\eta_i y
$$
have condition numbers $D^{o(1)}$, by their areas. Their complexifications have kernel lines $z_i=(-\eta_i:\xi_i)$.

**Theorem (proved).** For fixed $m\ge36$ exclude a set of at most $D^{m/2-1/4}$ ordered class tuples, independently of the basis choices. For each triple of the $m$ rows choose any three linearly independent integral trilinear forms with coefficient sup norms at most $D^{23/100+o(1)}$, as supplied in [the trilinear form theorem](R2119-a-strict-quarter-power-saving-in-every-selected-trilinear-ideal-block.md). Let $w_i=M_i w$, $M_i\in\mathrm{PGL}_2(\mathbf Q)$, describe a common projective parameter $w$. Suppose that the changes $M_j M_i^{-1}$ send $z_i$ to $z_j$. Equivalently the rational functions
$$
                \frac{l_i(M_i w)}{\bar l_i(M_i w)}
$$
are proportional, where conjugation is on the coefficients. Then on at least $\binom m3/\binom{36}3$ triples at least one of the three chosen forms is **not identically zero** on this parameterized curve. All constants in this fraction are absolute. The matrices need have no height bound.

## 1. The integral distances

Use rational matrix representatives. There is a single rational isomorphism $l:\mathbf Q^2\to K$ and $u_i\in K^\times$ with
$$
                      l_i M_i=u_i l,
$$
because these complex linear forms have the same zero line. Let $J_i=u_i^{-1}a_i$. These fractional ideals have classes $c_i^{-1}$. Equivalently $l(M_i^{-1}\mathbf Z^2)=J_i$. The projective map from slot $i$ to slot $j$ represents the identity on the common $K$ with respect to the two lattices. Write $d_{ij}$ for the absolute determinant of the primitive integral representative of $M_j M_i^{-1}$, and $H_{ij}=\sqrt{d_{ij}}$. This is symmetric in $i,j$ by the adjugate. In ideal terms $d_{ij}$ is the norm of the primitive integral ideal obtained by rational scaling of $J_i/J_j$. Indeed the primitive representative corresponds to a rational multiplier $a$ with $aJ_i\subset J_j$ and with no rational prime dividing every matrix entry. Its determinant is the index $[J_j:aJ_i]$. All its entries have absolute value $\le H_{ij}D^{o(1)}$, since multiplication by a complex scalar is conformal and both basis changes are well conditioned.

## 2. Counting simultaneous short distances

For eight given positions, count class tuples for which some fractional ideals in the specified classes have every $H_{ij}\le D^{2/5}$. At a split rational prime $q$, choose one of the two primes above it and take the difference of the two valuations of each $J_i$, obtaining integers $t_i$. Then $v_q(d_{ij})=|t_i-t_j|$. At a ramified prime take the valuation modulo two, so the same formula holds for $t_i\in\{0,1\}$. An inert prime contributes nothing. These descriptions follow by removing the common rational content. The data modulo common translation (resp. simultaneous flip at a ramified prime) determine the fractional ideal ratios up to rational principal ideals. Hence given one class they determine all eight classes.

At each prime let $s_q=\max_i t_i-\min_i t_i$. Then $\sum_{i<j}|t_i-t_j|\ge7s_q$, since each unit cut separates a nonempty proper subset of the eight positions. It follows that
$$
               B=\prod_q q^{s_q}\le
                    \Big(\prod_{i<j}d_{ij}\Big)^{1/7}
                            \le D^{16/5}.
$$
For fixed $B$ there are at most $\prod_{q\mid B}(1+s_q)^8=D^{o(1)}$ patterns. Thus the number of these ordered eight-tuples is $\le hD^{16/5+o(1)}=D^{3.7+o(1)}$. Exclude tuples having such a subtuple in any eight positions. This costs at most $D^{m/2-1/4}$ for large $D$.

Color an edge short if $H_{ij}\le D^{2/5}$ and long otherwise. There is no short clique of size eight. Since the elementary Ramsey recursion gives $R(8,3)\le\binom{9}2=36$, each set of 36 positions contains a long triangle. Counting the 36-sets containing each such triangle gives the stated positive fraction.

## 3. The lattice of the diagonal curve

Fix three positions, denoted $1,2,3$. Let $\mathcal R\subset\mathbf Z^8$ be the lattice of integral trilinear forms $F$ with
$$
                       F(M_1 w,M_2 w,M_3 w)\equiv0.
$$
This is a rank-four saturated lattice since the substitution maps over $\mathbf Q$ onto the binary cubics. We prove
$$
               \operatorname{covol}(\mathcal R)
                         =D^{o(1)} H_{12}H_{13}H_{23},             \tag{1}
$$
where equality up to $D^{o(1)}$ is two-sided and uniform in the matrices.

Change the common parameter so that $M_1$ is the identity and clear rational denominators in each matrix. Write $\Delta_i=|\det M_i|$. Each $M_i$ has both singular values $\sqrt{\Delta_i}D^{o(1)}$ by §1. Let $T$ be the $4$ by $8$ integer substitution matrix in the monomial bases. It is the ordinary multiplication of three linear forms composed with the three coordinate changes in the tensor factors. Thus all four nonzero singular values are $(\prod_i\sqrt{\Delta_i})D^{o(1)}$, since the fixed multiplication map has bounded positive singular values on its image and both upper and inverse norms of the changes are controlled. The kernel covolume is
$$
       \frac{\sqrt{\det(TT^t)}}{[\mathbf Z^4:T\mathbf Z^8]}
                =D^{o(1)}\frac{(\prod_i\Delta_i)^2}{[\mathbf Z^4:T\mathbf Z^8]}.
$$
The formula follows by lifting a basis of the image lattice and adjoining a basis of the kernel, then projecting orthogonally as in the trilinear form theorem.

We compute the index locally. For each rational prime $q$ a single basis of the parameter lattice over $\mathbf Z_q$ simultaneously diagonalizes the three lattices of linear forms spanned by the rows of $M_i$. Indeed the duals of these row lattices are $M_i^{-1}\mathbf Z_q^2$, identified via $l$ with the local ideals $J_i$. At split primes use the two factors, at inert primes all are homothetic, and at ramified primes there are just two homothety types, a lattice and its index-$q$ sublattice. This proves the asserted simultaneous choice by taking the dual basis. Since $M_1$ is the identity the parameter basis change is unimodular. Unimodular changes in the output slots likewise preserve the index.

Let the row lattices now have diagonal exponents $(a_i',a_i'+t_i)$, ordering $t_1\le t_2\le t_3$ locally, with relabeling permitted. Then $v_q(d_{ij})=|t_i-t_j|$ by primitive scaling. The image is generated by products of the linear forms in these three lattices. The minimum exponent in the coefficient of the monomial with second-variable degree $k$ is $\sum a_i'+\sum_{j\le k} t_j$ for $0\le k\le3$, and each minimum is attained on that monomial alone. Hence
$$
 \begin{aligned}
  v_q([\mathbf Z^4:T\mathbf Z^8])
     &=4\sum a_i'+3t_1+2t_2+t_3\\
     &=2\sum v_q(\Delta_i)-(t_3-t_1)
      =2\sum v_q(\Delta_i)-\tfrac12\sum_{i<j}v_q(d_{ij}).
 \end{aligned}
$$
This proves (1), including arbitrary powers at the ramified primes.

## 4. The third successive minimum

For any pair $i,j$ the determinant of the two vectors $B_{ji}v_i,v_j$, where $B_{ji}$ is the primitive matrix of the transition, vanishes on the diagonal. Multiplying by either coordinate of the remaining slot gives two independent relations of size at most $H_{ij}D^{o(1)}$. The relations from any two different pairs together are independent. In fact their two bilinear determinants are irreducible since the matrices are nonsingular, and are nonassociate as they involve different slots. A trilinear polynomial divisible by both must vanish because the common slot would have degree at least two. Thus if the three $H$'s in increasing order are $H_1,H_2,H_3$, the largest successive minimum of $\mathcal R$ is at most $H_2D^{o(1)}$.

By (1) and the volume bound for four independent lattice vectors the product of the first three successive minima is at least $H_1 H_3 D^{-o(1)}$. On a long triangle this exceeds $D^{4/5-o(1)}$. Three independent chosen forms have product of Euclidean lengths at most $D^{69/100+o(1)}$. They cannot all lie in $\mathcal R$. This proves the theorem.

The power-small exceptional class set can be avoided in the persistent selection of the angular rank theorem. Explicitly, for a set of bad ordered eight-tuples of density at most $D^{-\delta}$, flag prefixes of length $j$ having bad completion proportion greater than $D^{-\delta(8-j)/8}$ for $j<8$, taking all bad terminal tuples as flagged. One may start with a slightly smaller $\delta$. From any unflagged prefix at most a fraction $D^{-\delta/8}$ of next choices are flagged, by averaging. Check the boundedly many ordered subtuples as rows are selected, or symmetrize first and check increasing positions. This leaves the required dense choices. The theorem treats proportional directions only. It does not assert an unconditional rank lower bound across different triples.

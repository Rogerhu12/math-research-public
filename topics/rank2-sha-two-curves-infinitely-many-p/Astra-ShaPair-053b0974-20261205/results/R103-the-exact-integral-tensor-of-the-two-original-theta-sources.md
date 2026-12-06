# R103: the exact integral tensor of the two original theta sources

**Proved intermediate result.** The original usual Selmer comparison is unchanged. The exact tensor rank and integral factors below do not prove the required principal nonvanishing.

Let $P_1=P_{137},P_2=P_{219}$ be the signed one-variable factors of the original quaternionic Jacobi sections. Our rows are fixed by $b_dP_d(z)=\partial_2^4J_d(z,0)$, with $b_{137}=32640$, $b_{219}=23040$. In particular every derivative $P_d^{(n)}(0)$ is an integer. The conclusions below concern each sufficiently large ordinary split prime, with the same labelling of the two Gaussian factors as in [R43](R43-the-two-fixed-jacobi-sources-as-signed-integral-squares.md) and [R87](R87-exact-signed-fourier-reciprocity-with-the-same-original-jacobi-section.md).

Write $W=W(\overline{\mathbf F}_p)$ and fix the same ordinary formal isomorphism $\iota:\widehat{\mathbf G}_m\longrightarrow\widehat E_1$ for both sources. Its logarithmic period $\Omega_p$ is a unit. The actual additive Amice measures $\mu_d$ have transform
$$
 \widehat\mu_d(X)=P_d(\Omega_p\log(1+X))\in W[[X]],\qquad
 \int x^n\,d\mu_d(x)=\Omega_p^nP_d^{(n)}(0).
 \tag{1}
$$
Here the composition denotes its formal expansion. Its integrality follows from the [ordinary integral sigma construction](R43-supplement-the-original-integral-sigma-measures-and-signed-moments.md): multiplication by $i$ forces the quadratic correction in the ordinary sigma to vanish. The smooth integral theta, its translates through the old quaternionic maps, and the division by the fixed $b_d$ give (1) outside fixed primes. This also fixes the arithmetic frame used in the entire argument.

Define
$$
 A=x+y,\qquad B=219x-137y,\qquad
 \nu=(A,B)_*(\mu_1\boxtimes\mu_2).
$$
This is a single measure on the full additive product. In particular its depth-$j$ table at $(a,b)$ equals
$$
 m_{137,j}\big((137a+b)/356\big)\,
 m_{219,j}\big((219a-b)/356\big),\qquad
 m_{d,j}(c)=\mu_d(c+p^j\mathbf Z_p).
 \tag{2}
$$
The divisions in (2) take place modulo $p^j$. R87 gives $\bar\pi^jm_{d,j}(c)=c_{d,p,j}P_d^{\rm op}(cS_{d,j})$ with the actual finite constants at that level, including $p\mid c$. Thus (2) retains those two constants and the full $p$-parent. One can pass between this table and the convention with factors $137,219$ in the two arguments by the indicated fixed $p$-unit changes of coordinates; (2) is the convention throughout this proof.

**Theorem.** The measure $\nu$ has tensor rank exactly 356 over $\operatorname{Frac}(W)$. It has a decomposition of length 356 over $W$ given by integral compatible marginals of one measure, for all sufficiently large ordinary split primes. The same two finite index sets work at all such primes. The actual $p$ by $p$ depth-one cell array has rank 356 after reduction modulo $p$.

**The complex section.** In uniformizing coordinates put
$$
 K(z,w)=P_1(z+219w)P_2(z-137w).
$$
The original marked period lattice is $\Lambda=\Omega_\infty\mathbf Z[i]$. In period units $\eta_1(u+iv)=(-1)^{uv}$ and $\eta_2(u+iv)=(-1)^{uv+u+v}$ are the two semicharacters. These are the multipliers computed in [the R43 fixed-polynomial and common-divisor supplement](R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md); equivalently $P_1/U^{137}$ and $P_2/(U^{219}t)$ are elliptic, where the multiplier of $t$ is $(-1)^{u+v}$. The mixed term in the pulled-back Hermitian form vanishes by $137\cdot219+219(-137)=0$. For translations by $h,k\in\mathbf Z[i]$ the mixed parity from $\eta_1(h+219k)\eta_2(h-137k)$ vanishes as well. Hence $K$ belongs to $V_z\otimes V_w$, the holomorphic section spaces of the external-product line on $E_1^2$, of respective degrees
$$
 356,\qquad 137\cdot219\cdot356.
$$
The first semicharacter is $(-1)^{u+v}$. On an elliptic curve the two spaces have dimensions equal to these degrees.

Let $\phi(z,w)=(z+219w,z-137w)$. Its kernel is $\{(137t,t):t\in E_1[356]\}$. The pullback $\phi^*(P_1\boxtimes P_2)$ is fixed under the induced kernel linearization. The operator for $(137t,t)$ factors into the two magnetic translations on the external-product line, up to an irrelevant common scalar. Thus the image of the contraction $V_w^\vee\longrightarrow V_z$ is nonzero and stable under the operators on $V_z$ belonging to every $137t\in E_1[356]$. These exhaust $E_1[356]$. Choose a symplectic basis of the 356-torsion. Two corresponding lifts on this degree-356 line have commutator a primitive 356th root. On a nonzero stable subspace, take an eigenvector of one lift and apply the powers of the other. This produces 356 independent eigenvectors with different eigenvalues. The contraction therefore surjects onto $V_z$. Taylor jets at the origin separate each of the two finite-dimensional spaces by analytic continuation. Consequently the infinite matrix
$$
 D_{mn}=\partial_z^m\partial_w^n K(0,0)\quad(m,n\ge0)
 \tag{3}
$$
has rank 356. All its entries are integers by the product rule and the fixed signed normalization. For a section of degree $d$, vanishing of its jets through order $d$ would give more zeros than its degree, so those jets are injective. Thus one may restrict the first index to $0,\ldots,356$ and the second to $0,\ldots,137\cdot219\cdot356$. Fix the lexicographically first nonzero 356-square minor in this finite rectangle, with index sets $I,J$ and $\delta=\det D_{I,J}\ne0$.

**Compatible integral factors.** Exclude $p\mid356\delta$ and the original fixed exceptional primes. For all $m,n$ one has
$$
 \int A^mB^n\,d\nu=\Omega_p^{m+n}D_{mn}.
 \tag{4}
$$
In particular the matrix $L=(\Omega_p^{i+j}D_{ij})_{i\in I,j\in J}$ is invertible over $W$. Form the bounded integral measures
$$
 U_j(f)=\int f(A)B^j\,d\nu,\qquad
 V_i(h)=\int A^i h(B)\,d\nu\qquad (j\in J,\ i\in I).
$$
Then on the entire product one has the exact identity
$$
 \nu=\sum_{j\in J}U_j\boxtimes
           \left(\sum_{i\in I}(L^{-1})_{ji}V_i\right).
 \tag{5}
$$
Indeed all mixed monomial moments agree by (3), (4) and the pivot formula for a matrix of rank 356. Rational polynomials approximate characteristic functions of clopen subsets in each variable uniformly, by the binomial expansion of continuous functions on $\mathbf Z_p$. Since both sides are bounded, equality extends to every clopen rectangle and therefore to measures. Conversely the unit minor $L$ forces the rank in (5) to be at least 356. After reducing its entries modulo $p$ the monomial tests in $L$ depend only on the two residues modulo $p$. This forces the reduced depth-one table to have rank at least 356, and (5) bounds its rank from above.

The span of the $U_j$ is exactly the lattice of integral measures in its rational span: evaluation against $A^i$, $i\in I$, is an isomorphism from this span over $W$ to $W^{356}$ by (4). The same holds on the second axis. In particular the original annulus normalization is compatible with the lattices. If $\rho=\pi/\bar\pi$ and $D_\rho(\sigma)(C)=\sigma(\rho C)$, the original cone identity on each $\mu_d$ gives
$$
 (D_\rho\otimes D_\rho)\nu=\epsilon_{137}\epsilon_{219}\bar\pi^{-2}\nu,\qquad
 \epsilon_d=(p/d).
 \tag{6}
$$
Here $\ell=(A,B)$ commutes with scalar $\rho$ and belongs to $\mathrm{GL}_2(\mathbf Z_p)$. Since the right side has full tensor rank in the two rational spans, both spans are preserved isomorphically by $D_\rho$. Integrality and saturation give integral matrices for the two restrictions. In lattice bases realizing (5) their product, up to transposition, is the scalar in (6), a unit. Both matrices therefore have unit determinant.

**Original principal weights.** Let $h(x)=\log\langle x\rangle/\log(1+p)$ on $\mathbf Z_p^\times$, with the full tame projection understood. The original $M'_d(0)=\int_{\mathbf Z_p^\times} h(x)\,d\mu_d(x)$ occurs in (5) with the explicit test
$$
 \int_{137A+B\in\mathbf Z_p^\times}
      h\big((137A+B)/356\big)(219A-B)^4\,d\nu
       =356^4\Omega_p^4 P_{219}^{(4)}(0)M'_{137}(0).
 \tag{7}
$$
Interchanging the two inverse linear forms gives $356^4\Omega_p^4P_{137}^{(4)}(0)M'_{219}(0)$. These follow by recovering $(x,y)$ on the complete product. In contrast, a ratio test on $A,B\in\mathbf Z_p^\times$ factors into multiplicative transforms of the marginal factors in (5). Relating that test to the principal periods on the original torus requires the specific projection at the old places and the original parent stabilization, as in the [fixed-place translate theorem](R100-supplement-all-fixed-place-translates-of-the-original-signed-toric-measure.md). Formula (7) alone imposes no vanishing on that different test.
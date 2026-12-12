# A purely vertical orbit from odd scalar gluing

Let $E/\mathbf Q$ be non-CM with actual exceptional prime $p>37$ and imaginary quadratic Cartan field $K$. Take the following **fixed small prime** according to the residue of $p$.
$$
 \begin{array}{c|cccc}
    p\bmod8&1&3&5&7\\ \hline
          f&7&17&3&5
 \end{array}
 \qquad n=fp .
$$
Work over $K$ with the original elliptic curve in all three slots.

**Theorem (proved).** There are $p^{1/2+o(1)}$ distinct even integers $r$ with $\sqrt p/50<r\le\sqrt p/25$ and the following data for each $r$.

* An even positive integral binary Gram matrix $M$ of determinant $n$ and minimum $r$, with
$$
       M=\begin{pmatrix}r&nb\\nb&nc\end{pmatrix},\qquad rc-nb^2=1 .
$$
* A principal polarization on each of a conjugate pair of quotients of $E^3$ by graphs of order $n^2$, pulling back to $\operatorname{diag}(M,n)$. The graph map on $E[f]$ is the same scalar in both, while the two maps on $E[p]$ are opposite trace-zero rotations.
* A canonical set of three even characteristics on each quotient, permuted over $K$. In compatible Tate charts their upper bits are $0,0,e_0$ with $e_0$ the pure vertical generator. The period quadratic phases agree in their pure terms and differ in the mixed term, as specified in (5) below.

This differs from the rational $2p$ construction in allowing both the graph and its polarization to be defined over $K$. We count distinct minimum parameters and do not need a count of isomorphism classes of the resulting threefolds.

## 1. Producing the binary matrices

Put $R=\sqrt p/100$. We need $r=2m$, $R<m\le2R$, $(m,2fp)=1$, with a root of $-fp$ modulo $m$ and
$$
                (r/f)=(-1/f),\qquad (r/p)=-1 .                   \tag{1}
$$
The table gives $n\equiv3\bmod4$ and $(2/n)=-(-1/f)$. For odd $m$ the fundamental character $\chi=\chi_{-fp}$ satisfies $\chi(m)=(m/f)(m/p)$ by quadratic reciprocity. Thus it suffices to take primitive ideal norms of the maximal order of discriminant $-fp$, coprime to $2f$, with $(m/f)=(-2/f)$. Indeed each prime divisor then splits, $(m/p)=(m/f)$, and the displayed table gives (1). A square root modulo each prime power exists by lifting.

For completeness the number of such primitive ideals counted with multiplicities is $\gg R L(1,\chi)$ for large $p$. On integers coprime to $2f$ begin with $a=1*\chi$. For $p^{3/8}\le Y\le2R$ we have
$$
 \sum_{\substack{m\le Y\\(m,2f)=1}}a(m)
    =C_f L(1,\chi)Y+O(Yp^{-\eta}),\qquad
 \sum_{\substack{m\le Y\\(m,2f)=1}}(m/f)a(m)=O(Yp^{-\eta})           \tag{2}
$$
for an absolute $\eta>0$, with $C_f=\prod_{l\mid2f}(1-1/l)(1-\chi(l)/l)$ bounded below. Here and below $l$ ranges over primes in such products. To check this, restrict both convolution variables to the indicated coprimality. In the first sum cut the $\chi$ variable at $p^{5/16}$, summing the first variable by its density with $O(1)$ remainder below the cut. Above the cut sum $\chi$ first and bound both endpoint sums by the Burgess estimate with a fixed power margin. Partial summation extends the truncated harmonic character sum to infinity with power-saving error. The same proof for the second convolution uses the periodic zero-mean character $(\cdot/f)$ in the first variable and $(\cdot/p)$ in the second. In both applications one can separate residue classes modulo $2f$ and use translated intervals for the prime-modulus character as in [the odd progression argument](R2119-all-height-rank-over-the-cartan-field-from-one-small-split-prime-of-the-polarization-discriminant.md), using D. A. Burgess, [*On character sums and L-series II* (1963)](https://doi.org/10.1112/plms/s3-13.1.524). The harmonic series cost from the hyperbola is absorbed by reducing $\eta$.

Removing rational content by Möbius inversion as in [the short-minimum count](R2119-many-even-minima-and-long-free-theta-depths-in-the-actual-negative-genus.md) multiplies the main term on $(R,2R]$ by $\prod_{l\nmid2f}(1-l^{-2})$. Use (2) for contents up to $p^{1/32}$ and the divisor bound summed over the remaining contents, costing $O(Rp^{-1/32}\log p)$. Taking half the unsigned count plus the appropriate signed half proves the estimate by Siegel's lower bound. Each multiplicity is $p^{o(1)}$, giving the asserted number of distinct $r$.

Take a root $s$ modulo $m$, making it odd and choosing $|s|\le r/2$ by reduction modulo $2m$. Since $n\equiv3\bmod4$, the form with entries $r,s,(n+s^2)/r$ is even integral. Its shortest vectors are just the first basis vector and its negative, since square completion gives the lower bound $n/r$ on all vectors with nonzero second coordinate. Shear the second basis vector so the mixed entry is divisible by $n$, possible since $(r,n)=1$. The determinant then gives $M$ as stated. Its adjugate $B$ has the same minimum, now at $\pm(0,1)$, and every $(x,y)$ with $x\ne0$ has $B[x,y]\ge n/r$.

## 2. The two quotient polarizations

Choose $1\le\mu\le(f-1)/2$ with $r\equiv-\mu^2\bmod f$, and put $\lambda=\mu^{-1}\bmod f$. In the nonsplit Cartan algebra choose $u$ of trace zero with $u^2=c\bmod p$, possible since $c\equiv r^{-1}\bmod p$ is a nonsquare. Take
$$
 U_\pm|_{E[f]}=\lambda,\qquad U_\pm|_{E[p]}=\pm u,\qquad
 \pi_\pm:E^3\longrightarrow A_\pm=E^3/\{(0,v,U_\pm v):v\in E[n]\}.
$$
The graph lies in the kernel of the indicated pullback polarization. The alternating pairing on the graph is trivial since it is the Weil pairing raised to the exponent $c+\det U_\pm$ over each prime dividing $n$. Indeed $c\equiv-\lambda^2\bmod f$ and $\det u=-c\bmod p$. The graph has order $n^2$, the square root of the degree of the polarization. Isotropic descent therefore gives the claimed principal polarizations as in §1 of [the exact spectrum](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md). All maps and polarizations are defined over $K$, and Galois elements outside $K$ exchange the signs.

## 3. Tate coordinates

At a true pole work geometrically with a Tate parameter $Q$. The same calculation applies analytically for a small real nome. First divide out the graph at $f$. The character lattice of the resulting torus has original coordinates
$$
          \mathcal L=\{(x,y,z)\in\mathbf Z^3:y+\lambda z=0\bmod f\}.
$$
Indeed this is the annihilator of the angular kernel. More explicitly, the matrix with rows any basis of this lattice has determinant $\pm f$, and modulo $f$ its kernel is the indicated scalar line. Its map on elliptic cubes has exactly this full $f$-graph as kernel. Thus the intermediate variety is an elliptic cube. The remaining $p$-graph meets the angular $p$-torsion trivially, since $u$ has no eigenline. Choose the following character basis in $\mathcal L$,
$$
 e_0=(0,0,f),\qquad e_1=(0,1,z_1),\qquad e_2=(1,0,0),
 \qquad z_1\equiv-\mu\bmod f,\quad z_1\equiv0\bmod2 .
$$
Take $|z_1|<f$. Let $G$ be the matrix in this basis of
$$
                   G[x,y,z]=(B[x,y]+z^2)/f .                     \tag{3}
$$
It is integral since $B[x,y]\equiv r y^2\bmod f$, and $\det G=p$. If $P$ denotes the integral pullback matrix on the intermediate cube in these coordinates, then $G=pP^{-1}$ by inverting the original block matrix. The periods satisfy
$$
        \Omega_\pm=(\tau_Q G+C_\pm)/p,\qquad e(\tau_Q)=Q,\qquad
        e(x)=\exp(2\pi\mathrm i x),                               \tag{4}
$$
with integral symmetric $C_\pm$, whose entries may all be chosen divisible by eight since $p$ is odd. At a finite pole these are formal logarithms of the pairing. As in [the polarized period calculation](R2119-the-stable-graph-a-primitive-cross-ratio-and-the-common-sign-at-every-true-pole.md), the old periods are indexed by $P$ and the period indexed by any character has $p$-th power in the old periods with index vector $G$.

Write $u=\left(\begin{smallmatrix}\alpha&\beta\\\gamma&-\alpha\end{smallmatrix}\right)$ in the Tate basis $(\zeta_p,Q^{1/p})$ with $\gamma\ne0$. The matrices satisfy in original character coordinates
$$
          C_\pm[x,y,z]\equiv
           \frac{\alpha(r y^2+z^2)\ \pm 2yz}{f\gamma}\pmod p.       \tag{5}
$$
Indeed to compute the $p$-torsion period in original point coordinates, invert the intermediate change of basis modulo $p$. Its valuation vector modulo $p$ becomes $(0,ry/f,z/f)$, by (3) or by $p\operatorname{diag}(M,n)^{-1}$. Its angular entries in slots two and three must be
$$
               \frac{\alpha r y\pm z}{f\gamma},
               \qquad \frac{\alpha z\pm y}{f\gamma},
$$
respectively. Applying $\pm u$ to the second point gives the third, since $rc\equiv1\bmod p$. This point is unique by angular transversality. Evaluating the character proves (5).

## 4. The canonical three even marks

Identify two-torsion using the odd isogeny from the intermediate cube. The multiplicity space has pairing matrix $P\bmod2=G^{-1}\bmod2$. The characteristic vector of this pairing is the unique vector $w$ with $b(w,x)=b(x,x)$ for every $x$. Under an isometry to the three-dimensional dot product, as in [the binary marking proof](R2119-one-rational-bitangent-and-the-full-bitangent-field-on-every-actual-quartic.md), it becomes $(1,1,1)$. The canonical odd refinement given by the sum of the three odd elliptic refinements is independent of that isometry because every orthogonal transformation is a coordinate permutation. Translate this refinement by $a\otimes w$ for each nonzero $a\in E[2]$. In a dot basis the triples are $(a,a,a)$, hence even, and they are permuted as a set by Galois. They correspond under conjugation between signs.

In our basis $G\bmod2$ is block diagonal with entry one on $e_0$ and a nonsingular alternating binary block, since $B$ is even and $z_1$ even. The same holds for $P$. Thus $w=e_0$ in column coordinates. On both angular half-periods and complementary half-periods the base odd refinement has functional given by the diagonal of $P$, namely $e_0$. Indeed a half-period $\Omega_\pm d/2$ equals $p\Omega_\pm d/2$ modulo periods, and this is the old half-period $\tau_Q Gd/2$ up to an integral angular shift by the even choice of $C_\pm$. The complementary functional in period coordinates is therefore $G^t e_0=e_0\bmod2$. Translation by the three indicated torsion points toggles the corresponding bits independently. In the convention $[\alpha',\beta']$ of the period calculation the even marks are exactly
$$
                     [0,0],\qquad [0,e_0],\qquad [e_0,0].
$$
In particular the binary indices are integral for all three. This is the pure vertical property.

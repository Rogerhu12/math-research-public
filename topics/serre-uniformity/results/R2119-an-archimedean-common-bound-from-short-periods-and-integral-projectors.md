# Archimedean common mass for different free rows and columns

**Theorem (proved).** Fix any retained profile of [the swapped-ratio theorem](R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md) and the free labels of [the finite common valuation theorem](R2119-a-linear-common-mass-bound-for-free-marks-with-different-repeated-and-singleton-labels.md), with binary minimum $r\ge40$. If $m,m'$ have different rows and different columns, then uniformly at the archimedean place of an actual pair,
$$
 \min\{\log^+|W_m|^{-1},\log^+|W_{m'}|^{-1}\}
                         \ll p/\sqrt r+\log(2p).                  \tag{1}
$$
Here the theta functions are normalized by the elliptic discriminant as in [the individual evaluation theorem](R2119-thirty-six-individual-finite-theta-null-masses-over-the-original-bitangent-field.md). The proof also applies to the analogous real or complex marked elliptic sources for which the large-$Y$ Fourier estimates apply in their cusp charts. Together with [the all-finite estimate](R2119-linear-finite-common-mass-including-two-and-the-original-coefficient-prime.md) this gives $O(p)$ for the full common mass, including infinity and the degree primes.

## 1. The period systole

Take the source elliptic period $t=x+iY$ in the standard domain; $Y\ge\sqrt3/2$ and $|x|\le1/2$. If $Y\gg p$ with sufficiently large absolute constant, the individual evaluation theorem’s Fourier lower bounds for the leading short-coordinate elliptic coefficient and exponential tail, applied separately to each mark, give
$$
   \log |W_m|\ge 2\log|Q|^{-1}-C\log|Q|^{-1}/r-O(Y/p+\log p).
$$
Alternatively use its exact three-term long quadratic minima to make the constant precise. Then the maximum leading cost for the sixteenth power is at most $2(n+1+l_1+l_2) \log|Q|^{-1}/p+O(Y/p)$, whereas $n+1+l_1+l_2\ll p/r+r$ via $rt_0-s^2=2p$ in the reduced basis. The leading coefficient constant from the short theta is absolute. In particular both $W$ are bounded away from zero for the retained large minima of the swapped-ratio theorem (the excluded $p^{o(1)}$ profiles there are not reintroduced in (1)). It remains to treat $Y\ll p$.

Use source cube coordinates with polarization pullback $G=\operatorname{diag}(M,2p)$ in a reduced binary basis, $\det M=2p$. Represent a cycle of the quotient $A$ by $(a+tb)/(2p)$ for $a,b\in\mathbf Z^3$. Its squared Hodge length is
$$
        \bigl((a+xb)^tG(a+xb)/Y+Y b^tGb\bigr)/(2p)^2 .
$$
Integer changes of coordinates on the cube and a fixed normalization of length affect no estimates. If the $p$-torsion residue is zero, only halves of original integral cycles occur, giving length squared $\gg r/Y$. If the $p$-residue is nonzero its binary part is nonzero since the kernel is a graph. Both $b_{12},a_{12}$ lie in the binary radical modulo $p$. For each nonzero integral vector $c$ in that radical,
$$ c^t M c=(p/2)(Mc/p)^t\operatorname{adj}(M)(Mc/p)\ge pr/2,$$
since the adjugate form is integrally isometric to $M$. If $b_{12}\ne0$ this proves a lower bound $\gg r/(pY)$ using $Y\gg1$. Otherwise $a_{12}\ne0$ proves the same bound without a mixed real part. Also $b\ne0$: a nonzero graph element with entirely horizontal residue in all source coordinates would give an invariant horizontal line for the nonsplit operator $u$. If $b_{12}\ne0$ the same binary bound gives length squared $\gg Y/p$; otherwise $b_3\ne0$ gives it from the third diagonal. Thus
$$
 \operatorname{sys}(A)^2\gg
          \min\{r/Y,\max(r/(pY),Y/p)\}\gg\sqrt r/p
 \qquad(Y\ll p).
$$
Put $S=1+\operatorname{sys}(A)^{-2}$. The systole is for the principally polarized Hodge metric on the integral homology lattice.

## 2. A fixed compactification estimate

Use one fixed neat Siegel level carrying the individual even theta sections, for instance a suitable fixed multiple of level eight, and a smooth projective toroidal compactification $T$. Write $D$ for its boundary. Give $T$ any smooth projective metric. The theta sections extend in the canonical Hodge bundle; fix a smooth metric on that bundle over $T$. We use the following explicit consequence of toroidal coordinates. For an interior point of systole parameter $S$:

* its distance from $D$ is at least $c\exp(-CS)$;
* interior points at projective distance $\epsilon<c\exp(-CS)$ can be compared, trivializing homology along a short chart path, with Siegel invariant distance $O(\exp(CS)\epsilon)$;
* in smaller toroidal charts the smooth norm of a theta section is bounded by a fixed constant times its norm in the invariant Hodge metric.

Here and below constants can be enlarged between occurrences. For details of the coordinate construction see Mumford, *Hirzebruch's proportionality theorem in the non-compact case*, Invent. Math. 42 (1977), §3, and Faltings–Chai, *Degeneration of Abelian Varieties*, (1990), Ch. IV–V, on Siegel toroidal charts and canonical extensions. The relevant local estimates can be seen directly as follows. Around a boundary point take a polydisk chart with vanishing boundary parameters $z_1,\dots,z_k$. In a symplectic basis adapted to the isotropic degenerating lattice, on a logarithmic covering the period matrix has the form
$$
       Z=Z_0(z)+(2\pi i)^{-1}\sum_{i=1}^k B_i\log z_i .
$$
The $B_i$ are nonzero positive semidefinite rational symmetric matrices, integral in a common period normalization. The bounded holomorphic part $Z_0$ extends across the boundary after choosing local lifts of the lower-genus abelian base and its extension coordinates. This is the torus-coordinate definition: boundary parameters are monomials in the exponentials of the symmetric degenerating period block. A smooth cone gives monomial coordinates, its rays give the $B_i$, and unit factors have local holomorphic logarithms. The other blocks are the lower-genus period matrix and the locally lifted abelian coordinates. The imaginary part on the common kernel of the $B_i$ stays uniformly positive on a smaller chart because it is the abelian part of the stratum. Bounded mixed blocks and sufficiently small boundary coordinates therefore give
$$
       \Im Z\succeq cI+c\sum_iB_i\log|z_i|^{-1}.
$$
Indeed reserve half of the divergent positive term to absorb the bounded mixed block by completing the square. For every $i$ choose $0\ne v_i\in\mathbf Z^3\cap\operatorname{im}B_i$. Its angular cycle has squared length $v_i^t(\Im Z)^{-1}v_i\ll 1/\log|z_i|^{-1}$. Thus each $|z_i|\ge \exp(-CS)$. On the ball of a sufficiently small constant times the minimum boundary coordinate, the derivative of these periods is $O(\exp(CS))$ and the lower bound for $\Im Z$ remains valid. The invariant Siegel metric is bounded by this estimate because it uses $(\Im Z)^{-1}$ for its two factors. The relative differential frame corresponding to the displayed periods is a frame of the canonical Hodge extension, with logarithmic torus differentials and the lower-dimensional abelian differentials. Its invariant Hodge determinant norm is proportional to $(\det\Im Z)^{1/2}$, bounded below here. This proves the smooth-norm comparison for positive Hodge weights. On compact interior subsets all the estimates are automatic. Take finitely many smaller charts, keeping their closures in the corresponding larger ones, by compactness. This proves the three assertions including at higher-codimension boundary strata.

In the source angular chart the invariant norm of the weight-eight theta section is a fixed multiple of $|\theta_m|^{16}(\det\Im\Omega)^4$. Since $\Im\Omega=YG_0/p$ with $\det G_0=p$ in [the period computation](R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre.md), $Y\ll p$, and $W_m$ is the same scalar value divided by $\Delta(t)^2$ up to the fixed angular differential factor, this norm is $\ll p^C|W_m|$ (in fact $|\Delta(t)|$ is bounded on the elliptic fundamental domain). These estimates are uniform under the fixed label changes.

Let $Z_{m,m'}$ be the common zero set on $T$. On this fixed compact variety the analytic Łojasiewicz inequality applied in finitely many local frames bounds the distance to this set by $C(\max(\|s_m\|,\|s_{m'}\|))^\alpha$ for some absolute $\alpha>0$ when the maximum is small. If the zero set is empty the maximum has a positive lower bound. There are finitely many pairs. Consequently if both $|W|$ are smaller than $\exp(-C_1(S+\log(2p)))$ for sufficiently large $C_1$, there is an **interior** point $A'$ with both theta sections zero within invariant Siegel distance $p^{-B}$ of $A$, for any prescribed absolute $B$ by increasing $C_1$. The boundary distance estimate ensures a path in the interior with the asserted homology trivialization. Both vanishings are for the same two transported labels.

## 3. Integral matrices of an approximately complex elliptic projector

At $A'$ take a principal elliptic factor odd for both marks. This exists on an elliptic-surface product because both vanishing marks are odd on the elliptic factor. On a triple product each vanishing mark is odd on a pair of factors, and any two two-element subsets of a set of three intersect. Transport its polarization-orthogonal homology projector to $A$, keeping the polarization form and the two labels fixed. Write $e$ for this rational matrix in the original cube's isogeny coordinates. The integral projector on the quotient has rank two on homology and is self-adjoint for the integral alternating polarization. Therefore the blocks of
$$
   B_0=G e
$$
are integral two-by-two matrices in the common source elliptic homology basis. Indeed the alternating form of the composite of the original graph isogeny, the projector, its polarization, and the adjoint is integral on the original lattice. Its elliptic alternating form is unimodular, so dividing out that form leaves integral blocks. These assertions use only integral symplectic homology and do not presuppose a holomorphic projector at $A$.

Let $J_t$ be the complex structure in the original elliptic basis and $J=\operatorname{diag}(J_t,J_t,J_t)$. All entries of $G,G^{-1},J_t$, and the operator norms comparing the source-coordinate Euclidean metric with the Hodge metric, are bounded by fixed powers of $p$: $Y\ll p$, $Y\gg1$, and the eigenvalues of $M$ lie between $cr$ and $Cp$. For invariant distance $\epsilon\le1$, the two positive Hodge metrics differ by a factor $1+O(\epsilon)$ as quadratic forms, and their complex structures differ by $O(\epsilon)$ in the invariant norm at $A$. This follows by moving $A$ to the identity of the Siegel symmetric space and using uniform smooth local comparison there. The projector has operator norm one at $A'$ and commutes with its complex structure. Hence every block $X$ of $B_0$ has
$$
   \|X\|\le p^C,\qquad \|XJ_t-J_t X\|\le p^C\epsilon.       \tag{2}
$$
The constants are absolute. The matrix $(X-J_tXJ_t)/2$ commutes with $J_t$ and approximates $X$ within $p^C\epsilon$. All real matrices commuting with this complex structure form the commutative algebra $\mathbf R I+\mathbf R J_t$. Thus the pairwise commutators of the integral blocks are $O(p^C\epsilon)$; for sufficiently large $B$ they are zero exactly.

Every nonscalar block $X$ then has negative discriminant. Indeed its trace-free part $X_0=X-\operatorname{tr}(X)I/2$ is within $p^C\epsilon$ of $bJ_t$ for some real $|b|\le p^C$ (conjugate to the standard complex basis to see these polynomial bounds). Thus $\det X_0=b^2+O(p^C\epsilon)$. The determinant is a multiple of $1/4$, so if it is nonpositive it is zero. In that case $|b|\ll p^C\sqrt\epsilon$, whence $X_0=0$ by half-integrality for $B$ large. For a nonscalar block choose the sign of $J_0=\pm X_0/\sqrt{\det X_0}$ giving the positive orientation on the original elliptic lattice. All the blocks commute with $J_0$ because all commute with $X$. If all blocks are scalar, use any positive elliptic complex structure, including one with CM.

Endow the same source topological elliptic lattice with $J_0$ and use its same finite-level marking and graph. In the nonscalar case this is a CM source, since the integral nonscalar $X$ commutes with its complex structure. The quotient lattice and its integral polarization are precisely the transported ones: they use just the original graph and alternating form. The orthogonal idempotent $e=G^{-1}B_0$ now commutes with the cube complex structure and gives a genuine integral holomorphic principal elliptic factor. The same two labels restrict to odd refinements on its plane, since this uses only the marked integral homology. Both even theta constants therefore vanish on this CM product.

This is impossible for labels of different rows and columns. The ordinary product argument of §2 of the finite common valuation theorem applies over $\mathbf C$: the integral projector matrices are all in the same imaginary quadratic algebra, and the quadratic order and graph test gives that all its free marks odd on the selected factor are in one row or one column if the factor is fixed by the order involution, with the same restriction for the whole product when factors are exchanged. Equivalently use [the ordinary free-orbit calculation](R2119-unequal-swapped-theta-valuations-on-ordinary-products.md) directly, whose product and two-torsion proof depends only on the endomorphism order and preserved graph lattice, not on finite characteristic. This contradiction proves (1).

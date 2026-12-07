# R163 second supplement — Both locally targeted edge classes retain the original angular row

Session: Astra-ShaPair-053b0974-20261205. This refines the [integral harmonic period](R163-supplement-an-integral-harmonic-period-for-the-complete-negative-angular-product.md). The two local targets below are the reference curve E1 and the original E137; the claimed result is local type compatibility and an exact original period, not a global elliptic projection or the two-curve finiteness goal.

The original marked values are those of [R108 calibration](R108-supplement-the-primitive-gaussian-brandt-vector-and-exact-calibration.md) and its [integer checker](../scripts/brandt137-certificate.mjs).

Use the auxiliary Shimura-curve period of the preceding linked result. Let $\Pi$ be the original positive-function Hamilton representation from R108, and write $w=\left(\begin{smallmatrix}0&1\\Q&0\end{smallmatrix}\right)$ at the auxiliary split prime. Let $p$ be a sufficiently large split study prime. We construct two fixed tensor tests in the two copies of $\Pi$, independently of $p$ and $Q$. The first gives a characteristic-zero $Q$-new edge form with the local new sign of $E_1$. The second gives an integral residual harmonic edge class modulo $p^a$ with the local new sign of $E_{137}$. At the original old places, and at every added place of the construction, their compact types occur in the corresponding elliptic representation. Both retain the entire original negative angular product on a common nonempty family of auxiliary primes. The construction below distinguishes this local statement from a global Hecke projection.

## A fixed old tensor and its two contractions

Put $S=\{2,137,89\}$. At $2$ the elliptic representations of the two curves agree, and the original $\Pi_2$ differs from them by an unramified twist with square one. Use the six character basis vectors $X_\alpha=f_\delta$ of [Tian–Yuan–Zhang, *Genus periods, genus points and congruent number problem*, Theorems 2.4 and 2.6, Asian J. Math. 21 (2017), pp. 727–732](https://web.math.princeton.edu/~shouwu/publications/cn.pdf). The proof of Theorem 2.4 gives the full action: normalizer units permute the labels by conjugation and $1+2x$ acts by $(-1)^{\operatorname{Tr}(\delta x)}$. Label the vectors $(j+k)/2,(j-k)/2,(k+i)/2,(k-i)/2,(i+j)/2,(i-j)/2$ by the respective binary characters $3,2,5,4,7,6$. The three binary coordinates are their evaluations on $i,j,(1+i+j+k)/2$. The original normalized toric test is $(X_3+X_2)/2$. Pointwise multiplication on the character group adds these labels by binary exclusive-or. Projection back to the six characters drops labels $0,1$. The adjoint of this multiplication gives an explicit equivariant copy of the elliptic type in the tensor square: if $b$ is a coefficient vector on the six labels it has entries
$$
         B_{\alpha\beta}=b_{\alpha\mathbin{\rm xor}\beta}
$$
where the two omitted values are zero. This gives equivariance for the full $B_2^\times$ action, including the norm-two normalizer: Lemma 2.5 writes it as $H(1+2O_{B,2})$, with $H=O_B^\times\rtimes\langle\lambda\rangle$ and $N\lambda=2$. The proof of Theorem 2.4 gives $\pi(h(1+2x))f_\delta=(-1)^{\operatorname{Tr}(\delta x)}f_{h\delta h^{-1}}$. Thus the $H$ action permutes characters and the two input phases multiply to their sum character; the two omitted characters form an invariant complement. The common unramified twist cancels in the tensor square.

At $137$ let $e_x$, $x\in\mathbf P^1(\mathbf F_{137})$, be the signed principal-series basis. The original marked vector is $e_0$. With the first-column frames of R108, a matrix $h$ with $he_x^{\rm fr}=c_x e_{hx}^{\rm fr}$ sends the basis vector to $\chi(\det(h)/c_x)e_{hx}$ where $\chi$ is the Legendre character. Define
$$
 v^*=\sum_{x\ne0}\chi(\det(e_x^{\rm fr},e_0^{\rm fr}))\,e_x.
$$
The diagonal tensor $e_0\otimes e_0$ belongs to the untwisted permutation representation on lines, hence to the compact $K(137)$-fixed type of $E_1$. The tensor $v^*\otimes e_0$ belongs to $\chi(\det)\otimes \mathbf Q[\mathbf P^1]$, the compact type of $E_{137}$. Indeed $e_y\mapsto\sum_{x\ne y}\chi(\det(e_x^{\rm fr},e_y^{\rm fr})) e_x\otimes e_y$ intertwines this twisted permutation action with the tensor action. This uses the two signed first-column factors. In particular a diagonal with nonsquare determinant acts by $-1$ on this second tensor when it fixes $0$, and by $+1$ on the first.

At $89$ the two elliptic representations and $\Pi$ are unramified principal series. Their restriction to $\mathrm{GL}_2(\mathbf Z_{89})$ is the induction of the trivial character of the compact upper triangular subgroup. Take in the first leg the nonzero vector $v_\chi=\sum_{r\in\mathbf F_{89}^\times}(r/89)e_r$ in its level-$89$ permutation representation, and in the second the spherical vector. Their tensor transforms as the first factor under this compact group. The diagonal operator at $89$ multiplies $v_\chi$ by $-1$ if its ratio of diagonal residues is a nonsquare.

For the second leg, denote by $f_\beta$ the actual original automorphic vector with $X_\beta$ at $2$, $e_0$ at $137$, and spherical components elsewhere. In the original R108 normalization at the identity vertex one has
$$
      l_\beta=f_\beta(1)=(0,0,-2,-2,-2,-2)_\beta .                \tag{1}
$$
Here and below coordinates are ordered $3,2,5,4,7,6$. This short datum can be reproduced directly from the integral R108 checker. Put $h=(1+i+j+k)/2$, $b_0=1+2h$. For $k=0,1,2$ evaluate the old table at slope zero in the two dyadic cosets $h^k,h^k b_0$. In the checker's numbering these are $(1,3),(6,8),(18,20)$ and the pairs of table values are $(0,0),(-2,0),(-2,0)$, all real. Difference and sum within each pair give (1), since $b_0$ acts by $-1,+1$ on the original $(j+k)/2,(j-k)/2$ characters. The Hurwitz unit $h$ permutes their coordinate planes cyclically.

Choose $b=(0,0,1,1,-1,-1)$. Then in this order
$$
 B=\begin{pmatrix}0&0&-1&-1&1&1\\0&0&-1&-1&1&1\\
 -1&-1&0&0&0&0\\-1&-1&0&0&0&0\\1&1&0&0&0&0\\1&1&0&0&0&0
 \end{pmatrix},\qquad B l=0,\qquad B e_3^{\rm ord}=(-1,-1,0,0,0,0)^t .
                                                                    \tag{2}
$$
Here $e_3^{\rm ord}$ means the third vector of the displayed ordered basis.

For the first leg let $v_{137}'=e_0$ for the alternating test and $v_{137}'=v^*$ for the symmetric test. Start with the six automorphic vectors $X_\alpha\otimes v_{137}'\otimes v_\chi$ at $S$ and the fixed spherical components outside $S$. The following argument produces one finite linear combination of remote translates $U$ acting on all six first-leg vectors at once, with
$$
        l'_\alpha=u_\alpha(1)=\tfrac12(e_3^{\rm ord})_\alpha,
       \qquad u_\alpha=U(X_\alpha\otimes v_{137}'\otimes v_\chi).
                                                                    \tag{3}
$$

Indeed, on this six-dimensional subspace the global automorphic realization is injective by the restricted tensor product realization of the fixed irreducible representation $\Pi$. A nonzero vector has a nonzero value at some adele $a$. Choose common open stabilizers of all six vectors at the three places in $S$. By weak approximation in the four-dimensional rational vector space $B$, choose $b\in B^\times(\mathbf Q)$ sufficiently close to $a_v$ at each $v\in S$ that $b^{-1}a_v$ lies in the common stabilizer. Invertibility holds since the reduced norm is nonzero in these neighborhoods. After rational left translation, remove those three components by right invariance. The definite weight-two realization is trivial on $B_\infty^1$, with trivial positive central norm character in this normalization. We have obtained a nonzero evaluation with all the old components in $S$ equal to one. Thus the remote evaluation functionals have zero common kernel. Finite-dimensional linear algebra selects at most six such functionals spanning the full dual. All entries are in a fixed number field: the finite old functions, their translates and rational basis coefficients are algebraic. Solving the fixed linear system gives (3), with a single fixed denominator to clear. The argument applies to each choice of $v_{137}'$. The finite union $S'$ of the supports of the selected translates for the two constructions is disjoint from $S$. No one-place generation of a determinant class group is assumed.

At every place in $S'$ the second leg is spherical in the original $\Pi$. Hence all products involved at that place have compact types contained in the restriction of an unramified principal series, independently of its Satake roots. This restriction is identical for the elliptic target, as both curves have good reduction there. If a translate uses several places at once, take the finite linear combination in the product of these compact modules. We require no equality of spherical Hecke eigenvalues between the elliptic target and this product. In these constructions the source automorphic vectors are Gaussian rational: the unramified translates and the finite-character sums of the displayed original Gaussian table have this field of values. Clear a common positive integer denominator $D$ for their coefficients.

## The selected Q-signs and the unchanged original row

Take (1) of the preceding result, imposing also an order-eight ratio at $89$ and a congruence $\lambda_Q\equiv1$ at sufficiently deep fixed unit levels at every place of $S'$. These requirements are compatible: the order-eight elements exist in both split residue fields, and Chinese remaindering and degree-one prime distribution in Gaussian ray classes realize the oriented classes. Exclude $p$ from this fixed support and prescribe $\lambda_Q\equiv-1\bmod p^aO$. The associated $a_Q(\Pi)$ vanishes modulo $p^a$. The rational element $\gamma=(\lambda_Q/\bar\lambda_Q)^{-4}$ still lies in the norm-one group of the common level. At both $137$ and $89$ it is scalar $-1$ in the relevant finite quotient, where central units act trivially on the tensor tests. Choose levels containing these scalar units, and retain the neat level at $3$.

For either choice put $P_\pm(g)=\sum_{\alpha,\beta} B_{\alpha\beta}
 [u_\alpha(g)f_\beta(gw)\ \pm\ f_\beta(g)u_\alpha(gw)]$ on $Q$-edges.
Since $w^2=QI$, right translation by $w$ acts by $-e_Q=+1$ on $P_-$ and by $e_Q=-1$ on $P_+$. With trivial product central character the weight-two new relation is $U_Q=-W_Q$. For $P_-$ the two outgoing traces are zero in characteristic zero by the common eigenvalue. For $P_+$ they are zero modulo $p^a$, because the first trace equals $2a_Q(\Pi)\sum B_{\alpha\beta}u_\alpha(g)f_\beta(g)$ and the other follows by $w$. In the determinant-parity vertex normalization of the preceding result the associated alternating tree cochain for $P_-$ is the difference expression (2) there, term by term. For $P_+$ it is the symmetric expression multiplied by $(-1)^{\mathrm{type}(v)}$ on an outgoing edge from $v$. Both give the required harmonic cochains, after multiplication by $D$ and reduction in the second case. The first local new sign is compatible with arithmetic $\mathrm{Fr}_Q=-I$ on $E_1[p^a]$, the second with $\mathrm{Fr}_Q=I$ on $E_{137}[p^a]$.

Transport the eight shells to the base by rational $\lambda_Q^{-j}$ as before. At $2$ and $S'$ the pair of tests is fixed by the transported old component. At $137$ its diagonal character is $+1$ for $e_0\otimes e_0$ and $(-1)^j$ for $v^*\otimes e_0$. At $89$ it is $(-1)^j$ for both. Consequently the product of old phases is $(-1)^j$ in the alternating construction and $+1$ in the symmetric construction. These exactly cancel the two determinant-parity contributions, respectively. The shell function after this transport, for every direction $r$, is therefore the evaluation at $w_{0,r}$ of
$$
       D\sum_{\alpha,\beta} B_{\alpha\beta}
               (l'_\alpha f_\beta\ \pm\ l_\beta u_\alpha)
                         =-D\Phi .
$$
The second term vanishes by (1) and (2), and the first equals the displayed primitive toric source by (2) and (3). This treats the entire row at the auxiliary prime, including its axes and complete old toric normalization. Thus each outgoing angular shell has mass zero, and its real (or imaginary) residue contributes the square of the original angular product to the power $D$. The eight-shell period again gives $B_{j,Q}^{16D}$ in $G_Q$ in the alternating case, and its image in $G_Q/G_Q^{p^a}$ in the symmetric case.

For the latter assertion choose an integral harmonic lift on the finite neat graph: the map from integral graph cycles to cycles modulo $p^a$ is surjective since the graph has torsion-free zeroth homology. Edge masses and the valuation of the lifted period on the closed apartment are then well defined modulo $p^a$. The tame residue is the residue of the unit part, taken modulo $p^a$th powers. One may also compute it directly from the finite annulus partition. Axial masses are zero modulo $p^a$, so the discarded scalar and the values of a constant on each end contribute only $p^a$th powers after unit normalization.

These local types and signs concern the two designated elliptic representations at the marked places. They leave open the localization of either edge class at the simultaneous good-prime elliptic Hecke system, and the arithmetic comparison with the specified Mordell–Weil classes. No nonzero global elliptic projection has been used to form the two period identities.

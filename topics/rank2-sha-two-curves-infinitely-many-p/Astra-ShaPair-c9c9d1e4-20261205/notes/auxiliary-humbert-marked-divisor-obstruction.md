# A degree obstruction for the marked Humbert divisor

Take the exact cycles $Z_0,Z_{\rm all}$ on the full-level-eight $(1,2)$-polarized Siegel threefold from [the tangent construction](toric-fixed-siegel-humbert-tangent-norm.md). **No positive multiple of $D=4Z_0-Z_{\rm all}$ is the divisor of a rational function.** This rules out gluing the local equations into a single weight-zero modular function. Their directional initial forms are unaffected.

## Orthogonal lattice and endomorphism conditions

Let $V=O$ with its alternating form $E$. Orient $\wedge^4V^\vee$ so that $E^2=4$. The wedge pairing on $\wedge^2V^\vee$ is integral and unimodular. In an elementary-divisor symplectic basis let $\alpha,\beta$ be the primitive area forms of the two planes, so $E=\alpha+2\beta$. Then $L=E^\perp=U^2\oplus\langle-4\rangle$: the four cross-plane forms pair in two opposite pairs with values $\pm1$, and the remaining generator is $\alpha-2\beta$. The orthogonal positive two-plane is spanned by the real and imaginary parts of the holomorphic volume form; conversely an isotropic volume line corresponds to a decomposable two-form and its annihilator is the polarized Hodge plane. This gives the $(2,3)$ period model, with the symplectic group acting by exterior square.

For a rational trace-zero selfadjoint matrix $T$, put $b_T(x,y)=E(Tx,y)$. This identifies such matrices with $L_{\mathbf Q}$. Integrality of $T=E^{-1}b_T$ requires the two rows corresponding to the second symplectic plane to be even. The coefficient on its area form is already even, so the lattice of integral endomorphisms is
$$
 A=U(4)^2\oplus\langle-4\rangle\subset L
$$
with all four cross coefficients even. For an explicit norm check write $J_2=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ and $b=\left(\begin{smallmatrix}uJ_2&C\\-C^t&-2uJ_2\end{smallmatrix}\right)$ in the consecutive plane bases. The diagonal blocks of $T$ are $uI,-uI$ and direct multiplication gives $T^2=(u^2+\det C/2)I$, whereas $b^2/2=\operatorname{Pf}(b)=-2u^2-\det C$. Thus $T^2=219I$ is exactly $Q(b)=b^2/2=-438$. The matrix is primitive since 219 is squarefree. Two unoriented vectors of this norm have the same period-domain hyperplane only when they differ by sign.

A pure dyadic Hurwitz quaternion $J=xi+yj+zk$ has integral coordinates. Norm 219 forces all odd modulo 8. In R3 the zero colour means $(-1+3J)/2$ equals a Hurwitz unit modulo $4O_2$. Its scalar coordinate forces the unit to have real part $-1/2$, hence it is $(-1\pm i\pm j\pm k)/2$. Since the scalar difference is zero, the pure differences must all be multiples of four. This gives exactly $x,y,z\in\{3,5\}\bmod8$. All eight classes lift: the preliminary norm is $219\bmod16$ and replacing an odd $x_0$ by $x_0+8t$ changes it by $16(x_0t+4t^2)$; the parenthesized polynomial is a bijection of $\mathbf Z_2$ by Hensel lifting. The eight $T_J=L_JR_i$ are distinct modulo 8 by evaluation at $1$.

## An explicit transvection

Put $M=\{T_J:J\in O_2^0\}\subset\operatorname{End}(V_2)$. It satisfies $M\cap2^k\operatorname{End}=2^kM$, because $T_J(1)=Ji$ and $O_2^0\cap2^kO_2=2^kO_2^0$. In particular a member of $M\bmod2$ that annihilates $1$ vanishes. Set $N(v)=E(v,1)1$, $g=1+N$. It is an integral symplectic transvection acting by a change of full marking. Selfadjointness gives $E(T1,1)=0$, hence $NTN=0$. Thus $g^sTg^{-s}=T+s[N,T]$.

In the basis $(1,i,h,hi)$ with $h=(1+i+j+k)/2$, the matrix of $E$, up to overall sign, is
$$
 \begin{pmatrix}0&2&1&1\\-2&0&-1&1\\-1&1&0&2\\-1&-1&-2&0\end{pmatrix}.
$$
For odd $x,y,z$ we have $T_J=T_{i+j+k}\bmod2$; direct multiplication gives the permutation exchanging $1,i$ and $h,hi$. Also $N\bmod2$ has only entries $(1,3),(1,4)$ equal to one. The commutator $[N,T_J]\bmod2$ has first and second rows $(0,0,1,1)$ and zero last two rows. It is nonzero and annihilates $1$, hence lies outside $M\bmod2$. If $g^sT_Jg^{-s}$ were in $M\bmod8$ for $1\le s<8$, write $s=2^ru,\ u$ odd. Saturation permits division by $2^r$ and reduction mod 2, incorrectly putting $[N,T_J]\bmod2$ in $M\bmod2$. Consequently the eight translates of the odd-triple residues by $g^s$, $0\le s<8$, are disjoint; so too are translates of $\mathcal M_0$, with signs identified.

Over the generic point of an unlevelled Humbert component, the full-marking fibre is permuted by each deck transformation. For a fixed unoriented embedding the eight translates of the criterion on its matrix have the same cardinality and are disjoint. Counting in the marked-embedding correspondence gives, coefficient by coefficient for the forgetting map $\pi$,
$$
 \pi_*Z_0\le \tfrac18\pi_*Z_{\rm all},\qquad
 \pi_*D\le-\tfrac12\pi_*Z_{\rm all}.
$$
The right-hand divisor is nonzero since the original CM point lies on the Humbert locus. The Baily–Borel compactification is normal projective and adds strata of dimension at most one in this threefold. Thus taking closures adds no boundary divisor to any principal divisor. If a positive multiple of $D$ were principal, its pushforward by the field norm would be principal, with nonzero negative effective closure. The reciprocal would then be a nonconstant global regular function on a projective normal variety, a contradiction. Intersecting the closure with the square of the ample Hodge line also gives negative degree. A finite-order character on a weight-zero function is likewise ruled out by taking a power.

## The free-weight lifting space

Set $N_8=8A=U(256)^2\oplus\langle-256\rangle$. The finite quadratic module is $(\mathbf Z/256)^5$, with norm $ (x_1y_1+x_2y_2)/256-z^2/512$ modulo one in hyperbolic coordinates. The endomorphism matrix mod 8 is exactly its coset $\mu=b_T\bmod8A\in A/8A\subset N_8^\vee/N_8$, as clearing eight in an integral endomorphism also preserves rational selfadjointness and trace zero. In these coordinates $\mu$ has entries divisible by 32. Map the eight $T_J$ above to their $b_{T_J}$ to get $\mathcal M_0$. On a common further discriminant-kernel cover the formal principal part
$$
 q^{-438}\sum_{\mu\in A/8A}\bigl(4\,1_{\mathcal M_0}(\mu)-1\bigr)\mathbf e_\mu
$$
represents the geometric divisor, with a common convention for the $\pm$ multiplicity. Every vector counted at this norm in these cosets is in $A$ and supplies just the required integral endomorphism. A coset not representing this norm contributes no geometric divisor.

For this explicit negative part and freely varying constant terms, the Borcherds principal-parts theorem pairs its coefficient vector with the coefficients at 438 of the cusp forms $S_{5/2}(\rho_{N_8}^\vee)=S_{5/2}(\rho_{-N_8})$, using the input weight $-1/2$. One may average cusp forms under the finite image of the full-marked group on $N_8^\vee/N_8$, because the coefficient vector is invariant. See R. Borcherds, *The Gross–Kohnen–Zagier theorem in higher dimensions*, Theorem 3.1. The weight-zero impossibility just proved does not alone evaluate this free-weight cuspidal obstruction or classify alternative principal parts with the same geometric divisor.


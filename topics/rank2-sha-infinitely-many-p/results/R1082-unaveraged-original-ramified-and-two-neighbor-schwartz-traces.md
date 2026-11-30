# The unaveraged ramified-edge and inert two-neighbor Schwartz traces on the corrected pure axis

These are identities for the very Schwartz functions supplied by [the corrected original translated product](R1082-fixed-dyadic-and137-translation-in-the-original-theta-product.md). Source checkpoint: 50e08b9cd9f7f406a42fa43dfa1c95e5148e65e7. The root audit checks self-dual lattice volumes, every coset in both traces, the rank-one finite Fourier transform, and the full proper-ideal genus filter. Fixed exceptional places and the global normalization are left explicitly to the following comparison.

Keep the corrected tensor $G_L(Mz)G_K(z)$, with $M=8\cdot137^2$, on the D4 progression and take the pure $L=\mathbf Q(\sqrt{-627p})$ axis. At the auxiliary prime $\ell$ one of the two $L$ characters is active, and the inactive theta series is still depleted at $\ell$. The two local identities below are vector identities before passing to a Hecke eigenspace. In particular they preserve the physical endpoint at level $p\ell^2$. All traces in this note are coset sums, with no division by their indices. The split quaternion Weil representation uses the determinant, its polarized self-dual measure and an additive character of conductor the integer ring. Orthogonal changes of the binary norm coordinates transport the Schwartz functions and their ideal labels together.

## AF1. A ramified odd place, including the study prime

Let $s\in\{3,11,19,p\}$, $F=\mathbf Q_s$, $O=\mathbf Z_s$, and $U=L\otimes F$. This is a ramified quadratic field. Each $s$ is $3\bmod8$ and $-M=-2(2\cdot137)^2$ is a square unit of $F$. Choose $u\in O^\times$ with $u^2=-M$. The generator $j$ acts on the two-dimensional $F$-space $U$ by $z\mapsto u\bar z$. Its square and its reduced norm are $-M$ and $M$. Thus the two physical binary norm coordinates give the split-quaternion norm and the local Schwartz lattice
$$
 R=O_U+O_Uj\ \subset\operatorname{End}_F(U).
$$
Take $O_U=O[\delta]$ with $\bar\delta=-\delta$ and $v_F(\delta^2)=1$. Both $O_U$ and $\delta O_U$ are preserved. Conversely, write an operator as $x=a+b\,\mathrm{conj}$. The conditions $x(1)\in O_U$ and $x(\delta)\in\delta O_U$ imply $a+b,a-b\in O_U$, hence $a,b\in O_U$ since $2$ is a unit. This proves the two-end description and shows the endomorphism orders can be framed as
$$
 R_0=M_2(O),\qquad R_1=\begin{pmatrix}O&s^{-1}O\\ sO&O\end{pmatrix},
 \quad R=R_0\cap R_1,\quad R^\vee=\begin{pmatrix}O&s^{-1}O\\O&O\end{pmatrix}.
$$
The last dual is for the polarization of the determinant. The self-dual measure gives $R$ volume $1/s$. The Fourier involution therefore gives $s^{-1}1_{R^\vee}$, with Weil index one for this split quadratic space. The first representative of the level-$s$ trace fixes $1_R$. The other $s$ representatives $n(t)S$ project the dual lattice onto integral determinant and remove its denominator. Hence
$$
 \operatorname{Tr}_{K_0(s)}^K1_R=1_R+
             1_{\{x\in R^\vee:\det x\in O\}}=1_{R_0}+1_{R_1}.       \tag{AF1}
$$
Indeed in $R^\vee$ integrality requires either the lower left entry to lie in $sO$ or the upper right entry to lie in $O$. The intersection is exactly $R$. This is the actual integral identity even for $s=p$.

On this axis both original binary characters on the units of $U$ are trivial. The global quartic character $\phi$ is unramified and anticyclotomic with trivial restriction to rational ideles. Thus $\phi(\delta)^2=1$ and the unramified sign in each binary theta is the same; if represented as a local unramified determinant twist on both inputs, the two twists cancel. The auxiliary character is trivial at the entire decomposition group by (Q1). The toric characters $\nu$ and $\phi^2\nu$ both take value one on $\delta$. The two summands of (AF1) are simultaneous translates of the spherical tensor by the actual torus uniformizer, so their full toric evaluations agree. The unaveraged study trace contributes two equal evaluations with the same sign. Keeping the terms separately works independently of any global factorization.

## AF2. A nontrivial character of the full auxiliary cyclic quotient

In this section write $q=\ell$, $F=\mathbf Q_q$, $O=\mathbf Z_q$, $U/F$ unramified quadratic, $k=\mathbf F_q$, $k_2=\mathbf F_{q^2}$ and $\Lambda=\operatorname{End}_O(O_U)$. With the conjugation map $c$, every $x\in\Lambda$ is $a+bc$ with $a,b\in O_U$: the extension is étale and $q$ is odd. The determinant is $N(a)-N(b)$. The fixed $M$-scaled coordinate is put in this model with a unit of $O_U$ of norm $-M$. When the active coordinate is rescaled by this change, its residue contributes precisely the value (or inverse value under the reciprocal ideal convention) of its full ring character on this unit. It is one group translation for all specializations. Interchanging the two coordinates can instead be implemented by $c$ on one side, with the same transport of all labels.

Let $\nu$ be a nontrivial character of the indicated $p$-power quotient of $T=k_2^\times/k^\times$. Write its values on one-dimensional $k$-lines in $k_2$ as $\nu(i)$. Normalize the residue of the active coordinate in this calculation to be $a$. The precise local function is
$$
 \Phi(x)=1_{\Lambda}(x)\,1_{\bar a\ne0}\,1_{\bar b\ne0}\,\nu(\bar a).
$$
The second condition comes from the inactive but $\ell$-depleted factor. For a line $i$ let $L_i=\{v\in O_U:\bar v\in i\}$, and put $\Lambda_{ij}=\operatorname{Hom}_O(L_j,L_i)$ as a lattice in $\operatorname{End}_F(U)$. Then
$$
 \boxed{\ \operatorname{Tr}_{K_0(q^2)}^{K}\Phi
       =-\frac1q \sum_{i,j\in\mathbf P^1(k)}
                   \nu(i)\nu(j)^{-1}\,1_{\Lambda_{ij}}.\ }          \tag{AF2}
$$
No factor $q+1$ occurs on the right. In particular this comparison is integral at the study prime even if $p^b\mid q+1$. The group trace has the factor $q(q+1)$ built in. The two sums on the right range over all physical neighbors.

Here are the Fourier details. Let $F_0$ be the function on $\Lambda/q\Lambda$ defining $\Phi$ and take its unnormalized finite Fourier transform $\widehat F_0$ using the polarized determinant $B$. The sign of the additive character makes no difference in the sums below since $\nu(-1)=1$. The transform at zero is zero. If $z\ne0$ has rank one, write
$$
 z(v)=u\,\operatorname{Tr}_{k_2/k}(\bar wv),\qquad
 i=\operatorname{im}z=ku,\qquad j=\ker z=kwt_0 ,
$$
where $t_0$ is any nonzero trace-zero element. The linear coefficient of $z$ is $u\bar w$. The class of $t_0$ in $T$ has order two, so $\nu(t_0)=1$. Finite Fourier in the $b$ coordinate on $k_2^\times$ gives $-1$, because the antilinear coefficient of $z$ is nonzero. Finite Fourier in the $a$ coordinate gives $q\nu(u\bar w)$: after summing along $k^\times$ in each line, the trace-zero line contributes $q-1$ and every other line contributes $-1$. The total sum of the character on the lines is zero. Multiplying and using $\nu(\bar w)=\nu(w)^{-1}$ gives precisely
$$
        \widehat F_0(z)=-q\nu(i/j).                                \tag{AF3}
$$

The representatives $n(t)S$ for $t\bmod q^2$ and $S^{-1}n(qv)S$ for $v\bmod q$ account for the entire trace. The first family contributes
$$
 q^{-2}\,1_{\{x\in q^{-1}\Lambda:\det x\in O\}}\,
                        \widehat F_0(\overline{qx}).
$$
Indeed the local Fourier transform is $q^{-4}\widehat F_0(\overline{qx})$ on $q^{-1}\Lambda$; summing the additive phases produces $q^2$ on the indicated subset. For the second family sum over $v$ before applying the inverse Fourier transform. This requires $\det(\overline{qy})=0$ on the Fourier support. The answer is zero for $x\notin\Lambda$, and otherwise equals
$$
 q^{-3}\sum_{\mathrm{rk}(z)\le1}\widehat F_0(z)\,
                          e_k(-B(\bar x,z)).
$$
For integral $x$ the first-family term is zero. For each pair $i,j$, all nonzero rank-one $z$ with this pair form a $k^\times$-line. The sum of the additive characters on that line is $q1_{\bar xj\subset i}-1$: in bases adapted to $\ker z,\operatorname{im}z$ this follows directly by polarizing the determinant. The constant sums to zero after weighting by $\nu(i/j)$. Together with (AF3) this gives (AF2) at integral $x$.

For $x\in q^{-1}\Lambda\setminus\Lambda$ with integral determinant, $\overline{qx}$ has rank one and its image and kernel are the unique possible pair $i,j$. Use bases with each of these lines first. The upper right entry of $x$ has valuation $-1$, and the other entries are integral. The determinant condition now forces the lower left entry to lie in $qO$, exactly as required by $xL_j\subset L_i$. Conversely every element of $\Lambda_{ij}$ has integral determinant, since the two lattices have equal covolume. This proves (AF2) at all remaining points. The unipotent representatives and finite Fourier transform work unchanged if the other conventions give $\nu^{-1}$, provided the two ideal labels on the right are inverted at the same time.

The maximally spherical kernel attached to $1_{\Lambda_{ij}}$ is the left and right translate by the two indicated neighbors of the kernel for $1_\Lambda$ (the local determinants can both be chosen $q$). Thus (AF2) acts on the full two-neighbor packet, before applying the toric periods. The specialization $\nu=1$ was excluded in (AF3); it must be handled by its actual old vectors. For the global pairing of the corrected tensor, that specialization has value zero because the common central value contains $L(E,1)=0$.

## AF3. Global ideal bookkeeping needed to apply these formulas

Write the original unramified torus character on $L$ as $\phi$ and the two same-field characters on the pure axis as $\phi\nu,\phi$. In the second slot use the original alternate induction $\operatorname{Ind}_K\phi'=\operatorname{Ind}_L\phi$ with its very same Hecke-normalized $\ell$-depleted Fourier expansion. Representatives $A,B$ of the ordinary ideal classes can be chosen prime to the marked places. The positive quaternary theta for a pair is the norm sum on $A,B$ normalized by the two ideal norms. Up to an overall rational norm scale its underlying quaternion algebra is $(L,-M NA/NB)$, where reversing the quotient gives the same algebra. A representation generated by the original $f$ is discrete at no odd finite prime: at $137$ it is a ramified twist of a principal series. The Shimizu correspondence therefore gives zero on all pairs for which this definite quaternion is ramified at an odd prime. The untwisted $(L,-M)$ splits at every odd prime (at each odd ramified prime use $(-2/s)=1$, at other finite odd places use the unit-norm criterion, including the even valuation of $M$ at $137$). It is the Hamilton algebra by reciprocity.

For clarity, for a fractional ideal $D$ of the quadratic field, $ND$ is a rational norm from $L^\times$ if and only if $[D]$ is a square in the proper ideal class group. If $ND=N\alpha$ with $\alpha\in L^\times$, the fractional ideal $D/(\alpha)$ has norm one and hence equals $V/\bar V$ by its prime factorization. The converse follows by the same calculation. Thus Hilbert's norm theorem for quadratic extensions and local invariants give precisely the square-class constraint on $[A/B]$. One may avoid the norm theorem here by the standard equivalence $(L,t)$ split if and only if $t$ is a global norm and the classification of rational quaternion algebras by their ramified places. The map
$$
 ([U],[V])\longmapsto ([UV],[U\bar V])
$$
has this entire image and each fiber has cardinality $|\mathrm{Cl}(O_L)[2]|$. This kernel is a power of two (here $16$ by the elementary genus formula for the five prime discriminants). Use the actual product ideals as representatives. They have equal norms, and the actual norm lattice is the two-sided lattice obtained from $O_L+O_Lj$ by the two ideal translations. The unramified weight becomes $\phi(U)^2$, and the remaining ray ideal and residue labels are the two $\nu$ evaluations, with inverse signs according to whether a right argument or its dual is used. Using principal multiples to accommodate repeated representatives changes the coordinate residues and ideal labels reciprocally. Each binary ideal series has its original factor $1/2$ for the two global units. In particular this change of variables introduces no odd varying denominator, including when $p\mid\ell+1$. The two global characters for the toric factors are $\phi^2\nu$ and $\nu$ up to inversion. The equality of the unsquared periods on the *same* Schwartz function is Cai–Fan–Jiang, “Ichino periods for CM forms,” Proposition 2.8 and Theorem 3.2 (and the compatibility in local Theorem 4.1), https://arxiv.org/pdf/2310.02801 . The finite identities (AF1)–(AF3) compute that function at all the odd ramified primes and at the auxiliary prime. The fixed $2$ and $137$ comparisons and any common global scaling still need to be specified to identify this everywhere with a chosen rational Brandt normalization. No claim of a nonzero second augmentation coefficient is made by these trace identities.

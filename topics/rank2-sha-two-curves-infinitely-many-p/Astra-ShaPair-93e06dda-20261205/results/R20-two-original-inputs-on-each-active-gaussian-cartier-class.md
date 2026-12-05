# R20. Two independent original inputs on each active Gaussian Cartier class

**已证明（中间结果）。主目标尚未证明。** Use the two based morphisms $P_d:S\to A,\ d=137,219,\ A:y^2=x^3-5x$, the fixed square point, and exactly the level, scalings and finite toric vectors of [the common conductor-800 comparison](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md). Let $w=-x/y$ on the target and $X$ be the common period coordinate on the source. Write $J_d=\log_A P_d$, $w(P_d(X))=W_d(X^4)$, $c_d=W_d'(0)\ne0$, and
$$
            H_d(w)=w/W_d^{-1}(w),\qquad h_d(w)=\sqrt{H_d(w)/c_d},\qquad h_d(0)=1.
$$
For $p\equiv3\bmod4$ good let $s=(p+1)/4,\ e=(p-1)/2$ and $q_{d,j}=[z^{2j}]Q_{p,d}(z)$ for precisely the integral polynomial of [R20 (1)](../../Astra-ShaPair-94578025-20261204/results/R20-both-original-digits-in-one-explicit-genus-three-cartier-matrix.md). Its **first** row at the branch $(0,1)$ on $v^2=1+20z^8$ is the original sufficient digit. Put $a=1$ for $p\equiv3\bmod8$ and $a=3$ for $p\equiv7\bmod8$. Then for each such class there are two fixed indices $j_1,j_2\equiv a\bmod4$ such that, for every sufficiently large $p$ in that class,
$$
 \det\big(q_{d,j_i}\big)_{d=137,219;\,i=1,2}\ne0\bmod p.       \tag{1}
$$
Thus this holds after deleting **all** projective input coordinates killed by the first-row Cartier selection rule. In the class $p\equiv3\bmod8$, one can take $j_1=1$, and each row already has an individual unit there. A corresponding fixed two-minor also exists for the two vectors of actual *partial sums* of that row. The full binomial sums at the one specified point may still both vanish.

## Nonzero first contribution at the true point for $p\equiv3\bmod8$

In the given normalization the Gaussian first row is exactly
$$
 D_{p,d}=\sum_{k=0}^{m_p} q_{d,a+4k}
      20^{m_p-k}\binom e{m_p-k},\qquad m_p=(p-1-2a)/8 .       \tag{2}
$$
This is the coefficient of $z^{p-1}$ in $Q_{p,d}(z)(1+20z^8)^e$. No square or second output enters. Put $j_{d,n}=[X^n]J_d$. Since $\log_A(w)=w+O(w^5)$, the first two coefficients of $W_d(Y)$ are $c_d=j_{d,4}$ and $j_{d,8}$. Thus $H_d'(0)=j_{d,8}/j_{d,4}$. For fixed $j<s$, the low-part formula of R20 is
$$
        q_{d,j}=(2s)^{-1}[w^j]H_d(w)^{2s},\qquad
        q_{d,j}/q_{d,0}\equiv [w^j]h_d(w)\bmod p .              \tag{3}
$$
The reduction uses $2s=(p+1)/2$ and fixed jets at the origin, outside finitely many denominator primes. In particular
$$
                q_{d,1}=c_d^{\,2s-1}j_{d,8}/j_{d,4}.            \tag{4}
$$
Fourth contact gives $j_{d,4}\ne0$. Both $j_{d,8}\ne0$ are already proved in [R25, “The two true eighth coefficients”](../../Astra-ShaPair-94578025-20261204/results/R25-exact-smith-form-of-the-original-800-digit-matrices.md) using the genuine $L_d(8)L_{5d}(7)$ toric products with their actual fixed local tensors. Its [integer-interval certificate](../../Astra-ShaPair-94578025-20261204/scripts/certify-eighth-jet-central-values.py) verifies the four requisite central values. In the class $p\equiv3\bmod8$, the $k=0$ term of (2) is therefore a unit on **each** row for all sufficiently large $p$. This leaves the $k\ge1$ terms in (2). The new independence assertion below uses these known finite coefficients to rule out accidental identifications of actual rotated inverse branches.

## Independence of the four residue projections

For $0\le a\le3$ put $h_{d,a}(w)=\frac14\sum_{k=0}^3 i^{-ak} h_d(i^k w)$. We show the eight $h_d(i^k w)$ are linearly independent even with coefficients algebraic in $w$. This also gives independence of $h_{137,a},h_{219,a}$ for every $a$.

Work over $\mathbf C$; the original Taylor coefficients and their fixed roots are algebraic. On $A$ choose the identity branch of the parameter $w$; one has $w([i]P)=iw(P)$. Pull back the maps $P_d:S\to A$ along $P\mapsto[i]^kP$, take their fiber product over $A$, and take a normalized irreducible component containing the chosen eight local inverse branches at the specified Gaussian marks. Such branches exist simultaneously over the common local Puiseux parameter $w^{1/4}$; this also selects the component. Take any further finite cover necessary to realize algebraic coefficient functions. Call the resulting smooth projective curve $B$. Each of its eight maps to the source modular curve is finite and nonconstant. Away from finitely many points it carries the corresponding modular uniformizing parameters $\tau_{d,k}$, with all germs centered at $i$, and Cayley coordinates $X_{d,k}$. On these local branches
$$
        h_d(i^k w)=b_{d,k}\sqrt w\,X_{d,k}^{-2}
$$
for fixed nonzero constants $b_{d,k}$. Indeed $X_{d,k}^4=W_d^{-1}(i^kw)$. The sign from choosing square roots is constant on a germ.

We first exclude $\tau_2=g\tau_1$ for any two distinct branches and $g\in{\rm PGL}_2(\mathbf Q)^+$. Taking the limit at the common mark shows $g i=i$, and its Cayley action is $X_2=\alpha X_1$ for a constant $\alpha\ne0$. Within one $d$, the two pulled-back $P_d$'s differ by $[i]^{k'-k}$, exactly, at the target point. Taking based logarithms would give $J_d(\alpha X)=i^{k'-k}J_d(X)$. The nonzero fourth and eighth coefficients force $\alpha^4=i^{k'-k}=\alpha^8$, hence $k=k'$. Across the two $d$'s the exclusion is that of [R20, “Independence of the two actual polynomial inputs”](../../Astra-ShaPair-94578025-20261204/results/R20-both-original-digits-in-one-explicit-genus-three-cartier-matrix.md), allowing the additional fixed scalar $i^{k'-k}$ on the differential. Indeed $g$ is in the rational Gaussian torus. At 137 its translate of the Gauss vector retains the nontrivial character of the **full** compact split unit torus $T=(\mathbf Z_{137}^{\times})^2$; for instance ${\rm diag}(u,1)$ acts through the quadratic sign, by permuting $n(a/137)$ in the Gauss sum. The spherical vector has trivial $T$-character. The averaging operator used on the marked component is Haar projection for the **whole nonabelian compact group** $H={\rm SL}_2(\mathbf Z_{137})$. As $H$ is normal in $C={\rm GL}_2(\mathbf Z_{137})$, its projector commutes with $C$, hence with the full $T$. In the unramified principal series the $H$-fixed subspace is the spherical line: an $H$-fixed vector decomposes under $C/H$ into determinant characters, while the compact induction picture from $B\cap C$ with trivial inducing characters allows only the trivial determinant character, because $\det(B\cap C)=\mathbf Z_{137}^{\times}$. Thus the $H$-projector kills the translated Gauss vector and fixes its spherical counterpart. Every element actually averaged has determinant one, hence preserves the marked component after a common finite-level refinement; the full torus character was used to compute this projector inside the local representation. On the compact **norm-one torus** both characters are trivial; averaging just that torus would not distinguish the vectors. This is the distinction made explicitly in the last paragraph of R20's section on inversion and the two target two-torsion translations. A nonzero scalar multiplying either form does not affect the proof.

Here are details converting this pairwise exclusion into independence of the analytic continuations. On a common punctured $B^\circ$ the eight projective monodromies have finite-index image in ${\rm PSL}_2(\mathbf Z)$, up to the fixed component conjugacies. Indeed each map of curves is finite; after deleting all branch values and cusps and their inverse images, it gives a topological finite cover of its image target with these finitely many points removed. Restoring interior points in the target surjects on its fundamental group. The same statement is valid after any fixed further finite cover of $B$. The connected Zariski closure of the joint monodromy maps onto every ${\rm PSL}_2(\mathbf C)$ factor. A proper connected subdirect subgroup forces one pair to be the graph of an inner automorphism: induct on the number of factors, project away the last, and use simplicity of $\mathfrak{sl}_2$. If the preceding projection is full, the Lie kernel in the last factor is either that factor or zero; in the second case the surjection from the preceding product to the last simple algebra factors through precisely one summand. Automorphisms of $\mathfrak{sl}_2(\mathbf C)$ are inner. Passing to the finite-index fundamental subgroup mapping to the connected closure thus identifies that pair of monodromy homomorphisms by conjugacy by $g\in{\rm PGL}_2(\mathbf C)$.

In fact $g$ permutes $\mathbf P^1(\mathbf Q)$, the parabolic fixed points of each finite-index subgroup. Its values on $0,1,\infty$ show $g\in{\rm PGL}_2(\mathbf Q)$. Pass to a further finite covering of $B^\circ$ so both compared homomorphisms take values in one torsion-free principal congruence group of sufficiently high level that its compactified modular curve $Y$ has genus $>1$. If $g$ has positive determinant, the maps from this cover given by $g\tau_1,\tau_2$ to the corresponding punctured modular curve have the same fundamental-group homomorphism and are homotopic there, since the target has contractible universal cover. They extend across the compactification of the cover: the original maps are finite modular-curve maps and a rational $g$ gives an algebraic finite modular correspondence, or one may use the transformed cusp parameters. The resulting maps into $Y$ induce the same homomorphism on the compact fundamental groups, up to conjugacy, by surjectivity from the punctured groups. They are homotopic into $Y$, again as $Y$ has contractible universal cover. Two distinct nonconstant holomorphic maps from a compact curve to $Y$ cannot be homotopic: their distinct graphs have nonnegative intersection, whereas homotopic graphs have intersection equal to the graph self-intersection $\deg(f)(2-2g(Y))<0$. Therefore the holomorphic maps are equal and their uniformizing lifts differ by one deck transformation. This yields exactly the excluded relation $\tau_2=g'\tau_1$ with $g'\in{\rm PGL}_2(\mathbf Q)^+$. If $g$ has negative determinant, use $\overline{g\tau_1}$ as the antiholomorphic comparison into the upper half-plane. Its monodromy is still the conjugate homomorphism since the matrices are real. The compactified maps would then be homotopic with opposite nonzero topological degrees. Thus the joint closure is the full eightfold product.

A linear relation over algebraic functions between the $X_{d,k}^{-2}$ would, after the chosen finite cover and evaluation at a generic point of $B^\circ$, persist under continuation along every loop. It would give the same linear relation on a Zariski dense subset of the eight independent Möbius transforms of their values. Varying any one factor in the full product forces its coefficient to vanish. This excludes the relation and proves the asserted independence. The factor $\sqrt w$ and the eight nonzero constants preserve it. Taking the four invertible Fourier projections on each row proves the needed two-row independence within every class.

## Fixed active minors and the remaining full sum

For $a=1,3$, independence of the two projected series provides two fixed coefficient indices $j_i\equiv a\bmod4$ with nonzero algebraic determinant. Formula (3), after removing finitely many primes and taking $p$ large enough that $s>\max j_i$, proves (1). In class 1, since both first entries are nonzero, the first index can be 1. This argument makes no claim to have computed the second index or the class-3 indices.

For geometric interpretation take the actual polynomial differential $Q_{p,d}^{(a)}(z)\,dz/v$, where $Q_{p,d}^{(a)}=\sum_{j\equiv a\ (4)}q_{d,j}z^{2j}$. The only allowed Cartier output degrees on this summand come from exponents $p-1$ and $3p-1$ in the product with $(1+20z^8)^e$, as in R20. These exponents are distinct modulo eight for odd $p$. Exactly the first survives the chosen projection. Hence
$$
 \operatorname{Car}(Q_{p,d}^{(a)}\,dz/v)=D_{p,d}^{\,1/p}\,dz/v .
$$
Thus simultaneous zero at the specified original point would make these two independent selected differentials **individually exact as rational differentials** on the same curve. This follows from the usual one-variable Cartier kernel criterion over a perfect residue field, also proved in R20 by the separating-parameter basis. It does not assert exactness of either unprojected differential.

There is likewise a fixed two-minor of the genuine heads of (2). Divide a head by the unit $q_{d,0}20^{m_p}\binom e{m_p}$. For each fixed $K$, its limit in the sense of reduction of one fixed algebraic number at every sufficiently large prime in the class is
$$
 \sum_{k=0}^K [w^{a+4k}]h_d(w)\,
       (-20)^{-k}\frac{((1+2a)/8)_k}{((5+2a)/8)_k}.
$$
Here $(x)_k$ is the rising factorial. This follows by successive binomial ratios using $m_p\equiv-(1+2a)/8$, $e\equiv-1/2\bmod p$. The displayed rational weights are all nonzero and the passage from coefficients to their partial sums is invertible by taking successive differences. Two fixed cutoffs therefore give a nonzero two-row determinant, hence likewise after reduction. Under simultaneous zero of the original first rows those two tails would have to equal the negatives of the two independent actual heads. The calculation neither excludes that cancellation nor evaluates the entire specified fixed-point trace. It supplies no infinite-prime conclusion for the usual Tate–Shafarevich groups.


## The exact rational primitives have a fixed polynomial shape

The exactness statement above can be made completely explicit. Work over the perfect good residue field and put $m=m_p$, $q_k=q_{d,a+4k}$. For sufficiently large primes $m\ge1$. The equality $D_{p,d}=0$ is equivalent to the existence of a unique polynomial of the shape
$$
 R_d(z)=\sum_{k=0}^{m-1}r_{d,k}z^{2a+1+8k}
$$
such that
$$
 d(vR_d)=Q_{p,d}^{(a)}(z)\,\frac{dz}{v}.
$$
Uniqueness here is within the displayed polynomial space; general rational primitives remain defined modulo $p$th powers. The coefficients are determined successively by
$$
 \begin{split}
 r_{d,0}&=q_0/(2a+1),\\
 r_{d,k}&=\frac{q_k-20(2a-3+8k)r_{d,k-1}}{2a+1+8k}
                 \quad(1\le k<m),
 \end{split}
$$
and the one final condition is
$$
                         q_m=20(p-4)r_{d,m-1}. 
$$
Every displayed denominator is a positive integer less than $p$, so it is a unit.

Indeed, since $v^2=1+20z^8$,
$$
 d(vR)=\big((1+20z^8)R'+80z^7R\big)\,\frac{dz}{v}.
$$
The monomial $z^n$ contributes $n z^{n-1}+20(n+4)z^{n+7}$. For $n=2a+1+8k$ these are consecutive active monomials. The first $m$ coefficient equations have the nonzero diagonal just displayed, so this map is injective on the $m$-dimensional polynomial space. Its image has zero Cartier image because it consists of exact differentials. The selected Cartier functional on the $(m+1)$-dimensional active input space is nonzero: on the top monomial $z^{p-1}$ it has value one before the Frobenius root. Therefore its kernel has exactly dimension $m$ and equals this image. This proves the equivalence and the endpoint equation; at the endpoint $n=p-8$, so $n+4=p-4$.

On the compact genus-three curve $v$ has a pole of order four at each of the two points at infinity, while $\deg R_d\le p-8$. The actual primitives just constructed have poles there of order at most $p-4$ and no other poles. If the two original digits vanish, their two independent projected inputs therefore have two independent primitives of precisely this bounded form. No absence of such primitives for the actual input coefficients is asserted; the unresolved part is exactly failure of this final equation for at least one original row at infinitely many study primes.

## Registered source versions and division of credit

The original complete polynomial and genus-three Cartier matrix are #52 R20, latest read commit `957cff9529a14548d549c122add8f7f3f48e7274`. The true eighth coefficients and their integer certificates are #52 R25, latest read commit `becc36176f5289d9de63112de9c0ebf7f76c91f9`; they are used here as registered inputs, not claimed as new. The whole-fiber independence of our [R18](R18-four-independent-cartier-images-and-nonzero-original-gaussian-convolutions.md), `55edd53515a58cd40cd5505ac9c12afb1ccb6e1a`, is a different statement. The present result concerns only the coordinates actually sampled by the first-row original Gaussian functional, and gives an explicit form for its exact-differential kernel. The fixed original-orbit trace is our [R19](R19-the-original-marked-residue-as-an-oriented-gaussian-fixed-point-trace.md), `9784ae44c30ff8b6a3be478d9e72ce29740a1f00`.

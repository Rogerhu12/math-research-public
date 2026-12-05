# A common factorial divisor at the ordinary and supersingular places of the synchronized minor

Take any $s$ rows and $s$ distinct permissible columns from the [R78 coupled-minor construction](R78-supplement-nonzero-coupled-minors-and-their-unconditional-baseline.md). Use exactly $A_{ik}=q_i^{-k-1}C_{d_i,q_i,k}$; the determinant can in particular be chosen nonzero by the sector result. Put $m=\mathrm{lcm}_{p\in\mathcal P}\varphi(p^{n_p})$, so $4\mid m$ and $k+1$ is divisible by $m$. At every rational prime $\ell$ except a fixed old bad set and the auxiliary $q_i$, this same algebraic determinant satisfies the following unconditional estimates at every place above $\ell$, normalizing $v_\ell(\ell)=1$.

* For split $\ell$, put $g_\ell=(m,\ell-1)$. The determinant has valuation at least
$$
 \max\left\{\sum_{a=0}^{s-1}v_\ell(a!),\
       \frac{s^2}{2(1+(\ell-1)/g_\ell)}-\frac{s}{2},\ 0\right\}.      \tag{1}
$$
* For inert $\ell$, put $g_\ell=(m,\ell+1)$. It has valuation at least
$$
 \sum_{j=1}^s v_\ell(k_j!)
 -\frac{\sum_j k_j-g_\ell s(s+1)/2+s}{\ell+1}
 \quad\text{and hence at least}\quad
 \frac{g_\ell s(s+1)/2-s}{\ell+1}-s .                               \tag{2}
$$
Integrality at all these places also follows directly from the integral connection and CM projector.

In particular choose all $q_i>s$, which the simultaneous auxiliary condition allows. Since $g_\ell\ge4$ on both sides of the Gaussian splitting, the ideal supported on the good $\ell\le s$ supplied by (1)–(2) has per-old-degree log norm at least
$$
                            2s^2\log s-O_X(s^2).                     \tag{3}
$$
This is an actual common divisor on the mixed original matrix, independently of any vanishing conjecture, of coefficient height, and of the size of the selected $k_j$. Each conditional local estimate must be compared with the unconditional estimate at the same prime. No two estimates at the same prime are added without a quotient calculation, such as the unit-branch Vandermonde calculation in the preceding supplement.

**Ordinary places.** On the prime-to-$\ell$ level, choose the Igusa frame over the completed unramified enlargement at the canonical split Gaussian parent. Transport the frame to every child; the common factor for the $k$-th column is a unit $c_\ell^{2k+2}$. This part of R78(3) needs ordinarity and good reduction only: no condition that the study data split completely in their old fields, or that $\ell\mid q_i+1$, is needed here. The different child labels and the actual Eisenstein marker may be defined over an unramified extension, and their integral values can be regarded in one such complete coefficient ring. The true row is exactly a moment of a single integral measure $\nu_i$ on $\mathbf Z_\ell$:
$$
            c_\ell^{2k+2} A_{ik}=\int x^k\,d\nu_i(x).
$$
Indeed combine the measures of the true $\Omega_{d_i}/d\log w_v$ with the weights $h_aJ(v/a)$, push by $x\mapsto x/q_i$, and multiply by $q_i^{-1}$. This retains all nonunits in the moment. Multilinearity writes the column-normalized determinant as the product-measure integral of $\det(x_i^{k_j})$. Pointwise for $x_i\in\mathbf Z_\ell$ this determinant belongs to $\prod_{a=0}^{s-1}a!\,\mathbf Z_\ell$. In fact expand $x^k=\sum_t S(k,t)t!\binom xt$ with integral Stirling coefficients; in Cauchy–Binet each strictly increasing tuple $t_0,\ldots,t_{s-1}$ has $t_a\ge a$, and every $\binom xt$ is integral. For the second estimate, factor the alternant as $\prod_i x_i^{m-1}$ times an integral alternating polynomial in the $x_i^m$. Its Vandermonde factor contributes at least one per coincident pair modulo $\ell$, with at most $1+(\ell-1)/g_\ell$ possible residues including zero. For populations $b_u$, the resulting lower bound is $\sum_u \binom{b_u}{2}\ge\frac12(s^2/\#u-s)$. These integer-valued estimates persist on integration.

**The supersingular chart and the actual differential.** Fix an inert good $\ell\ne q_i$. The $s$ marked differentials on the parent disk before complex rotation averaging have integral expansions $H_i(t)dt$ in the same height-two Morita deformation parameter $t$. This point is needed because one uses distinct Taylor indices across rows. In detail the false elliptic deformation at the fine old point is the height-two, dimension-one deformation after Morita equivalence of the split quaternion algebra at $\ell$; the principal level away from $\ell$ is formally étale. The Gaussian action on the fixed parent is maximal locally since $\ell$ is outside the old set, so the fixed CM lift is the unramified canonical lift. The $q_i$-kernel lines lift uniquely and each quotient defines an integral map of the complete disk to its child. The original holomorphic differentials, their pullbacks, and the constant marked weights $h_aJ(v/a)$ are integral. For the normalized $X_1(5)$ marker discard the fixed primes of its nonzero denominator as well. A common integral change of the smooth parameter preserves these facts.

In the standard universal deformation with $t=0$ at this lift let $w=\Phi_1(t)/\Phi_0(t)$ be the Gross–Hopkins projective period in the two CM eigenlines. On every closed disk of radius $R<\ell^{-1/(\ell+1)}$, $w=t+\text{higher powers}$ has a compositional inverse $t=t(w)$ mapping that disk isometrically to itself, with $\|t\|_R\le R,\ \|t'\|_R\le1$. Moreover
$$
               w(\zeta t)=\zeta w(t),\qquad \zeta^{\ell+1}=1.        \tag{4}
$$
One can verify all the radii and characters directly from J.-K. Yu, *On the moduli of quasi-canonical liftings*, Compositio Math. 96 (1995), §11, Proposition 8 and the displayed normalizations defining $\Phi_0,\Phi_1$, pp. 310–312, https://www.numdam.org/article/CM_1995__96_3_293_0.pdf . In his formula specialized to height two, select singletons and dominoes in a tiling. A term of $\Phi_0$ with $2h$ singleton starts has denominator $\ell^h$ and exponent the sum of $\ell^a$ over its singleton start positions $a$; the constant term is one. For $h\ge1$ this exponent is at least $h(\ell+1)$. A term of $\Phi_1$ with $2h+1$ singleton starts has denominator $\ell^h$ and exponent at least $1+h(\ell+1)$; its sole linear term is $t$. In either case distinct positions give the lower degree bound by pairing the increasing positions, leaving the first position for the odd case. Since dominoes have length two, successive singleton starts alternate parity, beginning with even. Therefore the exponents mod $\ell+1$ are respectively zero and one. The strict-radius inequalities give $\|\Phi_0-1\|_R<1,\ \|\Phi_1-t\|_R<R$, hence $\|w-t\|_R<R$. After scaling the disk this is an invertible unit-linear term plus a strict contraction, giving the inverse and derivative bounds and (4). This is the first disk of the actual parent. No first-shell zero of a marked row, or deeper disk continuation of any primitive, is assumed.

In this coordinate the true algebraic R78 row reads, up to common column units,
$$
              A_{ik}=u_k\, k![w^k]\,H_i(t(w))t'(w),\quad
              v_\ell(u_k)=0 .                                      \tag{5}
$$
Here the $H_i$ are the differentials with the actual synchronized $h_aJ(v/a)$ on the source component. The $q_i^{-k-1}$ precisely cancels the polarization multiplier in pulling back $D^k{\rm KS}^{-1}\Omega$, by R78. To see the remaining factor take horizontal de Rham basis $e_0,e_1$ through the CM eigenbasis, with $e_0(0)=\eta_0$ and $e_1(0)$ a unit symplectic dual, at the fixed parent. Write the Hodge line as the span of $e_0+w_{\rm alg}e_1$. Its KS equals a unit times $dw_{\rm alg}$ in that frame, by pairing with its horizontal derivative. The projective coordinate $w_{\rm alg}$ differs from $w$ by a constant scalar, since the GH period map is this projectivized horizontal Hodge line with the same two CM axes, oriented to vanish at the fixed parent. The scalar is a unit: $w'(0)=1$ in Yu's parameter, while $w_{\rm alg}'(0)$ is a unit by integral KS in the smooth parameter and the symplectic basis. This identifies the period and integrality even when the frames have been extended to the complete local field. In computing $D^k$, every term already containing the horizontal $e_1$ is killed by projection at $0$ and the ideal generated by $e_1$ remains stable under covariant differentiation. The remaining terms differentiate the scalar differential $k$ times with respect to the indicated period. This proves (5), with the sign/KS choices and unit coordinate scaling all in the common column. For the projective period of the horizontal Hodge line see Gross–Hopkins, *Equivariant vector bundles on the Lubin–Tate moduli space*, in *Topology and Representation Theory*, Contemp. Math. 158 (1994), 23–88 (the rigid-analytic period map); see also Goren–Kassaei, *p-adic Dynamics of Hecke Operators on Modular Curves*, JTNB 33 (2021), §§5.7–5.9, https://doi.org/10.5802/jtnb.1165 . The earlier session R75 uses the same unmarked height-two local period calculation on a different compact source; its higher-radius bad-group hypothesis is not used here.

Write $H_i(t)=\sum_{a\ge0}h_{ia}t^a$, with integral coefficients. The change-of-variable matrix for (5) has entries
$$
 D_{a,k}=k![w^k]\,t(w)^a t'(w),\qquad
 v_\ell(D_{a,k})\ge v_\ell(k!)-(k-a)/(\ell+1)\quad (a\le k).
$$
This follows by applying the strict-radius Gauss estimate and taking the radius up to the boundary. Entries with $a>k$ vanish. By (4) they also vanish unless $a\equiv k\bmod(\ell+1)$. Thus every nonzero term of the finite Cauchy–Binet expansion uses distinct $a$'s, each $-1\bmod g_\ell$. In increasing order their sum is at least $g_\ell s(s+1)/2-s$. The determinant of $(h_{ia})$ is integral, and the entrywise estimate applies to every permutation in its paired $D$-minor. This yields (2). For the simplified lower bound use $v_\ell(k!)\ge\lfloor k/\ell\rfloor\ge k/(\ell+1)-1$. There is no logarithmic error depending on the chosen $k_j$ in this lower bound.

Finally, at split $\ell\le s$, (1) is at least $2s^2/(\ell+3)-s/2$. At inert $\ell\le s$, (2) is at least $2s^2/(\ell+1)-s$. Use the elementary prime estimates $\sum_{\ell\le s}\log\ell/\ell=\log s+O(1)$, $\sum_{\ell\le s}\log\ell=O(s)$, and the convergence of $\sum_\ell\log\ell/\ell^2$. Excluding finitely many fixed primes costs $O_X(s^2)$, and (3) follows at all embeddings in the fixed old field. On a hypothetical sequence whose $s$ columns are the first quartic sector $k=3,7,\ldots,4s-1$, the Stirling leading term of $\sum_j \log(k_j!)$ is precisely $2s^2\log s$. The actual study sector generally has $m>4$, and even for fixed $m$ its assured nonzero minor is in the effective window of the previous supplement. Also the auxiliary-conductor denominators have not been cleared in (3). Thus this common factor pays a quantified part of the original factorial budget while leaving the transfer to an unbounded set of successful study primes open.

**Refinement when the progression is fixed.** If $m=2^a u$, $a\ge2$, $u$ odd, stays fixed as $s$ grows, the same estimates yield
$$
 \sum_{\ell\le s,\ \ell\ {\rm good}}\!v_\ell(\det A)\log\ell
       \ \ge\ a\tau(u)s^2\log s-O_{X,m}(s^2),                       \tag{6}
$$
where the left side denotes the common lower divisor at every old completion, rather than choosing one favourable place. To verify the leading constant, expand
$$
 g_\ell=\sum_{d\mid m,\ d\mid\ell-\chi_{-4}(\ell)}\varphi(d).
$$
For each divisor $d$, the two possibilities for $\ell$ occupy the reduced classes $+1,-1$ modulo $\operatorname{lcm}(4,d)$. The prime number theorem in these fixed arithmetic progressions and partial summation give mean coefficient
$$
 \sum_{d\mid m}\frac{2\varphi(d)}{\varphi(\operatorname{lcm}(4,d))}
      =2a\tau(u).
$$
The quadratic leading term of (1) or (2) is $g_\ell s^2/(2\ell)$; their remaining terms sum to $O_{X,m}(s^2)$. This proves (6). The earliest $m$-sector columns would instead have factorial cost $(m/2)s^2\log s+O_m(s^2)$. These two guaranteed leading coefficients agree for $m=4$; for every $m>4$, $2a\tau(u)<m$. The constants in (6) depend on $m$, so this refinement is not uniform while the study primes or their depths vary.

# R1570 — The fixed tame weight-two Hecke component of the original first derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-full-weight-two-hecke-descent-and-the-exact-minus-p-component-of-the-primitive-first-moment.md)。以下保留全部证明正文。

# The full weight-two Hecke descent and the exact minus-p component of the primitive first moment

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$. Keep the angular marking $g_p=(1+p\delta)/(1-p\delta)$ at a good inert prime of the arithmetic curve $E_{225}$. Use the exact residue array $w_c$ and clearing integer $D$ from [the fixed split-divisor and holomorphic coefficient formula](../notes/2026-12-10-a-fixed-split-prime-divisor-series-and-holomorphic-theta-coefficients-for-the-original-first-derivative.md). Here $c$ ranges over the units modulo $180$. For an integral quaternion $Q=Q(\alpha,\beta)$, write $NQ=N_K\alpha+N_K\beta$. In particular $w_c(Q)$ is zero unless $NQ=c^2\bmod180$. All statements concern primes in the range of that formula and a fixed finite set of additional exclusions where indicated.

On bounded coefficient sequences write $U=U_p$ for extraction of the $p$-divisible indices, and $V=V_p$ for substitution of $q^p$ in place of $q$. Define
$$
 S_c(q)=\sum_{p\nmid\alpha\beta} w_c(Q)
     \frac{\log_p(\alpha\beta/\overline{\alpha\beta})}{2\log_p g_p}
                    q^{NQ}.
$$
Its coefficients are integral since any local unit has logarithm in $p\mathcal O_{K,p}$ and $v_p(\log_p g_p)=1$. The series need not be assumed to be a classical or overconvergent modular form. We identify every coefficient of $U^LS_c$ modulo $p^{L-1}$ in an old space of classical weight two. For $L=2$ one obtains the complete expansion in a fixed tame space with no $p$-degeneracy term. As $L$ tends to infinity a particular classical spectral component gives the characteristic-zero derivative of the original theta quotient.

## The finite moment at all Fourier indices

For an integral quaternion $Q$ primitive at $p$ with $p^L\mid NQ$, its kernel modulo $p^L$ is a single free line. Both $\alpha,\beta$ are local units and its slope is $-\beta/\bar\alpha$. Use the unique cyclic index $j_L(Q)\bmod p^{L-1}$ in the expression $\theta_0\epsilon g_p^{j_L(Q)}$ of this slope, with $\theta_0$ Teichmüller of norm $-1$ and $\epsilon\in\mu_{p+1}$. Below we use centered integer lifts; put $j_1=0$. Define the integral sequence
$$
 M_{L,c}(n)=
   \sum_{\substack{NQ=p^Ln\\ Q\ {\rm primitive\ at}\ p}}
                       w_c(Q)j_L(Q).
$$
Its zeroth coefficient is zero. The logarithm of the marked slope divided by its conjugate gives the full coefficientwise congruence
$$
                         U^L S_c \equiv M_{L,c}\pmod {p^{L-1}}.
                                                                    \tag{1}
$$
For $t\in(\mathcal O_K/180)^2$ use the actual integral quaternion residue, with its ordinary quaternion multiplication, and put
$$
 \Theta_t(q)=\sum_{A\equiv t\bmod180}q^{NA},\qquad
 d_{L,c}(t)=\frac1{12}
     \sum_{\substack{NQ_0=p^L\\ Q_0\ {\rm primitive\ at}\ p}}
                         j_L(Q_0)w_c(tQ_0),\qquad
 E_{L,c}=\sum_t d_{L,c}(t)\Theta_t .
$$
The sums over quaternions mean sums over their two coordinates in $\mathcal O_K$. Thus the functions $\Theta_t$ are positive definite rank-four coset theta functions, all holomorphic of weight two at one fixed tame level $N_0$. Indeed Poisson summation gives the finite Weil representation on the discriminant module of $(180\mathcal O_K)^2$ with quadratic form $N$. One can take a common principal congruence subgroup in its kernel and enlarge $N_0$ by a fixed factor if needed. Each individual coset used here has integral exponents and period one. Together with the principal subgroup this gives invariance on $\Gamma_1(N_0)$. The level has prime divisors only among $2,3,5$. The coefficients $d_{L,c}(t)$ lie in $\frac1{12}\mathbf Z$, which is integral at the study prime. No individual invariance of $w_c(tQ_0)$ under changing the representative $Q_0$ is required. Write $E_{1,c}=0$.

For every $L\ge2$ we have the exact precision
$$
             U^L S_c\equiv E_{L,c}-p V E_{L-1,c/p}
                                      \pmod {p^{L-1}} .             \tag{2}
$$
The congruence holds at every Fourier index including the multiples of $p$.

To prove it, multiply all primitive right factors $Q_0$ of norm $p^L$ by all left integral quaternions $A$ of norm $n$. Each norm-minus-one graph modulo $p^L$ is represented by twelve such right factors. For completeness its graph lattice is defined by $y=\vartheta x\bmod p^L$ and has covolume $3p^{2L}/4$. In the four-dimensional Euclidean ball of squared radius $2p^L$ Minkowski gives a nonzero vector; its squared length is a positive multiple of $p^L$, hence $p^L$. This vector and its quaternion perpendicular span the graph lattice by the determinant index $p^{2L}$. They are primitive at $p$ since the graph contains a point with first coordinate a unit. Taking the quaternion adjoint of this basis matrix gives a norm-$p^L$ matrix having the prescribed kernel. Any two such matrices differ on the left by one of the twelve integral units: their product with the inverse of the second is integral at $p$ by the equality of the kernel and elementary divisors, and integral away from $p$ by the determinant. The twelve unit multiples have exactly the same kernel index.

Fix $Q=AQ_0$. The coefficient weight of this product is $w_c(Q)$ independently of the factorization. If $Q$ is primitive it occurs for its unique kernel modulo $p^L$, giving total weight $w_c(Q)j_L(Q)$ after the division by twelve. For a nonprimitive $Q$ write $Q=p^b Q'$ with $Q'$ primitive. When $1\le b<L$, the left factor for a chosen $Q_0$ must be $Q'Q_0^\dagger/p^{L-b}$. This is integral exactly when its primitive kernel line $\ker Q_0=\operatorname{im}Q_0^\dagger\bmod p^{L-b}$ is killed by $Q'$. If $p^{L-b}\nmid NQ'$ there is no such line, since one elementary divisor of $Q'$ is a unit. Otherwise the line must equal the kernel of $Q'$ at that level. Since $NQ'=p^{L-2b}n$, this occurs precisely for $p^b\mid n$. All $p^b$ children above that fixed line occur, each twelve times. Their indices are the lifts of a single residue $j_{L-b}(Q')\bmod p^{L-b-1}$. The sum of their indices is $p^b j_{L-b}(Q')\bmod p^{L-1}$: the sum of the $p^b$ successive added digits is divisible by $p^b$ for odd $p$. This is zero if $L-b=1$. If $b\ge L$ every right kernel is allowed and the centered indices sum to zero. The zero quaternion also contributes zero. Finally $w_c(p^b Q')=w_{c/p^b}(Q')$ because $p$ is a unit modulo $180$.

The result of this counting is the congruence
$$
 E_{L,c}\equiv
       \sum_{b=0}^{L-2}p^b V^b M_{L-b,c/p^b}\pmod {p^{L-1}} .
$$
Subtract $p V E_{L-1,c/p}$ to cancel the complete sum of positive $b$. This and (1) prove (2). In particular at the first level all nonprimitive backtracking terms vanish even at $p$-divisible output indices. For instance if $Q=pQ'$ with $Q'$ of rank one modulo $p$, its $p$ children run once through all the cyclic indices. If $Q'$ has rank zero all $p(p+1)$ lines occur.

The global conjugation identity for $T_{c,p^2-1}$ in the linked coefficient formula yields in particular
$$
 U^2(T_{c,p^2-1}/p)\equiv
           (p^2-1)(\log_p g_p/p) E_{2,c}\pmod p.                    \tag{3}
$$
At a coefficient $p^2n$ the unit terms give (3) by expansion of their Teichmüller-free powers. The remaining terms are divisible by $p^{2(p^2-1)}$ before dividing by $p$. Formula (3) puts the whole divided Fourier expansion into the fixed characteristic-zero weight-two space after reduction. The coefficients $d_{2,c}(t)$ in that space record the marked old array at the actual prime.

## Extraction of the classical component in characteristic zero

Use a fixed number field containing all the tame newform coefficients and nebentypes at level $N_0$ and all roots of unity of order dividing the exponent of $(\mathbf Z/180)^\times$. Choose a completion at $p$, extending it if necessary for the two roots of each Hecke polynomial. Set
$$
 W_0=M_2(\Gamma_1(N_0)),\qquad
 W_p=W_0+V_p W_0,\qquad
 (\sigma_p\mathbf f)_c=f_{pc},\qquad
 \mathcal T=\sigma_p U_p^2 .
$$
The number of copies indexed by $c$ is fixed. On the direct sum of copies of $W_p$, $\mathcal T$ acts on a space of bounded dimension independently of $p$. Indeed $U_pV_p=1$, and on $W_0$ the Fourier formula is $U_pf=T_pf-p V_p\langle p\rangle f$. We use the usual tame operators and oldforms; see [Diamond and Im, Modular forms and modular curves, §§1.2 and 3.5](https://wstein.org/edu/Fall2003/252/references/diamond-im/Diamond-Im-Modular_forms_and_modular_curves.pdf).

For each fixed retained $p$ there is a unique vector $\mathbf v$ in the sum of the generalized eigenspaces of $\mathcal T$ of valuation strictly less than two such that
$$
             \mathcal T^h\mathbf S = \mathcal T^h\mathbf v
                                      + O_p(p^{2h})                  \tag{4}
$$
in the coefficient supremum norm, for all $h\ge1$. The implied valuation loss is a constant for this $p$ independent of $h$ and of the Fourier index. To see this choose the old approximants $\mathbf e_h$ from (2) with $L=2h$, rotating $c$ by $p^h$. Their errors have valuation at least $2h-1$ uniformly in the index, and $\mathbf e_{h+1}-\mathcal T\mathbf e_h$ has valuation at least $2h-1$ since extraction is bounded. All norms on the finite-dimensional old space are equivalent, including the coefficient supremum norm: old forms have bounded coefficients at $p$ and a finite set of coefficient coordinates separates them. Projection to each spectral summand therefore costs only a fixed constant. On a summand of eigenvalue valuation $s$, the norms of $\mathcal T^{\pm h}$ are bounded by a constant times $p^{\mp hs}$. This follows directly from a Jordan basis and bounded binomial coefficients for positive and negative integral exponents; the eigenvalues are nonzero by the quadratic old Hecke polynomial. If $s<2$, telescoping $\mathcal T^{-h}\mathbf e_h$ on that summand gives a Cauchy sequence with error of valuation at least $(2-s)h-O_p(1)$. Its limit contributes (4). If $s\ge2$, forward telescoping from the first approximant gives valuation at least $2h-O_p(1)$ on that summand by the ultrametric inequality. The same norm argument proves uniqueness.

Let $\ell$ extract the $q^1$ coefficient at the entry $c=1$. With $\operatorname{pr}_{-p}$ the spectral projection in this very old module, one has
$$
            \ell(\operatorname{pr}_{-p}\mathbf v)
                     =-\frac{24D(p+1)}{p\delta}F'(0).              \tag{5}
$$
In fact the $q^1$ coefficient of $\mathcal T^h\mathbf S$ is that of $U^{2h}S_{p^h}$. Modulo $p^{2h-1}$ it equals the raw first moment on the complete primitive quaternion shell. Relative to the sum over marked lines there are twelve matrices per line, and taking $w$ rather than the single $C,B$ evaluation multiplies the symmetrically lifted moment by $2D(-1)^h/\delta$. By the original single-coordinate first-moment identity it follows that
$$
 \lim_{h\to\infty}(-p)^{-h}\ell(\mathcal T^h\mathbf S)
                       =-\frac{24D(p+1)}{p\delta}F'(0).
$$
The error in (4) tends to zero after this normalization. To isolate the limit choose a polynomial killing the generalized eigenspaces of $\mathbf v$ with eigenvalue different from $-p$, and nonzero at $-p$. Apply it by shifts to the convergent scalar sequence, keeping the factors $(-p)^i$ for shifts by $i$. At the eigenvalue $-p$ the action is semisimple for all sufficiently large study primes, as verified below, so the resulting limit is that polynomial at $-p$ times $\ell(\operatorname{pr}_{-p}\mathbf v)$. This proves (5) even if other slopes have nonzero vectors.

There is an explicit description of this projection. On a tame cuspidal newform $f$ of character $\chi_f$ and any of its degeneracies away from $p$, the two old roots satisfy $\alpha^2-a_p(f)\alpha+p\chi_f(p)=0$. If $\varepsilon$ is an eigenvalue of $\sigma_p$, the condition $\varepsilon\alpha^2=-p$ requires
$$
                a_p(f)^2=-p\,\varepsilon^{-1}
                                   (1-\varepsilon\chi_f(p))^2 .
$$
The fixed coefficient field is unramified at all sufficiently large $p$. The finitely many nonzero differences of the indicated roots of unity are units there. Such a difference would give the square $a_p(f)^2$ odd valuation, an impossibility. The exact block is therefore given by
$$
                   a_p(f)=0,\qquad \varepsilon\chi_f(p)=1.          \tag{6}
$$
Conversely both roots of every such pair yield the eigenvalue $-p$. They are distinct in characteristic zero and the tame newform decomposition, including its fixed tame multiplicities, makes $U_p$ semisimple there. The Eisenstein systems have roots a root of unity and $p$ times a root of unity, and give no $-p$ summand. This also applies to the weight-two differences needed for a trivial-character Eisenstein series at positive level.

Thus (5) reads the original derivative on an explicitly selected part of the space of classical cusp forms of one fixed tame level. The fixed list of its tame systems and the restrictions (6) are uniform in $p$. The vector $\mathbf v$ is determined by the actual $w_c$ and its right-kernel moments, and can depend on the prime. Its nonzero evaluation for infinitely many admitted $p$ remains to be established.


## 补证：Exact finite CM moments and the 108 old norm-one coordinates

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-exact-cm-space-of-the-centered-first-moments-and-their-one-hundred-eight-old-coordinates.md)。以下保留全部证明正文。

# The exact CM space of the centered first moments and their 108 old coordinates

Use $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, the original rigidified sections $C,B$ on $E_1$ for the arithmetic curve $E_{225}$, and the signed old action $\rho$ at level $180$. Keep $w_c,D,F,g_p,r=p+1$ and the complete rows $M_{L,c}, E_{L,c}$ of [the weight-two Hecke descent](../notes/2026-12-10-the-full-weight-two-hecke-descent-and-the-exact-minus-p-component-of-the-primitive-first-moment.md). A quaternion means $Q(\alpha,\beta)$ for $(\alpha,\beta)\in\mathcal O_K^2$, with norm $NQ=N_K\alpha+N_K\beta$. The subscript $c$ runs over $(\mathbf Z/180)^\times$. The prime $p$ is good and inert and outside fixed finite exclusions.

For every even $L$ the centered, integral first moment at *all* Fourier indices is itself a classical weight-two form with CM by $K$, of level dividing
$$
                              N_0=3\cdot180^2 .
$$
For odd $L$ there is only an explicit $p$-degeneracy of the preceding even row. The full normalized $p$-adic limit is in the same fixed tame CM space. Its old residue expression has 108 possible coordinates. We identify the coordinate giving the original derivative with its exact marking.

## An inert spherical identity on the entire evaluation functional

Write $\operatorname{ev}$ for evaluation at $(O,O)$ on the complete tensor section space $\mathcal H=H^0(E_1^2,L\boxtimes L)$, with $L=\mathcal O(90[O])$. For every sufficiently large inert prime $\ell$,
$$
 \frac1{12}\sum_{\substack{NR=\ell^2\\R\ {\rm primitive\ at}\ \ell}}
          \operatorname{ev}\,\rho((R/\ell)^{-1}\bmod180)
                       =-(\ell+1)\operatorname{ev}.                 \tag{1}
$$
Indeed the twelve left unit multiples represent the same line and give the same evaluation. For each primitive line the actual graph operator is $-\rho((R/\ell)^{-1})$ by [the phase calibration](../notes/2026-12-10-the-exact-level-one-hundred-eighty-action-and-the-sign-of-every-old-quaternion-graph.md). On a pure tensor $R_1\otimes R_2$ its evaluation is
$$
     \ell^{-1}\sum_{x\bmod\ell}
                   R_1(x/\ell)R_2(\vartheta x/\ell)
$$
in the rigid frames. Sum over the full set of norm-minus-one slopes $\vartheta\bmod\ell^2$. At $x=0$ this gives $(\ell+1)R_1(O)R_2(O)$. If $x\ne0$ fix the reduction of $\vartheta$ modulo $\ell$ and sum over its $\ell$ principal lifts. Incrementing the lift by the generator $(1+\ell\delta)/(1-\ell\delta)$ changes the second argument by an integral period congruent to $2\delta\vartheta x$ modulo $\ell$. Its multiplier is the additive character furnished by $d[2\delta\vartheta x,\vartheta x]/2$ on the cyclic lifts, where $d=90$ and $[\, ,\,]$ is the integral area pairing. It is nontrivial: $[\delta y,y]$ is a fixed unit away from $2,3$ times $N_Ky$, and the norm of $y=\vartheta x$ is nonzero modulo the inert prime. The lift sum is zero. Pure tensors span $\mathcal H$, proving (1) on every old test, including the tests after any fixed old intertwiner.

For this step $\ell$ is independent of the study marking. In the following argument it is permitted to put $\ell=p$.

## A fixed Hecke identity and the CM type

Recall that the $q^n$ coefficient of $E_{L,c}$ is
$$
 \frac1{12}\sum_{NA=n}\ \sum_{\substack{NQ_0=p^L\\Q_0\ {\rm primitive}}}
                    j_L(Q_0)\,w_c(AQ_0),
$$
where $j_L$ uses the right kernel of $Q_0$. The rank-four integral lattice giving the theta functions in this series is the orthogonal sum of two copies of $180\mathcal O_K$ with form $N_K$. Its bilinear Gram matrices are $180^2$ times a Gram matrix of $A_2$. The level of its discriminant form is $3\cdot180^2$ by inversion of that Gram matrix. For even signature the finite Weil representation is trivial on the corresponding principal congruence subgroup; the integral exponents also give translation by one, hence the individual theta functions here belong to $M_2(\Gamma_1(N_0))$. See [Bruinier and Stein, §2, equation (2.7)](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/bruinier/publikationen/weil5.pdf).

For $n>0$ prime to an inert $\ell$ as in (1) one has
$$
                 [q^{\ell^2 n}]E_{L,\ell c}
                        =-\ell [q^n]E_{L,c}.                        \tag{2}
$$
For this factorization only the left variable $A$ changes. An $\ell$-primitive $A$ of norm $\ell^2n$ is a product $R A'$ with $R$ primitive of norm $\ell^2$ and $NA'=n$, in exactly twelve ways. This is the right-kernel factorization of the Hecke descent applied to its adjoint; $A'$ is invertible at $\ell$. An imprimitive $A$ is precisely $\ell A'$ and is counted once. For fixed $A',Q_0$, if $t=A'Q_0/c\bmod180$ lies in $S_0$, the pullback law gives
$$
 \rho\big(((R/\ell)t)^{-1}\big)
        =\rho((R/\ell)^{-1})\rho(t^{-1}).
$$
Apply (1) to the full section $\rho(t^{-1})(C\otimes B-B\otimes C)$. If the normalized residue is outside $S_0$, every term remains outside and the extended weight is zero. The primitive sum gives $-(\ell+1)$ times the original evaluation. The scalar $\ell A'$ contributes it once. This proves (2), also when $\ell=p$: the right variable and all its integer labels remain fixed in this calculation. The zeroth Fourier coefficient vanishes by the norm condition modulo $180$.

Let $(\sigma_u\mathbf f)_c=f_{uc}$. The tame Fourier formula for $T_{\ell^2}$ extracts the coefficient with index $\ell^2 n$ when $\ell\nmid n$. A fixed finite initial set of Fourier coordinates separates $M_2(\Gamma_1(N_0))$. Therefore for every inert $\ell$ larger than that fixed index bound, (2) implies the characteristic-zero identity
$$
                  T_{\ell^2}\sigma_\ell\mathbf E_L
                                  =-\ell\,\mathbf E_L.               \tag{3}
$$
The bound is independent of $L$ and $p$. The Hecke and diamond formulas are those in [Diamond and Im, Modular forms and modular curves](https://wstein.org/edu/Fall2003/252/references/diamond-im/Diamond-Im-Modular_forms_and_modular_curves.pdf).

Diagonalize the finite action of the $\sigma_u$ and the tame Hecke operators away from $N_0$. On a nonzero newform component write $\varepsilon$ for the character of the index permutations, $\chi_f$ for the nebentype and $a_\ell(f)$ for the trace. The Hecke recurrence and (3) give
$$
              a_\ell(f)^2
                    =\ell(\chi_f(\ell)-\varepsilon(\ell)^{-1}).     \tag{4}
$$
All the coefficient fields and character values belong to one fixed number field. At sufficiently large $\ell$ it is unramified, and each nonzero difference of the finitely many character values is a unit. Its product with $\ell$ cannot be a square there. Thus $a_\ell(f)=0$ and $\varepsilon(\ell)\chi_f(\ell)=1$ for every sufficiently large inert $\ell$. The Eisenstein traces, sums of a root of unity and $\ell$ times a root of unity, cannot be zero. The retained systems are cuspidal and agree with their twists by $\chi_K$ at all sufficiently large primes, since the split-prime twist leaves the trace unchanged. Strong multiplicity one and the self-twist criterion give precisely forms with CM by $K$ among the possible systems. This characterization is due to [Ribet, Galois representations attached to eigenforms with Nebentypus, §4](https://doi.org/10.1007/BFb0063943). Moreover $\varepsilon\chi_f=1$ as a full Dirichlet character. Indeed by Dirichlet's theorem it is trivial on the entire inert coset at the common modulus. Every element in the split subgroup is a product of two elements of that coset.

In particular, using (3) at the study prime, for every actual $\mathbf E_L$ one has
$$
                \sigma_p U_p^2\mathbf E_L=-p\,\mathbf E_L .
                                                                    \tag{5}
$$
On every retained tame system $T_pf=0$ and $\sigma_p\langle p\rangle f=f$. The tame Fourier formula gives $U_pf=-p V_p\langle p\rangle f$, and $U_pV_p=1$ gives (5), including all fixed tame multiplicities.

## The centered correction and the entire signed limit

Choose each $j_L$ in the symmetric interval of length $p^{L-1}$ about zero. Above a centered index $j_0$ modulo $p^{L-b-1}$ its $p^b$ lifts are exactly
$$
    j_0+p^{L-b-1}k,\qquad
    -(p^b-1)/2\le k\le(p^b-1)/2.
$$
Their ordinary integer sum is $p^b j_0$. In the proof of the previous weight-two descent this was the only reduction modulo $p^{L-1}$ needed when collecting the imprimitive factorizations. Therefore one has literal equalities of coefficient sequences
$$
                M_{L,c}=E_{L,c}-p V_p E_{L-1,c/p},\qquad E_{1,c}=0 .
                                                                    \tag{6}
$$
The comparison with the local logarithm $U_p^LS_c$ still has the precision $p^{L-1}$.

The definition of $E_{L,c}$ gives support only at $n$ with $p^L n=c^2\bmod180$, hence $(n,30)=1$. When $L$ is odd this support has $\chi_K(n)=-1$. At such $n$ the coefficients of every newform with CM by $K$ vanish: some inert prime must occur to an odd exponent. A nonidentity tame degeneracy $V_s$ has $s$ supported on $2,3,5$ and gives no coefficient at these indices either. Since these forms span the possible systems in $\mathbf E_L$, we obtain for every $h\ge1$
$$
 E_{2h-1,c}=0,\qquad M_{2h,c}=E_{2h,c},\qquad
 M_{2h+1,c}=-p V_p E_{2h,c/p}.                                    \tag{7}
$$
In particular the even finite rows of integer labels already belong to the fixed tame CM space before any normalization or limit.

Write $\mathcal T=\sigma_p U_p^2$. Then the full limit
$$
 \mathbf V_p=\lim_{h\to\infty}(-p)^{-h}\mathcal T^h\mathbf S
             =\lim_{h\to\infty}(-p)^{-h}\sigma_p^h\mathbf E_{2h}
                                                                    \tag{8}
$$
exists in the coefficient supremum norm and belongs to the fixed tame CM space at level $N_0$ together with its fixed $c$-index space. To check convergence put $\mathbf e_h=\sigma_p^h\mathbf E_{2h}$. The marked logarithm gives $\mathcal T^h\mathbf S-\mathbf e_h\in p^{2h-1}\mathcal O_{K,p}[[q]]$ componentwise. The operator $\mathcal T$ is bounded by one on these coefficient sequences, while $\mathcal T\mathbf e_h=-p\mathbf e_h$ by (5). Thus $\mathbf e_{h+1}+p\mathbf e_h$ has coefficients divisible by $p^{2h-1}$. Successive normalized differences have valuation at least $h-2$ uniformly on the whole expansion, proving (8). The same complete old space is closed in this norm because it is finite dimensional.

The unextracted input itself has a fixed-weight interpretation in Serre's space of $p$-adic modular forms. Take $m_j=(p^2-1)p^j$. In the coefficient supremum norm
$
            T_{c,m_j}/m_j\ \longrightarrow\ (\log_p g_p)S_c .
                                                                    \tag{8a}
$
For a local unit $x=\alpha\beta$, subtract the conjugate monomial using the exact antisymmetry of the old weight. Then $(x^{m_j}-\bar x^{m_j})/m_j$ differs from $\log_p(x/\bar x)$ by an element of valuation at least $j+2$. A nonunit monomial divided by $m_j$ has valuation at least $m_j-j$. These estimates are uniform in the Fourier index because finite summation preserves each lower bound. The constant test vanishes by the same conjugation. The classical weights $2m_j+2$ converge to two in weight space and the tame level stays fixed. This proves the assertion in Serre's sense and gives the normalization in (8a). A uniform bound on a strict neighborhood would require additional information beyond (8a).

## The norm-one support of the fixed binary expansion

Each weight-two primitive CM form in this space comes from an ideal character of $K$ of infinity type $(1,0)$ upon choosing the given complex embedding. Its conductor $\mathfrak f$ satisfies $3N_K\mathfrak f\mid N_0$. At $2$ and $5$ there is a single inert place, and at $3$ a single ramified place, so $\mathfrak f\mid180\mathcal O_K$. Class number one gives $\psi((\alpha))=\alpha\eta(\alpha)$ on the old units, for a character $\eta$ of $(\mathcal O_K/180)^\times$ with $\eta(e)=e^{-1}$ for $e\in\mu_6$. The nebentype is $\chi_f(c)=\chi_K(c)\eta(c)$ on rational units. Using the index character found after (4), and retaining only indices coprime to $30$ as required by support, one obtains a function $L_p$ on $(\mathcal O_K/180)^\times$ such that
$$
 (\mathbf V_p)_c(q)=\frac{\chi_K(c)}6
      \sum_{(\alpha,30)=1}\alpha L_p(\alpha/c\bmod180)q^{N_K\alpha},
 \qquad L_p(ea)=e^{-1}L_p(a).                                      \tag{9}
$$
The $\frac16$ counts the six generators of each ideal. Tame degeneracies of index greater than one vanish on the retained indices. At indices meeting $30$ both sides are zero. Exactly the same argument represents every finite row $\sigma_p^h\mathbf E_{2h}$; denote its function by $L_{p,h}$. Thus (9) also describes the finite, unnormalized rows.

Set $\mathcal N=\ker(N:(\mathcal O_K/180)^\times\to(\mathbf Z/180)^\times)$. Both $L_p$ and $L_{p,h}$ are supported on $\mathcal N$ and are unique. For any unit residue $a$ choose two generators $\alpha_i\equiv a\bmod180$ of ideals of distinct split rational prime norms. They exist by the prime ideal theorem in ray classes: the prime ideals of residual degree two are negligible, and a principal generator in the desired ray class can be changed by a sixth root of unity to give the specified residue. At $c=1$ the two prime coefficients in (9) are
$$
        \alpha_i L_p(a)+\bar\alpha_i L_p(\bar a)\qquad(i=1,2).
$$
Their two rows are independent, since proportionality would identify the nontrivial divisors of $\alpha_i/\bar\alpha_i$ at two distinct rational primes. If $a=\bar a$ the same equations still determine that one coordinate. This proves uniqueness; actual coefficients in $\mathbf Q_p$ determine values in $K_p$ by these equations. The normalized limit has support only at $n=1\bmod180$ when $c=1$, as does $\sigma_p^h\mathbf E_{2h}$. If $N_Ka\ne1\bmod180$, both prime coefficients vanish, proving the asserted support. The two determining auxiliary primes for each $a$ may be fixed once for all study primes. For the finite rows the same equations use rational integer-label coefficients and give values in $K$.

The three local norm kernels modulo $4,9,5$ have orders $6,18,6$. At the two unramified places the unit norm is surjective. Modulo $9$ there are $54$ units in $\mathcal O_K/9$ and their norms are precisely $1,4,7$: the norm is one modulo $3$, and rational-unit squares give all three residues. Hence $|\mathcal N|=648$. Sixth roots of unity act freely, leaving $108$ coordinates with the specified equivariance in (9). This count arises from the norm-one group at level $180$.

Finally the coefficient of $q^1$ at $c=1$ in (9) is $L_p(1)$. The characteristic-zero calibration in the Hecke descent gives
$$
              L_p(1)=-\frac{24D(p+1)}{p\delta}F'(0).                \tag{10}
$$
For any fixed split auxiliary prime $\ell_0=\alpha_0\bar\alpha_0$ with $\alpha_0=1\bmod180$, its coefficient in every finite row at $c=1$ equals $(\alpha_0+\bar\alpha_0)$ times its first coefficient, in characteristic zero. Equations (8)–(10) identify the arithmetic scalar remaining in the usual-primary question. Its $p$-adic value is a limit of the indicated actual centered integer-label rows. The prime-to-$p$ auxiliary coordinates determining the binary form are fixed, while the convergent sequence at those coordinates still depends on $p$. Nonvanishing of (10) for infinitely many study primes has not been established.


## 补证：Every principal character in a fixed tame CM space

完整补证原稿见 [来源笔记](../notes/2026-12-10-all-principal-characters-of-the-original-theta-pair-in-one-fixed-tame-cm-space.md)。以下保留全部证明正文。

# All principal characters of the original theta pair in one fixed tame CM space

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and let $p$ be a sufficiently large good inert prime. Write $\mathcal H=H^0(E_1,\mathcal O(90[O]))$. Fix two old sections $R,S\in\mathcal H$ over a number field containing their rigidified values. The original tests are $C,B$, where $C$ is the section for the arithmetic curve $E_{225}$ and $B$ is its unit frame. We use the signed pullback action $\rho$ of the old quaternion group $S_0$ at level $180$. For each rational unit residue $c$ define
$$
 w_c(Q)=D\,\operatorname{ev}_{(O,O)}
        \rho((Q/c)^{-1})(R\otimes S)
           \quad (Q/c\bmod180\in S_0).
$$
Extend this by zero on other residue classes. Choose a fixed integer $D>0$ clearing the finite old table; it may be shared between a fixed finite list of tests. In particular $w_c(Q)=0$ unless $NQ=c^2\bmod180$, for the quaternion norm $NQ=N_K\alpha+N_K\beta$. All tests and computations use the old line with its fixed rigidification.

We lift the entire marked group-ring row to fixed tame weight two. This gives all its principal character values, its constant and its first derivative, in the same 108 binary coordinates. In this argument the $p$-adic weight of the modular forms stays two throughout the principal-character family.

## All wild weights and the exact imprimitive correction

Choose the Teichmüller base point of norm $-1$ and $g_p=(1+p\delta)/(1-p\delta)$. For a primitive $p$-adic kernel of level $p^L$ write $j_L$ for its index in $\mathbf Z/p^{L-1}$ after division by the Teichmüller factors. In particular $j_1=0$. Take any function $f$ on these indices, with values in a finite free coefficient algebra. Set
$$
\begin{split}
 M^f_{L,c}(n)&=\sum_{\substack{NQ=p^L n\\Q\ {\rm primitive\ at}\ p}}
                                       w_c(Q) f(j_L(Q)),\\
 E^f_{L,c}(n)&=\frac1{12}\sum_{NA=n}
           \sum_{\substack{NQ_0=p^L\\Q_0\ {\rm primitive\ at}\ p}}
                                       w_c(AQ_0) f(j_L(Q_0)).
\end{split}                                                        \tag{1}
$$
Both constant coefficients vanish by the old norm condition. For $L\ge2$ define $\operatorname{Tr}f$ by summing over the $p$ lifts of each wild index at level $L-1$. With $V$ denoting $q\mapsto q^p$,
$$
                  M^f_{L,c}=E^f_{L,c}
                         -V E^{\operatorname{Tr}f}_{L-1,c/p}.       \tag{2}
$$

Indeed every primitive right kernel has twelve norm-$p^L$ integral representatives. An imprimitive product $AQ_0=pQ'$ contributes if its right kernel reduces at level $p^{L-1}$ to a line killed by $Q'$. Conversely, for every such line and every lift of it, $AQ_0=pQ'$ is possible: the required left matrix $pQ'Q_0^\dagger/p^L$ is integral, since both columns of $Q_0^\dagger$ belong to that kernel. The norm forces $p\mid n$ whenever this happens. Each line at the lower level has precisely $p$ lifts, all sharing its tame coordinate; their wild labels sum with weight $\operatorname{Tr}f$. The several left factorizations of $Q'$ are all included in $E_{L-1}$, even if $Q'$ has both coordinates divisible by an arbitrarily large power of $p$. Thus counting these products gives exactly the second term in (2), since $w_c(pQ')=w_{c/p}(Q')$. This also covers $L=2$ and retains the tame multiplicity $p+1$ over the one wild label at level one. The primitive product has exactly its own right kernel and supplies the first line of (1).

The full inert spherical calculation in [the characteristic-zero CM descent](../notes/2026-12-10-the-exact-cm-space-of-the-centered-first-moments-and-their-one-hundred-eight-old-coordinates.md) tests the whole functional $\operatorname{ev}_{(O,O)}$ on the tensor section space. At an inert auxiliary prime it changes only the left factor $A$ in (1); every $Q_0$ and its value $f(j_L(Q_0))$ stay fixed. The same Sturm argument, square-valuation argument and CM self-twist criterion there therefore apply to every coordinate of $E^f_L$, including the study-prime Hecke relation. These forms belong to the fixed space of $K$-CM weight-two systems in $M_2(\Gamma_1(3\cdot180^2))$, with fixed old multiplicities and index permutations $(\sigma_u H)_c=H_{uc}$. They satisfy $\sigma_p U_p^2 E^f_L=-pE^f_L$. For odd $L$, all allowed indices have $\chi_K(n)=-1$ and $(n,30)=1$. All CM systems vanish there and every nonidentity tame degeneracy has zero coefficients there. Consequently,
$$
              E^f_{2h-1}=0,\qquad M^f_{2h}=E^f_{2h}
                        \qquad(h\ge1).                             \tag{3}
$$
This argument uses no restriction on the parities or orders of the chosen character weights.

## Signed division of the entire modular form

Use $f_L(j)=\tau^j$ where $\tau$ has order $p^{L-1}$ and put
$$
          H_{h,c}=(-1)^hM^{f_{2h}}_{2h,p^hc}.
$$
In the natural projection to level $p^{2h-1}$ one has $H_{h+1}=pH_h$. Indeed, after that projection the weights at level $2h+2$ are the pullbacks of the weights at level $2h$. Extraction of their Fourier coefficients from the primitive sums gives $\sigma_p U_p^2$ of the preceding unsigned form with shifted index. Equation (3) and the study-prime Hecke relation then give the assertion, including the sign.

For a character of order $p^{2i}$ with $1\le i<h$ the whole $H_h$ specializes to zero. At depth $L=2i+1$ its weight is primitive and $\operatorname{Tr}f=0$; both (2) and (3) give $M^f_{2i+1}=0$. At every greater depth the form for the pulled-back character follows by extracting further $p$-divisible Fourier indices of this zero primitive sum. We may therefore divide integrally at all Fourier indices by
$$
 P_h(Y)=\prod_{i=1}^{h-1}\Phi_{p^{2i}}(1+Y),\qquad Y=\tau-1.
$$
Representatives change by multiples of $P_h\Psi_h$ with $\Psi_h=Y\prod_{i=1}^h\Phi_{p^{2i-1}}(1+Y)$. Monic division gives a unique quotient modulo $\Psi_h$. Since projection sends $P_{h+1}$ to $p P_h$ modulo $P_h\Psi_h$, the quotients form a compatible system. The $\Psi_h$ tend to zero in the maximal-ideal topology. Closedness of their principal ideals shows that the limit $\mathscr L_p^{R,S}(Y)$ is an integral power series of fixed tame CM forms. For precision about its coefficient lattice, division by the monic polynomial is a finite integral linear combination of the modular forms in the individual group coordinates of $H_h$. Each of these belongs to the fixed lattice of forms integral in their complete expansions. This lattice, a finite module over the valuation ring, is complete. A finite extension of the coefficient field accommodates the chosen old tests.

Use $\mathcal N=\ker(N:(\mathcal O_K/180)^\times\to(\mathbf Z/180)^\times)$. There is an integral array $\mathscr D_p^{R,S}(a;Y)$ supported on $\mathcal N$ with
$$
 (\mathscr L_p^{R,S})_c(q;Y)=\frac{\chi_K(c)}6
   \sum_{(\alpha,30)=1}\alpha\,
       \mathscr D_p^{R,S}(\alpha/c;Y)q^{N_K\alpha},
 \qquad \mathscr D_p^{R,S}(ea;Y)=e^{-1}\mathscr D_p^{R,S}(a;Y)
                                  \quad(e\in\mu_6).                \tag{4}
$$
Indeed this holds for every finite group coefficient by the binary expansion in the CM descent. To recover each of the 108 coordinates modulo $\mu_6$, use the two fixed degree-one prime generators $\lambda_i\equiv a\bmod180$ there. The determinant of the rows $(\lambda_i,\bar\lambda_i)$ is a fixed nonzero algebraic number. Excluding its finitely many prime divisors for the finite list of coordinates makes all inverse maps integral. Thus extraction commutes with the full signed division. This also proves uniqueness in (4).

For $c=1$ the $q^1$ coefficient of (4) is $\mathscr D_p^{R,S}(1;Y)$. At finite even depth the twelve norm-$p^{2h}$ representatives per marked kernel and the exact graph sign give
$$
            [q^1]H_{h,1}=12D\, b_h^{R,S},\qquad
            \mathscr D_p^{R,S}(1;Y)=12D\,a^{R,S}(Y),               \tag{5}
$$
where $b_h,a$ are the actual rows and signed quotients of [the all-depth graph evaluation](../notes/2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md). In particular $a^{B,B}(0)=p+1$, and
$$
 a^{C,B}(Y)=F((1+Y)^{-1}-1)\,a^{B,B}(Y),\qquad
 a^{C,C}(Y)=F(Y)F((1+Y)^{-1}-1)\,a^{B,B}(Y).                      \tag{6}
$$
These are identities at the marked coordinate $a=1$ and include the original first derivative. With a new reference section the corresponding signed rows in (5) change according to their actual components on the primitive eigenlines. Equations (4)–(6) do not require identifying the unit frame with the Yang toric vector of any particular rank-zero curve.


## 补证：Oriented split spheres and all unary transforms

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md)。以下保留全部证明正文。

# The oriented split spherical trace and the exact unary transform of every old CM coordinate

Use $\mathcal O=\mathbf Z[\omega]$, $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, $d=90$ and $\chi=\chi_{-3}$. Write $\mathcal H=H^0(E_1,\mathcal O(d[O]))$ in the same rigidified unitary frames and $e$ for evaluation at $O$. We determine the exact two oriented terms in the spherical covector at a split prime. This identifies all 108 old coordinates of [the principal-character family](../notes/2026-12-10-all-principal-characters-of-the-original-theta-pair-in-one-fixed-tame-cm-space.md) as transforms of its coordinate at one. Both tensor factors use the same unary transform. We keep the orientation even when the two old residues coincide.

## The finite unary representation

For $Nt=1$, $t\in K$, let $T_t$ be the normalized unary correspondence
$$
 (T_t v)(z)=[\mathcal O:\mathcal O_t]^{-1/2}
       \sum_{u\bmod\mathcal O_t}
             \exp(-\pi i d[u,z])\,v(t(z+u)),\qquad
 \mathcal O_t=\mathcal O\cap t^{-1}\mathcal O .
$$
The brackets denote integral oriented area. The correspondences compose exactly for coprime indices by the common-representative calculation for the [rigidified graph operators](../notes/2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md). For each unit residue $b\bmod180\mathcal O$ take a degree-one prime generator $\xi\equiv b$ of norm prime to $180$. Define
$$
                  W(b)=\frac{\xi}{\sqrt{N\xi}}\,T_{\xi/\bar\xi}.    \tag{1}
$$
This is a genuine unitary representation of $(\mathcal O/180)^\times$. On rational unit residues $u$ it acts by $\chi(u)I$. For $\epsilon\in\mu_6$, $W(\epsilon)=\epsilon U_{\epsilon^2}$, with $U_v f(z)=f(vz)$ for a lattice automorphism.

Here is a trace calculation fixing the phase in (1). Allow any $v\in\mathcal O$ with $(v,\bar v)=1$, $Nv$ prime to $180$, and $m=v+\bar v$ a unit at $2,3,5$. For $t=-v/\bar v$ one has $\mathcal O_t=\bar v\mathcal O$, $(t-1)\mathcal O_t=m\mathcal O$. The coincidence trace of the finite correspondence on the positive line gives
$$
 \operatorname{tr}T_{-v/\bar v}
 =\frac1{\sqrt{Nv}(1+v/\bar v)}
       \sum_{x\bmod m\mathcal O}\exp(\pi i d[x,(t-1)^{-1}x])
 =\chi(m)\frac{\bar v}{\sqrt{Nv}} .                               \tag{2}
$$
For the first equality apply the local holomorphic Lefschetz calculation of [the signed old action](../notes/2026-12-10-the-exact-level-one-hundred-eighty-action-and-the-sign-of-every-old-quaternion-graph.md) in dimension one: the inverse branches contribute the indicated line phases, the derivative determinant is $1-t$, and their common normalization is $1/\sqrt{Nv}$. The area pairing of the discriminant module is nonsingular at every prime dividing $m$ since $d$ is a unit there and $(t-1)^{-1}=-\bar v/m$; the alternating area coefficient is primitive there because $(v,\bar v)=1$ and $m$ is odd and prime to $3$. The quadratic phase is a unit multiple of the norm on each primary component. At split primes the two residue lines pair perfectly, and at inert prime powers $\ell^k$ the unnormalized Gauss sum is $(-1)^k\ell^k$ by summing over the last digit. The full sum is $\chi(|m|)|m|$. Since $\chi$ is odd, division by $\sqrt{Nv}\,m/\bar v$ yields the signed expression in (2).

Any two operators in (1) for the same $b$ have identical old Heisenberg covariance, since their slopes are congruent modulo $2d$. The finite Heisenberg representation on $\mathcal H$ is irreducible. To determine the possible scalar, choose a prime generator $\gamma$ of norm coprime to the candidate norms and such that $m=\gamma\xi+\bar\gamma\bar\xi$ is old-invertible. At the two inert old primes choose $\gamma/\bar\gamma$ avoiding the one forbidden norm-one residue, and at the ramified prime every unit has ratio $+1$ modulo $\delta$ and has nonzero trace. The ray-class prime ideal theorem supplies $\gamma$. Composition and (2) give
$$
 \operatorname{tr}\left(T_{-\gamma/\bar\gamma}
       \frac{\xi}{\sqrt{N\xi}}T_{\xi/\bar\xi}\right)
                 =\chi(\operatorname{Tr}_{K/\mathbf Q}(\gamma b))
                            \frac{\bar\gamma}{\sqrt{N\gamma}} .
$$
This common nonzero trace determines the normalization. The argument includes primitive products $\xi$ supported on split primes with $(\xi,\bar\xi)=1$, and units. Choosing pairwise coprime representatives proves the group law. The intertwining relations imply $W(b)^*W(b)$ is a positive scalar, and the finite order from the group law makes this scalar one. For rational $b=u$ the operator is scalar by its covariance; comparing the trace above with the trace for $b=1$ gives $\chi(u)$. Taking the representative $\xi=\epsilon$ gives the asserted formula on the six roots of unity.

## Two oriented summands in a split quaternion sphere

Fix $a$ in $\mathcal N=\ker N$ at level $180$. Write $\tau=1$ or $-1$ according as $a$ is $1$ or $-1$ modulo $\delta$. Choose a unit residue $b$ satisfying
$$
                           b/\bar b=\tau a .                         \tag{3}
$$
To verify existence, at the two unramified old places the kernel of $b\mapsto b/\bar b$ consists of rational units, and the norm map onto rational units is surjective. Modulo $9$ the unit group has order $54$ and its fixed units have order $6$. Indeed $u+v\omega$ is fixed precisely when $v\delta=0\bmod9$, which for integral $v$ is equivalent to $9\mid v$. The image of the coboundary has order $9$ and is precisely the norm-one residues reducing to $1\bmod\delta$. This proves (3). The ambiguity in $b$ is a rational unit.

Choose a prime generator $\lambda\equiv a\bmod180$ and put $\ell=N\lambda$, $s=\lambda/\bar\lambda$. Thus $\ell=1\bmod180$. On the two-variable section space, $D_a=\mathrm {diag}(a,\bar a)$ belongs to the old special unitary image. In fact, for a prime generator $\xi\equiv b$ the scalar $s_0=\tau\xi/\bar\xi$ represents $a$, and $\operatorname{diag}(s_0,s_0^{-1})$ is a lift. Its two-variable correspondence is a tensor product of the individual ones. Its least rational denominator has only split prime factors, so the signed special-unitary normalization from the old action is positive. We obtain
$$
                \rho(D_a)=U_\tau W(b)\otimes U_\tau W(b)^{-1}.      \tag{4}
$$
The inverse factor follows also from $W(\bar b)=W(b)^{-1}$, since $Nb=1\bmod3$. All scalar complex unit phases from the two lifts cancel exactly in (4).

For an integral quaternion matrix $R$ of norm $\ell$, set
$$
                  G_R=R\,\operatorname{diag}(1/\bar\lambda,1/\lambda).
$$
It is special unitary and $G_R\bmod180=R D_a$. Its denominator is $1$ or $\ell$, so its signed operator equals its geometric correspondence. The pullback convention gives $\rho(R^{-1})=\mathcal T_{G_R^{-1}}\rho(D_a)$, where $R^{-1}$ in this expression is its old reduction. We claim the full split shell satisfies
$$
 \frac1{12}\sum_{NR=\ell}(e\otimes e)\rho(R^{-1})
   =\sqrt\ell\,\big\{(eT_{s^{-1}})\otimes e
                         +e\otimes(eT_s)\big\}\rho(D_a).            \tag{5}
$$

Here is the actual character sum. Write $\mathcal O/\ell=k_+\times k_-$ with $\lambda^+=\bar\lambda^-=0$. For $u=R^\dagger x$, the images modulo $\ell$ in the two factors are a line in $k_+^2$ and its perpendicular in $k_-^2$. Every such pair occurs up to the twelve left unit multiples of $R$. Indeed the inverse-image lattice of the pair has index $\ell^2$, covolume $3\ell^2/4$, and all its norms are divisible by $\ell$. Minkowski in the open ball of squared radius $2\ell$ supplies a vector of norm $\ell$. Its quaternion perpendicular belongs to the same lattice, and the determinant $\ell$ gives a basis. The adjoint matrix supplies the corresponding $R$; a second choice of basis matrix of the same norm differs by an integral unitary quaternion, with twelve choices. One pair has $u_1^+=u_2^-=0$ and gives an integral $G_R^{-1}$. Its evaluation is $e\otimes e$.

For the other $\ell$ pairs, $u_2^+=k u_1^+$ and $u_1^-=-k u_2^-$, with $k\in\mathbf F_\ell$. At zero the correspondence evaluates the section at $(u_1/\lambda,u_2/\bar\lambda)$ with normalization $1/\ell$. Each pair of labels $(i,j)=(u_1^+,u_2^-)$ occurs once in this normalized sum. Relative to $k=0$ the coordinates change by periods $v,w$ satisfying
$$
                  v^-=-kj/\lambda^-,\qquad w^+=ki/\bar\lambda^+.
$$
The two rigid multipliers multiply to the additive phase of
$d([v,\bar\lambda u_1]+[w,\lambda u_2])/2$ divided by $\ell$, using the $k=0$ lifts. In split coordinates the two contributions have the same sign: $u_1^-=u_2^+=0$ at $k=0$, and the reversals from the area pairing and from $v^-$ cancel. The total character is $e_\ell(\pm d k i j/\delta^+)$ with the common sign depending only on the orientation of the area form. Its full $k$-sum preserves exactly $ij=0$. At $j=0$ choose $u_1=\bar\lambda u'$ and $u_2=0$; the surviving points are $(s^{-1}u',0)$ for $u'\bmod\lambda$. At $i=0$ one obtains $(0,s u')$ for $u'\bmod\bar\lambda$. The origin counted by both axes is balanced by the exceptional integral correspondence. The unary normalizations are $1/\sqrt\ell$. These observations give precisely (5).

## Identification of every old coordinate

Apply the unweighted quaternion theta sum to a variable tensor $T$ using
$$
       H_{T,c}(q)=\frac1{12}\!\!\!
         \sum_{\substack{A\ {\rm integral}\\A/c\bmod180\in S_0}}
                (e\otimes e)\rho((A/c)^{-1})T\,q^{NA}.
$$
The complete spherical proof at inert primes applies on this entire evaluation covector. It gives the fixed CM space and the same norm-one binary expansion as for the finite rows, with covectors $\Xi_a$ on $\mathcal H^{\otimes2}$ for the coefficients in that expansion. Its first coefficient is $\Xi_1(T)=(e\otimes e)T$, from the twelve unit quaternions. At the split prime $\ell$ chosen above the coefficient is
$$
                       \lambda\Xi_a+\bar\lambda\Xi_{\bar a}.
$$
All its norm-$\ell$ matrices qualify for the old action by their lifts $G_R$ and (4). Now $\sqrt\ell T_{s^{-1}}=\lambda W(\bar a)$ and $\sqrt\ell T_s=\bar\lambda W(a)$. By (3), the finite group law gives $W(a)=\tau W(b)^2$, using $W(\tau)=\tau I$ and $W(Nb)=I$. Substitution in (4) and (5), and $e U_\tau=e$, give
$$
 \lambda\Xi_a+\bar\lambda\Xi_{\bar a}
      =\lambda\tau(eW(b)^{-1})^{\otimes2}
                  +\bar\lambda\tau(eW(b))^{\otimes2}.
$$
Use two distinct prime ideals of distinct rational norms in the same marking. The determinant of the two rows $(\lambda_i,\bar\lambda_i)$ is nonzero by their divisors. Hence, including all self-conjugate $a$,
$$
              \Xi_a=\tau(eW(b)^{-1})^{\otimes2},\qquad
              \Xi_{\bar a}=\tau(eW(b))^{\otimes2}.                  \tag{6}
$$
Replacing $b$ by a rational unit times $b$ preserves these squares.

To apply (6) with the marked right kernel $Q_0$ in the even row and $c=1$ after the $p^h$ shift, factor $AQ_0/p^h=A(Q_0/p^h)$. The right factor has special-unitary reduction in $S_0$. Thus the coefficient extraction in the left variable $A$ gives exactly $\Xi_a\,\rho((Q_0/p^h)^{-1})$. The operator $W(b)^{\otimes2}$ commutes with this special-unitary operator. To check the phase, choose the generator $\xi\equiv b$ with norm coprime to the denominator of a chosen lift of the latter matrix. The scalar rational matrix $(\xi/\bar\xi)I$ commutes with the lift and its correspondence index is coprime to that of the lift. The two ordered products of actual geometric correspondences consequently agree, and the two scalar normalizations preserve that equality. This also proves the commutation for a general left variable in $S_0$.

It follows at every finite depth, and hence for the complete signed series of the principal-character family, that
$$
 \boxed{\displaystyle
   \mathscr D_p^{R,S}(a;Y)
     =\tau\,\mathscr D_p^{\,W(b)^{-1}R,\,W(b)^{-1}S}(1;Y).}         \tag{7}
$$
A common clearing factor $D$ can be used for all the finitely many old tests. If $R,S$ are eigenvectors of the unary representation with characters $\nu_R,\nu_S$, the multiplier in (7) is $\tau/(\nu_R(b)\nu_S(b))$. One must use the actual old sections to specialize these characters; the geometric frame $B$ used to divide the original angular coordinate has its own row. In particular switching to a Yang eigenvector with nonzero value at the origin can calibrate the mixed derivative, whereas equality of the full resulting series with the frame row would require their entire principal-character coordinates to agree. The formula determines the marked transformation of those rows and leaves the variation of their arithmetic scalar with the study prime open.


## 补证：The physical reference and the twenty-seven rational cubic twists

完整补证原稿见 [来源笔记](../notes/2026-12-10-twenty-seven-rational-cubic-twist-rows-for-the-original-derivative-with-its-physical-reference.md)。以下保留全部证明正文。

# The physical reference realizes the original signed derivative in twenty-seven rational cubic-twist rows

Let $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\omega]$, $\delta^2=-3$, and work in the original line $L=\mathcal O_{E_1}(90[O])$ with differential $dx/(2y)$. Use the spherical first section $C=s_{225}$ up to its fixed normalization. Write $B=(x\sigma^2)^{45}$ for the original unit frame and
$$
               R_0=a_{5625}/a_{5625}(0)
$$
for the normalized physical reference in this same degree. Its origin value one and its actual old toric vectors at $2,3,5$ are given in [the scalar-five source](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md). At a sufficiently large inert prime set $r=p+1$ and let $D$ denote angular coordinates of tame sums in a common invariant frame, as in [the corrected quaternionic comparison](../notes/2026-12-10-a-fixed-rational-scalar-in-the-complete-convolution-of-the-original-quaternionic-and-theta-rows.md). The two quotients
$$
            F=D_C/D_B,\qquad F_0=D_C/D_{R_0}
$$
satisfy $F_0'(0)=F'(0)$ because $D_C(0)=0$ and $D_B(0)=D_{R_0}(0)=r$.

For $\mathbf i=(i,j,k)\in\{0,1,2\}^3$ define $m_{\mathbf i}=2^i3^j5^k$ and
$$
                   f_{\mathbf i}=f_{E_{225m_{\mathbf i}^2}} .
$$
Sixth powers in the coefficient can be removed by rational isomorphism. We prove that the original derivative is, up to its stated scalar, the sum of twenty-seven coefficients $\beta_{\mathbf i,p}\in\mathbf Q_p$ of this explicit fixed list of CM newforms. More precisely the entire new limit has Fourier expansion
$$
 (\mathcal V_p^{\,0})_c
    =\sum_{\substack{n\ge1\\ (n,30)=1\\n\equiv c^2\bmod180}}
       \left(\sum_{\mathbf i}\beta_{\mathbf i,p}\,a_n(f_{\mathbf i})\right)q^n,
 \qquad
 \sum_{\mathbf i}\beta_{\mathbf i,p}
         =-\frac{24D_0(p+1)}{p\delta}F'(0).                          \tag{1}
$$
Here $D_0>0$ clears the fixed old weights for $(C,R_0)$, and $c$ runs over units modulo $180$. The twenty-seven coefficients are unique. In each finite centered even row, prior to its signed scalar normalization, the same expansion holds with rational coefficients. These assertions use the definite endomorphism $\sigma_p U_p^2$ on the old module of level $3\cdot180^2$.

## The partial signs act trivially on the physical pair

Let $Z$ be the eight-element group of rational unit residues modulo $180$ that are independently $+1$ or $-1$ modulo $4,9,5$. For $z\in Z$, the scalar $zI$ belongs to the finite special unitary image $S_0$. Indeed the specified local central matrices are images of the local quaternion norm-one group and may be approximated simultaneously by rational norm-one matrices via the Cayley parametrization; old congruence is open.

The old representation on the two-slot section space is a genuine action $\rho$ with its trace fixed in [the level-$180$ normalization, (1)–(5)](../notes/2026-12-10-the-exact-level-one-hundred-eighty-action-and-the-sign-of-every-old-quaternion-graph.md). On the one-slot finite Heisenberg representation choose a unitary intertwiner $J_z$ implementing the partial inversions, normalized by $J_z^2=1$. This exists by uniqueness of the representation with its marked central character. Equivalently use the local inversions on the primary factors of the theta group, acting identically on the other factors. The action on lifted translations is determined modulo $180=2\deg L$; the dyadic signs are included in that statement. On the tensor product $\rho(zI)=a J_z\otimes J_z$ for some $a=\pm1$, since both intertwiners square to one.

We check the scalar. Take $k=\operatorname{diag}(e,\bar e)$ with $e=-\omega$ if $z=1\bmod3$, and $e=\omega$ otherwise. The residue $2-z(e+\bar e)$ is a unit at $2,3,5$, congruent to one at three. The integral rotation $k$ has operator $U_e\otimes U_e^{-1}$, where $U_e$ is the rigidified unitary rotation of a single slot. Formula (5) of the level-$180$ normalization thus gives
$$
       1=\operatorname{tr}(\rho(k)\rho(zI))
         =a\left|\operatorname{tr}(U_eJ_z)\right|^2 .
$$
Here $J_z$ is self-adjoint and the equality of the two single-slot traces under conjugation uses cyclicity. It follows that $a=1$.

Both $C$ and $R_0$ are eigenvectors of the single-slot partial inversions: those inversions come from the norm-one tori in their true old local tests. Whatever common splitting is used for a single slot, the quotient of their eigencharacters at each old place is a cubic character, since the rational parameters $15$ and $75$ differ by $5$. Its value at either local sign is one. Hence the two eigenvalues of $J_z$ agree. As they are signs, their product is one. We get
$$
                  \rho(zI)(C\otimes R_0-R_0\otimes C)
                               =C\otimes R_0-R_0\otimes C.           \tag{2}
$$
The normalized $R_0$ is defined over $\mathbf Q$ by the descent in the corrected comparison. In particular the old weight obtained by evaluating this alternating tensor, followed by multiplication by $D_0/\delta$, is integral for a fixed $D_0$.

## The norm-one group and the cubic twists

Repeat the proof of [the complete weight-two CM descent](../notes/2026-12-10-the-exact-cm-space-of-the-centered-first-moments-and-their-one-hundred-eight-old-coordinates.md) with this alternating tensor. Its inert spherical identity holds on the whole evaluation functional, its Hecke factorization works for any test, and complex conjugation and the independent sixth-root rotations preserve the marked weights in the same way as before. The complete graph moment identity uses $D_C/D_{R_0}$. It therefore reads the same first derivative, with $D_0$ in the normalization. Write
$$
 U=(\mathcal O/180)^\times,\quad \mathcal N=\ker(N:U\to(\mathbf Z/180)^\times),
 \quad H=\mathcal N/\mu_6,\quad \chi_K=\chi_{-3}.
$$
The descent gives a unique function $\mathcal L_p$ supported on $\mathcal N$, with $\mathcal L_p(ea)=e^{-1}\mathcal L_p(a)$ for $e\in\mu_6$. For the present pair (2) implies $w_{zc}=w_c$, since $(Q/(zc))^{-1}$ and $(Q/c)^{-1}$ differ by the central $zI$ and have the same support. Thus the entire old vectors agree at $zc$ and $c$, including their finite-row analogues after the $\sigma_p^h$ relabeling. The binary expansion (9) in the descent then gives
$$
             \mathcal L_p(za)=\chi_K(z)\mathcal L_p(a)
              \quad(z\in Z,\ a\in\mathcal N).                        \tag{3}
$$
For example at $c=1$, the two coefficient sequences at $1,z$ coincide; uniqueness of the supported binary-coordinate expansion gives (3). This step uses the changed reference; the conclusion proved for the original frame itself is the equality of the marked scalar in (1).

The local norm kernels at the inert primes $2,5$ modulo $4,5$ are both cyclic of order six. At $2$ the six roots of unity give all six residues, as at five. At $3$ the kernel modulo $9$ has order eighteen and is the direct product of the six roots of unity with the order-three subgroup generated by $1+3\delta$. Its norm is $1\bmod9$, and $1+3\delta$ is trivial modulo $3$ whereas neither nontrivial cubic root of unity is. Consequently
$$
               H\simeq C_6^2\times C_3,\qquad H[2]=Z/\{\pm1\}.
$$
The norm image has order $24$; only the local norm at three has index two in the corresponding rational unit group. Let $\eta_{225}$ denote the finite unit character in $\psi_{225}((\alpha))=\alpha\eta_{225}(\alpha)$. Its value on rational units is $\chi_K$, since $f_{225}$ has trivial nebentype. Thus (3) says precisely that $\mathcal L_p/\eta_{225}$ is a function on $H/H[2]\simeq C_3^3$.

For each $m_{\mathbf i}$ let $\xi_{\mathbf i}$ be the relative finite character for $E_{225m_{\mathbf i}^2}$ versus $E_{225}$. This is the cubic Kummer character of $m_{\mathbf i}$ or its inverse, consistently throughout. Each conductor divides $180\mathcal O$. At $2$ and $5$ these prime-to-residual-characteristic cubic characters are tame, and they are unramified at every other place away from $3$. At three, local class field theory and the logarithm show that every element of $1+\delta^4\mathcal O_3$ is a cube in $K_3$: the logarithm and exponential are mutually inverse on $1+\delta^2\mathcal O_3$ and $\delta^2\mathcal O_3$, and $3\delta^2\mathcal O_3=\delta^4\mathcal O_3$. This gives the asserted conductor. All these characters are trivial on global units in the finite idelic unit product, have $\xi^c=\xi^{-1}$ and take values in $\mu_3$. They restrict to characters of $H/H[2]$.

The restrictions are distinct. A relative character $\xi$ trivial on $\mathcal N$ satisfies $\xi(u)^2=\xi(u/\bar u)=1$ on all finite residue units. It is consequently unramified everywhere, hence trivial by $h_K=1$. The corresponding Kummer parameter must be a cube in $K$. At primes above $2,3,5$, its valuations are the exponent at two, twice the exponent at three and the exponent at five, respectively. Thus all three exponents are zero modulo three. Counting gives exactly all twenty-seven characters of $H/H[2]$.

## Recovery on the full congruence classes

Write $\eta_{\mathbf i}=\eta_{225}\xi_{\mathbf i}$. The finite Fourier expansion just proved is
$$
          \mathcal L_p(a)=\sum_{\mathbf i}\beta_{\mathbf i,p}
                                      \eta_{\mathbf i}(a)
             \quad (a\in\mathcal N).
$$
On rational unit residues every $\eta_{\mathbf i}(c)=\chi_K(c)$, by the trivial nebentype. In the binary theta formula
$$
        (\mathcal V_p^{\,0})_c(q)
       =\frac{\chi_K(c)}6\sum_{(\alpha,30)=1}
            \alpha\mathcal L_p(\alpha/c)q^{N\alpha}
$$
the support condition is exactly $N\alpha=c^2\bmod180$. On that support the factors at $c$ cancel. Summing the six generators of each ideal gives precisely the Fourier coefficients of the primitive CM forms on the prime-to-$30$ indices. This proves (1). For $c=1$, the congruence filter can equivalently be written as the average of the twenty-four norm-image Dirichlet characters; extensions differing by $\chi_K$ give the same CM twist.

For the centered finite rows their integral Fourier coefficients determine $\mathcal L_{p,h}(a)\in K$ from two split prime-norm indices in each old residue, as in the descent. Since the coefficients are rational, conjugating the binary expansion and replacing $\alpha$ by $\bar\alpha$ gives $\overline{\mathcal L_{p,h}(\bar a)}=\mathcal L_{p,h}(a)$ by uniqueness. Every rational-curve character has $\overline{\eta_{\mathbf i}(\bar a)}=\eta_{\mathbf i}(a)$. Therefore all its finite-row Fourier scalars belong to $\mathbf Q$. Taking the signed coefficientwise limit over $h$ proves $\beta_{\mathbf i,p}\in\mathbf Q_p$. Finally the coefficient of $q^1$ is the sum in (1) because every normalized newform has $a_1=1$. Formula (10) of the weight-two descent with the new physical pair yields its stated scalar.

Here $E_{225}$ and the reference $E_{5625}$ occur among the same twenty-seven explicit curves; the latter is obtained with $m=5$. The numbers $\beta_{\mathbf i,p}$ are the coefficients of the primitive centered logarithmic projection in this basis. Identifying an individual coefficient with a regulator or obtaining nonvanishing of their required sum for infinitely many $p$ requires a further arithmetic input.


## 补证：The single coefficient-nine carrier and the retained cubic projector

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-single-coefficient-nine-cm-form-in-the-physical-first-moment-and-its-cubic-galois-projector.md)。以下保留全部证明正文。

# The single coefficient-nine CM form in the physical first moment and its cubic Galois projector

Write $E_B:y^2=x^3+B$, $K=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$ and $\delta=1+2\omega$. Choose the holomorphic CM type, the invariant differential $dx/(2y)$, and the original normalized pair in degree $90$ on $E_1$,
$$
 C=s_{225},\qquad R_0=a_{5625}/a_{5625}(0).
$$
Let $p$ be an inert study prime satisfying the fixed good-prime assumptions of [the signed comparison](../notes/2026-12-10-a-fixed-rational-scalar-in-the-complete-convolution-of-the-original-quaternionic-and-theta-rows.md). The original unit frame $B=(x\sigma^2)^{45}$ and the arithmetic reference $R_0$ give $F=D_C/D_B$ and $F_0=D_C/D_{R_0}$. Since $D_C(0)=0$ and $D_B(0)=D_{R_0}(0)=p+1$, their derivatives agree at zero. Work with the physical pair $(C,R_0)$ throughout the Hecke decomposition. Let $D_0$ be its fixed denominator in the integral centered-moment construction.

For every $c\in(\mathbf Z/180)^\times$ the complete limit and its first scalar satisfy
$$
 (\mathcal V_p^0)_c(q)=L_p(1)
       \sum_{\substack{n\equiv c^2\bmod180\\(n,30)=1}}
             a_n(E_9)q^n,\qquad
 L_p(1)=-\frac{24D_0(p+1)}{p\delta}F'(0).                 \tag{1}
$$
Each finite even centered row has the same restricted Fourier expansion, with its own rational first scalar. This identifies the Hecke system even at primes away from the full ray, on every retained index. The arithmetic product attached to the original pair retains a nontrivial order-three Artin character. It can be realized on a fixed cubic field by a degree-$27$ rational isogeny.

## The single-character calculation

Use the norm-one group $\mathcal N\subset(\mathcal O_K/180)^\times$ and its actual finite evaluation functional from [the full centered descent](../notes/2026-12-10-the-exact-cm-space-of-the-centered-first-moments-and-their-one-hundred-eight-old-coordinates.md). For $\alpha\in\mathcal N$ write $\tau=\pm1$ for its residue modulo $\delta$, and choose $b$ with $b/\bar b=\tau\alpha$. A split prime generator $\lambda\equiv b\bmod180$ may represent it. In the reduced sigma frame the unary correspondence is
$$
 W(b)=\frac{1}{\bar\lambda}\operatorname{Tr}_{[\bar\lambda]}[\lambda]^*.
                                                               \tag{2}
$$
Here the pullback and transfer are between the symmetric theta lines with their common rigidification. A rational prime norm $\ell$ gives exactly $\ell$ points of the trace fiber. The factor $1/\bar\lambda$ includes the two factors $1/\sqrt{\ell}$, one from the unitary correspondence and one from its finite descent, and the factor $\lambda$. [The oriented split-shell factorization, (6)–(7)](../notes/2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md) on the two slots evaluates at $\alpha$ by the covector
$\tau(\operatorname{ev}_0W(b)^{-1})^{\otimes2}$. It holds for both orientations of the two-slot alternating input and for each centered finite row. Each of $C,R_0$ is an eigenvector for (2). Indeed at the old places it intertwines exactly the norm-one rotation on the finite Heisenberg translations. Its ratio to the common adelic Weil lift of this rotation is scalar by irreducibility. At the three nonsplit old places the specified characters in the scalar-five Schwartz model are one-dimensional. Denote the eigenvalues by $w_C(b), w_R(b)$. The complete centered functional therefore satisfies
$$
 L_{p,h}(\alpha)=\frac{\tau}{w_C(b)w_R(b)}L_{p,h}(1),\qquad
 L_p(\alpha)=\frac{\tau}{w_C(b)w_R(b)}L_p(1).                \tag{3}
$$
The same multiplier applies to the complete signed principal-character series of this physical pair by (7) of the oriented split-shell calculation. These equations also hold when a first coefficient is zero. The unit-rotation and rational-unit laws for $W$ make their right sides independent of the choice of $b$. The old coefficient on $\mathcal N$ is one character. By [the central sign and cubic character calculation](../notes/2026-12-10-twenty-seven-rational-cubic-twist-rows-for-the-original-derivative-with-its-physical-reference.md), it is among the restrictions $\eta_{225m^2}$ for $m=2^i3^j5^k$, $0\le i,j,k<3$, with
$$
 \psi_B((b))=b\,\eta_B(b)
$$
for prime-to-$30$ principal ideals. In particular $\eta_B(\alpha)=\tau\eta_B(b)^2$ on the representation above. This convention uses the ideal generator in the holomorphic CM type.

We identify the absolute character in (3) by an exact split calculation on the given geometric sections. The comparison line used to determine the orientation is the actual $E_{25}$ section
$$
 G_{25}=\sigma^{30} P_{25}(x^3),\quad
 P_{25}(X)=(X^2+20X-8)(X^3-96X^2+48X+64).
$$
Its realization and normalized central value one are proved in [the scalar-five construction, (1)–(10)](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md). Pulling it back by $[\delta]$ puts it on the same degree-$90$ line as $C$ and $R_0$. The transfer in (2) commutes with this pullback because $N\delta=3$ is coprime to $\ell$. This follows directly from the bijection of transfer fibers and the normalized identities of symmetric theta lines. Thus its eigenvalue can be computed in degree $30$.

Here is why a common orientation for the relative characters suffices. In the scalar-five theory the splitting character is fixed as $\chi=\psi_{25}N^{-1/2}$. For each label the toric character satisfies $\chi\widetilde\eta_{B,0}=\psi_B N^{-1/2}$, where $\widetilde\eta(z)=\eta(z/\bar z)$. The old Weil eigenspace has character $\bar\eta_{B,0}$ by [Yang, (2.8) and Corollary 2.4](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf). In any two labels the splitting scalar cancels. The geometric isogeny action and this adelic action have one common choice of direct or inverse torus convention at all three old places. To see the uniformity, apply the transfer to the rational Heisenberg shifts $D_v$. Their geometric shifts are $w=-\bar v\Omega/8$ on the degree-$480$ cover in (7) of the scalar-five construction, with the same formula for every rational $v\in K$. Passing to the given cover changes this by one fixed $K^\times$ scalar. Conjugation of that shift by $f(z)\mapsto f(tz)$ replaces $w$ by $w/t$. Transfer commutes with the same conjugation on the finite theta group for $t=\lambda/\bar\lambda$, since the denominator is invertible there. This yields the same rational torus map at every old place. The old good-vacuum factors outside the three old places cancel in ratios; the finite Hecke twist at a prime generator follows from the principal idele relation. Consequently there is one $\epsilon\in\{1,-1\}$ such that
$$
 \frac{w_B(\lambda)}{w_{25}(\lambda)}
   =\left(\frac{\eta_B(\lambda)}{\eta_{25}(\lambda)}\right)^\epsilon
                      \quad(B=225,5625).                           \tag{4}
$$
The next calculation fixes that common convention and independently tests it on three different generators. Each individual $w_B$ is in $\mu_6$: (2) has finite image, is defined over $K$, and acts on the corresponding $K$-line. For $C,G_{25}$ this also follows immediately from their rational polynomials. The six possibilities stay distinct under reduction at any of our testing primes.

## The three complete trace fibers

Let $\lambda=a+b\omega$ have norm $\ell$, and let
$$
 r_\lambda(z)=\frac{\sigma(\lambda z)}{\sigma(z)^\ell}
      =\lambda\prod_{T\in(E_1[\lambda]\setminus0)/\{\pm1\}}
                            \big(x(z)-x(T)\big).
$$
Its divisor and leading term give this equality since $\ell$ is odd. For the invariant section $V=\sigma^d P(x^3)$ the eigenvalue in (2) can be evaluated at $[\bar\lambda]Z$ by
$$
 w_V(\lambda)=
 \frac{\sum_{S\in E_1[\bar\lambda]}
    \left(\frac{r_\lambda(Z+S)}{r_{\bar\lambda}(Z+S)}\right)^d
                     P\big(x([\lambda](Z+S))^3\big)}
      {\bar\lambda\,P\big(x([\bar\lambda]Z)^3\big)}.                \tag{5}
$$
We use the degree-fourteen $P_{225}$ of [the original division divisor, (2)](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). At a good testing prime the reduced expression (5) reads the characteristic-zero eigenvalue exactly as a sixth root. The certificate finds four denominator-unit fibers for each $\ell$, sums every point of each kernel and checks that every fiber gives the same two values. The reduction primes are split of the form $r=N(1+6m\ell\omega)$. All $E_1[2\delta]$ are rational at such primes: $x^3+1$ splits and $(0,\pm1)$ are the nonzero $\delta$-torsion. Thus the CM Frobenius, up to complex conjugation, is the generator congruent to $1$ modulo $2\delta$, giving $E_1[6m\ell]$ rational there. The script also constructs and checks all points of the two order-$\ell$ kernels directly, including their disjointness away from the origin.

| $\ell$ | $\lambda$ | $r$ | $\omega\bmod r$ | $w_{225}$ | $w_{25}$ | $(w_{225}w_{5625})^{-1}$ |
|---:|---|---:|---:|---|---|---|
| $7$ | $3+\omega$ | $1723$ | $1681$ | $\omega^2$ | $1$ | $\omega$ |
| $13$ | $4+\omega$ | $6007$ | $5929$ | $-1$ | $-\omega$ | $1$ |
| $19$ | $5+2\omega$ | $207481$ | $207025$ | $\omega^2$ | $\omega$ | $\omega$ |

For each coefficient $B$ and each of the three $\ell$, direct counting on $y^2=x^3+B$ over $\mathbf F_\ell$ gives the trace of $\eta_B(\lambda)\lambda$. Exactly one of the six unit multiples of $\lambda$ gives this trace. This follows also because equality of two traces for distinct units would make one element the conjugate of the other, with the wrong prime ideal. Comparing the first two measured columns in (4) selects $\epsilon=-1$ uniquely. The last column then follows from (4) with $B=5625$.

Checking the three last-column entries against $\eta_{225m^2}(\lambda)^2$ gives **exactly** $(i,j,k)=(0,0,2)$. Its curve has $B=140625=9\cdot5^6$, hence is rationally isomorphic to $E_9$. This checks all twenty-seven characters by direct finite-field counts. Independently the cubic symbols of $2,3,5$ at the three primes distinguish the twenty-seven vectors because their exponent matrix over $\mathbf F_3$ has full rank. The data and comparisons are reproducible in the [certificate](../scripts/verify_three_split_traces_of_the_physical_e225_section.py). The [Actions job](https://github.com/Rogerhu12/math-research-public/actions/runs/48466108038/job/148878441299) at head $c8a97ce9ab7e258786171ccb38e4897bf42abcb1$ produced report SHA-256 $b0a81f6f050d1ac74182474d001c0f2630f0ec6772f92956892be2d65d2c4aac$. Inserting the resulting $\eta_9$ into the norm-one Fourier formula and summing the six generators of each ideal proves (1).


## The order-three character on the fixed cubic field

Let $u=\sqrt[3]{5}$ be the real root, $M=\mathbf Q(u)$ and $H=K(u)$. Write $\sigma u=\omega u$ and let $\sigma$ fix $K$. Complex conjugation fixes $u$ and inverts $\sigma$. The Galois group of $H/\mathbf Q$ is $S_3$. The order-three character $\xi$ of $\operatorname{Gal}(H/K)$ occurs in the standard representation $\rho=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\xi$. The two choices $\xi,\xi^{-1}$ give the same induced representation. The original two CM characters differ from $\psi_9$ by these opposite cubic characters: $225/9=5^2$, $5625/9=5^4$. Restriction to $G_K$ and induction give the exact equality of representations and primitive Artin $L$-functions
$$
 V_p(E_9)\otimes\rho \simeq V_p(E_{225})\oplus V_p(E_{5625}),\qquad
 L(E_9,\rho,s)=L(E_{225},s)L(E_{5625},s).                         \tag{6}
$$
In particular checking the holomorphic carrier in (1) does not remove the cubic character at $5$ in (6).

There is an explicit integral form away from $3$. Over $M$ the maps
$$
 i_1(x,y)=(u^{-2}x,u^{-3}y),\qquad
 i_2(x,y)=(u^{-4}x,u^{-6}y)
$$
identify the last two curves with $E_9$. The map $(R,P,Q)\mapsto R+i_1(P)+i_2(Q)$ induces a rational homomorphism
$$
 E_9\times E_{225}\times E_{5625}
               \longrightarrow \operatorname{Res}_{M/\mathbf Q}E_9. \tag{7}
$$
Over $H$, identify all source and target factors with $E_9$. On the three embeddings $u,\omega u,\omega^2u$ its matrix is
$$
 \begin{pmatrix}1&1&1\\1&\omega&\omega^2\\1&\omega^2&\omega\end{pmatrix}.
$$
Its conjugate transpose composed with it is $3I$. Its determinant is $\pm3\delta$ of norm $27$, giving degree $27$ on the complex uniformization, with kernel killed by $3$. Consequently for every $p>3$ (including good split and inert primes) (7) induces isomorphisms on the full $p$-power Tate modules and on each $p^n$-torsion. It identifies the respective local Kummer images since its quasi-inverse has composition $[3]$. Shapiro globally and over each completion therefore identify the usual finite-level Selmer groups and, after the Mordell–Weil quotient, the entire usual $\Sha[p^\infty]$ over $M$ with the direct sum of the corresponding three groups over $\mathbf Q$. This includes primes of bad reduction. The degree argument requires no prior finiteness of a primary group.

For example, for every $p>3$ one can explicitly remove the $E_9$ component by the Galois idempotent $1-(1+\sigma+\sigma^2)/3$ on the three embedded copies over $H$. Over $K$ the two CM eigenspaces then separate by the idempotents $3^{-1}\sum_{j=0}^2[\omega]^{-kj}\sigma^j$ for $k=1,2$. In Mordell–Weil points, the two independent original rational points map to
$$
 i_1(-6,3)=(-6/u^2,3/5),\qquad i_1(6,21)=(6/u^2,21/5).             \tag{8}
$$
They satisfy $\sigma P'=[\omega]P'$. The opposite eigencharacter comes from $E_{5625}$. Its rational rank is zero and its $K$-rank is zero as well: the quadratic twist by $K$ is the rational $3$-isogenous CM curve $E_{-27\cdot5625}$. Meanwhile any rational point of $E_9$, including $(3,6)$, is killed by the displayed nontrivial projector.

At an inert $p>5$, $u$ has a unique value in $\mathbf Q_p$ and all three roots lie in $K_p$. The pullback of $dx/(2y)$ along $i_1$ has multiplier $u$. Thus for either $P=(-6,3)$ or $P=(6,21)$ the three Galois logarithms of (8), in this order, are
$$
 u\log_{E_{225}}(P)\,(1,\omega,\omega^2).                           \tag{9}
$$
The formula is exact after multiplication into the formal group, hence also for the group logarithm. Any two fixed linear functionals of this three-place logarithm give a matrix on the two points of rank at most one. In particular its determinant vanishes. The nonzero arithmetic scalar required by (1) cannot be deduced from two independent evaluations of these linear logarithms. A height or a derived reciprocity formula on the nontrivial cubic component would have to address the same original rank-two group identified by (6)–(8). The finite trace calculation gives no nonvanishing assertion across infinitely many study primes.


## 补证：The physical coefficient-144 carrier and a fixed rational winding symbol

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-rank-zero-coefficient-144-form-in-the-physical-moment-and-its-rational-winding-symbol.md)。以下保留全部证明正文。

# The rank-zero coefficient-144 form in the physical moment and its rational winding symbol

Let $K=\mathbf Q(\omega)$, $\delta=1+2\omega$, $\omega^2+\omega+1=0$, and $E_d:y^2=x^3+d$. Keep the original degree-$90$ line on $E_1$, with CM differential $dx/(2y)$, the rank-two section $C=s_{225}$ and the unit frame $B=(x\sigma^2)^{45}$. Take the following two arithmetic reference sections on that same line,
$$
 R_0=a_{5625}/a_{5625}(0), \qquad R_*=a_{22500}/a_{22500}(0).
$$
We determine the form obtained with $R_*$ and a fixed rational modular symbol which reads the original first derivative from its Fourier rows. The associated triple product has the exact complex central order of $E_{225}$. The coefficients of $E_{144}$ supply a rank-zero form in this comparison.

## The physical reference and its Hecke character

The [two positive binary axes](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md) identify the original section $a_{22500}(z)=F_{22500}(c_*\delta z/4)$, of degree $480\cdot3/16=90$, in the same reduced theta frame as $a_{225}$. They identify its three old toric vectors and prove $a_{22500}(0)\ne0$, with $L(E_{22500},1)\ne0$. The ratio $22500/5625=2^2$ changes the actual cubic character at the old places. We keep this change in the compact action.

Fix an inert study prime $p$ satisfying the good-prime assumptions of the [signed comparison](../notes/2026-12-10-a-fixed-rational-scalar-in-the-complete-convolution-of-the-original-quaternionic-and-theta-rows.md) and exclude the finitely many primes dividing the fixed denominators of the reference sections. Take $D_*>0$ clearing the physical pair for the [centered moment](../notes/2026-12-10-the-exact-cm-space-of-the-centered-first-moments-and-their-one-hundred-eight-old-coordinates.md). The signed coordinates of the normalized sections satisfy
$$
 D_C(0)=0,\qquad D_B(0)=D_{R_0}(0)=D_{R_*}(0)=p+1.
$$
In the original marked variable $Y$ this gives
$$
 F_*=\frac{D_C}{D_{R_*}},\qquad F=\frac{D_C}{D_B},\qquad
 F_*'(0)=F'(0).                                                     \tag{1}
$$
The two complete quotients differ by the unit $D_B/D_{R_*}$. Formula (1) uses only its value at zero.

For a unit residue $\alpha$ of norm one modulo $180$ put $\tau=\alpha\bmod\delta\in\{1,-1\}$ and choose $b/\bar b=\tau\alpha$ modulo $180$. Write $\psi_d((b))=b\eta_d(b)$ in the holomorphic ideal convention. For $W(b)$ the oriented split isogeny correspondence and $w_R(b)$ its eigenvalue on the toric section $R$, the [two-slot factorization, (6)–(7)](../notes/2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md) gives multiplier $\tau/(w_C(b)w_R(b))$. It applies at every finite even centered level and in the complete limit. The selected $R_*$ is an eigenvector because its three compact toric character vectors occur on the specified physical axes. The global orientation calibration in [the coefficient-nine calculation, (2)–(5)](../notes/2026-12-10-the-single-coefficient-nine-cm-form-in-the-physical-first-moment-and-its-cubic-galois-projector.md) gives
$$
 \frac{\tau}{w_C(b)w_{R_0}(b)}=\eta_9(\alpha),\qquad
 \frac{w_{R_0}(b)}{w_{R_*}(b)}=\frac{\eta_{22500}(b)}{\eta_{5625}(b)}.
$$
For the latter identity, the change of the old Weil character in Yang's toric line is the inverse of the change of the finite ideal character. The comparison of the geometric and adelic torus actions uses the same global map of Heisenberg shifts $v\mapsto-\bar v\Omega/8$ on the common cover. The calibration fixes its sign $-1$ before specifying either label. Normalizing each section at zero leaves these eigenvalues unchanged.

For rational $a$ prime to the test ideal let $\vartheta_a=\eta_{d a^2}/\eta_d$. These are cubic Kummer characters, multiplicative in $a$ and independent of $d$, by the CM isomorphism over $\sqrt[3]{a}$. In particular $\eta_{22500}/\eta_{5625}=\vartheta_2$ and $\eta_{144}/\eta_9=\vartheta_4$. Since $\vartheta_4^2=\vartheta_{16}=\vartheta_2$, and $\eta_d(\alpha)=\tau\eta_d(b)^2$, the complete new multiplier is $\eta_{144}(\alpha)$. Write $f=f_{144}=\sum a_n q^n$ for the normalized primitive rational weight-two form of $E_{144}$. In the notation of the centered descent, every genuine finite even moment and its limit now satisfy
$$
 (\mathcal V_{p,h}^*)_c(q)=L_{p,h}^*(1)
       \sum_{\substack{n\equiv c^2\bmod180\\(n,30)=1}} a_n q^n,\qquad
 (\mathcal V_p^*)_c(q)=L_p^*(1)
       \sum_{\substack{n\equiv c^2\bmod180\\(n,30)=1}} a_n q^n,
 \qquad L_p^*(1)=-\frac{24D_*(p+1)}{p\delta}F'(0).                  \tag{2}
$$
Indeed the norm-one coefficient just found multiplied by the holomorphic generator gives the ideal coefficient $\psi_{144}$. The six generators contribute equally in the fixed norm class, as in (1) of the coefficient-nine calculation. Each identity remains valid when that level has zero first scalar; no division by a moment has been used.

## A fixed rational winding functional

Set $U=(\mathbf Z/180)^\times$. For an array $S=(S_c)_{c\in U}$ write $A(S)=\frac18\sum_{c\in U}S_c$. Its effect on the restricted rows in (2) is to retain each square residue once. Indeed $U\simeq C_2\times C_6\times C_4$ and $|U[2]|=8$. Write $f^{[30]}$ for the form with all coefficients at indices divisible by $2,3,5$ deleted. Multiplying the coefficients of this form by the indicator of squares gives the fixed oldform
$$
 f_{\square}=\frac18\sum_{\varepsilon\in\widehat U[2]}
                 f^{[30]}\otimes\varepsilon .
$$
The three independent generating characters are $\chi_{-4},\chi_{-3},\chi_5$. The twist by $\chi_{-3}$ fixes $f^{[30]}$ since $f$ has CM by $K$. At the split primes $7$ and $13$ its traces are $a_7=5$ and $a_{13}=2$. The pairs $(\chi_{-4}(\ell),\chi_5(\ell))$ are $(-1,-1)$ and $(1,-1)$ respectively. Thus the rational Hecke operator
$$
 \mathcal E=\frac14(1+T_7/5)(1+T_{13}/2)
$$
selects precisely the two twists $1,\chi_{-3}$ on the above span. The good Hecke operators commute with the fixed depletion. This proves
$$
             \mathcal E f_\square =\tfrac14 f^{[30]}.                 \tag{3}
$$

Here the winding period is nonzero. Indeed the integral model $y^2+y=x^3+2$ gives $E_{144}$ by $X=4x$, $Y=8y+4$. Its primitive conductor is $243$ and its functional equation has sign $+1$. The model, Euler factors and Fricke data are recorded for [243.b2](https://www.lmfdb.org/EllipticCurve/Q/243/b/2/) and [its primitive form](https://www.lmfdb.org/L/2/3e5/1.1/c1/0/3). Positivity can be checked with a rational margin. Put $t=\exp(-2\pi/\sqrt{243})$, so $3/5<t<7/10$. Splitting the Mellin integral at the Fricke midpoint gives $L(f,1)/2=\sum a_n t^n/n$. Among $1\le n\le7$ the only nonzero terms are $t,-t^4/2,5t^7/7$. Deligne's bound gives $|a_n|/n\le d(n)/\sqrt n\le2$, hence
$$
 L(f,1)/2 > 3/5-(7/10)^4/2-2(7/10)^8/(1-7/10)>0 .
$$

Take the winding integral on the result of (3), normalized by the same integral of $f$. Equivalently apply $L(\,\cdot\,,1)/L(f,1)$ to the finite rational forms after $\mathcal E A$. The Euler polynomials at $2,3,5$ evaluated at $\ell^{-1}$ are respectively $3/2,1,6/5$. Consequently the resulting functional on the rational line of arrays in (2) has the exact value $9/20$ on its normalized generator. It therefore extends algebraically to the study completion. Writing this extended rational modular-symbol functional as $\mathcal W$, we obtain
$$
 \mathcal W(\mathcal V_{p,h}^*)=\frac9{20}L_{p,h}^*(1),\qquad
 \mathcal W(\mathcal V_p^*)=\frac9{20}L_p^*(1)
        =-\frac{54D_*(p+1)}{5p\delta}F'(0).                          \tag{4}
$$
This constructs the fixed path and both good Hecke projectors before passing to the $p$-adic limit. In particular (4) does not apply a complex integration procedure to $p$-adic coefficients.

## The rank-zero factors and the usual Selmer group over a cubic field

Let $w=\sqrt[3]{10}>0$, $M=\mathbf Q(w)$, $H=K(w)$ and $\rho=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\xi$ where $\xi$ is either nontrivial character of $\operatorname{Gal}(H/K)$. Complex conjugation fixes $w$ and sends $\sigma:w\mapsto\omega w$ to its inverse. Thus $\rho$ is the two-dimensional standard representation of $S_3$. Its classical weight-one theta series is denoted by $g$. The local conductor of $\xi$ is $(10)$ in $K$: the cubic extension is tame ramified at each of $2,5$ since $v(10)=1$ there, is split at $3$ since $10\in1+9\mathbf Z_3$ is a cube, and is unramified away from $2,3,5$. The discriminant-conductor formula gives the primitive level $3N(10)=300$ for $g$.

Put $u_1=w/2$, $u_2=w^2/2$. The maps $(x,y)\mapsto(u_j^{-2}x,u_j^{-3}y)$ identify $E_{225}$ and $E_{22500}$, respectively, with $E_{144}$ over $M$. Here $u_1^6=225/144$ and $u_2^6=22500/144$. Over $K$ their CM characters differ from those of $E_{144}$ by the two opposite cubic characters $\xi,\xi^{-1}$. It follows, including inertia at the old places, that for the rational Tate representations
$$
 V_{144}\otimes\rho \simeq V_{225}\oplus V_{22500},\qquad
 \rho\otimes\rho \simeq 1\oplus\chi_K\oplus\rho .
$$
The quadratic twist $E_{144}^{\chi_K}$ is rationally $3$-isogenous to $E_{144}$; this also follows from CM induction. Thus the *primitive* triple product, with every local factor, is
$$
 L(f\otimes g\otimes g,s)
       = L(E_{144},s)^2\,L(E_{22500},s)\, L(E_{225},s).              \tag{5}
$$
The first three factors counted with multiplicity have nonzero central values. In particular the order at $s=1$ is exactly $\operatorname{ord}_{s=1}L(E_{225},s)$, with explicit leading-coefficient multiplier $L(E_{144},1)^2 L(E_{22500},1)$. The three Artin parts $1,\chi_K,\rho$ have respective orders $0,0,\operatorname{ord}_{s=1}L(E_{225},s)$.

The sum of the identity on $E_{144}$ and the above two maps induces a rational isogeny
$$
 E_{144}\times E_{225}\times E_{22500}\longrightarrow
             \operatorname{Res}_{M/\mathbf Q}E_{144}.
$$
After identifying the elliptic factors over $H$, the three embeddings give the length-three Fourier matrix $(\omega^{ij})_{0\le i,j\le2}$. Its conjugate transpose times itself is $3I$ and the norm of its determinant is $27$. The isogeny has degree $27$, with kernel killed by $3$. At every $p>3$, the maps on $p^n$-torsion and the local Kummer images are isomorphisms, since the quasi-inverse composes to multiplication by $3$. Global and local Shapiro, followed by the Mordell–Weil quotient, identify the *whole* usual primary group over $M$ with
$$
 \Sha(E_{144}/M)[p^\infty]\simeq
 \Sha(E_{144}/\mathbf Q)[p^\infty]\oplus\Sha(E_{225}/\mathbf Q)[p^\infty]
                   \oplus\Sha(E_{22500}/\mathbf Q)[p^\infty].        \tag{6}
$$
The two rank-zero analytic factors have finite Tate–Shafarevich groups by the analytic-rank-zero theorem for modular elliptic curves. For all sufficiently large $p$ the middle term is therefore the whole right hand side. This identifies a fixed cubic field in which the only possible infinite primary group in (6) comes from the original target. It does not settle whether the scalar in (4) is nonzero for infinitely many study primes.

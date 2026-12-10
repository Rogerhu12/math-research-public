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

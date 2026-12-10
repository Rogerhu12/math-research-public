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

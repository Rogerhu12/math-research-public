# A single physical convolution positive on every wild character

**Proved intermediate result.** Removing this particular forced contribution does not itself supply the original horizontal nonvanishing.

Use the complete original tables $B_{d,\delta}\in\mathbf Z[i][H]$ of [R105](R105-the-original-gaussian-group-matrix-at-the-second-division-level.md) for $d=137,219$. Here $H=(\mathbf F_p^2,+)$, $q=p^2$, $\delta$ ranges over the Teichmüller representatives of $\mathbf F_q^\times$ modulo $p^2$, and $M(b)$ denotes convolution by $b$ in the group basis. For each $d$ and each complex character $\chi$ of $H$, some $\widehat B_{d,\delta}(\chi)$ is nonzero, by the full R105 Fourier calculation including the trivial character. Its table-size estimate is
$$
 \sum_\delta\|B_{d,\delta}\|_2^2\ll_d p^8(\log p)^3 .
$$

There is a common choice of group-ring weights $W_\delta$ for which the single vector $c'_d=\sum_\delta W_\delta B_{d,\delta}$ has no zero complex wild Fourier coefficient for either curve and
$$
   \sum_d\|c'_d\|_2^2\ll p^{10}(\log p)^4,\qquad
       W_\delta\equiv\omega(\delta)[0]\pmod p .                       \tag{1}
$$
The weights only translate in the same physical wild group, keeping the entire original angular tables. This permits the strictly positive form $M(c'_d)^*M(c'_d)$ with no sum of the separate angular energies added.

Fix generators $e_1,e_2$ of $H$ and $L=\lceil\log_2(20q)\rceil<p$. Round the two coordinates of $\omega(\delta)\bmod p$ independently to mean-zero integer representatives $w_\delta$ of absolute value at most $p$ per coordinate. Choose independent uniform $k_\delta\in\{-2,-1,0,1,2\}$ and signs $\varepsilon_{\delta ij}\in\{-1,1\}$, independent also of the rounding. Set
$$
 W_\delta=(w_\delta+pk_\delta)[0]+
   p\sum_{i=1}^2\sum_{j=1}^L
     \varepsilon_{\delta ij}([j e_i]-[0]).                            \tag{2}
$$
At the trivial character the signs disappear. For each curve, conditioning on all variables except one $k_\delta$ for which $\widehat B_{d,\delta}(1)\ne0$ bounds its failure probability by $1/5$. At a nontrivial character choose $i$ with $\chi(e_i)=\zeta$ primitive and $\delta$ with $\widehat B_{d,\delta}(\chi)\ne0$. The $L$ values $\zeta^j-1$ are linearly independent over $\mathbf Q$: a relation gives a polynomial of degree at most $p-1$ vanishing at both $\zeta$ and $1$, hence the zero polynomial. Condition on every variable except these $L$ signs. Their $2^L$ sums are distinct, also after multiplication by the nonzero common spectral value. The probability of a zero is at most $2^{-L}$. Summing these estimates over both curves and all characters gives failure probability at most $2/5+2(q-1)2^{-L}<1/2$.

Independence, mean zero and the isometry of group translation give
$$
 {\bf E}\sum_d\|c'_d\|_2^2
       \le (8L+4)p^2\sum_{d,\delta}\|B_{d,\delta}\|_2^2 .
$$
With probability at least $3/4$ this energy is bounded by four times its expectation, so both the nonvanishing and (1) hold for one common outcome. This is a finite prescription, for instance using the first good outcome under any chosen ordering.

**Comparison in the second digit.** For every individual tame representative the actual wild augmentation satisfies
$$
    \operatorname{aug} B_{d,\delta}
            =D_0(1-p)C_{d,1}(\delta)\in p\mathbf Z[i].                \tag{3}
$$
Indeed the primitive orbit gives $-p^3 C_{d,1}(\delta)$ before normalization: summing over the two independent wild indices traces $\tau$ to $-p\tau(T_1)$ and the original $b_d=\partial^2\log f_d$ to $+p^2b_d(T_1)$, with the old odd-packet sign as in R105. The lower orbit gives $+p^2 C_{d,1}(\delta)$. Now use $D_0 C_{d,1}/p\in\mathbf Z[i]$ from R104. Thus for any earlier scalar lifts $c_d=\sum w_\delta^{\rm old} B_{d,\delta}$ one has $c'_d-c_d=pT$ with $\bar T$ in the augmentation ideal $I$ of $k[H]$. Under the original bad condition $\bar c_d\in I^4$. For any two integral middle columns $\bar v,\bar w\in I^{p-3}$, the two cross terms in the change of their scalar Gram entry divided by $p$ belong on reduction to $I^{4+1+2(p-3)}=I^{2p-1}=0$. The original added positive term has an explicit factor $p^2$. We obtain
$$
 \langle M(c'_d)v,M(c'_d)w\rangle
 \equiv \langle v,K_dw\rangle\pmod{p^2}                              \tag{4}
$$
for the *same* columns and the original corrected form $K_d$. This retains the whole first possible nonzero digit, whether it vanishes or not.

**Size of the positive pair.** Use the four-line Radon columns of the [Radon input construction](R105-supplement-saturated-four-line-radon-inputs-and-the-height-twelve-bound.md): each has augmentation zero, squared norm at most $64p^2$, and the $p-2$ leading forms are a basis in degree $p-3$. These facts follow there from integral zero-sum quadratic lifts on four lines, whose degree-two pointwise numerator is zero modulo $p$ before division by $p$. Apply one common $g\in\operatorname{GL}_2(\mathbf F_p)$ to the inputs. For every fixed $b$ the average squared output per column $v$ is
$$
 {\bf E}_g\|M(b)\,gv\|_2^2=
 \frac{q}{q-1}\|v\|_2^2\big(\|b\|_2^2-|\operatorname{aug} b|^2/q\big).
$$
This is Parseval and transitivity on nontrivial characters; no independence among the columns is needed. After choosing the common outcome in (1), take a $g$ whose joint trace is at most the expectation. For $V=(gv_s)_s$, the matrices $V^*M(c'_d)^*M(c'_d)V$ and their sum $\mathcal G'$ are positive definite, since $M(c'_d)$ is invertible in characteristic zero and $V$ has full column rank. Their determinants are positive rational integers. The arithmetic--geometric mean inequality gives
$$
 \log\det\mathcal G'\le
 (p-2)\{12\log p+4\log\log p+O_{137,219}(1)\}.
$$
In particular the pair retains the bad divisor $p^{p-2}$ and the same-column congruence (4). The construction removes the separate angular-energy term from the positive matrix. A further bound for its remaining physical convolution would be needed for horizontal nonvanishing.


**The remaining exact norm baseline.** Put $s=p-2$. For $r=2$ unconditionally, or $r=4$ under original badness, the reduction of $c'_d$ belongs to $I^r$. At $\pi=\zeta_p-1$, each nontrivial Fourier value consequently has valuation at least $r$: the integral terms from $I^r$ have this order, and a coefficient divisible by $p$ has order at least $p-1>r$. All values are nonzero. On each projective line their relative norm over $\mathbf Q(i)$ is thus a nonzero element of $p^r\mathbf Z[i]$, giving
$$
 \left(\prod_{k\in\mathbf F_p^\times}
       |\widehat c'_d(k\lambda)|^2\right)^{1/(p-1)}
                   \ge p^{2r/(p-1)} .
$$
The exact Fourier-minor argument in [the previous norm calculation](R105-supplement-the-unavoidable-size-of-the-full-physical-positive-correction.md) uses only the integral initial basis, independently of the removed correction. On $s$ distinct directions its squared determinant has geometric mean at least $p^{2(p-3)s/(p-1)}$. Cauchy–Binet in the unitary Fourier basis, retaining all $(p-1)^s$ choices of one nontrivial frequency on each of those directions, therefore proves
$$
 \det(V^*M(c'_d)^*M(c'_d)V)
 \ge
 \left\{\frac{p-1}{p^2}
          p^{[2(p-3)+2r]/(p-1)}\right\}^{s}.
$$
For $r=2$ this is $(p-1)^s$; for $r=4$ it is
$(p-1)^s p^{4s/(p-1)}$. The same lower bound holds for the positive sum of the two curves, by monotonicity of the determinant for positive definite matrices. This baseline comes from the actual Gaussian row and its original reduction. It is close to the bad-divisor size and is substantially different from the leading-8 lower bound for the removed complete correction. The stated upper bound still leaves the required strict budget unproved.

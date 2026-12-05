# A fixed definite form and integer potentials for the actual split-study-prime series

For either original $d=137,219$, let $p=\pi\bar\pi$ be sufficiently large and split, at the place $(\pi)$. Use the principal group $G_j=\mathbf Z/p^{j-1}\mathbf Z$, its generator $\gamma$, $T=\gamma-1$, $\Delta=2-\gamma-\gamma^{-1}$, and the original integral measure $F$ and fixed integer $B_d$ of R32 and the integral-circulant result. Write $\#$ for group inversion. Let $t_{d,p,j}$ be the actual positive integers in the no-lift primitive spectral series. There is a fixed nonzero positive rational number $b_d$ and, at every level $j\ge2$, an explicit integral toric vector $\Theta_j\in\mathbf Z[G_j]$ from one fixed definite modular form. Put $\Theta_1=0$. Writing ${\rm Inf}$ for the unnormalized lift of coefficients to all the children, the measures
$$
   \theta_j=\bar\pi^{-j}(\Theta_j-\bar\pi^{-1}{\rm Inf}\Theta_{j-1})
$$
are compatible and give $\theta\in\mathbf Z_p[[T]]$. The original identity is
$$
             B_d^2 F F^\#=b_d^2\theta\theta^\#.                    \tag{1}
$$
In particular $\theta\in T^2\mathbf Z_p[[T]]$. If $s=[T^2]\theta$, then $B_d[T^2]F=\pm b_d s$, including equality of the zero conditions. The constant $b_d$ is independent of the study prime and the level.

Each ordinary integer coefficient of $\Theta_j$ is $O_d(p)$, uniformly in $j$. Every $\Theta_j$ has an integer solution $Y_j\in\mathbf Z[G_j]$ of $\Delta Y_j=\Theta_j$. Two solutions differ by a constant vector. In the actual fibers above $y\in G_{j-1}$, label their $p$ elements in any order and set $Y_{y,a}=Y_j(y,a)$. Then
$$
 \frac{t_{d,p,j}}{b_d^2}
       =\sum_{y\in G_{j-1}}\sum_{a<b}(Y_{y,a}-Y_{y,b})^2,\qquad
 \sum_{x\in G_j}Y_j(x)
       \equiv-\bar\pi^2 U_{j-1}s\pmod{p^{j-1}},                    \tag{2}
$$
where $U_k=(\bar\pi^k-\pi^k)/(\bar\pi-\pi)\in\mathbf Z$ is a $p$-unit. Thus the unsquared mean of the potential, well defined modulo $p^{j-1}$, reads every digit of the same old second coefficient. In particular $t_{d,p,2}/b_d^2$ modulo $p$ is the negative square of this mean. These are identities for the original central-value coefficients; they give no horizontal nonzero lower digit.

## The fixed class sum and its exact moving local factor

Use $K=\mathbf Q(i)$, $\pi_1={\rm AI}_K(\rho)$ of $E_1$ in the unitary normalization, the Hamilton algebra $B=(-1,-1)$ and the first Gaussian axis of [R16](R16-fixed-definite-integer-square-and-full-angular-energy.md). For $d=219$ use exactly its dyadic integer vector $\Phi$ and its two marked odd neighbors. For $d=137$ use $\tau=\chi_{137}\circ N$; for 219 keep $\tau=\chi_{-219}\circ N$. The resulting twists over $K$ of $\rho$ are the original Hecke characters up to the common normalization to center $1/2$. At 137 choose one neighbor away from the split apartment, with spherical vector at other odd places, as in R16's precise local computation at 73. The character at 137 is ramified quadratic on units. There are no inert odd old marks for 137. Its dyadic $\tau_2$ is trivial since $137\equiv1\bmod8$.

For clarity, the fixed split toric model at all odd nonsplit unramified places follows from the unramified principal-series model restricted to the transitive torus on $\mathbf P^1(\mathbf Q_\ell)$. At a split torus the algebra is split. At infinity the weight-two representation and the trivial angular character have the definite toric line. The global sign of the base change twisted by $\tau$ is positive because it has two equal self-dual Hecke factors with equal root number. The Tunnell–Saito dichotomy then gives the remaining division line at 2, for each indicated $\tau_2$. Compactness modulo center realizes its character in the representation itself. Choose a finite dyadic level in the kernel. Imposing the rational Hecke equations of $E_1$ and rational dyadic sign equations on the fixed finite definite set leaves a complex line by multiplicity one, with a rational generator; scale to integer values. This gives the required $\Phi_d$, independently of any central nonvanishing in the trivial character.

Fix compatible vertices $x_j(u)$ off the split apartment at $p$, corresponding to the homothety class of $\mathbf Z_p(u,1)+p^j\mathbf Z_p^2$ at a base apartment vertex, for $u\in(\mathbf Z/p^j)^\times$. Their stabilizer in the compact split torus consists of the units whose split-coordinate ratio is $1\bmod p^j$. The parent for $j\ge2$ is $x_{j-1}(u\bmod p^{j-1})$. Use the class sum
$$
    \Theta_j=\sum_{t\in{\rm Pic}(\mathbf Z+d p^jO_K)}
                 \tau(t)\Phi_d(t g_dg_{p,j})[\ell(t_+/t_-)] ,       \tag{3}
$$
in the ratio convention of R16: in (3) take unit representatives at the primes of the conductor via the class-number-one presentation, and the split-coordinate label at $p$ is the ratio of the local representative. Reversing this ratio in all layers has no effect on (1)–(2). The old $g_d$ are the indicated fixed neighbors and $g_{p,j}$ gives $x_j(1)$. The corresponding toric character sums are well defined on the ideal classes by the stabilizers and the old toric transformation of the function. At the dyadic place each principal angular character is trivial on the uniformizer $1+i$, whose ratio is a fourth root of unity. With unit cosets at the old odd places and at $p$ the remaining common global unit quotient has order two. Thus the class group has order $A_d p^{j-1}(p-1)/2$, where $A_{219}=(3+1)(73-1)=288$ and $A_{137}=137-1=136$. Each coefficient has $A_d(p-1)/2$ summands in the fixed bounded integer alphabet. Summing all coefficients gives zero at every $j$: the unweighted toric period for $\tau$ has central factor $L(E_d,1)^2=0$ by Waldspurger for any translate of the local test vector.

For primitive principal $\chi$ of conductor $p^j$, only the local normalized integral at $p$ changes with $j$. We apply the published local/global formula of Cai–Shu–Tian, §2 (2-1), with the fixed Haar normalization and old factors verified in R16. At 137 the same split calculation as at 73 is independent of the unramified part of $\chi_{\rm ac}$: the total character is already ramified on units, so all nonzero-valuation shells vanish and its normalized factor is $137/(137-1)^2$. At $p$ a nonunit split ratio moves the apartment vertex, so the distance of $x_j(1)$ to its translate is $2j+|v_p(t)|$, independent of the unit part. Such shells also vanish. For a unit $t$, the distance is $2(j-\min(j,v_p(t-1)))$ by the displayed lattice model. The integral of a primitive character on $1+p^k\mathbf Z_p$ vanishes for $1\le k<j$, and its integral on all units vanishes. Subtract the nested shells. Only the final difference of the spherical coefficients at distances zero and two remains, with multiplier $1/(p^{j-1}(p-1))$, the mass of $1+p^j\mathbf Z_p$. The local primitive $L$-factor is one. The three adjoint and discriminant factors are those of R16 (5), giving
$$
                      \beta_{p,j}=\frac{p^{2-j}}{(p-1)^2}.
$$
The square of the class number in converting the toric average into (3) therefore leaves the exact moving factor $p^j$. The two archimedean and old-place normalizations and the norm of the translated vector are fixed. Consequently in the chosen complex embedding
$$
           |\Theta_j(\chi)|^2=k_d p^j J_j(\chi)J_j(\chi^{-1}),
       \qquad J_j(\chi)=L(1,\bar\psi_d\bar\chi_{\rm ac})/\Omega_d,  \tag{4}
$$
with $k_d>0$ fixed even as $p$ varies. This uses the two conjugate factors in the base change, interchanging orientations in both rows together. The finite class labels are integral, so the left side is the character evaluation of $\Theta_j\Theta_j^\#$.

## The ordinary distribution and rational square of its normalization

At depth $j\ge2$, summing $\Phi_d$ over the $p$ children gives $a_p(E_1)\Phi_d$ at the vertex minus the value at its one parent. Summing in (3) over old and tame labels gives
$$
     {\rm pr}\Theta_{j+1}=a_p(E_1)\Theta_j-{\rm Inf}\Theta_{j-1}.
$$
Indeed, at fixed principal label modulo $p^{j-1}$, reduction from its $p-1$ full-unit representatives to the corresponding $p-1$ tame representatives of its parent is bijective. Old weights are constant throughout those children. With $a_p(E_1)=\pi+\bar\pi$ and ${\rm pr}\,{\rm Inf}=p$, this proves the compatibility of the displayed $\theta_j$. The system starts with augmentation zero at $j=2$.

Put $c_d=16 B_d^2/k_d>0$. By (4) and the R32 ring-class formula,
$B_d^2\bar\pi^{2j}\widehat C_j(\chi)=c_d|\Theta_j(\chi)|^2$ for every primitive $\chi$, where $C=FF^\#$. The primitive blocks of the left and right group elements before the scalar $c_d$ both have rational coefficients, by the integral-circulant descent and rational orthogonal projection. At a fixed good $p$ choose a sufficiently high $j$ with nonzero primitive spectrum (e.g. the published ordinary $\mu=0$ input for the original measure, or the fixed-prime anticyclotomic nonvanishing theorem applied to the sign $+1$ principal twists). The ratio of any corresponding nonzero rational coefficients puts $c_d$ in $\mathbf Q_{>0}$. It may now be used in the selected $p$-adic embedding. At a primitive character $\theta_j(\chi)=\bar\pi^{-j}\Theta_j(\chi)$; the inflated term vanishes. At any imprimitive nontrivial character use projection to its own primitive layer. At the trivial character both sides vanish. Fourier inversion on every finite quotient yields $B_d^2 FF^\#=c_d\theta\theta^\#$.

For each sufficiently large split $p$, $F\ne0$ by the same fixed-prime nonvanishing. Write $s_0$ for its exact finite order at $T=0$, so $\theta$ has the same order. Its first nonzero coefficient $F_{s_0}$ is in $\mathbf Z_p$. Indeed every local arithmetic Frobenius acts on $F$ by a group translation by the full-cell Galois computation in the integral-circulant result, hence fixes that first coefficient. The fixed ring of arithmetic Frobenius on $W(\overline{\mathbf F}_p)$ is $\mathbf Z_p$. Comparing the coefficients of $T^{2s_0}$, the signs $(-1)^{s_0}$ on the two sides cancel. Thus $c_d$ is a square in $\mathbf Q_p^\times$ for all sufficiently large split $p$. A nonsquare positive rational number generates a real quadratic field independent of $\mathbf Q(i)$; Chebotarev would give infinitely many split $p$ inert in that real field. This proves $c_d=b_d^2$ with fixed $b_d\in\mathbf Q_{>0}$. Finally comparing fourth-degree coefficients proves the asserted second-coefficient relation without assuming that either is nonzero.

## The integer cycle potentials

Since $F\in T^2W[[T]]$, (1) gives $\theta\in T^2\mathbf Z_p[[T]]=\Delta\mathbf Z_p[[T]]$. Its projections belong to $\Delta\mathbf Z_p[G_j]$. From the stabilization formula, $\Theta_1=0$, and $\Delta\,{\rm Inf}={\rm Inf}\,\Delta$, induction gives $\Theta_j\in\Delta\mathbf Z_p[G_j]$. On an integral cycle of size $N=p^{j-1}$, an augmentation-zero vector $v$ has integral first-difference primitives; choosing different integration constants changes the sum of such a primitive by $N$. It is itself an integral difference exactly when that sum is zero modulo $N$. Equivalently the cokernel of $\Delta=-\gamma^{-1}T^2$ on the augmentation-zero target has only this obstruction in $\mathbf Z/N$. The $p$-integral solution therefore gives an ordinary integer solution $Y_j$. Its ambiguity is the constant vector.

For such a solution, evaluation on primitive characters and (4) identify $t_{d,p,j}/b_d^2$ with $p^{-(j-2)}\sum_{\chi\ {\rm primitive}}|\widehat Y_j(\chi)|^2$. Subtracting Parseval on $G_{j-1}$ from Parseval on $G_j$ gives the first formula of (2), since $p\sum_a y_a^2-(\sum_a y_a)^2=\sum_{a<b}(y_a-y_b)^2$. Let $y_j=\sum_{x\in G_j}Y_j(x)\bmod p^{j-1}$, with $y_1=0$. The stabilization divided by $\Delta$ identifies $\bar\pi^{-j}(Y_j-\bar\pi^{-1}{\rm Inf}Y_{j-1})$ with the projection of $\theta/\Delta$, up to an integral constant vector. The augmentation of $\theta/\Delta$ is $-s$. Therefore $y_j\equiv p\bar\pi^{-1}y_{j-1}-\bar\pi^j s\bmod p^{j-1}$. Iteration gives the second formula of (2), since $\sum_{a=0}^{j-2}\bar\pi^{j-a}\pi^a=\bar\pi^2 U_{j-1}$. The provision that $U_{j-1}$ is a $p$-unit follows on reducing its sum modulo $\pi$. At $j=2$ the first formula gives $t_{d,p,2}/b_d^2\equiv-y_2^2\bmod p$.

Source for the fixed definite period and its local normalization: Cai–Shu–Tian, [*Explicit Gross–Zagier and Waldspurger formulae*, §2](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf), and R16 for the fixed local test vectors and the spherical distance-two calculation.

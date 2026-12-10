# R57.405. A common list of all elementary divisors for unramified and ramified companions at equal depth

Fix an original curve and a sufficiently large inert $p$. Use $N=p+1$, $O=\mathbf Z_{p^2}$, $\Lambda=O[[T]]$ and the transpose convention of R361. For any positive integer $u$ prime to $p$ and depth $h\ge1$, consider the two actual discrete groups:

* $B_{u,h}$ from R360, at $s=Nup^{h-1}$, without a study-prime twist;
* $S_{u,h}$ from R403 for **odd** $u$, at $s+1=Nup^{h-1}/2$, with the quadratic twist ramified at $p$.

There are integers $e_i\ge0,t_i$, $1\le i\le r=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$, independent of $u,h$, such that for $h$ sufficiently large, **uniformly in every allowed multiplier**, either group is
$$
                     \bigoplus_{i=1}^r\mathbf Z/p^{e_i h+t_i}.          \tag{1}
$$
Each pair $(e_i,t_i)$ has even multiplicity. If $F$ is the original $\mathrm{Sha}[p^\infty]$ modulo its maximal divisible subgroup, the zero slopes give exactly the elementary factors of $F$. The positive slopes are
$$
               d_1,d_1,d_3,d_3,\ldots,d_{1+c},d_{1+c},
                \qquad c=c_d(p),\qquad d_{1+c}=1,                      \tag{2}
$$
in terms of the strict augmentation exponents of R361. In particular they sum to $2m_{d,p}$; even in the infinite-primary case a pair of unit slopes is retained. The total of all intercepts, including the finite factors, is $2b_{d,p}$ of R398. Thus (1) yields a simultaneous formula even when the original primary is infinite.

For $c=0$ both families have the same eventual group
$$
              \mathrm{Sha}(E/\mathbf Q)[p^\infty]\ \oplus\
                              (\mathbf Z/p^{h+\nu_d})^2,               \tag{3}
$$
where $\nu_d$ is the original saturated height valuation of R362. These are abstract isomorphisms, not canonical splittings.


## 1. The whole ramified group is a specialization

Use the compact family $\operatorname{Ind}_K^{\mathbf Q}(\psi_d\vartheta^{-1})$ of R361 and put $a=\langle\psi/\psi^c\rangle$. On the group $\Gamma$ this is the inverse of the $\kappa$ in R362, so $v_p(a(\gamma)-1)=1$ for a generator. In the second family set
$$
                 \xi=a^{s+1},\qquad x=\xi(\gamma)-1.
$$
By R403 (2), on $G_K$ one new inducing slot is $\psi_d^c a^{s+1}$, hence the other is $\psi_d a^{-(s+1)}$, the exact family specialization. This identification holds integrally: tensoring the semilinear rank-one Gaussian lattice with $O$ over $\mathbf Z_p$ splits the two embeddings by the étale idempotents, and complex conjugation interchanges them. Its extra twisting sign on conjugation is $+1$ as in R403. Thus there is one rank-two $O$-representation, not two copies of the group.

The free local plane in R361 with its symmetric bilinear Tate form specializes integrally at $\xi$. Its minus summand is primitive isotropic there and at the augmentation. At the latter point it is precisely the ordinary Kummer condition in the sense of usual local points, by R362 §“A specialization with both duality errors zero”. Since $x\in pO$, its reduction at $\xi$ is the same residual line. R403 proves that the true ramified Bloch–Kato line has this reduction too. Both lines now lie in the **same characteristic-zero specialization**, so the hyperbolic basis argument of R403 §4 over $O$ itself proves equality of the entire lattices, not just equality through depth $h$. Taking the images with divisible coefficients identifies the discrete lines as well. This is where the comparison of the residual conditions in R403 is essential.


Elsewhere the finite conditions are the unramified ones off $2pd$, and zero at the remaining bad places by R403. Apply the integral specialization proved in R361, §“The signed lines and their actual arithmetic specializations”, with this $\xi$. It gives
$$
            S_{u,h}^{\vee}\otimes_{\mathbf Z_p}O
                         \simeq X_-/(T-x)X_-.                          \tag{4}
$$
The dual uses the perfect unramified trace. R361 treats arbitrary continuous evaluations and proves equality of the full kernels; no pseudo-isomorphism is being specialized. Likewise for the first family take $\xi=a^{-Nup^{h-1}}$, by the calculation of R362 (2) with the exponent multiplied by $u$ as in R360. Both evaluations satisfy $v_p x=h$. Inverting the variable convention affects both the module and the evaluations. In fact for the same odd $u$ in our convention $1+x_B=(1+x_S)^{-2}$; they are not asserted to be the same point of weight space.

## 2. Determinantal valuations, without a uniformity assumption on the multiplier

R362 gives a square integral presentation $M(T)$ of $X_-$ with nonzero determinant. Split off any invertible elementary pivots over the local ring. The remaining size is $r$ by (4) at the ground character (R361 with the usual axis), followed by reduction modulo $p$, using the usual Kummer sequence and no global $p$-torsion. Its determinant still generates the Rubin ideal in R362. For $1\le i\le r$, let $D_i$ be the least order at $T=0$ of a nonzero $i$-rowed minor, and $C_i$ the least valuation of a leading coefficient of a minor of order $D_i$. Set $D_0=C_0=0$.


For **every** $x\in pO$ with $h=v_p(x)>\max_i C_i$, the valuation of the ideal of $i$-minors after evaluation is exactly
$$
                               D_i h+C_i .
$$
Indeed each minor is $T^{D_i}(c+TQ(T))$ with integral $Q$ and $v_p c\ge C_i$; one achieves equality and the higher terms cannot affect the minimum. This gives a single threshold even for all principal-unit evaluations, with no dependence on their leading digits. By Smith form take
$$
                    e_i=D_i-D_{i-1},\qquad t_i=C_i-C_{i-1}.
$$
Specializing the square presentation yields (1), since tensor from $\mathbf Z_p$ to $O$ preserves the cyclic exponents individually. At the augmentation DVR the same determinantal argument gives Smith exponents $e_i$, so R361 (1) gives (2) including its final pair. The minors of order zero recover all finite factors of the ground module at $T=0$, giving exactly $F$ (or use R403 (1)). For the finite groups in (4), the perfect alternating pairing of R403 implies that consecutive entries in the increasing Smith list agree in pairs. Since they agree for unbounded $h$, both slope and intercept agree separately. A slope one has nonnegative intercept by R403 (1) at depth $h$; we do not require the same for a larger slope.


Finally $\sum e_i=D_r=2m_{d,p}$ by R362 and R396. The leading coefficient valuation $C_r=\sum t_i$ is $2b_{d,p}$ since R396 (1) uses a unit denominator and an argument of valuation $1+v_p(n)$, and R398 (1) evaluates at $n=p^t$. Any unit factor, conjugation or inversion of the parameter preserves the first nonzero coefficient valuation. When $c=0$ there are two unit slopes, and R362 computes $C_r=2\nu_d+\operatorname{length}_{\mathbf Z_p}F$. Subtracting the finite factors' total length gives the common intercept $\nu_d$, proving (3).

Thus neither the higher conductor nor freedom in the unit multiplier gives independent choices of the eventual lengths. Beyond the displayed depth threshold both families have the entire same list. To settle G1 from this one would still need to bound the number of long factors for unbounded study primes, not merely prove equality of the two lists.

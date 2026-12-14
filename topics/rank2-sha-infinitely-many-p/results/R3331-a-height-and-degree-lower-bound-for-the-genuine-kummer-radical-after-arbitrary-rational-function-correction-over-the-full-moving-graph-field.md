# R3331 — A height and degree lower bound for the genuine Kummer radical after arbitrary rational-function correction over the full moving graph field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-height-and-degree-lower-bound-for-the-genuine-kummer-radical-after-arbitrary-rational-function-correction-over-the-full-moving-graph-field.md)。以下保留全部证明正文。

# A height and degree lower bound for the genuine Kummer radical after arbitrary rational-function correction over the full moving graph field

Keep the fixed curve $A=E_{225}$, rational basis $P_1,P_2$, $N=p^b$, a primitive $S\in A[\pi^b]$, and the two actual Miller values $w_i=m_S(P_i;H)$ of the [one-sided radical formula](../notes/2026-12-13-one-cyclotomic-miller-product-of-the-original-graph-and-two-fixed-rational-point-values-give-the-same-unramified-kummer-radical.md). Choose the same fixed rational shift $H$ for the two points, so $H,H+P_1,H+P_2$ are distinct and nontorsion. Write $L_b=K((\psi_A/\bar\psi_A)\bmod N)$ for the original graph field.

Let $f$ be any nonzero rational function on $A$ **over $L_b$** with finite nonzero value at $S$, and let $d$ be its degree as a map to the projective line, zero for constants. Both $f$ and its coefficients can vary without a coefficient-height bound. For integers $u,v$ put $M=\max(|u|,|v|)$. For any choice of root define
$$
                    \beta=f(S)\sqrt[N]{w_1^u w_2^v}.
$$
There is a constant $c>0$, depending only on the original curve, basis and shift, for which
$$
                     h(\beta)+d\ \ge c\min(N,M)                         \tag{1}
$$
at all sufficiently large study primes and every $b\ge1$. With $f=1$ the sharper estimate $h(\beta)\asymp M$ holds without the minimum. Thus the estimate continues to control representatives after multiplying their radicals by an arbitrary exact $N$th power obtained from a geometric correction of prescribed degree over the genuine graph field.

For example suppose the original usual primary is finite, $k=b-\nu_p>0$, and $(u,v)$ gives the cyclic subgroup of the actual original radical in the two rational-point coordinates. By the [single rational origin theorem](../notes/2026-12-13-the-exact-intersection-with-every-rational-point-division-tower-and-two-sided-height-bounds-for-a-single-rational-generator-of-the-original-field.md), (1) implies
$$
                    h(\beta)+d\ \gg p^{\,\nu_p+\epsilon_p k},
             \qquad \epsilon_p=\frac{c'}{p^3(\log p)^3}.                \tag{2}
$$
For fixed $p$, every moving representative of this type of subexponential height requires corrections of exponentially growing degree in the independent torsion variable. Arbitrary constants from $L_b$ are included. Allowing coefficients from the full field containing $S$ would let a constant encode the missing variable and is outside (1).

## The independent torsion variable

Over $L_b$ the Galois action on $A[N]$ contains every diagonal scalar $(a,a)$, $a\in(\mathbf Z/N)^\times$, by the CM principal-ray description. Therefore, conditional on an embedding of $L_b$ extending a chosen embedding of $K$, the conjugates of $S$ range uniformly over
$$
                 \mathcal G=A[\pi^b]\setminus A[\pi^{b-1}] .
$$
The rational function is fixed on this orbit, although it can be a different function for each embedding of $L_b$. The absolute value of an $N$th root is independent of its choice.

On the complex torus $A(\mathbf C)=\mathbf C/\Lambda_0$ fix its Green function $\lambda$ for the origin, with logarithmic singularity and bounded smooth part away from the origin. By the principal-divisor identity for $f_S$ the quantities $N^{-1}\log|w_i|$ on this orbit are fixed real functions $G_i(S)$. Up to a common sign and individual constants they are
$$
       G_i(z)=\lambda(H+P_i-z)-\lambda(H-z)+\text{constant}.
$$
The three real functions $G_1,G_2,1$ are linearly independent, since the first two have separate logarithmic singularities at $H+P_1$ and $H+P_2$. There exist three closed small disks away from the singularities and a constant $c_0>0$ such that for any real $(u,v,C)$ one of the disks satisfies
$$
          |uG_1(z)+vG_2(z)+C|\ge c_0\max(|u|,|v|,|C|)
                           \quad\text{throughout that disk}.             \tag{3}
$$
Choose three centers whose value matrix is invertible and then shrink their disks, using uniform continuity. The choices do not involve $p,b$.

The full torsion grid is the quotient of the rotated, scaled lattice $\pi^{-b}\Lambda_0$ by $\Lambda_0$ and has $N$ points with separation comparable to $N^{-1/2}$. Each fixed disk from (3) contains at least a fixed multiple of $N$ full-grid points at all sufficiently large $N$, by counting fundamental cells. Removing the $N/p$ imprimitive points preserves a bound $c_1N$ for all sufficiently large $p$, uniform in $b$. This proves the lower bound $\gg M$ when $f=1$ by averaging the absolute logarithms. Indeed absolute logarithmic height is half the sum of the absolute local logarithms with their standard weights. The upper bound $\ll M$ in this case follows from the two uniform Miller height bounds.

## Variable divisors and the cost of their poles

For the complex conjugate of $f$ under consideration, express $\log|f(z)|$ as a real constant plus a sum of at most $2d$ signed translates of $\lambda(z)$, counting zeros and poles with multiplicity. This is the principal-divisor identity on the compact torus; the constant may be arbitrarily large. For each translate with center $z_0$ omit a nearest grid point in $\mathcal G$. Call the union of the omitted points $E_f$, so $|E_f|\le2d$.

There is a uniform bound
$$
      \frac1{|\mathcal G|}\sum_{z\in\mathcal G\setminus E_f}
                          |\lambda(z-z_0)|\ll 1
$$
for every center in this divisor. In fact after removing a nearest point the distances from the center are $\gg N^{-1/2}$ by separation. The number in a disk of radius $\rho$ is $O(1+N\rho^2)$ uniformly in its center, by packing. Integration of this bound against the logarithmic singularity down to the separation scale, together with boundedness off a fixed disk, gives the assertion. It follows that for some constant $C_f$
$$
   \frac1{|\mathcal G|}\sum_{z\in\mathcal G\setminus E_f}
                               |\log|f(z)|-C_f|\ll d.                    \tag{4}
$$
This bound is independent of the positions of the zeros and poles and of the field of the coefficients.

If $2d\ge c_1N/2$, the degree alone proves (1). Otherwise apply (3) with $C=C_f$. At least $c_1N/2$ points remain in the indicated disk after the exclusions. The triangle inequality and (4) show that the orbit average of $|\log|\beta||$, including all points, is at least a fixed multiple of $M$ minus $O(d)$. This holds for every embedding of the coefficients extending the chosen complex CM type. Averaging in the absolute height formula proves (1). For (2), the congruence characterization of the true field and the two-logarithm bound give $M\gg p^{\nu_p+\epsilon_p k}$, while $N=p^{\nu_p+k}$. The argument gives a height cost of the chosen nonzero radical classes. It does not prove their nonvanishing when $\nu_p$ is unknown.

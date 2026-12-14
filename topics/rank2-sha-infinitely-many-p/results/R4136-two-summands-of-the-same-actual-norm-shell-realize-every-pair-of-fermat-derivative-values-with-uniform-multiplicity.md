# R4136 — Two summands of the same actual norm shell realize every pair of Fermat derivative values with uniform multiplicity

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-summands-of-the-same-actual-norm-shell-realize-every-pair-of-fermat-derivative-values-with-uniform-multiplicity.md)。以下保留全部证明正文。

# Two summands of the same actual norm shell realize every pair of Fermat derivative values with uniform multiplicity

Use the common quaternion order $\mathcal R$, the marked split embedding at $p$, and the common residue class $c=j\overline{t_{19}}\bmod3$ of [the two logarithmic differentials](../notes/2026-12-14-two-fixed-logarithmic-differentials-with-disjoint-poles-on-the-same-norm-shells-for-the-rank-two-fermat-cubics.md). In that notation put
$$
 F_n(z)=\sum_{t\in\mathcal T_n(c)}w_n(t)
              \frac{\log_p R_t(z)}{\log_p(1+p)},\qquad n=19,37.
$$
On a residue disk avoiding the fixed zeros and poles these are the actual inner sums on the two Fermat shells, with the common fixed conventions of that note. We work at the retained ordinary primes in the native branch. Write $h$ for the fixed number of norm-one residue classes in $\mathcal R/3\mathcal R$.

For every sufficiently large such $p$, every $b\ge1$, and each $k=b+4,b+5,b+6,b+7$, set $d=k-b-1$. There is a set of $p^2+O(p)$ ordered pairs of distinct residue disks on which the following holds. For each target $(u,v)\in(\mathbf Z/p^b)^2$, the number of ordered quaternions $y_1,y_2$ from those disk pairs, of norm $p^k$ and residue $c$ at $3$, with both rows nonzero modulo $p$, satisfying
$$
   \big(F_{19}(y_1)+F_{19}(y_2),\,F_{37}(y_1)+F_{37}(y_2)\big)
                                      \equiv(u,v)\pmod {p^b}             \tag{1}
$$
is
$$
           (12/h)^2 p^{2d+2}\big(1+O(1/p)\big).                        \tag{2}
$$
Here $F_n(y)$ evaluates on the first projective row of $y$ at the marked prime. All constants are uniform in $p,b,k,u,v$. The two fixed nonzero row normalizations from the trace may also be included by scaling the two target coordinates. In particular this conclusion applies to the actual $p^6,p^8$ shells of the first residual test.

## Exact rows with three to six unfixed powers

Put $s=b+1$ and fix a line $L$ which is a rank-one direct summand in $(\mathbf Z/p^s)^2$. Locally at $p$ use the matrix model of the linked paper. The elements with rows in $L$ modulo $p^s$ form a left ideal of index $p^{2s}$. The norm-Euclidean property gives a generator $t_L$ with $N(t_L)=p^s$. Its local row lattice has elementary divisors $1,p^s$, so $t_L$ is primitive modulo $p$. Every quaternion under this row condition is uniquely $y't_L$ for an integral $y'$, once the generator is fixed. Requiring $Ny=p^k$ and $y\equiv c\bmod3$ is equivalent to
$$
                Ny'=p^d,\qquad y'\equiv c'=ct_L^{-1}\pmod3.
$$
The old class has norm one since $p\equiv1\bmod3$.

We give the uniform count in each $c'$. The theta series of the cosets $c'+3\mathcal R$ are classical weight-two modular forms of one fixed level. The difference for any two norm-one classes is cuspidal. Indeed at $3$ right or left multiplication by a norm-one local unit takes one coset to the other. To construct it, lift their quotient and multiply by the inverse square root of its norm in $1+3\mathbf Z_3$. Elsewhere the cosets have identical local test functions. The theta transformation law gives the same constant term at each cusp: the constant term after a slash operation is the value at zero of the transformed finite Schwartz function times the common archimedean factor, since the real norm is positive definite. The local isometry commutes with the Weil representation and fixes zero. This proves the cuspidality claim directly.

The sum of their $p^d$ coefficients is $12\sum_{i=0}^d p^i$. Indeed principal left ideals of generator norm $p^d$ correspond, in the split local model, to row lattices in $\mathbf Z_p^2$ of index $p^d$. All other completions equal the full order. Each ideal has twelve generators, and the lattice count is the Hermite normal form count. Weight-two cuspidal bounds therefore give, for every old class,
$$
        \#\{Ny'=p^d,\ y'\equiv c'\bmod3\}
          =\frac{12}{h}\sum_{i=0}^d p^i+O((d+1)p^{d/2}).               \tag{3}
$$
One can apply the primitive newform bound after the oldform decomposition at the fixed level, or pass from the fixed principal congruence group to a fixed $\Gamma_1$ level by rescaling the variable. In the latter case only a fixed prime-to-$p$ factor is inserted in the Fourier index. See [Deligne, Théorème 8.2](https://www.numdam.org/articles/10.1007/BF02684373/).

Exclude $y'$ divisible by $p$. Their total count is $O(p^{d-2})$ by the same ideal formula. For primitive $y'$ its kernel and its image modulo $p$ are lines. Exclude the single kernel line $\operatorname{im}(t_L\bmod p)$, which would make the product zero, and the two possible coordinate-axis image lines, which would make one output row zero. For any specified kernel line the number of primitive elements of norm $p^d$ with that line is $12p^{d-1}$, by the $p^{d-1}$ rank-one row-line lifts to $\mathbf Z/p^d$. The image count is identical using column lattices and right ideals. The union bound also applies inside any old residue class. We have proved
$$
 \#\{Ny=p^k,\ y\equiv c\bmod3,\ 
        \text{both rows nonzero mod }p,\ \operatorname{row}(y\bmod p^s)=L\}
       = (12/h)p^d+O(p^{d-1}).                                         \tag{4}
$$
Here the row span is indeed $L$: the nonzero first row modulo $p$ generates this rank-one module over the local ring. Since $3\le d\le6$, the error and the positivity threshold are independent of $s$.

## Two residue disks

Put $D_n(z)=\Omega_{n,c}/dz$. Away from finitely many places the two rational functions reduce with their disjoint nonempty pole sets and their fixed degrees. The ratio $D_{37}/D_{19}$ stays nonconstant. Exclude from the finite affine line the fixed bad coordinates, poles and zeros of the integrands and of the two derivatives, as well as the axes. There are $p-O(1)$ remaining residues. Among ordered pairs $z_0,z_1$ of them discard those with equal values of $D_{37}/D_{19}$. Each fiber has at most the fixed degree, giving $p^2+O(p)$ allowed pairs and nonzero determinant
$$
 D_{19}(z_0)D_{37}(z_1)-D_{19}(z_1)D_{37}(z_0)\ne0\pmod p.
$$
Take any integral lifts of the two residues. On the disk $z=z_i+pa$ the logarithms are integral after normalization. Their Taylor series in $a$ have linear coefficient $(p/\log_p(1+p))D_n(z_i)$, and all higher coefficients are divisible by $p$: expanding the logarithm of each unit linear numerator and denominator gives coefficients in $p^m/(m\log_p(1+p))\mathbf Z_p$ at degree $m\ge2$. The series and their derivatives converge on the closed disks.

Consequently the map in (1) as a function of the two local parameters is affine invertible modulo $p$ and has invertible Jacobian on the two disks. Induction on the digits gives, for each target and each transverse ordered disk pair, exactly one parameter pair modulo $p^b$. This specifies two first-row lines modulo $p^{b+1}$. Multiplying the two counts (4) and summing over the allowed ordered disk pairs proves (2). All angular terms have survived the $p$-unit deletion because the chosen residues avoid the fixed zeros and poles.

The result prescribes two summands on each actual shell while keeping the original old class on both. The full projected derivative uses every summand of several shells with fixed signs. Formula (2) leaves open its total and hence also the cross-prime nonvanishing required for the usual primary groups.

# The rational sequence and the first coefficient before the auxiliary Hecke operator

Keep the two marked quadratic fields, the Hamilton colour conventions and the Hilbert divisor formula of R57.110. Write $\chi=(-292/\cdot)$, $\xi_8=(8/\cdot)$ and $H(v)=\sum_{e\mid v}\chi(e)$. For every positive odd $n$ define
$$
 f_n(b)=\xi_8(nb)H((3n^2-b^2)/2),\quad
 \Omega_n=\sum_b f_n(b),\quad V_n=\prod_b b^{f_n(b)}\in\mathbb Q_{>0},
$$
over odd $0<b<\sqrt3 n$. These sequences have no auxiliary prime in their definition. Take $q>3\cdot73^2$ on the ray of R57.110. If $T_q$ denotes its product $\prod b^{3w_b}$, with the very same integer exponents, then
$$
 T_q=\left(73^{\Omega_q-1}\frac{V_{73q}V_q}{V_{73}}\right)^3
 \quad\text{in }\mathbb Q_{>0},\qquad
 \Omega_{73q}=-\Omega_q.                                            \tag{1}
$$
In particular the right side is a $q$-adic unit, and its sixty-fourth power reduces to $\mathcal B_q^{64}$.

Indeed $\xi_8(73)=1$ and $H(73^2v)=H(v)$. The sum with the factor $1+\mathbf1_{73\mid b}$ in R57.110 is exactly the sum for $n=73q$ plus the sum for $n=q$ with the base of each power changed from $b$ to $73b$. In both sums remove all multiples of $q$. For $L=1,73$ these multiples are $q u$ with $u$ positive odd and $u<\sqrt3 L$. Since $\chi(q)=-1$ and $0<(3L^2-u^2)/2<q$, one has $f_{Lq}(qu)=f_L(u)$. The removed sums and products are consequently $\Omega_L$ and $q^{\Omega_L}V_L$. The exact vanishing of the total mass gives the second equation of (1), using $\Omega_1=1$, $V_1=1$ and $\Omega_{73}=-1$. The extra factor of $73$ in each base contributes $73^{\Omega_q-\Omega_1}$. The two removed powers of $q$ cancel since $\Omega_1+\Omega_{73}=0$.

For reproducibility the following plain integer loop gives $\Omega_{73}=-1$ and $v_5(V_{73})=-3$. Here $\operatorname{Kronecker}$ denotes the integer Kronecker symbol.
$$
 \begin{aligned}
 w_b&=(8/73b)\sum_{e\mid(15987-b^2)/2}(-292/e),\quad b=1,3,\ldots,125,\\
 \Omega_{73}&=\sum w_b,\qquad v_5(V_{73})=\sum_{5\mid b} w_b v_5(b).
 \end{aligned}
$$
The nonzero entries on multiples of five are $(b,w_b)=(25,2),(35,-6),(55,2),(65,2),(95,3),(115,-2),(125,-2)$.

There is a common holomorphic theta series for all the exponents. Let $B(z)=\tfrac12\sum_{[I]\in {\rm Cl}(-292)}\theta_I(2z)$, where $\theta_I(z)=\sum_{x\in I}\exp(2\pi i N(x)z/N(I))$. Its constant term is two and the coefficient at exponent $2v>0$ is $H(v)$. This follows by mapping $x\ne0$ to $(x)I^{-1}$, which counts every integral ideal of norm $v$ twice on summing over all four classes. With $t=\exp(2\pi iz)$ the fixed two-variable series
$$
  B(z)\sum_{b\in\mathbb Z}\xi_8(b)t^{b^2}y^{16b}
$$
has coefficient $\xi_8(n) f_n(b)$ at $(3n^2,16b)$, for the indicated $b$. Its unary factor has elliptic index $64$: translating the elliptic variable by $z$ changes $b$ by eight and preserves the character. Splitting the unary sum into its eight residue classes gives the standard fixed-level theta components. The arithmetic formulas above need only their displayed Fourier coefficients.

For the actual angular ring $\Lambda=O[C_m]$, $m=p^a\mid q-1$, put $[b]=T^{j_q(b)}$ for $b$ prime to $q$, and put $[b]=0$ for $q\mid b$. Define the integral series
$$
 \mathcal T=B(z)\sum_{b\in\mathbb Z}\xi_8(b)[b]t^{b^2},\qquad
 \mathcal S=(U_{73^2}+[73])\mathcal T.
$$
Here the operator picks coefficient $73^2 n$ at $n$. The two actual coefficients have augmentation zero and first augmentation coordinates
$$
 \partial\big(\tfrac12 a(3,\mathcal S)\big)=j_q(73V_{73}),\qquad
 \partial\big(\tfrac12 a(3q^2,\mathcal S)\big)
      =\xi_8(q) j_q(\mathcal B_q)/3.                                 \tag{2}
$$
The expansion and the bijection $b\leftrightarrow -b$ prove both identities, since $[-1]=1$. At $3$ no term is deleted when $q>3\cdot73^2$. The two masses there are $\Omega_{73}$ and $\Omega_1$. At $3q^2$ the two surviving rows are precisely the rows used in (1), and the scalar $[73]$ supplies the shifted base on the second row.

For each complex finite character $\nu$ of $C_m$, the unary series is the usual theta function of the even Dirichlet character $\xi_8\nu$, extended by zero on multiples of $q$, including at trivial $\nu$. It has level dividing $256q^2$. The binary factor has level dividing $584$. In the usual theta multiplier convention the product has weight $3/2$ and character $\chi_{-4}\chi\,\xi_8\nu$ on level $256\cdot73q^2$. The extra $\chi_{-4}$ comes from the square of the half-weight theta multiplier. The factor $73$ divides the level so that $U_{73^2}$ is the ordinary bad-prime coefficient operator. In the squarefree-$3$ Shimura lift of this specialized series the coefficients at $1,q$ are $a(3,\mathcal S_\nu)$ and $a(3q^2,\mathcal S_\nu)$. The divisor-$q$ term is zero since its Dirichlet character is taken at level divisible by $q$. This uses the holomorphic weight-$3/2$ lift, without a cuspidality assertion, as in B. Cipra, “On the Niwa-Shintani theta-kernel lifting of modular forms”, Nagoya Math. J. 91 (1983), equation (2.60) and Theorems 2.16–2.17, pp. 89–91, https://doi.org/10.1017/S0027763000020468. Formula (2) is an equality for the integral positive coefficients and needs no descent of constant terms.

For each sufficiently large study prime $p$ and $m=p^a$ one can choose infinitely many admissible $q$ at which the first quantity in (2) is primitive. The valuation $-3$ at five makes $X^m-73V_{73}$ a full Kummer extension of degree $m$ over $\mathbb Q(\mu_m)$, totally ramified locally at five: the valuation of any root is $-3/m$ in the normalized unramified base. Its cyclic Galois group is its full inertia group at five. The fixed old congruence conditions are unramified at five on the displayed ray. Even over a fixed further compatible number field the ramification degrees at five are prime to all sufficiently large $p$. Thus one may impose the old ray, splitting in $\mathbb Q(\mu_m)$, and a generator in this Kummer group by rational Chebotarev in the compositum. At such a $q$ the logarithm of the reduction of $73V_{73}$ generates $\mathbb Z/m$. The two coefficients in (2) are on the same series. Transferring this primitivity to its coefficient at $q$ requires control of the auxiliary Hecke operator on the actual series. A form killed by $U_q$ can have a primitive coefficient at one.

## Independent finite and source checks

The integer divisor loop above was independently rerun on all sixty-three positive odd values $b<\sqrt{15987}$, by factoring each $(15987-b^2)/2$ and using $H(\ell^e)=e+1,1,\mathbf1_{2\mid e}$ according as $\chi(\ell)=1,0,-1$. It gives exactly the displayed seven nonzero entries on multiples of five, total mass $-1$, and valuation $-3$. The primary published text of Cipra, pp. 88–91, was read directly: Theorem 2.16 establishes holomorphy for positive integral $\lambda$ (here $\lambda=1$), and Theorem 2.17 identifies the theta lift with the series defined by (2.60). No cuspidality or survival under $U_q$ is inferred from either theorem.

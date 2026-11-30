# R1082：全部inert素数的同一标记周期及其临界Hecke系数

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

保原E137、f-torsion、Jacobi模型、全周期和真实Frobenius。本条把不同p的标记化成同一固定germ乘实际µ4单位，并识别其全部Cayley系数的精确Hecke临界值；末式只识别第一Cartier窗，不宣称原三窗组合的上界。

Use $I=\mathbf Q(i)$, $D=137$, $E:y^2=x^3-D^2x$, $f=(2+2i)D$, $\psi((a))=a/\epsilon(a)$ and $\Lambda_\omega=\Omega\mathbf Z[i]$. Write $\kappa:E\to C_0$, $\kappa^*\omega_J=h_0\omega$, $h_0=\sqrt{274}$, and $\Omega_J=h_0\Omega$. In the fixed Jacobi family let $S_t(\lambda)$ denote the unique local torsion section through $\kappa(\Omega t/f)$. All sections and all ratios of differentials below are taken on the full marked cover. Let $R_+(\lambda)$ be the coefficient, with respect to $\omega_J$ at the origin, of the logarithmic differential of the marked Miller tensor with divisor $\sum_t\epsilon(t)[-S_t(\lambda)]$. The sum runs through $(\mathbf Z[i]/f)^\times$. The positive and negative choices of the divisor are fixed by the displayed signs.

## Frobenius on the full marking

For an inert good $p$, take the precise Frobenius $\sigma$ used to label the reduction of the quotient family, including the chosen level-four mark. There is a unique $c_\sigma\in(\mathbf Z[i]/f)^\times$ such that
$$
 \sigma(\kappa T_1)=\kappa T_{c_\sigma},\qquad T_t=\Omega t/f.
$$
Indeed $\kappa T_1$ generates the full $f$-kernel over $\mathbf Z[i]/f$, and the Jacobi automorphism $(v,w)\mapsto(iv,w)$ is conjugated to its inverse. It follows that $\sigma(\kappa T_t)=\kappa T_{c_\sigma\bar t}$ for each actual label. The primary Gaussian unit is equivariant under conjugation since $(2+2i)$ is stable as an ideal, and the quadratic norm character is fixed. Thus $\bar\epsilon(t)=\epsilon(\bar t)$. Uniqueness of the unramified lift of every prime-to-$p$ torsion section gives, over the entire formal marked disc,
$$
                 R_\sigma(\lambda)=\epsilon(c_\sigma)^{-1}R_+(\lambda).
 \tag{1}
$$
In particular the *same* characteristic-zero germ $R_+$ works for all these primes. This formula retains the scalar of the actual Frobenius marking.

The constant is fixed by the original complete Hecke series. With $E_1^*$ the periodic zeta of principal part $1/z$, the Miller formula gives
$$
 R_+(0)=h_0^{-1}\sum_t\epsilon(t)E_1^*(T_t,\Omega\mathbf Z[i])
       ={4f\over h_0}\,{L(\bar\psi,1)\over\Omega}=0.
 \tag{2}
$$
For the second equality group the continued sum of $\epsilon(a)/a$ by $a\bmod f$. A single residue class gives $\Omega E_1^*(T_t)/f$, and there are four generators per integral ideal. Here $\bar\psi((a))/N(a)=\epsilon(a)/a$. The known ordinary Mordell–Weil rank at least two and the rank-zero theorem for this CM curve give $L(E,1)=L(\bar\psi,1)=0$. Equivalently $R_\sigma(0)$ is $\sigma$ applied to the entire algebraic expression in (2). The Frobenius acts on the exterior coefficient $\epsilon(t)$ as well as on the marked points.

## Period coordinate and Hecke values

Retain the normalized horizontal Picard–Fuchs solutions $U,V$ of the marked Jacobi equation, with $U(0)=V'(0)=1$ and $U'(0)=V(0)=0$, and let $\theta_0=(\nabla_{\partial_\lambda}\omega_J)_0=[v^2dv/(4w)]$. Orient the real cycle $A$ so that its $\omega_J$-period is $\Omega_J$ and the second cycle is $iA$. The period of $\theta_0$ on $A$ is
$$
               B=-{\pi\over 2\Omega_J}.
$$
In fact the periods on $iA$ are $i\Omega_J,-iB$. With these cycle orientations the period determinant is $2\pi i\sum\mathrm{Res}((\int\omega_J)\theta_0)$. Each of the two infinities contributes $1/4$, so the determinant $-2i\Omega_J B$ is $\pi i$. The full period of the marked cycle $a\in\mathbf Z[i]$ on the moving fiber is therefore $\Omega_J Ua+BV\bar a$.

Set $z=V/U$ and
$$
            G(z)=U(\lambda(z))R_+(\lambda(z)).
$$
These are formal series at zero with $\lambda'(0)=1$. For odd $n$ one has $[z^n]G=0$. For every even $n\ge0$,
$$
 [z^n]G(z)= {4f\over\Omega_J}
       \left(-{fB\over\bar f\,\Omega_J}\right)^n
                   L(\bar\psi^{\,2n+1},n+1).                 \tag{3}
$$
For a proof put $\gamma=fB/(\bar f\Omega_J)$. On dividing the moving lattice and the marks by $\Omega_J U/f$, the complete set of translated lattice vectors is $a+\gamma z\bar a$ with multiplicity $\epsilon(a)$, summed over nonzero $a$ prime to $f$. For $\Re s$ large use the continued Eisenstein–Kronecker kernel $\bar w/|w|^{2s}$. Its pure holomorphic $z$ derivative divided by $n!$, at $z=0$, gives the factor $(-\gamma)^n(s)_n/n!$ times $\epsilon(a)(\bar a/a)^n\bar a/|a|^{2s}$. The rescaling of the lattice at $s=1$ is precisely $f/\Omega_J$ after multiplication by $U$. This differentiation commutes with continuation to $s=1$. One justification uses the Mellin integral of the Gaussian theta series of each of the finitely many translated lattices with the corresponding polynomial insertion. On a small closed complex disc the positive definite Gaussian norm is uniformly comparable to $|a|^2$. Termwise differentiated sums and the dual sums after Poisson summation therefore converge exponentially at the two ends, locally uniformly in $z$ and in $s$ away from their explicit constant terms. The nontrivial residue weight removes the dual constant, and the imprimitive zero residue is absent at the large-time end. The pure derivatives of the prefactor that carry $s-1$ then vanish at $s=1$. Odd $n$ cancel by $a\mapsto ia$. At even $n$ the finite factor is $\epsilon^{2n+1}=\epsilon$ and the remaining complete sum is $4L(\bar\psi^{2n+1},n+1)$. This proves (3), including the phase of $f/\bar f$. The coefficients are algebraic in the fixed marking field because both $R_+$ and the rational-coordinate period series at zero have algebraic coefficients.

The Wronskian gives the further exact identity at the origin
$$
 {R_+U\,d\lambda\over(4-\lambda^2)V^2}={1\over4}G(z){dz\over z^2}.
 \tag{4}
$$
Both sides are regular there, by (2) and the parity in (3). At a sufficiently large inert $p$, $U$ first has a denominator at degree $p+1$, and $V$ has integral coefficients through degree $p+1$. Thus $z,\lambda(z)$ are integral through degree $p+1$, and $G$ is integral through degree $p+1$ because $R_+$ vanishes to order at least two. The invariant value at zero of the Cartier operator in (4), or the change of coordinate for a regular differential modulo $p$ through degree $p-1$, gives
$$
 [\lambda^{p-1}]{R_+U\over(4-\lambda^2)V^2}
       \equiv {1\over4}[z^{p+1}]G(z)\pmod p.                 \tag{5}
$$
The change of coordinate only uses the indicated integral jets. All terms $z^jdz$ with $0\le j<p-1$ are exact in characteristic $p$, and the linear term of $z$ is $\lambda$, which proves the assertion directly.

Formula (3) gives a fixed complex and algebraic realization of the germ entering the full physical trace. Equation (5) extracts only its first residue window. Its vanishing modulo $p$ is compatible with ordinary Mordell–Weil rank two. The upper bound on the valuation of the complete three-window residue at infinitely many primes remains open.


## 依赖与剩余原量

The horizontal U,V and their full scalar normalization are established in the [marked Picard–Fuchs comparison](R1082-fixed-jacobi-picard-fuchs-weighted-residue.md). The zero constant (2) is the same positive-character comparison proved in the [three original coefficient ranges](R1082-three-picard-fuchs-ranges-original-trace.md), using Coates–Wiles, *On the conjecture of Birch and Swinnerton-Dyer*, Theorem 1 ([primary article](https://doi.org/10.1007/BF01402975)). The additional statements here keep that convention while removing the need to partition the primes by their full Frobenius marks.

In (3) the unramified local scalar epsilon(c_sigma)^(-1) must multiply the entire series when used for the physical quotient trace. Formula (4) is an identity on the central formal branch; it does not continue that inverse branch across a zero of U. The complete p-adic reading still includes all three ranges and the physical angular correction, not only one of these complex L-values.

# R2431 — The ordinary wild discriminant exactly cancels the Gauss factor in the genuine toric order

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-ordinary-wild-discriminant-exactly-cancels-the-gauss-factor-in-the-genuine-toric-order.md)。以下保留全部证明正文。

# The ordinary wild discriminant exactly cancels the Gauss factor in the genuine toric order

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $r$ be sufficiently large and split. Put $s=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$. Let $\theta$ be an order-$r^i$ character of an ordinary anticyclotomic ring class extension with arbitrary native component and arbitrary regular tame split support. At the tame places take characters of squarefree conductor; the order of their values may be any allowed $r$-power. Write $r^b$ for the conductor at $r$, including $b=0$ when the native component is unramified. Let $C_i/K$ be the cyclic character field, $C_{i-1}$ its index-$r$ subfield, $A$ the kernel of $\operatorname{Res}_{C_i/K}E\to\operatorname{Res}_{C_{i-1}/K}E$, $u=\theta^{r^{i-1}}$, $\pi_i=\zeta_{r^i}-1$, and $\Theta(\theta)$ the actual unaveraged toric sum at its primitive conductor for the fixed integral quaternionic test vector.

When $\Theta(\theta)\ne0$, the usual primary group satisfies
$$
                 \ell_r\Sha(A/K)[r^\infty]
                          =2v_{\pi_i}\Theta(\theta).              \tag{1}
$$
In all cases, with infinite valuation at zero,
$$
   v_{\pi_i}\Theta(\theta)\ge s,\qquad
   v_{\pi_i}\Theta(\theta)=s \quad\Longleftrightarrow\quad
                         D_u\ \text{is invertible}.               \tag{2}
$$
This applies to the pure native character at every depth, and to all the simultaneous mixed primitive specializations in [the native-slope construction](../notes/2026-12-12-all-native-slopes-on-one-tame-prime-and-an-integral-trace-identity-over-ordinary-anticyclotomic-layers.md).

For the ordinary native trivial-branch theta element $\vartheta_r(T)\in\mathbf Z_r[[T]]$ of this fixed vector, put $\bar\lambda_r=\operatorname{ord}_T(\vartheta_r(T)\bmod r)$, with value infinity for the zero reduction. Then
$$
        \bar\lambda_r\ge s,\qquad
        \bar\lambda_r=s\quad\Longleftrightarrow\quad
                            D_{\rm native}\ \text{is invertible}. \tag{3}
$$
This uses the order of the reduction, which can exceed the characteristic-zero central order.

## The integral local volume on the wild relative kernel

Use the elliptic Néron differential at the study places, and, on each lattice twist, the exterior product form obtained from an integral basis over the splitting field. The Galois action on its determinant is trivial for the lattices here, as $G$ has odd order. For the permutation lattices at $C_i,C_{i-1}$ and their integral augmentation kernel, the forms are compatible up to sign by the exact sequence of free integral lattices. At the complex place their covolumes are the corresponding powers of the elliptic covolume. It remains to account for the finite local volume and Tamagawa factors in BSD.

Fix one $v\mid r$, and normalize additive mass on $\mathbf Z_r$ to one. With the above descended form write $m_v(B)=\int_{B(K_v)}|\omega_B|_v$ for local mass. The finite volume factor in BSD is $m_v(B)L_v(B,1)$ for this choice of the form and additive Haar measure; in terms of a minimal form it is the local component order corrected by the differential index. Consider $R_D=\operatorname{Res}_{D/K}E$ with $D=C_i$ or $C_{i-1}$. For each field $D_w$ above $v$, evaluate the product differential on an integral basis in the local coordinate of the elliptic formal group. Its determinant is the determinant of the conjugate embedding matrix. Its absolute value is $|\mathfrak d_{D_w/K_v}|_v^{1/2}$, independent of the basis. The usual elliptic local mass in the $D_w$-additive measure with $\mathcal O_{D_w}$ of mass one is $\#\widetilde E(k_w)/\# k_w$, the inverse elliptic Euler factor. The determinant comparison holds on a sufficiently small formal subgroup and extends to the full compact groups by Haar invariance. Since the Euler factors of a Weil restriction are the products over $w$, we get
$$
        m_v(R_D)L_v(R_D,1)=|\mathfrak d_{D/K,v}|_v^{1/2}.       \tag{4}
$$
In particular the contribution is one in the unramified case.

The top norm on elliptic local points is onto on the $r$-primary completion by good ordinary nonanomalous reduction and [the local norm theorem, diagram (B.1)](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf#page=31). The local cokernel is killed by the relative degree $r$, so it is zero. For the smooth exact norm sequence in characteristic zero the compatible top forms identify the fiber measure with the measure of the augmentation kernel. Integrating over the compact groups gives $m_v(A)=m_v(R_{C_i})/m_v(R_{C_{i-1}})$. The local Euler factors have the same multiplicativity by rational representation decomposition. The conductor-discriminant formula gives the local discriminant exponent difference $b\varphi(r^i)$, since precisely the primitive characters of this cyclic group are added and all have conductor exponent $b$ at $v$. Thus the sum of the valuations of the two local BSD factors at $r$ is
$$
                         -b\varphi(r^i).                          \tag{5}
$$
The half exponent in (4) occurs at each of the two split primes.

At other conductors the elliptic curve has good regular reduction with no $r$-torsion over the residue extensions. The rational component corrections are $r$-units as in [the tame augmentation calculation](../notes/2026-12-12-the-entire-reduced-primary-group-on-all-rectangles-of-a-deep-optimal-tame-pencil.md). At unramified good places the twists have good reduction; at the fixed bad places their geometric component orders remain prime to sufficiently large $r$ after unramified splitting. Finite differential scalings at places away from $r$ contribute only powers of the residue characteristic. The lattices and their duals split over an $r$-extension having no elliptic $r$-torsion, so the torsion factors are $r$-units. Hence (5) is the full correction to the product elliptic period relevant to (1).

## The split local integral for the genuine sum

At a ramified split prime $l$ with conductor $l^a$ translate the spherical test vector by the upper unipotent with entry $l^{-a}$. In the split Whittaker integral the zero-valuation shell gives the Gauss sum of the primitive character divided by $\varphi(l^a)$. Negative shells have zero spherical value. Positive shells pair the primitive multiplicative character with an additive character of smaller conductor and vanish. The squared absolute value on the zero shell is $l^a/\varphi(l^a)^2$. The spherical norm cancels the adjoint factor of the normalized split toric integral. Passing from the probability-normalized period to the original ring class sum cancels the squared unit indices, since $K$ has class number one and the unit index is three at any of these nontrivial conductors. In particular the actual $r$-factor in the formula for $L(E/K,\theta,1)/\Omega(E/K)$ is $r^{-b}|\Theta(\theta)|^2$, with all remaining conductor norms prime to $r$. The fixed factors from the old test vector, Haar measures and elliptic period comparison are algebraic and $r$-units for all sufficiently large $r$, as in [the integral toric normalization](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md). See [Cai–Shu–Tian, explicit Waldspurger formula](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf) and [the split local integral and ordinary interpolation, §§3–4](https://arxiv.org/html/2408.13932v3).

Take the product over the $\varphi(r^i)$ primitive characters in the orbit. Its $r$-valuation after dividing by the elliptic product period is
$$
                     2v_{\pi_i}\Theta(\theta)-b\varphi(r^i).
$$
Here the norm of a uniformizer of $\mathbf Q_r(\zeta_{r^i})$ has valuation one. The test vector is rational, so complex conjugation and every Galois conjugate preserve its normalized cyclotomic valuation. When the period is nonzero, the primitive CM factors have analytic rank zero. Rank-zero [CM BSD, Theorem 1.2 and Corollary 6](https://arxiv.org/pdf/2206.09874) applies over $K$: the cyclic primitive augmentation lattice is $\mathbf Z[\zeta_{r^i}]$ and the CM action extends to the maximal order of $K(\zeta_{r^i})$ by the coprime discriminants. Subtracting (5) in BSD proves (1).

## Unconditional equality test and reduction of the ordinary series

Let $U=\operatorname{Sel}_r(E/C_i)$ and write $\pi=\sigma-1$ on this residual group. Its $\pi$-kernel is the original residual group over $K$, of dimension $2s$. Its $\pi^{\varphi(r^i)}$-kernel is the residual group of the primitive augmentation variety by invariant descent and local norm surjectivity. These facts hold also for pure native ramification, as proved in the native-slope theorem. If the period is nonzero then the finite primary group on the left of (1) contains this entire latter residual group, giving the lower bound. Equality implies $U[\pi^{\varphi(r^i)}]=U[\pi]$, so nilpotence gives $U=U[\pi]$, and in particular the first cyclic obstruction is invertible. Conversely invertibility at level one forces $U=U[\pi]$ at all depths by the same nilpotence argument. The cyclic group then fixes the rationalized Selmer space, and the primitive CM twists have vanishing Bloch–Kato groups. [Burungale–Tian, Theorem 3.1](https://arxiv.org/pdf/2506.03465v2#page=5) gives actual complex nonvanishing. The finite primitive group over $\mathbf Z_r[\zeta_{r^i}]$ has $r$-socle killed by $\pi_i$ of dimension $2s$; as $r$ is a unit times $\pi_i^{\varphi(r^i)}$ with exponent greater than one, the full group is killed by $\pi_i$ and has length $2s$. This proves (2).

At a ramified pure native character the ordinary stabilization multiplies the primitive period by an $r$-unit: the term from the previous conductor cancels against the primitive character, and the normalization uses a power of the unit root. Equivalently use [ordinary theta interpolation, Proposition 4.3 and Theorem 4.4](https://arxiv.org/html/2408.13932v3#S4). For any integral series of finite reduction order $\lambda$, its value at $\zeta_{r^i}-1$ has normalized valuation exactly $\lambda$ for $\varphi(r^i)>\lambda$. If its reduction is identically zero, its nonzero values have valuation at least $\varphi(r^i)$. Applying (2) along all pure native depths proves (3), without assuming a $\mu$-invariant beforehand. In particular $\bar\lambda_r=2$ gives $s=2$ and vanishing of the entire original primary group by the rank-two Kummer sequence. Establishing this order at infinitely many distinct $r$ remains open.
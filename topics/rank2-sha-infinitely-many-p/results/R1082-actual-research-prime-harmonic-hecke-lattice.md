# The actual research-prime Hecke operator on the complete harmonic lattice

**会话核验：2026-11-30。** 接续 [实际 Legendre 调和整块](R1082-legendre-harmonic-lift-and-full-integral-block.md)。以下 T 是该固定 tame 层、经典权 2p 的真实研究素数 Hecke 算子。证明直接计算整个格，不将原权二稳定根或一个有理特征分支移植进来。

Use the fixed quaternionic tame type, the physical place and the harmonic lattice $\mathcal H_{p-1}$ of (Z1)–(Z3). In particular $p=11\bmod56$, $n=p-1$, $k=\mathbf F_p$ (with the fixed unramified coefficient extension allowed), and the scalar fixed-tame module has the single old system $h$ of $E_1$. At the end retain the full prescribed $137$ norm twist, or transport it consistently through every edge to work on $E_{137}$. The integral comparison is on the proper finite Brandt set. A fixed tame type realized by a direct summand or by a line in a finite-dimensional tame representation is understood everywhere with its transports. We enlarge the fixed exceptional set if a fixed tame idempotent has a denominator. The residual away-Hecke maximal ideal of $h$ is $\mathfrak m$.

## T1. The entire residual operator on the tree

Let $z$ be a vertex of the tame Brandt quotient and let $e:z\to w$ run over all $p+1$ outgoing edges **with multiplicity** before the finite stabilizer quotient. The opposite edge is $\bar e$. In compatible representatives its integral action in classical weight $2p$ on the harmonic coefficient has the form
$$
  (TF)_z(x)=\sum_{e:z\to w}\iota_e\,F_w(B_e x),\qquad
  B_e x=p\gamma_e^{-1}x\gamma_e.                                 \tag{T1}
$$
Here $\iota_e$ is the true tame transport, including any retained twist, and $\gamma_e$ identifies the lattices of the edge, with elementary divisors $1,p$ at $p$. These are the conventions for the usual integral good-prime double coset on polynomials: conjugation alone is the central-weight-zero coefficient, and multiplying the argument by $p$ contributes the classical normalization $p^n$. On the reverse edge $B_{\bar e}B_e=p^2$ up to the identifying vertex automorphism; $\iota_e\iota_{\bar e}$ is the corresponding stabilizer action. Central rational scalars have trivial central character. At places away from $p$ the edge is a lattice identification followed, in $B_e$, by scalar multiplication by $p$. In one local pair of bases, for traceless $x=\left(\begin{smallmatrix}a&b\\c&-a\end{smallmatrix}\right)$,
$$
 B_ex=\begin{pmatrix}pa&b\\p^2c&-pa\end{pmatrix}.
$$

For a residual vertex lattice identify its $p+1$ adjacent lines with vectors $v_A\in k^2-\{0\}$ modulo nonzero rational residue scalars; the lines themselves are the $\mathbf F_p$-lines. Let $c_A$ be any nonzero $\mathbf F_p$-rational nilpotent with image and kernel $A$. Define $l_A(x)=\det(v_A,xv_A)$ using an $\mathbf F_p$ frame. Changing these choices makes no difference in degree $n=p-1$. The local matrix calculation gives
$$
 (T\bar F)_z(x)=\sum_{e:z\to w} \iota_e\,u_w(\bar e)\,l_e(x)^{p-1},
 \qquad u_z(A)=\bar F_z(c_A).                                    \tag{T2}
$$
Indeed modulo $p$ the image of $B_e$ is the nilpotent for the reverse edge, with scalar a nonzero rational residue multiple of $l_e(x)$. This identity is an identity of homogeneous polynomials. By (Z2)–(Z3) the evaluation $u$ takes its values in the augmentation subspace of the flags, so the outgoing sum is zero. Also $l_e(c_A)$ vanishes exactly when $e=A$. Consequently, writing $E$ for this evaluation map and $\operatorname{rev}$ for edge reversal with the indicated tame transport,
$$
 E(T\bar F)_z(A)=\sum_{e:z\to w}\iota_e u_w(\bar e)
                         -\iota_A u_{w_A}(\bar A).                \tag{T3}
$$
In particular $\ker E$ is killed by $T$ on the **entire** residual lattice, by (T2). The first term in (T3) is independent of $A$ and is the actual incoming trace from Iwahori to spherical level at $p$. It commutes with all away-from-$p$ Hecke operators being localized.

## T2. The original block is a ramified quadratic Hecke lattice

Put $r_z(x)=h(z)Q(x)^{(p-1)/2}$ in the residual harmonic lattice. In the Steinberg quotient of the original automorphic block take the element with coordinates
$$
                 u_z(A)=\iota_A h(w_A).                            \tag{T4}
$$
Its outgoing sum is zero because the spherical eigenvalue $a_p(E_1)$ is zero. This vector is the transported old opposite degeneracy; it is nonzero since some value of $h$ is a unit and every reverse edge occurs. The projective Steinberg splitting and (Z3) lift it to an element $s$ of the original block modulo $p$, unique up to $r$. The original block modulo $p$ has basis $r,s$. Equation (T2) gives $Tr=0$ and $Ts=r$. For the latter, two transports cancel on the second endpoint, and
$$
 \sum_{A\in\mathbf P^1(\mathbf F_p)} l_A(x)^{p-1}=Q(x)^{(p-1)/2}.
$$
For nonscalar $x$ the number of projective eigenlines is $1+(-Q(x)\mid p)$, including the nonzero nilpotent case. At $x=0$ both sides vanish. Since $(-1\mid p)=-1$, this proves the equality on every residue vector and hence as polynomials (the degree in every coordinate is below $p$).

Start with the integral zonal lift $R_0$ of the old radial element. At a vertex this is $h(z)Z_b$ with the genuine stabilizer average, or any fixed stabilizer-compatible linear combination of the norm-one zonals of total coefficient $h(z)$. Its projection $R$ on the integral $\mathfrak m$-block still reduces to $r$. In computing $TR_0/p$ the local norm $Q(B_ex)=p^2Q(x)$ kills every term of $Z_b$ except its leading monomial modulo $p^2$. The leading coefficient $d_n/p$ is $-1\bmod p$ by (Z2) and the factorial expression. For a nonzero residual output on the isotropic line $c_{\bar e}$, the pairing with the nonsplit $b$ is a unit. Therefore
$$
 E(TR_0/p)_z(A)=-\sum_{e\ne A}\iota_e h(w)
                 =\iota_A h(w_A).
$$
There is no division of a residual-zero evaluation of unknown order here: every individual summand of $TR_0$ has polynomial coefficients in $p\mathcal O$. Applying the integral $\mathfrak m$-projector commutes with $E$ after reduction, and (T4) is already in $\mathfrak m$. It follows that $TR/p=s+c r\bmod p$ for some scalar $c$. Choosing a different lift of the same $r$ in the block changes this by an element of $T\langle r,s\rangle=\langle r\rangle$.

Thus on the rank-two integral block $T$ has trace in $p\mathcal O$, determinant $-p\bmod p^2$, and
$$
                 (T^2/p)R\equiv r\pmod p.                        \tag{T5}
$$
For instance in a basis lifting $s,r$ the two off-diagonal leading coefficients are $1$ and $p$, and both diagonal entries reduce to zero. The characteristic polynomial is Eisenstein. The order $\mathcal O[T]$ is a ramified quadratic discrete valuation ring, with uniformizer $T$. (The coefficient ring here is unramified.) The true block is free of rank one over it; indeed $s$ and $Ts$ lift an $\mathcal O$-basis. The two high-weight Hecke eigenvalues of $T$ have slope $1/2$. The sign $\det T=-p\bmod p^2$ refers to the high harmonic block; this is not obtained by transplanting the two old weight-two stabilization roots.



## 原典与边界

完整 harmonic Brandt 对应的定义可对照 [Sirolli–Tornaría](https://arxiv.org/pdf/2107.04483) 的 (3.1)–(3.3)、Proposition 5.11 和 (5.12)。本文 T1–T2 直接核定研究位的整缩放、全出边与稳定子运输，给原 rank-two 高格本身的 Eisenstein 性。这个局部格结论尚未决定原 radial 除 p theta 的非零性。

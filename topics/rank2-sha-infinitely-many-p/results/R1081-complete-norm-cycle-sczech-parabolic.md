# R1081：原完整norm循环与其真实支撑上的固定非零尖点周期

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**完整恒等式及固定周期已证明，主目标未完成。** 保全部原u和tame标，J成为同一固定Sczech同态的完整二次权循环。独立Weierstrass加法与全q分布核绝对号：C₁⁄₈=q(q+1)A*/8，A*=−192A₈，A*/(c_Ec_B)为固定非零有理数。单项非零不替完整加权和非零。

Use the physical $B=X_0(49)^{(5)}$, $E=B^{(2)}$, $K=\mathbf Q(\sqrt{-7})$, the lattice $\Lambda=\Omega\mathcal O_K$, the periods, conductors, constants, primitive signs and derivative functions of (C1)–(C8). In particular $F_B=5\delta$, $F_E=8F_B$, $c_E=\sqrt2F_E$, $c_B=2F_B$. Write $T_{i,t}=\Omega t/F_i$. Sums over a mark carry its original weight $\epsilon_i(t)$ on primitive $t\bmod F_i$, extended by zero elsewhere. Both weights are odd. On the fibre of the map $[8]:B[F_E]\to B[F_B]$, the total $E$-weight is zero: at a primitive odd-conductor image the two independent odd mod-$8$ coordinates give $16$ terms with character $\vartheta(t)=\chi_8(Nt)$ of sum zero. Nonprimitive odd-conductor images have no support. Equivalently, $\epsilon_E=\epsilon_B\vartheta$ with the complete original CRT labelling.

Choose inert rational $q$ in the smaller progression $q\equiv-1\bmod 2240$, $q\equiv1\bmod h$, where $h=p^b$ is on the original research ray, $p$ sufficiently large. These congruences are compatible and give infinitely many auxiliary primes for each $h$. They imply $q\equiv-1\bmod F_E$. For $u\in(\mathcal O_K/q)^\times$ let
$$
 C_u(q)=\sum_{P\in B[q]} f_E([u]P)\,f_B(P).
$$
The term at $O$ is zero. Let $W(t)=t(t-h)$ on the representatives $0\le t<h$. The complete mass, with the original generator in (C3), is exactly
$$
 J_{q,h}=\frac{D_ED_B}{q c_Ec_B}\sum_{u\ne0}
        W\big(\langle-\ell_q(Nu)\rangle_h\big)\,C_u(q).                 \tag{S1}
$$
Indeed set the first point equal to $u$ times the second point in (C2). This keeps every member of every norm fibre.

### A single homomorphism on a fixed group

Let $E_1(z)$ be the residue-one periodic Eisenstein–Kronecker kernel of $\Lambda$. Write $E_2(z)=\wp(z)+E_2(0)$ for a nonlattice argument, and $2E(z)=\wp(z)-E_1(z)^2$ there, with $E(0)=E_2(0)$. Put $E_0(0)=-1$ and $E_0(z)=0$ off the lattice. The latter values follow directly from the integral defining the shifted Epstein zeta: the small-time theta series has its common area term, and removing the zero vector subtracts the additional constant $1$ precisely for the lattice shift; the zero of $1/\Gamma(s/2)$ at $0$ then gives the stated values. With the physical invariant differential $dz$, the actual normalized rational functions have
$$
 f_i(P)=\sum_t\epsilon_i(t)E_1(P-T_{i,t}).                            \tag{S2}
$$
Indeed the real periodic Green potential of the signed divisor differs from $\log|U_i|^2$ by a harmonic function on the compact torus. Their $(1,0)$ derivatives agree, with the residues fixing the sign. This applies as well to the linearized unit tensor, component by component. There is no unspecified additive constant.

Use R. Sczech, “Dedekind sums and power residue symbols”, *Compositio Mathematica* **59** (1986), 89–112, §4, displayed generalized sum on p. 100 and Theorem 9 on p. 101. Define the common normalization of its cocycle $\Phi$ by requiring the coefficient of
$$
 \sum_{r\in\Lambda/c\Lambda}
 E_1\big((ar+x^*)/c\big)E_1\big((r+x)/c\big)
$$
to be $+1/c$, changing the overall sign of a convention with $-1/c$. The four exterior terms for $c\ne0$ are scalar multiples of $E(x),E(x^*),E_0(x)E_2(y),E_0(x^*)E_2(y^*)$. The right-action identity is $\Phi(AB;v)=\Phi(A;v)+\Phi(B;vA)$, with $(x^*,y^*)=(x,y)A$. Put $\Gamma=\Gamma(F_E)\subset\mathrm{SL}_2(\mathcal O_K)$ and
$$
 L(\gamma)=\sum_{T,S}\epsilon_B(T)\epsilon_E(S)\Phi(\gamma;T,-S),
 \qquad T\in B[F_B],\quad S\in B[F_E].                                \tag{S3}
$$
Every $\gamma\in\Gamma$ fixes the marked pair, hence $L$ is an additive homomorphism independent of $p,q,h$.

Choose $a,d\in\mathcal O_K$ congruent to $u,u^{-1}\bmod q$ respectively, both zero modulo $F_E$. Let $b_0=(ad-1)/q$, $A_u=\left(\begin{smallmatrix}a&b_0\\q&d\end{smallmatrix}\right)$, $W_0=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ and $\gamma_u=A_u W_0^{-1}=\left(\begin{smallmatrix}b_0&-a\\d&-q\end{smallmatrix}\right)\in\Gamma$. Since $q\equiv-1\bmod F_E$, $(T,-S)$ goes to $(S,T)$ under both $A_u$ and $W_0$. In the $A_u$ sum one may take the lifts $x=-qT$, $y=-S$: then $x^*/q=-aT-S=-S$ on the torus. For each matrix both exterior $E$ terms vanish upon summing the other odd weight; the $E_0 E_2$ terms vanish at the nonzero original arguments. The two-kernel term for $W_0$ also vanishes after summation, by $f_E(O)=0$. Thus the cocycle and (S2) give
$$
 L(\gamma_u)=C_u(q)/q,\qquad
 J_{q,h}=\frac{D_ED_B}{c_Ec_B}
 \sum_{u\ne0}W\big(\langle-\ell_q(Nu)\rangle_h\big)L(\gamma_u).          \tag{S4}
$$
In particular the periods in (S4) are independent of the choices of the two CRT lifts. The remaining expression has the coefficients of the original group-ring element, including the full prime-to-$p$ part of each fibre.

### The absolute sign and a nonzero period on the original support

Define the fixed sum
$$
 A_*=\sum_{t\bmod F_E}^{*}\vartheta(t)E_2(T_{E,t}).
$$
Let $x,d_0\in\mathcal O_K$ satisfy $(x,8d_0)=1$ and $(x d_0,F_E)=1$, and choose $g\in\mathrm{SL}_2(\mathcal O_K)$ with first column $(x,8d_0)^{\mathsf t}$. Further impose $q\equiv-1\bmod 8xd_0 F_E$ when considering this slope. Write $y=8d_0$ and $k=-(q+1)/(xy)$. Then
$$
 g\begin{pmatrix}1&k\\0&1\end{pmatrix}g^{-1}
 =
 \begin{pmatrix}1-xyk&x^2k\\-y^2k&1+xyk\end{pmatrix}
 =\gamma_{x/y\bmod q}.                                                  \tag{S5}
$$
Its lower right entry is $-q$, its reduction modulo $F_E$ is the identity, and $-x^2 k\equiv x/y\bmod q$. Under the preliminary frame $g$ the first argument in (S3) is $xT-8d_0 S$. The exterior $E$ term at this argument vanishes by the full sixteen-term cancellation at fixed $8S$. The $E_0$ term is supported exactly on $T=d_0 T_{B,t}$, $S=xT_{E,t}$. On this matching locus the second argument is $-T_{E,t}$ by $\det g=1$. The surviving weights are $\epsilon_B(d_0)\epsilon_E(x)\vartheta(t)$. The absolute sign and scale can be verified without relying on the overall sign conventions in the cocycle literature, as follows.

Replace $C_{x/y}(q)$ by $\sum_{P\in B[q]}f_E(xP)f_B(yP)$, valid because $y$ is a unit modulo $q$. The $E_1$ distribution with its true invariant tangent writes this product as $\sum_{a,b} w_a v_b E_1(P-a)E_1(P-b)$, where $w_a=\epsilon_E(xa)/x$ and $v_b=\epsilon_B(yb)/y$ run over the full inverse fibres of the marked sets. Each full system has zero mass. For $a\ne b$ the Weierstrass addition law gives
$$
 E_1(P-a)E_1(P-b)=
 E_1(b-a)\{E_1(P-b)-E_1(P-a)\}
 -E(P-a)-E(P-b)-E(b-a).
$$
This follows by squaring $E_1(X)-E_1(Y)-E_1(X-Y)$ and using the definition of $E$. At $a=b$ the correct product is $\wp(P-a)-2E(P-a)$. Consequently all the $E(P-a),E(P-b)$ terms cancel by the two zero masses. The remaining constant is $-\sum_{a\ne b}w_av_b E(b-a)$. In fact $\sum_{a,b}w_av_b E(b-a)=0$: $v_b$ is invariant under the full $B[8]$, while each $B[8]$ orbit of the extended $w_a$ has zero total, since $x$ is odd and induces a permutation of $B[8]$. Therefore the remaining constant is $\sum_a w_av_a E_2(0)$.

Every pole $a,b$ is fixed by $[-q]$ by the progression imposed above. Thus the trace over $B[q]$ of the simple $E_1$ terms is $-q$ times their value at $O$, and that of each $\wp(P-a)$ is $q^2$ times its value at $O$. The latter follows from the distribution of $E_2$ for the integer $q$. The constant has trace $q^2$ times itself. As $f_E(O)f_B(O)=0$, eliminating the simple terms at $O$ gives exactly
$$
 C_{x/y}(q)=q(q+1)\sum_a w_a v_a E_2(a)
 =\frac{q(q+1)}{8xd_0}\,\epsilon_E(x)\epsilon_B(d_0)\, A_* .             \tag{S6}
$$
Here any common pole $a$ lies in $B[F_E]$ since $[F_E]a$ is killed by both $x$ and $d_0$; it is primitive there exactly on the original support. This proves the sign for the cocycle normalized in (S3) and (S4). In particular, with $x=d_0=1$ and $g=\left(\begin{smallmatrix}1&0\\8&1\end{smallmatrix}\right)$, $L(gT_{280}g^{-1})=-280 A_*$. Indeed $L(gT_kg^{-1})=-k A_*$ at the nonzero multiple $k=-(q+1)/8$ of $280$, and $L$ is an additive homomorphism. It follows already at *one* fixed actual residue $u=8^{-1}$ that
$$
 C_{1/8}(q)=q(q+1)A_*/8.                                                 \tag{S7}
$$

### Reduction to the sixteen primitive points and fixed nonvanishing

The zero total of $\vartheta$ removes $E_2(0)$ in $A_*$. Define $A_8=\sum_{t\in(\mathcal O_K/8)^\times}\chi_8(Nt)x_B(\Omega t/8)$. To raise a modulus by a new principal prime $\gamma$, the sum over all $[\gamma]$-preimages satisfies $\sum_{[\gamma]Q=P} x_B(Q)=\gamma^2 x_B(P)+C_\gamma$ by the pole and the true tangent at $O$. The constants vanish after signed summation. Removing the imprimitive $\gamma$-multiples then subtracts $\vartheta(\gamma)$ times the lower sum. The rational prime $5$ is inert in $K$, $\delta$ generates the ramified prime at $7$, and $\vartheta(5)=\chi_8(25)=1$, $\vartheta(\delta)=\chi_8(7)=1$. It follows that
$$
 A_*=(25-1)(-7-1)A_8=-192 A_8.                                          \tag{S8}
$$
The CM Galois action permutes the sixteen primitive points on $B[8]$, and the signed sum transforms by $\chi_8(Na)$, the quadratic character of its actual cyclotomic determinant. Complex conjugation preserves the sum: at conductor $8$ it sends $t$ to $\bar t$ and the weight is real and invariant. Thus $A_8/\sqrt2$ is rational.

For nonvanishing write $\eta((\alpha))=\chi_8(N\alpha)(\alpha/|\alpha|)^{-2}$. This is well defined on principal ideals prime to $8$; $K$ has class number one and its two units act trivially. Group the analytically regularized $E_2$ series in the original residue classes, first in the convergent half-plane. At the limit one obtains
$$
 A_8=2(8/\Omega)^2 L_{(8)}(1,\eta).
$$
Both $\eta$ and $\eta^2$ have nontrivial archimedean type, so their Hecke $L$-functions are regular at $1$. The Euler-product inequality $\zeta_{K,(8)}(s)^3|L_{(8)}(s,\eta)|^4|L_{(8)}(s,\eta^2)|\ge1$ for real $s>1$ follows from $3+4\cos t+\cos(2t)\ge0$. A zero at $1$ contradicts the simple pole of the zeta function. Hence $A_*/(c_Ec_B)=(12/175) A_8/\sqrt2$ is a fixed nonzero rational number. The fixed parabolic (S7) thus has unit normalized period at every sufficiently large research prime.

One may arrange also $\ell_q(8)\not\equiv0\bmod p$ at infinitely many of the original auxiliary primes: the maximal abelian subextension of $\mathbf Q(\mu_p,2^{1/p})/\mathbf Q$ is $\mathbf Q(\mu_p)$, since for $p>3$ its translation subgroup is its commutator subgroup. The radical is nontrivial already by the valuation at $2$. The prescribed automorphism on $\mathbf Q(\mu_{2240p^b})$ fixes $\mu_p$, so Chebotarev permits a nontrivial translation on $2^{1/p}$ simultaneously. Thus the factor $W(\langle-\ell_q(N(1/8))\rangle_h)$ is itself a unit at $p$. The same CRT construction of the matrices permits any fixed finite set of the slopes in (S5) by adding their congruences whenever compatible. No individual nonzero term, nor the nonzero value on a fixed integral parabolic, determines the complete weighted cycle (S4). All the remaining $u$ must still be accounted for before any conclusion about (C4) or usual $\Sha[p^\infty]$.


## Sources and exact scope

The preceding (C1)–(C8) are in [the original rank-zero companion test](R1081-rank-zero-companion-native-second-moment.md). The cocycle convention can also be checked in Klinger-Logan–Thalagoda–Wong, *A Dedekind–Rademacher cocycle for Bianchi groups*, [arXiv:2507.16671v1](https://arxiv.org/pdf/2507.16671), §2.1, pp.3–4, equation (2.1); published in JTNB 37 (2025), 285–298. Their two-kernel term is −D, so the common cocycle used above is its global negative. Its upper-triangular contribution after the full marked sum is consequently −k A*. The original [Sczech paper](https://www.numdam.org/article/CM_1986__59_1_89_0.pdf), §4 and Theorem 9, supplies the same cocycle identity. The independent addition-law argument above fixes the absolute sign relative to the actual f_E and f_B, rather than only naming a sign convention. The full original usual-Sha necessary condition remains [the integral horizontal theorem](R1081-cm7-integral-horizontal.md).

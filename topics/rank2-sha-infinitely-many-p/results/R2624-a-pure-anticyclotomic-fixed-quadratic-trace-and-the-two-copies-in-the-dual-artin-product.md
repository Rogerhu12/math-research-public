# R2624 — A pure anticyclotomic fixed quadratic trace and the two copies in the dual Artin product

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-pure-anticyclotomic-fixed-quadratic-trace-and-the-two-copies-in-the-dual-artin-product.md)。以下保留全部证明正文。

# A pure anticyclotomic fixed quadratic trace and the two copies in the dual Artin product

For $E:y^2=x^3+225$ and $K=\mathbf Q(\omega)$ the fixed trace of [R2620](../notes/2026-12-12-one-fixed-nonzero-quadratic-trace-of-the-complete-old-kernel-at-both-study-types.md) admits a **pure anticyclotomic** version at a positive-density set of ordinary study primes. One can use a single $K$-Galois orbit of primitive characters of fixed odd prime-power order, trivial on the entire cyclotomic part of the marking. The resulting complete trace is one fixed nonzero **rational number**. It is a unit outside finitely many primes and is realized there by the same-old-kernel two-source Frobenius commutators, with loss just the two target logarithms. The associated two nontrivial Hecke factors in a dual weight-one Artin product both have nonzero central values. We specify precisely the additional original factor in that product.

## One pure character orbit in the original old kernel

Use $g$ constructed from the complete old $G$ or its $(11)$-smoothing in [R2612](../notes/2026-12-12-the-exact-old-eisenstein-function-and-its-robert-smoothing-in-a-nonzero-two-source-center.md). Fix one sufficiently large inert rational auxiliary prime $\ell$ prime to the old conductor and the one-sided regularization prime. In the anticyclotomic $\mathbf Z_\ell$-extension of $K$, a character $\chi$ of order $\ell^k>1$ has conductor $\ell^{k+1}$. For sufficiently large $k$ of the plus parity, both $L(\psi\chi,1)$ and $L(\psi\chi^{-1},1)$ are nonzero for primitive characters. Here $\psi$ is the CM Hecke character of $E$. This is the published anticyclotomic nonvanishing theorem of [Rohrlich](https://doi.org/10.1007/BF01388635), with the inert root sign $(-1)^{k+1}W(\psi)$ (see also [the inert-prime CM theorem and root-number discussion](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/padic-lfunctions-and-rational-points-on-cm-elliptic-curves-at-inert-primes/7F847A218FE1F6DBB390CC0279089C34)). Its published generalization is [Jia, Acta Arithmetica 224 (2026)](https://doi.org/10.4064/aa241210-23-10). The complex conjugate or inverse character has the same conductor and sign; the same statement holds with $\bar\psi$ by conjugation. We fix one such $k,\chi$ once and for all, and put $m=\ell^{k+1}$.

Choose the real generator $T=\Omega/m$ of $E[m]$ as an $\mathcal O_K/m$-module in the original period basis. Let $K_m=K(E[m])$ with its full scalar group $\Gamma=(\mathcal O_K/m)^\times$, by local Lubin–Tate inertia. The Fourier coefficient of $G(T)$ on the primitive orbit at $\chi$ is nonzero. To recall the identification, multiply the fixed old sum
$$
              fG([t]T)=\sum_b\bar\epsilon(b)
                 E_1^*(b\Omega/f+t\Omega/m),\qquad f=90,
$$
by $\chi(t)$ and sum over $t\in\Gamma$. The residue $a=mb+ft\bmod fm$ runs once through the invertible residues, and the two weights become a nonzero fixed scalar times $\bar\epsilon(a)\chi(a)$. Summing the full lattice cosets in the Eisenstein–Kronecker formula gives the algebraic-period normalization of $L^{(fm)}(\bar\psi\chi,1)$, up to a nonzero period and elementary conductor factor, since $\bar\psi((a))/N(a)=\bar\epsilon(a)/a$. This is the same grouping used in the [fixed-function formula](../notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md); it uses the full invertible $\mathcal O_K/m$-orbit rather than a split one-sided orbit. It can equivalently be checked by grouping the absolutely convergent series at $\operatorname{Re}(s)>1$ and continuing to $1$. The $\ell$-factor is already absent by primitivity. Imprimitive factors at old places where needed are nonzero by their complex absolute values. Reversing the Fourier convention exchanges $\chi,\chi^{-1}$.

The operator $G\mapsto121G-11t(11)^{-1}G\circ[11]$ multiplies such a coefficient by a nonzero number (the magnitudes of the two terms are $121$ and $11$). The one-sided difference $H\mapsto H\circ[\alpha]-t(\alpha)H/\alpha$ does so too (the magnitudes are $1$ and $1/|\alpha|$). Hence $g(T)$ has nonzero projection on the $K$-simple component $W$ of the orbit of $\chi$. This component is fixed under inversion and under complex conjugation; $\ell>3$ gives $K\cap\mathbf Q(\mu_{\ell^k})=\mathbf Q$. All orbit characters factor through the same anticyclotomic quotient $\Delta=\operatorname{Gal}(N/K)$ of order $\ell^k$. In the regular module $K_m$ each character line has multiplicity one, so $W\subset N$ and all of $W$ is obtained by $K$-linear combinations of conjugates of $g(T)$.

## A real trace and actual rational sources

Write $c$ for complex conjugation. Lift a generator $s$ of $\Delta$ to an element of $\Gamma$ of norm one modulo $m$. Such a lift is available by taking a ratio $b/\bar b$: on the odd-order anticyclotomic quotient this is a square, and squaring is onto. On $\Delta$ one has $csc=s^{-1}$. As in R2620, the Hermitian trace $H(x,y)=\operatorname{Tr}_{N/K}(x\,c(y))$ is nondegenerate on $W$, since it is stable under $c$ and the character pairing by inversion. Here $s$ is **self-adjoint** for $H$: its adjoint is $(s^{-1})^c=s$. Since $\ell^k>2$ the operator $s-s^{-1}$ is nonzero on the selected component. Polarization gives $w\in W$ such that
$$
 D=\operatorname{Tr}_{N/K}\bigl(w\,s c(w)-(s w)c(w)\bigr)\ne0.
 \tag{1}
$$
Indeed the right side is $H(w,(s^{-1}-s)w)$. This time it is real, so $D\in\mathbf Q^\times$. Clear denominators once in the $K[\Gamma]$-combination realizing $w$. Scalar lifts of the group-ring terms can be required to be units at the fixed earlier marking primes. As in R2620 this combination gives one fixed dilated complete-old-kernel function $h$ with $h(T)=w$, $h^c(T)=c(w)$.

Choose ordinary study primes by requiring linear CM Frobenius $1+m\bmod m^2$. The $m$-Kummer translations of the two rational sources $P,Q$ can be prescribed to be $T,sT$, respectively. For completeness the full translation image on the pair over $K(E[\ell^\infty])$ follows by the residual Kummer independence in R2620 and inflation-restriction from this infinite abelian scalar field, still using a central residual scalar distinct from one. The translation group over that field is a closed $\mathbf Z_\ell$-submodule of $(T_\ell E)^2$ surjecting modulo $\ell$, so it is the whole group by Nakayama. This also permits the prescribed translations over the finite $m^2$-torsion field. Chebotarev gives positive density. The $\ell$-primary reduction group is exactly $E[m]$, and the usual $m$-Kummer translations are exactly the $\ell$-primary reductions because $(\psi(v)-1)/m=1\bmod m$. Multiplying both rational sources by a common positive $p$-unit congruent to one modulo $m$ and killing the prime-to-$\ell$ part of the reduction group gives the required fixed local lifts $T,sT$.

The ordinary original-place reading is now the ordered pair $h(H),h^c(H)$ up to the common unit $\bar\pi-1$ at either source. This uses $p=1\bmod m$ and the rational $3$-torsion excluding $a_p(E)=1$. In particular the second source has values $s w,s c(w)$: both functions are evaluated at the same $sT$. The chosen embedding of $T$ is real in characteristic zero, while $sT$ need not be. The elementary identity
$$
 \delta_s(\tau w+\tau^c w)-\delta_s(\tau w-\tau^c w)
             =2(\tau+\tau^c)\delta_s(w),\qquad
 \delta_s(w)=w\,s c(w)-(s w)c(w)
$$
uses commutativity of $\Delta$ and remains valid for $s^c=s^{-1}$. Summing over $\tau$ realizes $4D$ by the fixed signed product of physical commutators of R2604 and R2612. It has order $p^{e-w_p(U)-w_p(V)+2}$ at each $e>w_p(U)+w_p(V)-2$, after removing finitely many study primes. The old character $t(b)$ is complete, and all new character terms in (1) are in one primitive, pure anticyclotomic orbit paired with its inverse. For inert study primes, the real line $T,2T$ used in R2620 is indistinguishable on a purely anticyclotomic component because rational unit scalars act trivially there. This ordinary argument does not give the same pure-orbit statement on those real lines.

## The exact fixed Artin factor

In the odd cyclic character subgroup choose $\eta^2=\chi$ and let $\rho=\operatorname{Ind}_{K}^{\mathbf Q}\eta$. The standard decomposition, verified by restriction to $K$ and the action interchanging the two lines, is
$$
 \rho\otimes\rho^\vee=\mathbf1\oplus\epsilon_K
                            \oplus\operatorname{Ind}_{K}^{\mathbf Q}\chi.
$$
Thus the nontrivial complementary factor of the associated triple product is exactly the pair of nonzero Hecke values used above, without a cyclotomic twist:
$$
 L(E\otimes\rho\otimes\rho^\vee,s)
 =L(E,s)^2 L(\psi\chi,s)L(\psi\chi^{-1},s).
$$
The second copy of $E$ follows from its CM quadratic self-twist by $\epsilon_K$. One cannot keep the same complementary two-dimensional representation in a dual dihedral pair from a different quadratic field $F$ to exchange that second copy: $\det(\operatorname{Ind}_K^{\mathbf Q}\chi)=\epsilon_K$, whereas the analogous complementary representation $\operatorname{Ind}_F^{\mathbf Q}(\eta'/\eta'^{\,c_F})$ has determinant $\epsilon_F$. In the latter identity the character ratio is one on products $g^2$ with $g\notin G_F$, directly from its definition. Hence equality forces $F=K$.

The nonzero $D$ pays the pure marked inverse-character contraction on a fixed orbit. The displayed Artin factorization keeps the original $L(E,s)^2$, and the original trivial-character angular second coefficient has not been inferred from $D$.

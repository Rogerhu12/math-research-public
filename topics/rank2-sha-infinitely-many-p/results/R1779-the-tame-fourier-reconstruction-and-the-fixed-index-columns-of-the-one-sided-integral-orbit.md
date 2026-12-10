# R1779 — Tame Fourier reconstruction and fixed-index columns of the one-sided integral orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-tame-fourier-reconstruction-and-the-fixed-index-columns-of-the-one-sided-integral-orbit.md)。以下保留全部证明正文。

# Tame Fourier reconstruction and fixed-index columns of the one-sided integral orbit

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $C=225$, and $E_R:y^2=x^3+R$. Set $R_1=5625$, $R_2=16$, $R_3=400$. We use the arithmetic Artin convention and $\psi_R((z))=\epsilon_R(z)z$. Write $q=\lambda\bar\lambda$ for a split rational auxiliary prime away from the fixed bad set, $G=(\mathcal O_K/\lambda)^\times/\mu_6$, and $m=(q-1)/6$. The study primes are the sufficiently large $p$ for which $p^j\parallel m$ and $p\nmid\#E_C(\mathbf F_q)$. All fixed exclusions below are independent of $p,q,j$.

There is a single integral Hermitian array on $C_{2m}$ whose ideal on each such $p$-quotient is the original marked ideal after an automorphism of the cyclic coordinate. All entries of this array, as characteristic-zero integers in $\mathcal O_K$, can be reconstructed using just reduction at the single auxiliary prime $(\lambda)$ and two centered rational integer lifts. The finite Fourier formula uses products of complementary Taylor coefficients of fixed rational functions on $E_C$. In addition, each fixed physical index of the constituent correlations has an exact affine formula in $\lambda,\bar\lambda$ on a fixed finite partition of the auxiliary rays.

## Reciprocity of two primitive old conductors

Take the *primitive* old conductors $\mathfrak f_R=(f_R)$. We can take $f_C=f_{5625}=90$, $f_{16}=3$, $f_{400}=15$: the rational CM levels $24300,24300,27,675$ give their norms by division by $3$, and there is just one prime ideal over each of $2,3,5$. Let $\Omega_R\mathcal O_K$ be the period lattice for $dx/(2y)$, and $e_R=\bar\Omega_R/\Omega_R$. Let $d_R$ be the group-ring orbit with only the new Euler factor at $\lambda$ omitted, formed by the sum with weight $\bar\epsilon_R$ and modulus $f_R\lambda$ in [the fixed-field trace construction](../notes/2026-12-10-a-trace-one-test-over-the-fixed-cm-field-for-every-one-sided-marked-orbit.md). In particular
$$
   \theta(d_R)=L^{(\lambda)}(\bar\psi_R\theta,1)/\Omega_R,\qquad
   \operatorname{aug}d_R=c_R(1-u_R/\lambda),
   \qquad u_R=\bar\epsilon_R(\lambda).
$$
Here $c_R=L(\bar\psi_R,1)/\Omega_R$. For $R=R_i$ this is nonzero by the existing central-value certificates, and $\bar c_R/c_R=e_R^{-1}$ because the untwisted central value is real. For $C$ the augmentation is zero. The orbit with both new Euler factors omitted differs from $d_C$ by a group-ring unit on each admissible $p$-quotient, by the nonanomalous assumption. For the three references set
$$
         J_R=\lambda d_R^\iota d_C/c_R,\qquad
         J_R(h)={\lambda\over c_R}\sum_{g\in G} d_{R,g}d_{C,gh}
                             \quad(h\in G).
$$
The superscript $\iota$ inverts group elements; $\dagger$ also conjugates coefficient values. The coefficients of $J_R$ are in $K$ by Galois permutation.

Writing $h_R=\operatorname{Art}(\mathfrak f_C/\mathfrak f_R)$, one has an exact global identity
$$
                       J_R=(u_Ru_C e_C)[h_R]J_R^\dagger .              \tag{1}
$$
Indeed at a nontrivial $\theta$ use the primitive functional equation for $\theta(d_C)$ and that for $\theta^{-1}(d_R)$. The two new Gauss factors multiply to $q\theta_{\mathfrak q}(-1)=q$, since $-1$ is a global unit and the character is unramified away from $\mathfrak q$. The factors from the additive different and the new uniformizer cancel in opposite characters. At each old place the remaining twist factor has exponent $a(\psi_C)-a(\psi_R)$, giving exactly $\theta(h_R)$ in the convention of [the primitive Gauss equation](../notes/2026-12-10-the-one-sided-functional-equation-and-a-rational-polynomial-for-the-whole-marked-primary-orbit.md). All four untwisted signs are positive. The remaining scalar is
$$
     {\lambda\over\bar\lambda}{\bar c_R\over c_R}
               e_R e_C\,q\,{u_R u_C\over\lambda^2}=u_Ru_Ce_C.
$$
At the trivial character both sides vanish. This argument uses primitive old conductors, so there are no unmatched old Euler polynomials for $R=16,400$.

Fix $a/\bar a=e_C^{-1}$ and put $c=a/u_C$. There exist $s_R\in K$, taken from a finite set independent of $q$, with
$$
       \sum_Rs_R=c,\qquad s_R= (u_Ru_C e_C)^{-1}\bar s_R,\qquad
                              \sum_Rs_R u_R=c u_C.                   \tag{2}
$$
The middle condition defines a rational line in $K$ for each $u_R$. Two distinct lines span $K$. If all the $u_R$ coincide, their common value is $u_C$ by the sextic identity $225\cdot400=5625\cdot16$; $c$ then lies on the indicated line. In both cases the last equation follows by summing the middle one after multiplication by $u_R$, using $c/\bar c=e_C^{-1}u_C^{-2}$.

Choose a generator $X$ of $G$ and $b_R$ with $X^{b_R}=h_R$. Use $X=y^2$ in $C_{2m}=\langle y\rangle$. Set
$$
                 H(y)=D_0\sum_R s_R y^{-b_R}J_R(y^2).                \tag{3}
$$
Equation (1) says $H=H^\dagger$. Choose a single positive integer $D_0$ so that all coefficients are in $\mathcal O_K$. To check uniformity, the old torsion addition argument for the fixed-field trace gives $\lambda d_{R,g}$ integral up to a fixed denominator, and $\lambda d_{C,g}$ is in every prime above $(\lambda)$ after clearing this denominator. The latter uses reduction of the connected $\lambda$-kernel to zero and the vanishing of the old central value for $C$. Thus $\lambda J_R(h)$ has trace in $(\lambda)$ after clearing a fixed denominator; equivalently $J_R(h)$ is integral at $(\lambda)$ outside the fixed set. Integrality away from $(\lambda)$ follows immediately. More explicitly the trace referred to is $\operatorname{Tr}_{K(\lambda)/K}((\lambda d_{R,1})(\lambda d_{C,h})/c_R)=\lambda J_R(h)$.

On every admissible $p$-quotient the variable squaring is an automorphism and the multiplier of $d_C(y^2)$ in (3) has augmentation $D_0\sum_R s_R(\lambda-u_R)=D_0 c(\lambda-u_C)$, a unit. The original $b$ and $H$ therefore define the same ideal after this coordinate automorphism and coefficient extension. This realizes the comparison for all admissible study primes in the same integral row. The individual bound
$$
                         |H_l|\ll_E\sqrt q\log(2q)                     \tag{4}
$$
follows even without a fourth moment: each of the two $d$-tuples has squared Euclidean norm $O(\log(2q))$ by the planar lattice shell count for the zeta kernel. Cauchy–Schwarz gives $|J_R(h)|\ll\sqrt q\log(2q)$. Multiplying by the finitely many fixed constants and adding three translates preserves the bound.

## The Fourier formula in residue characteristic $q$

Use $f=90$ and a common marked point $Z_\lambda=[f^{-1}\bmod\lambda]\Omega_C/\lambda$ of $E_C[\lambda]$. Fix marked isomorphisms $\iota_R:E_C\to E_R$ over a fixed number field, identifying the chosen period generators; in coordinates these use a fixed sixth root of $R/C$, and a unit can be included in the choice of orientation. There are actual rational functions $F_{R,\lambda}$ on $E_C$, from a fixed finite list indexed by old residues of $\lambda$, such that
$$
         \lambda d_{R,g}=F_{R,\lambda}([g]Z_\lambda),
          \qquad F_{R,\lambda}([v]P)=F_{R,\lambda}(P)\quad(v\in\mu_6),
          \qquad F_{C,\lambda}(0)=0.                                 \tag{5}
$$
Here and below a representative $g\bmod\lambda$ suffices at a torsion point. For clarity define $A_b=[b\lambda^{-1}\bmod f_R]\Omega_R/f_R$ for $b\in(\mathcal O_K/f_R)^\times$ and
$$
 G_{R,\lambda}(Z)=\sum_b\bar\epsilon_R(b)
     \left(E_1^*(A_b)+{y(A_b)-y(Z)\over x(A_b)-x(Z)}\right).
$$
Then take $F_{R,\lambda}(P)=(6f_R)^{-1}\sum_{v\in\mu_6}
  G_{R,\lambda}([v]\iota_R([f/f_R]P))$. The old character sum kills the common $E_1^*(Z)$ in zeta addition and its common simple principal part at zero. All remaining poles are simple and supported on a fixed old torsion set disjoint from zero. These statements hold after the multiplication by the fixed integer $f/f_R$ since those maps are étale in characteristic zero. The CRT decomposition of the original $(f_R\lambda)$-division argument now proves (5). In particular no global inverse isogeny $[1/f_R]$ is used.

Write $f_{R,k}=[z^k]F_{R,\lambda}(\exp_{E_C}z)$ for the Taylor coefficients at zero with $dx/(2y)=dz$. They belong to a fixed number field and vanish unless $6\mid k$. At every place above $\mathfrak q=(\lambda)$ one has
$$
   J_R(h)\equiv-{m\over u_Cc_R}
         \sum_{\ell=0}^{q-1}f_{R,q-1-\ell}f_{C,\ell}\,h^\ell
                                                        \pmod{\mathfrak q}.
                                                                         \tag{6}
$$
Here reduction of coefficients is taken at a chosen place over $\mathfrak q$. The value on the left is in $K$. The expression uses only the tame residue $h$ at $\mathfrak q$.

To prove (6), take $t=-x/y$ in the formal group of $E_C$ at $\mathfrak q$, and the integral parameter
$$
             U(P)=\frac1{q-1}\sum_{\xi\in\mu_{q-1}}
                              \xi^{-1}t([\xi]P).
$$
The completed CM ring at $\mathfrak q$ is $\mathbf Z_q$ on this connected formal group. Its Teichmüller endomorphisms preserve the integral ring and $U([\xi]P)=\xi U(P)$. The coordinate has linear coefficient one, so it is an integral change of variable. By equivariance its expansion in the logarithmic variable is $U=z+O(z^q)$. Thus through degree $q-1$ the coefficients in the integral $U$ expansion are precisely $f_{R,k}$; all denominators in these degrees are units.

In this coordinate $[\lambda](U)=\lambda U+\alpha U^q+\cdots$ with all occurring exponents congruent to $1\bmod(q-1)$. Reducing the CM action gives $[\lambda]=[u_C]\operatorname{Fr}_q$ because $\operatorname{Fr}_q=[\psi_C(\mathfrak q)]=[\epsilon_C(\lambda)\lambda]$ on the reduction. The original parameter and its Teichmüller average are defined over $K_{\mathfrak q}=\mathbf Q_q$, whence $\alpha\bmod\mathfrak q=u_C$. Dividing the torsion equation by $U$ gives $v_{\mathfrak q}(U(Z_\lambda))=1/(q-1)$ and
$$
                {U(Z_\lambda)^{q-1}\over\lambda}
                                     \equiv-u_C^{-1}
$$
in residue characteristic $q$. The first valuation also follows by comparing the terms of the indicated equation, since the coefficient at $q$ is a unit and all higher coefficients are integral.

By (5),
$$
        J_R(h)=\frac1{\lambda c_R}\sum_{g\in G}
                    F_{R,\lambda}([g]Z_\lambda)
                    F_{C,\lambda}([gh]Z_\lambda).
$$
Represent the multiplier on $\lambda$-torsion by the Teichmüller lift of each residue. In the convergent $U$-expansions, sum over $G$ or equivalently one sixth of the complete sum over $\mathbf F_q^\times$. Orthogonality deletes every total degree not divisible by $q-1$. The constant term vanishes. Total degree at least $2(q-1)$ vanishes in the residue field after division by $\lambda$, and the degree $q-1$ term gives (6).

For large $q$, (4) puts both rational integers
$$
               H_l+H_{-l},\qquad (H_l-H_{-l})/\delta
$$
strictly between $-q/2$ and $q/2$. They are integers because $H_l\in\mathcal O_K$ and $H_{-l}=\bar H_l$. Compute them modulo $\mathfrak q$ by (3) and (6), then take their unique centered integer representatives modulo $q$. This recovers *every* $H_l$ in characteristic zero, including both coordinates. Thus the one-sided integral array controlling $p^j\mid m$ admits a lift from one auxiliary residue field of characteristic $q$, without any unspecified multiple of $q$ per entry.

## Exact columns of fixed physical index

Fix a nonzero $h\in\mathcal O_K$, independent of $\lambda$, and exclude primes dividing its norm. Its marked index in the preceding formula is its image in $G$, not a fixed discrete logarithm. On any fixed old residue branch, let $V(P)=F_{R,\lambda}(P)F_{C,\lambda}([h]P)$. This is one fixed rational function with $V(0)=0$ and torsion poles of order at most two. Write
$$
       V(P)=v_0+\sum_T r_T E_1^*(P-T)+\sum_T s_T\wp(P-T),\qquad
                    \sum_T r_T=0.                                    \tag{7}
$$
The $s_T$ and $r_T$ are the two principal coefficients in the translated uniformizing parameter. The sum of residues is zero. Hence the completed zeta sum is meromorphic, since its nonholomorphic term linear in $\bar z$ cancels. Removing the indicated poles leaves a constant on the complete elliptic curve. All constants in (7) are algebraic: principal parts are in the fixed torsion field and the constant can be found by evaluation at zero using algebraicity of the old torsion values $E_1^*(T)$ and $\wp(T)$. None of the poles is zero.

The distributions on the full $\lambda$-kernel are $\sum_P E_1^*(z+P)=\lambda E_1^*(\lambda z)$ and $\sum_P\wp(z+P)=\lambda^2\wp(\lambda z)$. Indeed the corresponding principal parts agree; the completed zeta has its anti-linear terms scaled by $q=\lambda\bar\lambda$, and oddness fixes its remaining constant. For $\wp$ the constant vanishes by summing the $\mu_6$-orbits with weight $-2$. Including the zero of the kernel contributes $V(0)=0$. The characteristic-zero evaluation is therefore
$$
        J_R(h)={1\over6c_R}
                  \left(v_0\bar\lambda+
                    \sum_T r_TE_1^*(-\lambda T)
                         +\lambda\sum_Ts_T\wp(-\lambda T)\right).      \tag{8}
$$
On each residue class of $\lambda$ modulo the fixed pole orders all torsion arguments on the right are fixed. This proves the affine formula. If $[h]$ kills the pole support of $F_{R,\lambda}$ then these poles are canceled by the zero of $F_{C,\lambda}$ at zero. There are no double poles and the last sum vanishes. Equations (6) and (8) give simultaneous information on the actual integral coefficient array. The divisibility of its second and third discrete-logarithm moments for unbounded study primes remains open.

# R1786 — Two explicit cusp loops splitting the integral marked period at all large study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-two-explicit-cusp-loops-splitting-the-integral-marked-period-at-all-large-study-primes.md)。以下保留全部证明正文。

# Two explicit cusp loops splitting the integral marked period at all large study primes

Let $K=\mathbf Q(\sqrt{-3})$, $\omega=(-1+\sqrt{-3})/2$, $f=90$. Restrict the split auxiliary primes $\mathfrak q=(\lambda)$ to $\lambda\equiv1\bmod f$. This is a fixed ray condition. For $C=225$, $R=5625$ the two primitive CM conductors are both $(f)$, and $u_C=u_R=1$ on this ray. A single correlation $J_R$ of [the integral orbit](../notes/2026-12-10-the-tame-fourier-reconstruction-and-the-fixed-index-columns-of-the-one-sided-integral-orbit.md) therefore generates the original marked ideal, up to an integral unit at each sufficiently large $p^j\parallel(q-1)/6$ with $p\nmid\#E_C(\mathbf F_q)$. Indeed the multiplier has augmentation $\lambda-1$, a unit at these places. The opposite Euler factor is likewise a unit. In the half-translation construction $h_R=1$, and the fixed scalar can be chosen using just this reference.

Write $M=H_1(\Gamma(f),\mathbf Z)$, and $L:M\to K$ for $L_{R,1}$ of [the fixed Bianchi period formula](../notes/2026-12-10-the-two-marked-moments-as-periods-of-integral-classes-at-one-fixed-bianchi-level.md), applying the normalized trace to $K$ as there. We compute the periods of two actual loops. They give an explicit section for $L$ after normalizing by a single nonzero fixed algebraic number and inverting a fixed rational integer.

## Restriction of the exact period to conjugate parabolics

Use compatible periods $\Omega_C,\Omega_R,\Omega_9$ for the models $y^2=x^3+C,R,9$ with differential $dx/(2y)$. Set $\rho=5^{1/3}>0$ and choose
$$
                  \Omega_R=\Omega_C/\rho,\qquad
                  \Omega_9=\rho\Omega_C .
$$
These choices follow by the sixth-root isomorphism of the equations, since $R/C=C/9=25$. Let $c_R=L(\bar\psi_R,1)/\Omega_R\in K^\times$. For $x\in(\mathcal O_K/f)^\times$ use $T_x=x\Omega_C/f$ and $\psi_W((z))=\epsilon_W(z)z$ for $W=C,R,9$ on old-coprime ideals. The two distributions entering the exact period on this ray are
$$
             r_{T_x}=\rho\,\bar\epsilon_R(x)/f,\qquad
             t_{T_x}=\bar\epsilon_C(x)/f,
$$
supported on the primitive old points. In fact $f_R=f$ and $\lambda^{-1}=1$ on the old marks. In the unit sum for $F_{R,\lambda}(P)$ replacing the old residue $b$ by $v x$ gives $\bar\epsilon_R(v)=v$ and $E_1(v Z)=v^{-1}E_1(Z)$. These cancel exactly in all six terms. The lattice change gives the factor $\rho$ for $R$ and one for $C$.

For $A=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\in\mathrm{SL}_2(\mathcal O_K)$ put
$$
           P_{a,c}=\left[A\begin{pmatrix}1&f\\0&1\end{pmatrix}
                                  A^{-1}\right]\in M.
$$
Changing the second column adds an upper translation before the conjugation and gives the same matrix. In Sczech's cocycle, the period of the conjugate equals the period of the middle translation on the transformed marks. The two remaining terms cancel because this translation acts trivially on the $f$-torsion labels. More explicitly Sczech writes the translation term at $(u,v)$ as
$-I(f)E(u)-fE_0(u)E_2(v)$, with $I(z)=z-\bar z$. The real integer $f$ makes the first term zero. The analytically continued degree-zero function equals $-1$ at the lattice and $0$ elsewhere. This also follows by Mellin transformation of the shifted theta series: after removal of the zero term the constant term at small time, other than its simple polar term, is $-1$ exactly on the lattice. Thus the middle translation contributes
$$
          f\,\mathbf 1_{aT+cS=0}\,E_2(bT+dS).
$$
For the definitions and the cocycle law see [Sczech, §4, pp. 100–101](https://www.numdam.org/article/CM_1986__59_1_89_0.pdf).

If $a$ or $c$ is a nonunit modulo $f$, the two primitive points cannot satisfy $aT+cS=0$: at a prime dividing the nonunit coefficient the other coefficient is a unit by the determinant condition, and the other mark remains primitive. If both are units, all solutions are uniquely of the form $T=cT_x$, $S=-aT_x$ with $x$ an old unit. The other argument is $(bc-da)T_x=-T_x$. The function $E_2$ is even. Applying the sign $-1/(6c_R)$ of the Bianchi period and $\bar\epsilon_C(-1)=-1$ gives
$$
 L(P_{a,c})=
 \begin{cases}
  \bar\epsilon_R(c)\bar\epsilon_C(a)\,\Lambda_0,&(ac,f)=1,\\
  0,&(ac,f)\ne1,
 \end{cases}\qquad
 \Lambda_0={\rho\over6 f c_R}
       \sum_{x\bmod f}^{\times}\bar\epsilon_R(x)\bar\epsilon_C(x)E_2(T_x).
                                                                       \tag{1}
$$
The calculation so far holds before tracing to $K$. All the displayed values already belong to $K$, as shown next.

## A nonzero fixed value and the section

Recognizing the weight-two sum in its convergent half-plane and continuing to the boundary gives
$$
 \Lambda_0={\rho f\over c_R\Omega_C^2}
                  L^{(f)}(\bar\psi_R\bar\psi_C,2)
            ={5 f\over c_R\Omega_9^2}L^{(f)}(\bar\psi_9^2,2).          \tag{2}
$$
Indeed the ideal term at the special point is $\bar\epsilon_R(z)\bar\epsilon_C(z)/z^2$, and all six associated generators contribute equally. The two sextic twists of $E_9$ by $5^2$ and $5^4$ have inverse characters, since the product of their coefficients relative to $9$ is $5^6$. Hence $\psi_R\psi_C=\psi_9^2$ on ideals coprime to $f$. The period conversion uses $\rho^3=5$. The subscript $(f)$ on the $L$-factor is essential: fixed Euler factors which become unramified after the two old characters multiply remain omitted.

The last ratio with $\Omega_9^2$ belongs to $K$. To check descent, express it on $E_9$ by the same finite sum of $\bar\epsilon_9(x)^2E_2(x\Omega_9/f)$ and a rational power of $f$. On the equianharmonic lattice $E_2(0)=0$ by the order-three symmetry, so $E_2(z)=\wp(z)$ away from zero. The values are algebraic. At old-coprime arithmetic Frobenius $(z)$ the torsion indices are multiplied by $\epsilon_9(z)z$, and $\epsilon_9(\epsilon_9(z)z)=1$. The finite weights are unchanged by this permutation. This gives Galois invariance and proves the asserted descent. In particular the field trace used in defining $L$ preserves (1).

For nonvanishing write $\nu=\bar\psi_9^2/N$, a nontrivial unitary Hecke character of nonzero infinity weight. Its square also has nonzero infinity weight. The omitted Euler factors stay nonzero at $1$. The Hecke continuations of $L^{(f)}(\nu,s)$ and $L^{(f)}(\nu^2,s)$ are holomorphic at $s=1$. For real $s>1$ the Euler products satisfy
$$
       \zeta_K^{(f)}(s)^3 |L^{(f)}(\nu,s)|^4
                                  |L^{(f)}(\nu^2,s)|\ \ge 1 .
$$
Each prime-power term of the logarithm is nonnegative by
$3+4\cos t+\cos(2t)=2(1+\cos t)^2$. A zero of $L^{(f)}(\nu,s)$ at one would give a zero of this product at the limit since $\zeta_K$ has a simple pole. Consequently $L^{(f)}(\bar\psi_9^2,2)\ne0$ and $\Lambda_0\in K^\times$.

Use $P_{1,1}$ and $P_{\omega,1}$. They have periods $\Lambda_0$ and $\omega\Lambda_0$ by (1), since $\bar\epsilon_C(\omega)=\omega$. Define the additive homomorphism
$$
       s:\mathcal O_K\longrightarrow M,\qquad
                 s(1)=P_{1,1},\quad s(\omega)=P_{\omega,1}.
$$
Then $L\circ s=\Lambda_0\,\mathrm{id}$. The finitely generated group $M$ and the fixed-field algebraicity of $L$ permit a single integer $D$ with $\Lambda_0^{-1}L(M)\subseteq\mathcal O_K[1/D]$. After inversion of $D$, the endomorphism $s\Lambda_0^{-1}L$ is idempotent, with image the two exhibited cusp directions. In particular the original period on $M\otimes\mathbf Z_p$ maps onto both $\mathbf Z_p$ coordinates of $\mathcal O_K\otimes\mathbf Z_p$ up to the same fixed unit for every sufficiently large study prime, including the inert primes. This holds before any choice of $q$ inside the indicated fixed old ray. The congruences on the actual quadratic and cubic classes involve their images under this explicit projection. The existence of the section alone does not prove that those two particular classes hit a unit for infinitely many study primes.

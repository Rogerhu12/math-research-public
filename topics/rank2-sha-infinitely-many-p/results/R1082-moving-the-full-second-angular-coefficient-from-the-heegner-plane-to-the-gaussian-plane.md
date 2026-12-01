# Moving the full second angular coefficient from the Heegner plane to the Gaussian plane

**已证明。** 在同一原全局取值、同一固定上层和同一组 $137,32$ 标记上，惰性环素的二次角可从 Heegner 二元平面转置到 Gaussian 平面，代价恰为一个负号。这给原椭圆首导一个由 Gaussian 环类扭的二权微分原函数组成的整 Fourier 输入。把相应 Hecke 角色的无穷指数单独置零时，两个四次域 Euler 乘积都从 Gaussian 域下降。研究素在该域惰性，本文的整比较采用系数和微分算子。

Use the [two complete neighbor stars](R1082-the-complete-two-star-trace-at-a-ring-prime-inert-in-both-cm-fields.md). The fields are $K=\mathbf Q(\sqrt{-7})$, $I=\mathbf Q(i)$, $F=\mathbf Q(\sqrt7)$, $H=FI=FK$. The study prime $p>137$ is inert in $I$ and split in $K$, $\chi_{137}(p)=-1$. At the auxiliary $q$ assume $q$ is inert in both $K$ and $I$, so $F$ splits. Put $m=p^M\parallel q+1$, $h=(q+1)/m$ and $N_C=\sum_{j=0}^{m-1}Z^j$. Choose the residue identifications of both binary fields with $E=\mathbf F_{q^2}$ using one of the two places above $q$ in $F$. On $E^\times/\mathbf F_q^\times$ take the prescribed logarithm $d$. This also defines a genuine ring class character on the Gaussian side: $\mathbf Z[i]$ has class number one and its four units have trivial image in the odd $p$-quotient. Reversing the identification on this side alone reverses the Gaussian digit and preserves the second coefficient below.

Keep the physical high form $H_\kappa=\theta_K(\nu\Lambda)$, where $\nu^2=\gamma=\chi_{137}\circ N_K$, $\kappa=(p^2-1)p^b$ and $\Lambda((a))=(a/\bar a)^{\kappa/2}$. Use the same original Schwartz tensors, harmonic of degree $\kappa-1$, complete $136$ marked terms, two length-five orientations, cusp and Hodge normalizations, and fixed high pairing. At $q$ compare two actual group-ring Schwartz traces. In the first put $W_Z$ on the $K$ coordinate $y$ and the spherical lattice on the Gaussian coordinate $X$. In the second put it on $X$ and the spherical lattice on $y$. In either binary plane $W_Z$ is $Z^{d(u)}$ on units, $hN_C$ on the full imprimitive lattice $q\mathcal O$ and $0$ outside $\mathcal O$. Apply the same simultaneous determinant-one transport and the same unnormalized $q(q+1)$-term compact trace to both tensor products. The minus sign from the original inverse-reference mixed comparison is retained on both when comparing their normalized outputs. The second input is defined directly by this trace, so its construction does not assume a mixed-period identity with two new varying high forms.

The proof of (2) of the two-star calculation is symmetric in the two anisotropic norm planes. For each fixed nonzero $X$ residue line there are exactly $q+1$ isotropic lines over it. Thus both traces have the full old correction $hN_C$, and are respectively
$$
 \sum_D Z^{d(y_D)}{\bf1}_{M_D},\qquad
 \sum_D Z^{d(X_D)}{\bf1}_{M_D}.                                        \tag{1}
$$
These are exact identities of Schwartz functions in characteristic zero on every Fourier index. The neighbor and every other coefficient of the Schwartz tensor are identical in the two sums.

In the matrix model $u\mapsto yu+tX\bar u$, $N(t)=-1$, an isotropic line with image $a$ and kernel $b$ is represented by $a\,\operatorname{Tr}(iu/b)$. This gives
$$ d(y_D)=d(a)-d(b),\qquad
   d(X_D)=d(a)+d(b)-d(t).                                               \tag{2}$$
In fact the semilinear coefficient is $a\overline{i/b}=-ai/\bar b$, and $d(i)=d(-1)=0$. This formula retains the same simultaneous representative for both Hilbert places. In particular changing the integral semilinear splitting and its basis never permits one to shift the origin separately on each flag.

Let $\mathcal L_K(Z),\mathcal L_I(Z)$ be the corresponding two full traces paired with the fixed high eigenform after all the prescribed original finite operations. Write $B_{a,b}$ for its test evaluations on the two stars, with any one consistent placement of the two common signs. It satisfies $\sum_a B_{a,b}=\sum_b B_{a,b}=0$ exactly by the two high Satake pairs $(1,-1)$. For $Z=1+U$ in $(\mathcal O/m)[U]/U^3$ these two traces have zero constant and linear coefficients. Termwise in the original fixed tame operations,
$$
  [U^2]\mathcal L_K(Z)=-[U^2]\mathcal L_I(Z).                          \tag{3}
$$
Indeed the only mixed products in (2) are respectively $-d(a)d(b)$ and $+d(a)d(b)$. The $d(t)$ shift contributes only constant and linear terms, which vanish after the two row sums. This also treats any retained fixed tame reindexing $Z^c$ on a whole marked summand. Thus (3) holds at the original global identity. It uses neither an average over a new torus nor a denominator $q+1$. For a fixed rational spectral functional first apply the row and column identities and coefficient calculation to its cleared numerator, paying the original fixed denominator at the final precision. The [fixed Fourier functional](R1082-a-fixed-finite-fourier-functional-on-the-inverse-reference-angular-shells.md) remains an available way to make that step.

At a nontrivial character of $C_m$ the Gaussian unit lattice in the second trace is the actual primitive angle of the theta series for $\psi_I^{\kappa-1}\eta_I$. Here $\psi_I$ uses the primary Gaussian generator; $\eta_I$ on ideals uses the digit on that generator. The group-ring input also specifies the zero-character correction. For a Fourier coefficient before fixed translates write
$$ F_{k,Z}(n)=\sum_{\substack{\alpha\ {\rm primary}\\
                                N_I\alpha=n}}\alpha^{k-1}W_Z(\alpha)
                  \qquad (n\ge1),                                      \tag{4}$$
with all fixed Gaussian conductor conditions understood. Choose $b$ with $(p^2-1)p^{e-1}\mid\kappa$ and $\kappa-1\ge e$. For $p\nmid n$, $\alpha^{\kappa-1}\equiv\alpha^{-1}=\bar\alpha/n\pmod {p^e}$ in the unramified quadratic ring. Conjugation preserves the primary congruence ideal and interchanges $W_Z,W_{Z^{-1}}$, including the whole correction $hN_C$. For $p\mid n$ the inertness of $p$ forces $p\mid\alpha$ and the high coefficient vanishes modulo $p^e$. Hence, coefficientwise in the entire integral group ring, with $\partial=q_{\rm exp}\,d/dq_{\rm exp}$,
$$              F_{\kappa,Z}\equiv
             \partial^{-1}F_{2,Z^{-1}}^{[p]}\pmod {p^e}.               \tag{5}
$$
On the right the superscript deletes all indices divisible by $p$ and the constant, and the inverse operator divides the remaining coefficient by its positive index. Fixed Gaussian translates can instead be applied to (4) before reindexing, carrying each finite test to its conjugate on the right and preserving its original coefficient. In scaled norm coordinates one must retain the same fixed index and harmonic scaling. Equation (5) describes the integral input that is available for the usual fixed Fourier-coordinate method. Neither an ordinary unit root in the Gaussian field nor a comparison of two complex periods enters (5).

Here is the separate Euler-product statement which clarifies the change of angular variable. Write $\Psi=\psi_I/|\psi_I|$ in unitary normalization, $d_0=\kappa-1$, and let subscripts denote the two norm pullbacks to $H$. In the [Hilbert toric parameter](R1082-the-hilbert-base-change-representation-and-the-torus-of-the-complete-inert-angular-shell.md), move the ring character to the Gaussian factor. The finite idelic character is the inverse on residue units of the ideal character in (4). With a chosen consistent convention put
$$
 \Omega=(\Psi^{d_0}\eta_I)_{I}\,\nu_K,\qquad
 \lambda=(\nu\Lambda)_K.
$$
The two central characters of the Artin $L$ product are $\lambda\Omega^{-1}$ and $\lambda^c\Omega^{-1}$, where $c$ conjugates both imaginary subfields. Conjugating the first by the involution of $H/K$ and the second by $c$ rewrites them as
$$
      (\Psi^{d_0}\eta_I)_{I}\Lambda_K,\qquad
      (\Psi^{d_0}\eta_I)_{I}(\gamma\Lambda)_K .                         \tag{6}
$$
The transformations apply to entire Euler products. At the separate algebraic parameter $d_0=-1$, $\Lambda=1$, these are norm lifts from $I$, since $\gamma_K$ is also the norm lift of $\chi_{137}\circ N_{I/\mathbf Q}$. Induction for $H/I$ gives their four primitive factors over $I$. After conjugation on $I$ they correspond to the weight-two Gaussian form for $\psi_I\eta_I^{-1}$ and its three quadratic twists by $\chi_{-7},\chi_{137},\chi_{-959}$. This is a characteristic-zero factorization at that parameter. Equations (3) and (5) are the finite-precision transfer with its actual angular variation. A supersingular comparison would be needed to infer a $p$-adic value at that parameter from (6); the nonvanishing of the scalar in (3) remains open.

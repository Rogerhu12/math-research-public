# Both ordinary toric distributions and the individual neighbors at seven

Use the fixed quaternion algebra $D=(-3,-17)$, $K=\mathbf Q(\sqrt{-3})$, and representation $\pi=\mathrm{JL}(\mathrm{AI}(\psi_a))$ of the [degree-fourteen calculation](2026-12-07-the-degree-fourteen-six-sigma-section-and-the-definite-discriminant-seventeen-test.md). Let $\omega$ be its central character. The [marked ordinary seesaw](2026-12-07-a-single-ordinary-quaternionic-period-for-the-degree-fourteen-source.md) identifies the plus period on the original test. Here are a choice of dual test and a separate calculation with the six individual off-axis neighbors at $7$. Throughout, periods integrate $f(t)\chi(t)$ and $\chi|_{\mathbf A_{\mathbf Q}^{\times}}=\omega^{-1}$.

## A compatible dual test

Fix a good split $p>7$, and identify $\pi^\vee$ with $\pi\otimes(\omega^{-1}\circ\mathrm{Nrd})$. In automorphic realizations the map is $If(g)=\omega^{-1}(\mathrm{Nrd}(g))f(g)$. Choose a rational normalizer $j$ with $j^2=-17$, so $tj=j\bar t$ for $t\in K^\times$. In the original model $j_0^2=-7/17$, one takes $j=(17/(2+\sqrt{-3}))j_0$. At $p$, choose split integral coordinates with
$$
 j_p=aw,\qquad a=\operatorname{diag}(1,-17),\qquad
 w=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
Indeed any anti-diagonal integral unit with square $-17$ is conjugate to this matrix by a diagonal unit. Such a change only reparametrizes a local unit translate.

Take the given plus test $f^{+,p}$ away from $p$ and take $I\pi(j^p)f^{+,p}$ for the minus test there. At $p$ use the standard ordinary vectors of Disegni. His Kirillov formulas give $f^{-,\circ}(y)=\omega^{-1}(y)f^{+,\circ}(y)$. At level $r\ge1$ both test vectors have the same normalization $|p|^{-r}\alpha(p)^{-r}$. The matrix on the plus side is $s_r=\left(\begin{smallmatrix}p^r&1\\0&1\end{smallmatrix}\right)$; the matrix on the minus side is $s_r^*=p^{-r}s_r$. The determinant of $s_r^*$ is $p^{-r}$. The resulting factor $\omega(p)^r$ in the twisted representation cancels the central factor $\omega(p)^{-r}$ from its action on the plus test. Hence the two normalized level-$r$ automorphic forms satisfy
$$
 f_r^-(g)=\omega^{-1}(\mathrm{Nrd}(g))\, f_r^+(g j^p).
$$
The plus ordinary vector at level zero is Iwahori-invariant: it is the ordinary stabilization of the unramified spherical vector. Now
$$
 s_r^{-1} w s_r=\begin{pmatrix}-1&0\\p^r&1\end{pmatrix}
$$
belongs to this Iwahori, so $f_r^+$ is right-invariant under $w$ at $p$. See [Disegni, §10.1, (10.1.2)–(10.1.4)](https://arxiv.org/pdf/1510.02114).

With normalized period integrals $P_\pm$, evaluate at any finite character on the anticyclotomic branch, taking $r$ at least its conductor exponent and at least one. Because $\chi(t)\chi(\bar t)=\omega^{-1}(Nt)$, the preceding identities give
$$
\begin{aligned}
 P_-(\chi^{-1})
 &=\int_{[T]} f_r^+(t j^p)\chi(\bar t)\,dt\\
 &=\int_{[T]} f_r^+(t j_p^{-1})\chi(t)\,dt
 =\chi_p(\bar a)P_+(\chi).
\end{aligned}
$$
The second equality uses $j^p=j j_p^{-1}$, left invariance under the rational element $j$, and the substitution $t\mapsto\bar t$. The last uses $j_p^{-1}=\bar a^{-1}w$ and the established $w$-invariance. A change of the fixed period or Haar normalizations multiplies the equality by a fixed nonzero constant. Finite characters determine the bounded distributions. Inversion of the argument identifies the two theta elements up to the analytic unit represented by evaluation at $\bar a$. Thus they have the same vanishing order at corresponding central characters. On the specific test of the marked ordinary seesaw this is the order of the original six-sigma germ, since the auxiliary elliptic unit measure has nonzero central mass.

## The six off-axis neighbors

Keep that plus representation and anticyclotomic character branch. At $7$ let $f_7$ be spherical and choose the split torus as the diagonal torus. Among the eight neighbors of its vertex in the Bruhat–Tits tree, the two along the fixed apartment are represented by $a_7=\operatorname{diag}(7,1)$ and $b_7=\operatorname{diag}(1,7)$. The other six form one orbit of diagonal units: on the residual projective line they are the six nonzero finite slopes. Take the standard integral determinant-$7$ representatives of the spherical Hecke double coset. A diagonal unit carrying one such slope to another changes its representative on the right by $\mathrm{GL}_2(\mathbf Z_7)$. The varying toric character is unramified on $\mathcal O_{K,7}^{\times}$. Hence all six translated toric distributions are equal.

Write $\alpha_7,\beta_7$ for the unitary Satake parameters at $7$, and $L_7=\sqrt7(\alpha_7+\beta_7)$ for the unnormalized adjacency eigenvalue. If $d$ is any of the six off-axis representatives, applying the toric functional to the full adjacency identity yields
$$
 P_{\pi(d)f}(\chi)=
 \frac{L_7-\chi_7(a_7)^{-1}-\chi_7(b_7)^{-1}}6\ P_f(\chi).
$$
The scalar at the original central character is nonzero. To verify this, put $\delta^2=-3$, $\lambda=2+\delta$. The level-36 CM character takes $\lambda,\bar\lambda$ to $-\lambda,-\bar\lambda$. For $\kappa=\psi_{17}/\psi_1$ in the elliptic-curve subscript convention of the degree-fourteen note, reduction in $\mathbf F_{289}$ gives $\kappa(\lambda)=\lambda^{-48}=(1-\delta)/2$. For the auxiliary character $\eta$ of that note, $\eta^c/\eta=\kappa^{-1}$ and $\psi_a=\psi_{17}/\eta$. Consequently the ratio of the two Satake parameters, up to inversion, is
$$
 \frac{\lambda}{\bar\lambda}\kappa(\lambda)
 =\frac{(1+4\delta)(1-\delta)}{14}
 =\frac{13+3\delta}{14}.
$$
This has complex absolute value one and real part $13/14$. Therefore $|L_7|^2=27$. At the center the two horizontal character values have absolute value one, so their sum cannot be $L_7$. The displayed scalar is an analytic unit near the center. In particular each single off-axis neighbor retains exactly the original order and its first derivative is a nonzero multiple of the original derivative, whose constant term vanishes. A nontrivial unit-character projector at $7$ annihilates this branch by invariance of the toric integral. Independent nonvanishing information would have to evaluate a new global period or a new global relation; the individual-neighbor identities above compute their exact scalars on this fixed representation.

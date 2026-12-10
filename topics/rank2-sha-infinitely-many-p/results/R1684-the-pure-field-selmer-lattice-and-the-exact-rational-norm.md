# R1684 — The pure field Selmer lattice and the exact rational norm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-entire-pure-deep-field-selmer-lattice-its-reduced-signs-and-the-exact-rational-norm.md)。以下保留全部证明正文。

# The entire pure deep field Selmer lattice, its reduced signs and the exact rational norm

Use a pure deep slope with the [perfect finite plane](../notes/2026-12-10-a-free-selmer-lattice-and-a-perfect-finite-plane-in-the-pure-deep-tower.md). Keep $D/F$, $m=p^a$, $\Lambda=\mathbf Z_p[\operatorname{Gal}(D/F)]$, $z=\sigma-1$, $N$ the norm element, $H$ the full norm kernel, $C=\Sha(H/F)[p^\infty]$ and $E:y^2=x^3+225$. Put $T=\Sha(E/\mathbf Q)[p^\infty]$, $n=\dim T[p]$, $\delta=\operatorname{corank} T$, $T_0=\bigoplus_{j=1}^{n-\delta}\mathbf Z/p^{a_j}$ for the quotient by the maximal divisible subgroup. Use the same subscript for all reduced groups.

Write $\mathcal D=\operatorname{Sel}_{p^\infty}(E/D)$ and $B=\Sha(E/D)[p^\infty]$. Then
$$
 \begin{aligned}
  (\mathcal D_{\rm div})^\vee&\simeq\Lambda\oplus\mathbf Z_p^{2+\delta},\\
  B_0^+&\simeq\bigoplus_{j=1}^{n-\delta}\mathbf Z/p^{a+a_j},\qquad
  B_0^-\simeq(\mathbf Z/m)^n,\qquad zB_0=0.                           \tag{1}
 \end{aligned}
$$
The trivial summands in the first line are for rotations. The original positive reduced group embeds as $mB_0^+$. Restriction on the **entire** $H^1(F,E)[p^\infty]$ is injective. These assertions also cover missing primitive point layers.

## Integral gluing

Let $R=\operatorname{Res}_{D/F}E$. Denote the diagonal by $i:E\to R$, the inclusion by $\alpha:H\to R$, and $z:R\to H$ by $\beta$. Put $\mathcal S=\operatorname{Sel}_{p^\infty}(H/F)$ and $\mathcal F=\operatorname{Sel}_{p^\infty}(E/F)$. Both $i$ and $\alpha$ induce injections on usual Selmer groups by the vanishing of rational $p$-primary torsion on their cokernel varieties $H$ and $E$. The divisible part of $\mathcal D$ is the sum of $i\mathcal F_{\rm div}$ and $\alpha\mathcal S_{\rm div}$ by isogeny. Their intersection is exactly the image of
$$
                        L=\mathcal S_{\rm div}[z].
$$
Indeed the intersection is killed by $z$ on the second summand. Conversely by the perfect plane proof $L$ is a free rank-one summand in the rational point plane modulo $m$. Its image by inclusion is precisely its diagonal image from the ordinary rational points. This uses the diagonal identification of $H[z]$ with $E[m]$.

The dual of the sum is thus a fiber product of $\mathbf Z_p^{3+\delta}$ and $\Lambda/(N)$ over $L^\vee\simeq\mathbf Z/m$. The restriction maps are onto. The first can be made the first coordinate modulo $m$, the second augmentation modulo $m$ by scaling a generator by a unit. The fiber product of those two coordinates is $\Lambda$. Indeed the map from $\Lambda$ to the pair of quotients is injective since a multiple of $N$ with augmentation zero is zero, and any compatible pair is obtained by adding an integral multiple of $N$ to correct the augmentation. This proves the first line of (1).

## The two maps on reduced groups

Let $W$ be the subgroup of $H^1(F,E)[p^\infty]$ locally trivial after restriction to $D$. The natural map
$$
                    W/T_{\rm div}\longrightarrow B_0
$$
is injective. First, the kernel of restriction before passing to the reduced quotient is the image of the point subgroup of $\mathcal S[z]$ in elliptic cohomology by cyclic inflation as in [the prescribed line calculation](../notes/2026-12-10-prescribed-selmer-lines-at-every-depth-and-the-exact-character-support-of-the-cyclic-kernel.md). That subgroup lies in $L$ and its elliptic image is zero since $L$ is rational. Next, if a restriction lies in $B_{\rm div}$, use the isogeny $E\times H\to R$ to subtract an element of $T_{\rm div}$ and express the restriction as $\alpha v$ for $v\in C_{\rm div}$. Applying $\beta$ gives $zv=0$. The map $L\to C_{\rm div}[z]$ is onto since $z$ is onto on the divisible point subgroup. The image of $L$ in elliptic cohomology is zero, so by diagonal inclusion $\alpha v=0$. This proves injectivity.

The induced map $\alpha:C_0\to B_0$ kills the positive summand, since it is supplied by rational points in $\mathcal S[z]$. The negative summand comes from the negative switched group, which maps injectively into $W$ since the primitive old negative point is detected at each deep conductor. By the injection just proved it retains order $m$ in $B_0$. Thus $\ker\alpha=C_0^+$.

Under the perfect pairing on $C_0$ and the elliptic Cassels–Tate pairing on $B_0$, the adjoint of $\alpha$ is $(1+\sigma^{-1})\beta$ up to the convention for the rotation. Indeed the dual projection to $H^\vee$ followed by $\sigma-\sigma^{-1}$ is that map. The image of $\beta$ on $B_0$ is therefore the orthogonal complement of $C_0^+$, namely $C_0^+$ itself. It follows that $zB_0=\alpha\beta B_0=0$. The kernel of $\beta$ on $B_0$ is the image of $W$. In fact $\beta$ is onto $C_{\rm div}$ on $B_{\rm div}$ because $\beta\alpha=z$ is onto $C_{\rm div}$. Subtract such a divisible lift and use exactness for the diagonal $E\to R\to H$. Since $\beta$ reverses signs on the reduced groups where rotation is trivial, we have
$$
 B_0^+=W^+/T_{\rm div},\qquad
 0\longrightarrow W^-\longrightarrow B_0^-\longrightarrow C_0^+
                      \longrightarrow0.                            \tag{2}
$$

At each deep prime the relative local group is $\mathbf Z/m$ in each sign and it vanishes elsewhere. By finite Poitou–Tate the attainable localizations of $W[m]$ are the annihilator of the ordinary Selmer rows on the corresponding sign, by relaxing just these local conditions. In the negative sign one primitive point row gives $W^-=(\mathbf Z/m)^{n-1}$, since $mW^-=0$. Also $mB_0^-=0$ by triviality of rotation and vanishing of the negative original primary. Hence (2) splits on the negative side over $\mathbf Z/m$. On the positive side the joint kernel on the old Selmer group is the rational plane. Thus
$$
      |W^+[m]|=|T[m]|\cdot m^n/|T[m]|=m^n .
$$
Dividing by $T_{\rm div}$ leaves $(n-\delta)a$ units of length killed by $m$. Adjunction to the injection on $T_0$ gives trace onto $T_0$, so $mB_0^+=\operatorname{res}T_0$. The $n-\delta$ shifted factors in (1) exhaust that length, proving the second line.

## The exact norm on rational points

Let $I\subseteq\{1,\ldots,a\}$ record the primitive layers of positive point rank. Write $h=|I|$. The actual norm group satisfies
$$
  NE(D)^\wedge_p/m E(F)^\wedge_p
          = p^{a-h} L\quad\text{inside }E(F)^\wedge_p/m .           \tag{3}
$$
To see this, the norm-zero point lattice $P=H(F)^\wedge_p$ has $P/zP$ inside the cyclic $L$, so is cyclic over $\Lambda$ by Nakayama. Each rational constituent of the ambient Selmer dual has multiplicity one on the nontrivial factors. Thus monic division and saturation give
$$
                 P\simeq\Lambda/\big(\prod_{s\in I}\Phi_{p^s}(\sigma)\big).
$$
Consequently $P/zP$ has order $p^h$. Its entire Kummer image is rational and is the norm line by the split-coordinate identity of the prescribed line calculation. This gives (3). The same saturated-kernel calculation on the divisible Selmer dual gives
$$
       C_{\rm div}^\vee\simeq
           \Lambda/\big(\prod_{s\notin I,\ 1\le s\le a}\Phi_{p^s}(\sigma)\big).
$$
In particular the cyclic field injection and the finite factors in (1) hold independently of $h$.

# Split horizontal eigenvectors and the actual divided high-weight toric evaluation

**会话核验：2026-11-30。** 接续 [原 split 两旗与全 marked 平方投影](R1082-split-two-edge-reader-and-actual-square-hecke-projection.md) 和 [同一真 CM 高线](R1082-actual-cm-lift-reverse-edge-next-digits.md)。原 V1 ray 的全投影仍须保留；固定 d=8 的另一个母 packet 需另行核对其适用范围。

Let $p\equiv11\bmod56$, $n=p-1$, and keep the scalar Brandt vector $h$, its true tame transports, the marking at $137$ and the fixed physical integral lattice. In the split case let $x$ be an integral trace-zero CM endomorphism whose two eigenvalues are distinct units modulo $p$. Use the signed distribution (S1) rooted at the initial vertex $z$. The scalar attached to a path includes its transport to the starting tame coefficient. Local eigen-coordinates and the order of the two eigenlines are fixed until an explicit change is made.

## P1. The split torus and its two excluded discs

Write $e_+,e_-$ for a $\mathbf Z_p$ basis of eigenvectors and $r=v_-/v_+$ on the projective line. The first-edge matrix $B_ex=p\gamma_e^{-1}x\gamma_e$ in (T1) is divisible by $p$ exactly for its two eigenlines. In an integral frame adapted to the first line, this says that the lower-left entry of $x$ is zero modulo $p$. Every further composition stays imprimitive if the first output is divisible by $p$. For an allowed first direction and a nonbacktracking continuation, each new output is primitive: equivalently the composite lattice inclusion of degree $p^s$ has rank one modulo $p$, and its initial vector $v$ satisfies $\det(v,xv)\ne0\bmod p$. Thus the surviving points at depth $s$ are the split-torus units $r\in(\mathbf Z/p^s)^\times$. The two omitted first discs are the positive and negative horizontal directions. In a complete Picard orbit they are the two shifts by the chosen prime above $p$ and its conjugate. On the original untwisted toric character this reindexes that orbit. After moving the $137$ norm twist onto the torus its unramified factor at either prime is $\chi_{137}(p)$.

Denote the set of allowed boundary points by $U=\mathbf Z_p^\times$. At depth two write $r=\zeta\exp(pk)$ modulo $p^2$, with $\zeta\in\mu_{p-1}$ and $k\in\mathbf F_p$. Put
$$
 M_j=\sum_{\zeta,k}\zeta^j k h_{\zeta,k}\quad\bmod p .
 \tag{P1}
$$
The $p$ second steps at each $\zeta$ sum to $-h(z)$ by the old recursion. For every integer $N\equiv j\bmod(p-1)$ with $j\ne0\bmod(p-1)$ one therefore has
$$
  \int_U r^N\,d\mu_z^+\equiv-NM_j\pmod p .                       \tag{P2}
$$
Indeed the constant term $\sum_{\zeta,k}\zeta^jh_{\zeta,k}$ is exactly zero, and $(1+pk)^N\equiv1+pNk\bmod p^2$, including for $N<0$. The two-to-three refinement vanishes modulo $p$ by the equal child masses and the sum of all $k$, and the deeper refinements satisfy the bound in (S1)–(S2). The test is analytic on the units. It can be extended by zero on the omitted discs for this integral.

## P2. Each affine moment is an integral difference on the two true CM eigenlines

Let $\widetilde H$ be a generator of the integral high-weight line of (A5), normalized to reduce at every vertex to
$$
 H_w(X,Y)=\sum_B\iota_Bh(w_B)\det(v_B,(X,Y))^n.
$$
Its automorphic form is $\theta(\psi_1^p)\otimes\chi_{-p}$ with the compact coefficient $\operatorname{Sym}^n\det^{-n/2}(\det\bmod p\mid p)$. In particular $H_w(v_B)=-\iota_Bh(w_B)$ on every rational line. If the scalar model has been untwisted at a fixed tame prime, the same external test must be applied to each term on both sides.

The neighbor for the first step $\zeta$ has lattice
$$
  L_\zeta=\langle e_++\zeta e_-,\,p e_-\rangle .
$$
Use exactly this ordered basis when evaluating the transported homogeneous polynomial $\widetilde H_\zeta$ there. The reverse line is $(0,1)$. The second edge indexed by $k$ is $(1,\zeta k)$ modulo $p$. The two integral primitive eigenvectors of $x$ at $L_\zeta$ are the *actual vectors*
$$
  p e_-=(0,1),\qquad p e_+=(p,-\zeta).
$$
They are also eigenvectors of the endomorphism $px$ of $L_\zeta$, for eigenvalues $\pm p\sqrt{-d}$ according to the labels. Thus the local optimal order at the neighbor has conductor $p$. The primitive vectors have the same projective reduction.

For the affine moment $\mu_\zeta=\sum_k k h_{\zeta,k}$ one gets
$$
 \boxed{\displaystyle
 \mu_\zeta\equiv
 \frac{\widetilde H_\zeta(0,1)-\widetilde H_\zeta(p,-\zeta)}p
 \pmod p .}                                                       \tag{P3}
$$
To see this, the sum of $t\,H_\zeta(1,t)$ over all $t\in\mathbf F_p$ is the negative of the coefficient of $XY^{n-1}$ in $H_\zeta$. Replacing $t$ by $\zeta k$ and using the minus sign of $H_\zeta(1,\zeta k)=-h_{\zeta,k}$ gives $\mu_\zeta=\zeta^{-1}\partial_XH_\zeta(0,1)$. Homogeneity and $(-\zeta)^n=1$ give the **exact** identity $\widetilde H_\zeta(p,-\zeta)=\widetilde H_\zeta(-p/\zeta,1)$. Taylor expansion to first order proves (P3), in particular divisibility over the original integral coefficient lattice at each individual neighbor. Changing an integral frame transports both vectors and the same determinant line. Its quadratic determinant factor times $\det^{-n/2}$ is $1$ modulo $p$ on units and multiplies a numerator already divisible by $p$. The first-edge tame transport also belongs on both terms.

Consequently $M_j$ equals modulo $p$ the complete $\zeta^j$-weighted difference of the two extreme CM evaluations at these neighbors divided by $p$. It may be paired with any of the existing parent weights before reduction. All eigenvectors in (P3) are normalized at $L_\zeta$ with its own determinant line. Replacing them by the root vectors $e_\pm$ scales a homogeneous evaluation by $p^{-n}$ before any change of determinant frame. A characteristic-zero interpolation formula must use the same two normalizations, including $\wedge^2 L_\zeta=p\,\wedge^2 L_z$. The assertion is an integral comparison of specified evaluations. No Petersson, adjoint or complex period normalization enters its proof.

## P3. The split reference gradient and its scalar term

For a nonsplit reference $x_0$ in the independent fixed tame-equivariant reference law write
$$
 R(r)=q_x(1,r)/q_{x_0}(1,r)=K r/((r-a)(r-\bar a))
$$
with $a,\bar a$ conjugate units in the unramified quadratic extension, distinct modulo $p$. The constant $K$ is a unit. The coefficient of $k$ in $\log_pR(\zeta\exp(pk))/p\bmod p$ is
$$
 D(\zeta)=1-\frac{\zeta}{\zeta-a}-\frac{\zeta}{\zeta-\bar a}
   =-\sum_{j=1}^{p-2}
       \frac{a^{j+1}-\bar a^{j+1}}{a-\bar a}\,\zeta^{-j}
          \pmod p .                                                \tag{P4}
$$
Expand the two denominators as finite geometric sums and use $a^p\equiv\bar a$. The constant is zero, and the coefficients of $\zeta^{-1},\zeta$ are $-\operatorname{Tr}a$ and $\operatorname{Tr}a/Na$.

For completeness set $\delta=a-\bar a$, $b=a/\delta$, $t=Nb$, $\Lambda=K/\delta$. Then $\bar b=1-b$. Averaging $g=\log_p R$ first over $\zeta$ gives, for $v\in1+p\mathbf Z_p$,
$$
 g_0(v)=\log_p(Kv)-\frac1{p-1}\log_p N(v^{p-1}-a^{p-1}),\qquad
 \frac{g_0(1)}p\equiv
       \frac{\log_p\Lambda}{p}+q_p(t)-\pounds_1(b)\pmod p .
 \tag{P5}
$$
Here logarithms of unramified units kill all Teichmüller units. For the congruence put $\lambda_y=\log_p(y)/p\bmod p$. From $a^p/\bar a\equiv1-p\lambda_{\bar a}\bmod p^2$ and its conjugate, the logarithm of $N(1-a^{p-1})$, divided by $p$, is
$$
 2\lambda_\delta-\lambda_a-\lambda_{\bar a}
          +(\bar a\lambda_{\bar a}-a\lambda_a)/\delta .
$$
Adding $\lambda_K$ reduces this to $\lambda_\Lambda-\lambda_t-b\lambda_b-(1-b)\lambda_{1-b}$. Since $b+\bar b=1$, the identity for $(1-b^p-(1-b)^p)/p$ identifies the last weighted sum with $\pounds_1(b)$. Also $\lambda_t=-q_p(t)$. This proves (P5). The factor $\Lambda^2=d/Q(x_0)$ with these eigenvalue conventions. The complete off-axis integral therefore has contribution $(p-1)h(z)g_0(1)/p$ and the negative of the contraction of the nontrivial coefficients of (P4) with (P1). Restoring the full primitive split reader also requires the two raw omitted first-disc terms, or the already justified away-Hecke projection of the whole sequence, including its imprimitive indices. The bare off-axis integral at a fixed $d$ is only one component.

In the same split basis write $x_0=\left(\begin{smallmatrix}A&B\\C&-A\end{smallmatrix}\right)$ with eigenvalues $\pm\lambda_0$. The two coefficients in (P4) become $2A/B,2A/C$. If $Y=A^2/\lambda_0^2$, then $1-Y=BC/\lambda_0^2$ and $t=(1-Y)/4$. Conjugating $x_0$ by the upper or lower unipotent root, respectively, gives the exact characteristic-zero identities
$$
    2A/B=-\partial_{E_{12}}\log(1-Y),\qquad
    2A/C= \partial_{E_{21}}\log(1-Y).                             \tag{P6}
$$
These are algebraic logarithmic derivatives in a frame of eigenvectors, not derivatives of the $p$-adic logarithm after reduction. Each formula is valid before the prescribed reference average.

One valid fixed law at a coarse Hurwitz vertex averages over the six pure quaternion units of norm one of its maximal order; use its transports on every fixed tame frame. This finite orbit is intrinsic to the order. In rational Hamilton coordinates $X_1,X_2,X_3$ along its three perpendicular unit axes and $Q=\sum X_i^2$, the two averaged coefficients are the indicated signed logarithmic derivatives divided by three of
$$
       F(X)=\frac{(X_1^2+X_2^2)(X_2^2+X_3^2)(X_3^2+X_1^2)}{Q^3}.
 \tag{P7}
$$
For this statement the derivatives act on the common frame of the reference axes; moving the source relative to fixed axes instead changes both signs. This keeps the original common reference law. All finite pairings and group averages must be taken after transporting this law.

The existence of a nonzero local gradient in (P6), or of a nonzero individual evaluation in (P3), gives no nonvanishing of the complete split reader by itself.

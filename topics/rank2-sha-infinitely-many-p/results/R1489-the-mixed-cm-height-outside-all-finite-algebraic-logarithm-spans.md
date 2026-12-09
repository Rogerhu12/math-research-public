# R1489 — 指定混合CM高度不属于任何有限代数对数线性空间

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-specified-mixed-cm-height-outside-all-algebraic-logarithm-spans.md)。以下保留全部证明正文。

# The specified mixed CM height is outside every finite algebraic logarithm span

Let $E/\mathbf Q$ be $y^2=x^3+225$, let $K=\mathbf Q(\delta)$ with $\delta^2=-3$, and set $\omega=(-1+\delta)/2$. Fix the differential $dx/(2y)$ and a good prime $p>5$ split in $K$, together with the chosen embedding $\overline{\mathbf Q}\hookrightarrow\mathbf C_p$ extending the marked place $\mathfrak p$ of $K$. The branch of the logarithm has $\log_p(p)=0$. Let $P,Q$ be two independent rational points, and use the symmetric polarization $b_{\mathfrak p}$, with $b_{\mathfrak p}(S,S)=h_{\mathfrak p}(S)$, of the CM ordinary height for $\log_p\kappa_{\mathfrak p}$. These are exactly the height, local splitting and marking of [the mixed-height comparison](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md).

Inside $\mathbf C_p$ put
$$
 \mathscr L_{\mathrm{alg}}
  =\left\{a_0+\sum_{i=1}^r a_i\log_p u_i:
           r\ge0,\ a_i\in\overline{\mathbf Q},\
           u_i\in\overline{\mathbf Q}^{\,\times}\right\}.
$$
Only finite sums are included; no topological closure is being taken. We prove
$$
                     b_{\mathfrak p}([\delta]P,Q)
                           \notin\mathscr L_{\mathrm{alg}}.             \tag{1}
$$
In particular this specified height is transcendental over $\overline{\mathbf Q}$, and no nonzero algebraic multiple of it can be cancelled by an algebraic constant and finitely many algebraic logarithms. The same assertion holds for its nonzero multiple
$H_p(P,Q)=b^-_{\mathfrak p}([\delta]P,Q)=2b_{\mathfrak p}([\delta]P,Q)$.

This strengthens the nonvanishing input in the ordinary Hamilton comparison. It does not identify a nonzero proportion between a specialized generalized Kato class and the strict Mordell–Weil line, and it does not yet prove nonvanishing of the original Hamilton derivative for infinitely many research primes.

## The algebraic extension and its two explicit points

We retain the precise objects already constructed in the mixed-height proof, including its rigidification. They are recalled here to specify all signs and the points used in the analytic subgroup theorem. Let $\sigma$ be the normalized CM sigma germ in the additive coordinate; its weight-two correction is zero for $K$. Put
$$
 \theta_0(v)=\wp(v)\sigma(v)^2,\qquad
 \Theta(v_1,v_2)=\frac{\theta_0(v_1+v_2)}{\theta_0(v_1-v_2)} .
$$
Both germs have value one at the origin, and $\Theta(-v)=\Theta(v)$, $\Theta(\omega v)=\Theta(v)$. On $A=E^2$ let
$$
 D_0=[(0,15)]+[(0,-15)],\qquad
 D=s_+^*D_0-s_-^*D_0,\qquad s_\pm(X,Y)=X\pm Y.
$$
Under the product principal polarization, $\phi_D$ has matrix
$\left(\begin{smallmatrix}0&4\\4&0\end{smallmatrix}\right)$ up to the common polarization convention. In particular it is an isogeny.

Choose a common positive integer $m$ so that
$$
 x_0=(A_1,A_2)=([\delta]mP,mQ),\qquad
 z=(\log_E A_1,\log_E A_2)
$$
lie in all the small neighborhoods used below. Multiplication by arbitrarily high powers of $p$ permits this. Set
$$
 L=T_{x_0}^*\mathcal O(D)\otimes\mathcal O(-D),
   \qquad G=(L^\vee)^\times,\qquad e=-\phi_D(x_0)\in A^\vee .
$$
The fiber at zero is rigidified and
$$
             1\longrightarrow\mathbf G_m\longrightarrow G
                           \longrightarrow A\longrightarrow0
$$
is a commutative algebraic extension of class $e$. The class $e$ is not torsion.

In the algebraic rational section used in the mixed-height proof, the multiplication law is
$$
 (X,t)(Y,t')=(X+Y,tt'\mathcal C(x_0,X,Y)),
$$
where the normalized cube function
$$
 \mathcal C(a,v,w)=
 \frac{\Theta(a+v+w)\Theta(a)\Theta(v)\Theta(w)}
      {\Theta(a+v)\Theta(a+w)\Theta(v+w)}
$$
is rational over $\overline{\mathbf Q}$ after descending the theta automorphy factors. In particular specializing its first argument to $x_0$ is algebraic. The analytic homomorphism on a common small additive neighborhood is
$$
 c_z(v)=\left(\exp_A(v),H_z(v)\right),\qquad
 H_z(v)=\frac{\Theta(z+v)}{\Theta(z)\Theta(v)}.
$$
Write $v_0=\log_G c_z(z)$ and let $e_T\in\operatorname{Lie}G$ be the tangent of the kernel $\mathbf G_m$ with its usual coordinate. Because $c_z$ is analytic and additive, $\log_G c_z(\omega z)=\omega v_0$.

Put $\vartheta=\Theta(z)$ and $h=\log_p\vartheta$. The sigma duplication identity gives
$$
 r_z=\frac{\Theta(2z)}{\Theta(z)^4}\in\overline{\mathbf Q}^{\,\times}.
$$
Indeed it is the ratio, for $S_\pm=A_1\pm A_2$, of the rational functions
$x([2]S)(2y(S))^2/x(S)^4$. We work where these values are defined; $P,Q$ are $K$-independent, so none of the required nonzero multiples is torsion, and a sufficiently small common formal neighborhood suffices. The two symmetries of $\Theta$ also give
$$
               H_z(z)=r_z\vartheta^2,\qquad
               H_z(\omega z)=\vartheta^{-1}.
$$
Consequently the two points, expressed in the same algebraic rational section,
$$
                 a=(x_0,r_z),\qquad b=([\omega]x_0,1)                  \tag{2}
$$
are algebraic points of $G$. Their logarithms are
$$
       \log_G a=v_0-2h e_T,\qquad
       \log_G b=\omega v_0+h e_T,
$$
and hence
$$
                     \log_G b-\omega\log_G a=\delta h e_T.           \tag{3}
$$
The points are in the domain $G(\mathbf C_p)_f$ of the group logarithm: in the chosen neighborhood they differ from the analytic lifts $c_z(z),c_z(\omega z)$ by principal units of the kernel. This also follows directly by taking successive $p$-multiples.

The global height formula, with all non-$\mathfrak p$ terms included, supplies an algebraic number $\xi\ne0$ such that
$$
             8m^2 b_{\mathfrak p}([\delta]P,Q)
                       =\log_p\xi-h .                               \tag{4}
$$
The factor $8$ is worth fixing: the difference of the two quadratic heights of $S_+$ and $S_-$ is $4m^2b_{\mathfrak p}([\delta]P,Q)$, whereas the local sigma formula expresses twice each height. The ideal correction in that formula is the logarithm of an algebraic number because $h_K=1$. All bad places and the place $\bar{\mathfrak p}$ are included in that correction. These facts are precisely the height calculation in Perrin-Riou, Chapter III, §2, proof of Theorem 7, as checked in the mixed-height proof; see [the monograph](https://www.numdam.org/issue/MSMF_1984_2_17__1_0.pdf).

Thus it is enough to prove $h\notin\mathscr L_{\mathrm{alg}}$.

## The algebraic logarithm relation and its forced subgroup

Suppose, to the contrary, that
$$
                         h=a_0+\sum_{i=1}^r a_i\log_p u_i.            \tag{5}
$$
Each $u_i$ may be assumed a $p$-adic unit without changing its logarithm. Its valuation is rational; dividing by an algebraic rational power of $p$ gives a unit and contributes zero to the specified logarithm. After this adjustment the finitely many $u_i$ lie in the logarithm domains of their multiplicative groups. An algebraic unit has a finite residue-field order, and suitable successive powers tend to one.

Use the connected commutative algebraic group
$$
                    \mathscr G=G^2\times\mathbf G_m^r\times\mathbf G_a
$$
and its algebraic point
$$
                        \gamma=(a,b,u_1,\ldots,u_r,1).
$$
The additive coordinate has logarithm $1$. Define the $\overline{\mathbf Q}$-linear subspace of its full Lie algebra by the vector equation in $\operatorname{Lie}G$
$$
 W=\left\{(v_1,v_2,t_1,\ldots,t_r,t_0):
 v_2-\omega v_1-\delta
       \left(a_0t_0+\sum_{i=1}^r a_it_i\right)e_T=0\right\}.           \tag{6}
$$
The torus tangent $e_T$ and the CM scalar $\omega$ are algebraic. Equations (3) and (5) say that $\log_{\mathscr G}\gamma$ belongs to $W\otimes\mathbf C_p$. This logarithm is nonzero because its projection to the first copy of $\operatorname{Lie}A$ is $z\ne0$.

The $p$-adic analytic subgroup theorem, in the form of [Fuchs–Pham, Theorem 2.2](https://arxiv.org/pdf/1502.00768), gives an algebraic subgroup containing $\gamma$ whose Lie algebra is contained in $W$. Pass to its identity component $H$; some positive integer multiple of $\gamma$ belongs to $H$. Projection of (6) to $\operatorname{Lie}A^2$ lies in the graph of $[\omega]$.

The cyclic subgroup generated by $x_0$ is Zariski dense in $A$. A proper connected abelian subvariety of $E^2$ containing a positive multiple of $x_0$ would yield a nonzero relation between its two coordinates over $\operatorname{End}^0(E)=K$. There is no such relation: the rational independence of $P,Q$ and the same relation after complex conjugation first give independence over $K$, and multiplying $P$ by $\delta$ preserves it. Therefore the image of $H$ in $A^2$ is exactly the graph of $[\omega]$, not a proper subvariety of that graph.

## The character lattice contradicts the Lie relation

Pull the ambient group back to this graph and identify its base with $A$. Its affine kernel is
$$
                         T\times\mathbf G_a,\qquad T=\mathbf G_m^{r+2}.
$$
Its extension classes in the first two multiplicative coordinates are $e$ and $[\omega]^*e=\bar\omega e$; the other multiplicative factors and the additive factor are split. Here dualizing the CM action under the product principal polarization is its complex conjugate. Thus a character
$\mathbf n=(n_1,n_2,n_3,\ldots,n_{r+2})$ of $T$ pushes out this ambient extension to the class
$$
                              (n_1+n_2\bar\omega)e                    \tag{7}
$$
in $A^\vee$.

Let $H_{\mathrm{lin}}$ be the maximal connected affine subgroup of $H$. It is the identity component of the kernel of $H\longrightarrow A$: a connected affine algebraic group has trivial image in an abelian variety, and the kernel is affine. In characteristic zero it is a product $S\times U$, with a subtorus $S\subset T$ and an additive subgroup $U\subset\mathbf G_a$. The quotient
$$
                              H/H_{\mathrm{lin}}\longrightarrow A
$$
is an isogeny of abelian varieties.

Take any integral character $\mathbf n$ of $T$ trivial on $S$, and extend it trivially across the additive factor. It kills all of $H_{\mathrm{lin}}$, since a homomorphism from an additive group to $\mathbf G_m$ is trivial. In the pushout extension with class (7), the image of $H$ therefore descends to a lift of this isogeny. Pulling (7) back along the isogeny is split. Its class is consequently torsion, because pullback along an isogeny on $\operatorname{Pic}^0$ has finite kernel.

If $(n_1,n_2)\ne(0,0)$, then $n_1+n_2\bar\omega$ is a nonzero CM endomorphism and is an isogeny on $A^\vee$. It cannot take the nontorsion point $e$ to torsion. We conclude that every integral character of $T$ trivial on $S$ has
$$
                                  n_1=n_2=0.                          \tag{8}
$$
By the character lattice description of a subtorus, (8) forces $S$ to contain the entire first two coordinate tori $\mathbf G_m^2$. But their Lie algebra is not contained in $W$. For example the vector with $v_1=e_T$, all other coordinates zero, has left side $-\omega e_T\ne0$ in (6). This contradicts $\operatorname{Lie}H\subset W$.

It follows that (5) is impossible. Equation (4) then proves (1). Finally $cP=P,cQ=Q,c([\delta]P)=-[\delta]P$ and bilinearity give
$b^-_{\mathfrak p}([\delta]P,Q)=2b_{\mathfrak p}([\delta]P,Q)$, so its asserted strengthening follows as well.

## The precise use of the strengthening

For any $\lambda\in\overline{\mathbf Q}^{\,\times}$, any algebraic $a_0,a_i$ and any finitely many algebraic $u_i\ne0$ one now has the exact inequality
$$
 \lambda\, b_{\mathfrak p}([\delta]P,Q)
               +a_0+\sum_i a_i\log_p u_i\ne0 .
$$
Thus an actual reciprocity identity of this form would give a nonzero target without leaving an unknown logarithmic compensation. The existence of that identity for the original Hamilton derivative or for the specified geometric specialization has not been established here. In particular nonvanishing of a raw theta coefficient, or of a different CM tangent, still has to survive the original ordinary and isotypic projections before (1) can be applied.

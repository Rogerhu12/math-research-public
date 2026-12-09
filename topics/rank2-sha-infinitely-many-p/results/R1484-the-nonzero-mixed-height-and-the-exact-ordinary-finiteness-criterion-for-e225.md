# R1484 — 两有理点的混合高度非零与原225普通有限性的精确判据

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md)。以下保留全部证明正文。

# The mixed height of the two rational points and the ordinary Hamilton derivative of the coefficient-225 curve

Let $E$ be the curve $y^2=x^3+225$, let $K=\mathbf Q(\delta)$ with $\delta^2=-3$, and write $\omega=(-1+\delta)/2$. Choose independent rational points $P,Q$ spanning $E(\mathbf Q)\otimes\mathbf Q$. We use the established rank two of this particular curve. For every good split prime covered by the ordinary Hamilton comparison, its physical first derivative $J_w$ satisfies
$$
J_w\ne0\quad\Longleftrightarrow\quad
\#\Sha(E/\mathbf Q)[p^\infty]<\infty.                                      \tag{1}
$$
The split prime in the height computation is fixed throughout; its finite exceptional normalizations are exactly those in the ordinary comparison. The new ingredient for the implication from right to left is the following assertion, which applies at every good split $p>5$. Fix $\mathfrak p\mid p$ and let $b_{\mathfrak p}$ be the symmetric bilinear polarization of the CM quadratic height for the character $\log_p\kappa_{\mathfrak p}$, with $b(S,S)=h(S)$. Then
$$
                         b_{\mathfrak p}([\delta]P,Q)\ne0.                \tag{2}
$$
We prove (2) directly using a semiabelian variety associated to these two points. Bertrand's 1984 paper on multivariable theta functions treats the underlying transcendence question. The ordinary height here is specified by its idele character and local splitting. The Hamilton comparison in (1) uses the ordinary anticyclotomic line.

## From a height equality to an algebraic theta value

Fix the embedding $\iota_{\mathfrak p}:K\hookrightarrow\mathbf Q_p$, extend it to $\overline{\mathbf Q}\hookrightarrow\mathbf C_p$, and use $\log_p(p)=0$. Take the invariant differential $dx/(2y)$ and its additive logarithm $v$. With this choice $x(\exp_E v)=\wp(v)$, $2y(\exp_E v)=\wp'(v)$. The CM constant $s_2$ in the normalized sigma function is zero. Indeed multiplication by $\omega$ preserves the period lattice and multiplies the regularized Eisenstein sum of weight two by $\omega^{-2}\ne1$. Perrin-Riou, Chapter III, §1.2, Example 1, gives this calculation for $K$ explicitly. Thus the ordinary CM sigma function, as a convergent germ in $v$, has the same algebraic Taylor coefficients as Weierstrass sigma for this model, with $\sigma(v)=v+\cdots$. Define
$$
  \theta_0(v)=\wp(v)\sigma(v)^2,\qquad \theta_0(0)=1,\qquad
  \Theta(v_1,v_2)=\frac{\theta_0(v_1+v_2)}{\theta_0(v_1-v_2)}.            \tag{3}
$$
The two functions are regular units in sufficiently small neighborhoods of their origins. We work there throughout calculations with the exponential. The complex divisor of the theta section $\theta_0$ on $E$ is
$D_0=[(0,15)]+[(0,-15)]$. In fact $\sigma^2$ has divisor $2[0]$ as a theta section, and the rational function $x$ has divisor $D_0-2[0]$. The same algebraic divisor defines its line bundle at every embedding. Evenness and the hexagonal lattice give
$$
      \theta_0(-v)=\theta_0(v),\qquad \theta_0(\omega v)=\theta_0(v).
$$
For the second formula $\wp(\omega v)=\omega^{-2}\wp(v)$ and $\sigma(\omega v)=\omega\sigma(v)$. These identities hold on the $p$-adic germ by equality of the power series. The sigma duplication formula also gives
$$
  \frac{\theta_0(2v)}{\theta_0(v)^4}
   =\frac{x([2]S)(2y(S))^2}{x(S)^4},\qquad S=\exp_E(v),                 \tag{4}
$$
as a rational identity on its domain. The powers remove the sign in sigma duplication.

Choose a common positive integer $m$ so that $A_1=[\delta]mP$, $A_2=mQ$ lie in both formal groups over $p$, in nonsingular identity neighborhoods at the finitely many bad places of the chosen integral model, and as small as needed at $\mathfrak p$. One can multiply an integer satisfying the reduction conditions by arbitrarily high powers of $p$. Set $z=(\log_E A_1,\log_E A_2)$, $x_0=(A_1,A_2)$ and $S_\pm=A_1\pm A_2$. The pair $A_1,A_2$ is $K$-linearly independent in $E(K)\otimes\mathbf Q$. Indeed any $K$-relation between the rational $P,Q$ and its complex conjugate split into two rational relations after division by $\delta$. Multiplying $P$ by $\delta$ preserves independence. In particular $S_\pm$ and all their nonzero integer multiples have infinite order.

We spell out the global to local height step. In Chapter III, §2, proof of Theorem 7, Perrin-Riou writes on this subgroup
$$
 h_\rho(S)=m_\rho(S)+\tfrac12\sum_{v\in S_\rho}
               \rho_v\big(\sigma_v(\log_E S)^2\wp(S)\big).
$$
For $\rho=\log_p\kappa_{\mathfrak p}$ and $K$ itself, the ramified place set is $\{\mathfrak p\}$. On units there $\rho_{\mathfrak p}=-\log_p$. The term $m_\rho(S)$ is one half the image of the fractional ideal $\mathfrak h(S)^2(x(S))$, where $\mathfrak h(S)^2$ is the denominator ideal of $x(S)$. It is prime to $\mathfrak p$ for $S$ sufficiently small, since the leading terms of $t^2x$ and $\sigma/t$ are units. The character on prime-to-$\mathfrak p$ ideals is the logarithm of a generator up to the finite CM character, which is killed by $\log_p$. This follows also from the local character formulas at the end of Chapter III, §1.3. Here $h_K=1$, so these values are logarithms of actual algebraic numbers under the chosen embedding. All terms from the finite places outside $\mathfrak p$, including $\bar{\mathfrak p}$ and the bad places, are accounted for by this ideal term. Thus there are algebraic numbers $\xi(S)\in K^\times$ with
$$
          2h_{\mathfrak p}(S)=\log_p\iota_{\mathfrak p}(\xi(S))
                                    -\log_p\theta_0(\log_E S).           \tag{5}
$$
The quadratic polarization gives $h_{\mathfrak p}(S_+)-h_{\mathfrak p}(S_-)=4m^2 b_{\mathfrak p}([\delta]P,Q)$. If (2) failed, (5) would give
$\log_p(\Theta(z)/\iota_{\mathfrak p}(\xi(S_+)/\xi(S_-)))=0$.
Both sides of the ratio belong to $\mathbf Q_p^\times$. The kernel of this logarithm on $\mathbf Q_p^\times$ is $p^\mathbf Z\mu_{p-1}$. Hence $\Theta(z)$ would be algebraic. This is the only implication concerning the logarithm kernel that we need.

## The extension defined by the two points

Put $A=E^2$, let $s_\pm:A\longrightarrow E$ be $(X,Y)\mapsto X\pm Y$, and put $D=s_+^*D_0-s_-^*D_0$. The divisor $D$ avoids zero and (3) gives a meromorphic theta section normalized to one at zero. Since $D_0\sim2[0]$, the associated homomorphism $\phi_D:A\longrightarrow A^\vee$, with the product principal polarizations used to identify the target, has matrix up to the common polarization sign
$$
             2\left\{\binom11(1,1)-\binom1{-1}(1,-1)\right\}
                        =\begin{pmatrix}0&4\\4&0\end{pmatrix}.            \tag{6}
$$
In particular $\phi_D$ is an isogeny.

Here are explicit coordinates on the semiabelian variety used below. The normalized cube function of three variables on $A$ is
$$
 {\cal C}(a,v,w)=
 \frac{\Theta(a+v+w)\Theta(a)\Theta(v)\Theta(w)}
      {\Theta(a+v)\Theta(a+w)\Theta(v+w)}.                               \tag{7}
$$
In (7) we first use complex logarithm coordinates, then identify the resulting rational function with its power series at zero. The expression is periodic in each variable: for each period, the logarithms of the linear exponential factors of theta add to zero between numerator and denominator, and the constant automorphy factors cancel with the same multiplicities. Thus (7) descends to a meromorphic function on the projective variety $A^3$ and is rational. Its divisor is the corresponding alternating sum of pullbacks of the algebraic divisor $D$ under the sum maps. It has value one when an argument is zero wherever the terms are defined, in particular it is a unit of value one at the triple origin. These two properties descend it to $\overline{\mathbf Q}(A^3)$: the space of rational functions with the specified principal divisor, together with zero, is a one-dimensional vector space after scalar extension, and its normalized element is unique. Equivalently, this is the rigidified theorem of the cube in the rational section with divisor $D$. The convergent formal expansion over $\mathbf C_p$ of this same rational function on $A^3$ agrees with (7), since the formal group logarithm, $\Theta$, and the rational function have algebraic Taylor coefficients and the complex germs agree. In particular specializing $a=z$ amounts to specializing the *rational* first argument to the algebraic point $x_0$. There is no transcendental constant left in the specialized multiplication law.

Let $L=T_{x_0}^*\mathcal O(D)\otimes\mathcal O(-D)\in\operatorname{Pic}^0(A)$ with its fiber at zero rigidified. Its class is $\phi_D(x_0)$. The complement of the zero section in the dual line bundle $L^\vee$ is a commutative algebraic group $G$ in an exact sequence
$$
                 1\longrightarrow\mathbf G_m\longrightarrow G
                          \longrightarrow A\longrightarrow 0.           \tag{8}
$$
For clarity one can choose a rational section $s$ of $L$ with divisor $T_{x_0}^*D-D$ and with $s(0)=1$ under the rigidification. On the dual rational section $s^{-1}$, the product of the points with coordinates $(X,t),(Y,t')$ has coordinate $(X+Y,tt'{\cal C}(x_0,X,Y))$. In fact the quotient of the translated section $s(X+Y)$ by $s(X)s(Y)$ has the divisor of the specialized (7), and the restrictions to either zero axis normalize the quotient to precisely (7). The dual section gives the displayed sign. This is also the cubical construction of (8). Its extension class in $\operatorname{Ext}^1(A,\mathbf G_m)=\operatorname{Pic}^0(A)$ is $-\phi_D(x_0)$ with this choice of dual. Both $L$ and the chosen coordinate around zero are algebraic.

Consider the analytic map on a sufficiently small additive neighborhood
$$
       v\longmapsto \left(\exp_A(v),
                 H_z(v)\right),\qquad H_z(v)=
                       \frac{\Theta(z+v)}{\Theta(z)\Theta(v)} .          \tag{9}
$$
It is a homomorphism on a small open additive subgroup, because its multiplicative defect is exactly (7):
$H_z(v+w)/(H_z(v)H_z(w))={\cal C}(z,v,w)$.
The same common small ball works for $z,v,w$ and their indicated sums, by regularity of all the unit germs at zero. Multiplying $m$ before fixing $x_0$ puts $z,\omega z$ in such a ball. More explicitly, (9) takes values in $G(\mathbf C_p)_f$, the domain of its group logarithm, on that subgroup: the $p^n$-multiples map to the images of $p^n v$ and tend to the identity. Its logarithm is the differential of (9) applied to $v$. The differential is $\mathbf C_p$-linear. This does not require the analytic splitting (9) itself to be algebraic.

For a contradiction suppose that $\Theta(z)$ is algebraic. Both $H_z(z)$ and $H_z(\omega z)$ are then algebraic. For the first, (4) applied to $S_\pm$ makes $\Theta(2z)/\Theta(z)^4$ algebraic. For the second, $(1+\omega)z=-\omega^2z$ and the two unit symmetries in (3) give $H_z(\omega z)=1/\Theta(z)$. The points in (9) above $z$ and $\omega z$ therefore form an algebraic point $\gamma$ of $G^2$. Its logarithm is $(v_0,\iota_{\mathfrak p}(\omega)v_0)$ for the same tangent vector $v_0$, with nonzero projection $z$ to $\operatorname{Lie}A$. On the full algebraic Lie algebra take the proper nonzero $\overline{\mathbf Q}$-subspace
$$
              W=\{(v,\omega v):v\in\operatorname{Lie}G\}.
$$
Fuchs and Pham, *The $p$-adic analytic subgroup theorem revisited*, Theorem 2.2, give an algebraic subgroup $H\subset G^2$ containing $\gamma$ with $\operatorname{Lie}H\subset W$. A positive multiple of $\gamma$ belongs to $H^0$.

The multiples of $x_0$ are Zariski dense in $A$: a proper connected abelian subvariety containing some nonzero multiple would be annihilated by a nonzero homomorphism $E^2\to E$ with CM coefficients. This contradicts the $K$-independence already checked. Consequently the projection of $H^0$ to $A^2$ contains the graph of $[\omega]$ on $A$, since $\gamma$ projects to $(x_0,[\omega]x_0)$. It has dimension at most two, by the projection of $W$, and equals that graph. The connected component of the kernel on $H^0$ is a subtorus of $\mathbf G_m^2$. No such positive-dimensional subtorus has tangent space inside the line $(t,\omega t)$: a one-dimensional subtorus has integral exponent vector, whereas $\omega\notin\mathbf Q$. Thus $H^0$ maps onto the graph with finite kernel and is itself an abelian variety. Its map to the first copy of $G$ lifts an isogeny to $A$. Pulling back (8) by that isogeny splits it, forcing $\phi_D(x_0)$ into the finite kernel of the dual isogeny on $\operatorname{Pic}^0(A)$. This contradicts (6) and the infinite order of $x_0$. We have in fact proved that $\Theta(z)$ is transcendental; in particular (5) proves (2).

## The anticyclotomic regulator and the original Hamilton chart

Complex conjugation on $E(K)$ is denoted by $c$. The quadratic height for $\log_p\kappa_{\bar{\mathfrak p}}$ is obtained from the $\mathfrak p$ height by $c$. Hence the bilinear height along the anticyclotomic character $\rho=\kappa_{\mathfrak p}/\kappa_{\bar{\mathfrak p}}$ is the nonzero choice of scale of
$$
                  b^-(S,T)=b_{\mathfrak p}(S,T)-
                                    b_{\mathfrak p}(cS,cT).
$$
The CM norm property gives $b_{\mathfrak p}(\delta S,T)=b_{\mathfrak p}(S,-\delta T)$ by polarization, as in Perrin-Riou, III, §1.3, Lemma 6. Multiplication by $\delta$ identifies the plus and minus eigenspaces of $c$ on $E(K)\otimes\mathbf Q$, and the plus eigenspace is $E(\mathbf Q)\otimes\mathbf Q$. Thus $P,Q,\delta P,\delta Q$ span the entire rational Mordell-Weil space. The two diagonal two-by-two blocks of $b^-$ vanish. In the lower left block the entries are $2b_{\mathfrak p}(\delta P_i,P_j)$ for $(P_1,P_2)=(P,Q)$; this block is alternating with nonzero off-diagonal entry by (2). The upper right block is its transpose. Therefore the full bilinear form is nondegenerate. In particular its restriction from the $\mathfrak p$-eigenspace against the $\bar{\mathfrak p}$-eigenspace is a perfect pairing over $\mathbf Q_p$: each eigenspace pairs trivially with itself by the adjoint rule for CM endomorphisms. This is the pairing on Mordell-Weil points used in the anticyclotomic specialization of Perrin-Riou's theorem.

Let $r$ be the corank of $\Sha(E/K)[\mathfrak p^\infty]$. For $p>5$, restriction and corestriction identify $\Sha(E/\mathbf Q)[p^\infty]$ with the $c$-invariants of $\Sha(E/K)[p^\infty]$. Projection to the $\mathfrak p$ component is an isomorphism from these invariants, with inverse $x\mapsto x+cx$. Thus $r=0$ is equivalent to the finiteness in (1), since these primary groups are cofinitely generated. The $\mathcal O_K$-rank of $E(K)$ is two. Write $H_{\mathfrak p}$ for the two-variable CM characteristic function in the central chart of Perrin-Riou. The Leopoldt hypotheses for both $\mathfrak p$ and $\bar{\mathfrak p}$ hold here. All finite layers of the CM division tower and its subextensions are abelian over $K$, since $G_K$ acts on the full $p$-adic Tate module through $(\mathcal O_K\otimes\mathbf Z_p)^\times$. By Brumer's theorem as stated in Perrin-Riou, Chapter II, §2.2, p. 44, the one-sided Leopoldt defect vanishes on every such finite layer, for either of the two primes. Her Theorem V.8(1),(2) gives order at least $2+r$ on $\rho^s$ at $s=0$, and equality precisely for a nondegenerate height on the two dual compact Selmer spaces. If $r=0$ the rational compact Selmer spaces are the Mordell-Weil eigenspaces, and the restriction of her algebraic height to those spaces is the geometric CM height (Chapter V, the comparison with Chapter III, also Theorem V.17). We have just proved its nondegeneracy on the specified $\rho$. Thus
$$
       \operatorname{ord}_{s=0}H_{\mathfrak p}(\rho^s)=2
                      \quad\Longleftrightarrow\quad r=0.                \tag{10}
$$
The left-to-right direction uses the lower bound, so no finiteness hypothesis enters there. Taking the finite-order component of the CM two-variable main conjecture at the character of $E$ identifies $H_{\mathfrak p}(\rho^s)$ with the central anticyclotomic Katz branch for $E$ up to a unit and the conventional inversion of the parameter. This is the split CM main conjecture of Rubin, with the elliptic-unit/Katz comparison; it is also the good-split self-dual $W=+1$ specialization used in the original Hamilton comparison. The $p$-Euler factors at the trivial finite-order twist are nonzero, since neither ordinary CM Frobenius unit root can equal one. Changing the topological generator of the line has nonzero differential.

For the last identification use the actual split ordinary Hamilton source with factors $E_{225},E_{400}$, *The ordinary Hamilton logarithm and the usual primary group of the curve with coefficient 225*, equations (4)–(9). The convolution identity for the pure toric vector $f$ identifies its squared theta measure, up to an invertible analytic factor at the origin and the stated sign of the parameter, with the product of those two central Katz branches. The $400$ branch at the origin is nonzero by its certified rank-zero complex value, interpolation and the nonzero ordinary Euler factors. The original $f$ has zero augmentation. Its first derivative therefore is nonzero exactly when the $225$ branch has order two. For the integral row $w=(f-\bar f)/(2\delta)$, the normalizer reflects the parameter and contributes a group element multiplying the theta measure. The derivative of that group element is multiplied by zero augmentation. In the unit-annulus coordinate of the Hamilton source this gives $J_w=J_f/\delta$, with the same nonzero logarithmic normalization on both sides. These steps yield (1) from (10). They do not impose the ordinary height formula on an inert prime or identify the squared whole distribution for $w$ with that for $f$.

In particular, the rank-two equivalence (1) requires no conjecture about a cyclotomic regulator. Its extension to infinitely many primes still requires an arithmetic input on the number of $p$ for which the characteristic order is exactly two.

**Sources.** B. Perrin-Riou, *Arithmétique des courbes elliptiques et théorie d'Iwasawa*, Mém. SMF 17 (1984), Chapter III §§1–2 and Chapter V Theorems 8 and 17, [original monograph](https://www.numdam.org/issue/MSMF_1984_2_17__1_0.pdf). C. Fuchs and D.H. Pham, *The $p$-adic analytic subgroup theorem revisited*, Theorem 2.2, [author preprint](https://arxiv.org/pdf/1502.00768). D. Bertrand, *Propriétés arithmétiques de fonctions thêta à plusieurs variables*, LNM 1068 (1984), 17–22, [publisher](https://doi.org/10.1007/BFb0099438). K. Rubin, *The “main conjectures” of Iwasawa theory for imaginary quadratic fields*, Invent. Math. 103 (1991), 25–68, Theorem 4.1 and the CM elliptic curve application. For the fixed pure vector, the rank-zero factor and the involution with the original angular coordinate, see [the ordinary Hamilton comparison](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md).

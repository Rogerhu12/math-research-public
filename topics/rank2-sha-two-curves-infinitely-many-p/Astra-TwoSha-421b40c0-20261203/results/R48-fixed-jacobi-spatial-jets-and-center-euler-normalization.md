# R48 — A fixed Jacobi theta germ for the two spatial jets and the center normalization of the ordinary tangent

**已证明（中间结论）。** 同一 Gaussian 方形 CM 曲线上的原中央导数与另一个 CM 权族的取值，分别来自固定二元 theta 函数的对角导数和轴向导数。可以选取对称的延拓，同时保留原来的全部对角导数。普通族严格插值带 Euler 因子的中心取值；该因子在趋近权一的正整数列上消失到任意固定阶。

Use one of $F=F_\theta$, $b=1,3$ and $\ell=137,73$ of [R23](R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md), and $J=\mathbf Q(\sqrt{-\ell})$. Let $\lambda$ be the finite quadratic character of $J$ in [R28](R28-alternate-cm-induction-and-fixed-nonzero-katz-value.md). The primitive weight-one theta newforms $g_{\lambda,0}$ and $g_{\lambda^c,0}$ agree by conjugating ideals. At the good primes of [R45](R45-ordinary-cm-weight-derivative-and-corrected-outer-boundaries.md), $p$ is inert in $\mathbf Q(i)$ and splits in $J$. Write $\Omega=H_0(e)\ne0$ for one primitive generator of the Gaussian source Tate module. Use this same choice for both refinements. The marked square source has complex coordinate $\tau=i$.

## 1. The Euler factor at the actual square center

Start with the positive alternate CM family of R45, with its chosen fixed tame continuation. At sufficiently congruent positive arithmetic weights $k=1+s>1$ the form is $W_s=g_k-\beta_k V_pg_k$, where $\alpha_k=a(s)$ is its ordinary root, $\alpha_k\beta_k=p^{k-1}\eta_k(p)$, and $g_k$ is the *unstabilized classical* CM form with that tame continuation. The corresponding spherical parent has scalar diamond $\eta_k$ at $p$. The tame operators commute with stabilization. Analytic scalar multiples of the individual translates, equal to their prescribed values at zero, can also be used, as will be specified below.

For each first line $A$ let $h_A=H_0(v_A)=\Omega u_A$ with $u_A\in\mathcal O_{\mathbf Q_{p^2}}^\times$. Let $Z_A(s)$ be the genuine analytic scalar of R45 (4), interpolating the stabilized value at $(E_A,H_{\rm can},h_A\sigma_A)$ with the retained tame label. It is constructed by a finite outgoing $U_p$ inverse from deep actual canonical nodes and $Z_A(0)=0$. Put $D_+(s)=p^{-1}\sum_A u_A\langle u_A\rangle^s Z_A(s)$ with $\langle u_A\rangle=u_A/[u_A]$. Restrict the positive integers $s$ to a multiple of $p^2-1$ and the finite-order congruence moduli of the branches. They remain dense in a small weight disk around zero. Then
$$
 \boxed{\quad
   \frac{D_+(s)}{a(s)}
   =\left(1-\frac{\beta_k}{p\alpha_k}\right)
                \Omega^{-k}g_k(E_0,P,\omega_0).
 \quad}                                                         \tag{1}
$$
Indeed $u_A\langle u_A\rangle^s=u_A^k$ so the individual term before the trace normalization is $\Omega^{-k}W_s(E_A,q_AP,H_{\rm can},\sigma_A)$. The outgoing spherical trace of $g_k$ divided by $p$ has eigenvalue $\alpha_k+\beta_k$. For the other term take $r=q_A^\vee:E_A\to E_0$, the canonical return with $rq_A=[p]$ and $r^*\omega_0=p\sigma_A$. In the $q$-expansion convention for $V_p$ its single return evaluates
$$
 (V_pg)(E',P',H,\omega')
      =p^{-k}g(E'/H,p^{-1}rP',(r^*)^{-1}\omega').
$$
For a primitive $\Gamma_1$ vector the canonical quotient of the Tate curve is $z\mapsto z^p$. Its roots-of-unity marking goes to the $p$th power of that marking, and its target differential pulls back to $p$ times the source differential. The formula therefore gives exactly $g(q^p)$. For the fixed translates on a full level lift use the displayed scalar tame correction, which commutes with every prime-to-$p$ translate, and hence gives the same degeneracy operator on their span. In the composite with an actual outgoing arrow it restores $P$. Using the return identification via $[-p]$ instead gives the isomorphic marked value after transforming the differential too. Each first vertex therefore contributes $g_k(E_0,P,\omega_0)$ to the $V_p$ term before division by $p$. Subtracting $(1+p^{-1})\beta_k$ proves (1).

Now $D_+(0)=0$ and $D_+'(0)=A_p/\Omega$ for the R45 continuation, with $a(0)=1$. The analytic function in (1) interpolates Euler-modified values exactly. For the unmodified values, every fixed order of its asymptotic Taylor expansion at weight one agrees: $v_p(\beta_k/(p\alpha_k))=k-2$, whereas $v_p(k-1)\le\log_p(k-1)$. The interpolating function is bounded on a smaller disk and the Euler factor has bounded inverse at all sufficiently large positive arithmetic $k$. In particular
$$
 \lim_{k\to1}\frac{\Omega^{-k}g_k(E_0,P,\omega_0)}{k-1}=A_p/\Omega
                                                                    \tag{2}
$$
along those weights. The proof does not interpolate $p^{k-1}$. If some unmodified sample is nonzero at a fixed positive arithmetic weight $k_0>2$, the unmodified samples on the dense branch cannot interpolate continuously there: other large integers approaching $k_0$ have Euler factor tending to one, while the fixed factor at $k_0$ differs from one. This conditional observation is unnecessary for (1) and (2). For a branch through the negative refinement the same formula (1) uses $D_-,a_-$ with $a_-(0)=-1$; its derivative at zero is $(D_-/a_-)'(0)=-D_-'(0)$.

## 2. A fixed binary lattice for the arithmetic weights

Write $h_J$ for the class number and $L=2h_J$. For any ideal $\mathfrak a$ with $\mathfrak a^{h_J}=(z_{\mathfrak a})$ put $P_L(\mathfrak a)=z_{\mathfrak a}^2$. It is well-defined and multiplicative since the only units are $\{\pm1\}$. It has type $(L,0)$, absolute value $(N\mathfrak a)^{L/2}$ and satisfies $P_L(\bar{\mathfrak a})=\overline{P_L(\mathfrak a)}$. For $L\mid s,\ s\ge0$, put
$$
 g_{\lambda,s}(\tau)=\sum_{\mathfrak a\subset\mathcal O_J,\ \mathfrak a\ne0}
            \lambda(\mathfrak a)P_L(\mathfrak a)^{s/L}q^{N\mathfrak a},
       \qquad q=e^{2\pi i\tau},
$$
extending $\lambda$ by zero on ideals not prime to its conductor. This is the classical theta series of the primitive character $\lambda P_L^{s/L}$ of weight $1+s$. Use the same construction for $\lambda^c$. These normalized classical series are independent of $p$. At each allowed $p$ their positive weights agree with the primitive arithmetic forms in the two alternate CM families after a further congruence in $s$. Indeed the $L$th power of the type-$(1,0)$ weight-generating Hecke character in [R34](R34-nonzero-specialization-of-the-signed-katz-symbol-period.md) differs from $P_L$ by a finite-order character: on a common ray modulus the quotient is trivial on principal generators with trivial residue and hence factors through a finite ray class group. Killing that character identifies the primitive Hecke characters, including the restored Euler factors when removing the auxiliary modulus. This applies to either finite character. The resulting congruent integers are dense in a small disk about zero. [Ferrara, §§5.3–5.5](https://arxiv.org/pdf/1904.10561v2).

Choose an integral ideal $\mathfrak b$ in each ideal class, prime to the conductor, and $w_{\mathfrak b}^L=P_L(\mathfrak b)$. Then $|w_{\mathfrak b}|^2=N\mathfrak b$. The nonzero integral ideals in that class are $(z)\mathfrak b$ with nonzero $z\in\mathfrak b^{-1}$, each counted twice by $\pm z$. For $v=\operatorname{Im}\tau$, $c_v=(4\pi v)^{-1}$ define the fixed spatial theta germ
$$
 \mathcal K_\lambda(x,y;\tau)=\frac12 e^{-c_vxy}
      \sum_{\mathfrak b}\sum_{0\ne z\in\mathfrak b^{-1}}
         \lambda((z)\mathfrak b)
      \exp\{2\pi i|zw_{\mathfrak b}|^2\tau+
                  zw_{\mathfrak b}x+\overline{zw_{\mathfrak b}}y\}.  \tag{3}
$$
Gaussian decay on fixed rank-two lattices gives absolute local uniform convergence for all complex $x,y$, and termwise differentiation. The root choices in (3) do not affect the derivative indices below. Write $\delta_k=(2\pi i)^{-1}\partial_\tau-k/(4\pi v)$, $\delta_k^m=\delta_{k+2m-2}\cdots\delta_k$. Then
$$
 \begin{aligned}
 (\partial_x^{s+m}\partial_y^m\mathcal K_\lambda)(0,0;\tau)
              &=\delta_{1+s}^m g_{\lambda,s}(\tau),\\
 (\partial_x^m\partial_y^{s+m}\mathcal K_\lambda)(0,0;\tau)
              &=\delta_{1+s}^m g_{\lambda^c,s}(\tau)
             \qquad (L\mid s,\ s,m\ge0).                          \tag{4}
 \end{aligned}
$$
For a term with $w=zw_{\mathfrak b}$, the first derivative is $w^s q^{|w|^2}$ times
$$
       \sum_{j=0}^m (-c_v)^j \binom{s+m}{j}\binom mj j!
                         |w|^{2(m-j)} .                            \tag{5}
$$
The iterated Maass operator on $q^N$ gives this same polynomial in $N=|w|^2$. Indeed $(2\pi i)^{-1}\partial_\tau c_v=c_v^2$. If $B_{m,j}=\binom{s+m}{j}\binom mj j!$, differentiation gives the new coefficient $B_{m,j}+(1+s+2m-(j-1))B_{m,j-1}=B_{m+1,j}$, with zero terms outside the index range. For the second derivative the factor $w^s$ changes to $\bar w^s$. Conjugating each ideal and using $L\mid s$ gives the second row of (4).

## 3. Full tame translations and the original diagonal

Choose a fixed finite linear combination of the primitive newvector's tame translates giving the actual $F$ at weight one as in R45. On the identity complex component it can be written with positive rational matrices $\gamma_j$ acting on the primitive classical form. In fact the stabilizer of the primitive $\Gamma_1$ newvector has surjective determinant on finite integral units. A finite-adelic representative can be given positive rational determinant modulo that stabilizer and then made rational by strong approximation for $\mathrm{SL}_2$. Equivalently do this first at the finitely many nontrivial tame places, with an integral stabilizer elsewhere. Thus the same geometric tame translates can be fixed before choosing a sufficiently large good $p$. Use the finite-adelic translates on the $p$-stabilized families and the rational matrix formula on their unstabilized parents. Normalizations use Tate differentials. The finite coefficients of the linear combination can be chosen algebraic by solving the linear system on a common finite level in algebraic cusp expansions of the translates; the normalized parents and the given section are algebraic.

Scale each $\gamma_j=\left(\begin{smallmatrix}a_j&b_j\\c_j&d'_j\end{smallmatrix}\right)$ to an integral matrix of determinant $d_j>0$, and put $\tau_j=\gamma_j i$, $l_j(\tau)=d_j/(c_j\tau+d'_j)$, $\rho_j=l_j(i)/\sqrt{d_j}$ with the positive real square root. Multiplication by $l_j(\tau)$ sends $\mathbf Z+\tau\mathbf Z$ into $\mathbf Z+\gamma_j\tau\mathbf Z$ with index $d_j$, since $l_j=a_j-c_j\gamma_j\tau$ and $l_j\tau=d'_j\gamma_j\tau-b_j$. It is the isogeny multiplier. Denote the fixed expansion coefficients by $b_j^*$, so $F^{\rm T}(\tau)=\sum_j b_j^*l_j(\tau)g_{\lambda,0}(\gamma_j\tau)$, with $F^{\rm T}=F^{\rm per}/(2\pi i)$ as in R30.

Use the particular weight-$1+s$ continuation
$$
    \mathcal T_s g(\tau)=\sum_j b_j^*d_j^{-s/2}
                           l_j(\tau)^{1+s}g(\gamma_j\tau).
$$
This is equivalently the fixed coefficients $b_j^*\sqrt{d_j}$ on the determinant-normalized weight slash operations. On the Hida disk lift the same geometric tame operations and use the scalar $\exp[-s\log_p(d_j)/2]$; after removing primes dividing the determinants and restricting positive arithmetic $s$ also to $2(p-1)\mid s$, this is the displayed factor. The geometric labels are transported with the isogenies. This prescribes the continuation at nonzero weight and hence its tangent.

Set $\mathcal J(x,y)=\sum_j b_j^*l_j(i)\mathcal K_\lambda(\rho_jx,\rho_jy;\tau_j)$. This single finite complex germ is independent of $p$. It satisfies
$$
 \begin{aligned}
 \partial_x^{s+m}\partial_y^m\mathcal J(0,0)
     &=\big(\delta_{1+s}^m\mathcal T_s g_{\lambda,s}\big)(i),\\
 \partial_x^m\partial_y^{s+m}\mathcal J(0,0)
     &=\big(\delta_{1+s}^m\mathcal T_s g_{\lambda^c,s}\big)(i).
                                                                    \tag{6}
 \end{aligned}
$$
Indeed the Maass operator commutes with the determinant-normalized slash upon raising its weight by two. Direct differentiation of $\gamma_j\tau$ and $\operatorname{Im}(\gamma_j\tau)=d_jv/|c_j\tau+d'_j|^2$ gives the factor $l_j(\tau)^2/d_j$ per derivative in the geometric frame. The resulting total factor is precisely $b_j^*l_j(i)\rho_j^{s+2m}$. The degree normalization thus allows identical scalings of the two spatial coordinates.

For $s=0$ this gives all the original signed diagonal jets. More precisely R23 (4) and its original Gaussian chart give
$$
 \kappa_{\theta,m}=\frac{2\pi i}{k(0)}
       \frac{(-4\pi Z_{\rm per}'(0))^m}{m!}\,
                      \partial_x^m\partial_y^m\mathcal J(0,0).       \tag{7}
$$
Here $k(0)$ and $Z'_{\rm per}(0)$ are the R23 chart scalars; the former is unrelated to the varying integer weight. Equation (7) follows from $F^{\rm per}=2\pi i F^{\rm T}$ and $A_m(F)=(-4\pi)^m\delta_1^mF^{\rm per}(i)/m!$. In particular it retains $F(E_0)=0$, the first nonzero jet at $m=4$, the full fourfold support, and the exact signed ratio with the unchanged R27 reference.

At $m=0$ the two axes are the Tate-normalized center values of the primitive CM forms with the fixed operator $\mathcal T_s$. To obtain evaluation in the differential $\omega_0$, multiply the respective axis by $((2\pi i\,dz)/\omega_0)^{1+s}$ in the chosen complex uniformization. The resulting algebraic values are embedded in (1). This does not assign a $p$-adic image to the complex period itself.

Finally $\mathcal J_{\rm sym}(x,y)=(\mathcal J(x,y)+\mathcal J(y,x))/2$ has exactly the same full diagonal (7), including the center value, and its axis is the average of the two indicated primitive CM families. Apply their ordinary stabilizations separately, with $a_+(0)=1$ and $a_-(0)=-1$, and then average their sections in the construction of R45. At weight one their average is $(F-\beta_+V_pF+F-\beta_-V_pF)/2=F$ on the full tower. At the initial odd vertices of the positive-rooted tree each stabilized section vanishes separately, as in R45. At even $n$ the factors $a_\pm(0)^{n-1}$ in the two cone formulas R45 (4) are $+1$ and $-1$. The proof of R45 (1) and (2) therefore applies for this particular tangent with constant
$$
 A_{p,\rm sym}=\frac{\Omega}{2}
       \left[\left(\frac{D_+}{a_+}\right)'(0)
                 +\left(\frac{D_-}{a_-}\right)'(0)\right].         \tag{8}
$$
In detail the derivative of each cone equation gives just $a_\pm(0)^{n-1}Z'_{\pm,A}(0)$. The discriminant correction in their average uses the original average $F$, so the exact shell sum, gauge descent and annular double-index proof of R45 follow on the same supported component. Formula (1) on the two axes shows that the normalized unmodified arithmetic axis of the symmetrized germ has asymptotic slope $A_{p,\rm sym}/\Omega$. This determines the constant for the chosen symmetric continuation. R45's original $A_p$ belonged to its stated continuation and need not equal (8). Its finite recovery of $I_*$ through successive outer differences is independent of this auxiliary choice.

## Scope of the two parameters

The variables $x,y$ in (3) are spatial exponential variables on a fixed binary lattice. The analytic parameter in (1) is the weight exponent $s$. Formula (7) uses the mixed derivative order $m$ on the original central sequence $m=(p+1)p^\nu$. Symmetric averaging equates the two axial families and preserves every mixed diagonal jet. An analytic interpolation of the *exponents* of the normalized mixed moments in both variables, retaining the reference denominator and the local factors of R27, would be additional information. In particular $v_p(\kappa_{b,(p+1)p^\nu})=-p^\nu$ by R27: analytic variation of the normalized axes does not yield a uniform bound on unscaled diagonal coefficients. These identities do not equate $A_{p,\rm sym}$ with $I_*$ or show that either is nonzero.

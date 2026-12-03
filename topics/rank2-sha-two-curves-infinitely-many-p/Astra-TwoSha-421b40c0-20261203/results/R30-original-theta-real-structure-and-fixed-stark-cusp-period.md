# R30 — The real structure and the fixed Stark-unit cusp period of the original toric theta section 

**已证明（中间结论）。** The statements below do not establish the infinitude required in the topic.

Let $(d,b,\ell)=(137,1,137)$ or $(219,3,73)$. Let $F=F_\theta$ be the particular algebraic weight-one section of [R23](R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md), including its nonsplit full-torus lines and its oriented split Kirillov vector. Write $F=F^{\rm per}$ for its identity component in the period-one frame $dz$ on $\mathbf C/(\mathbf Z+\tau\mathbf Z)$. Put $\Delta_\infty=2\pi i$ and $F^{\rm T}=F^{\rm per}/\Delta_\infty$. This is the very same section evaluated on the invariant Tate differential $dq_{\rm ell}/q_{\rm ell}=\Delta_\infty dz$, where $q_{\rm ell}=e^{2\pi iz}$ is the fiber coordinate and $q=e^{2\pi i\tau}$ the modular parameter. The inverse scaling of the value is the weight-one convention. Write $\varphi$ for the corresponding adelic vector, $u=\bar\psi_b(\mathfrak l)$, $u\bar u=\ell$, and $\eta=\chi_{-4}$. Use the central character $\eta$ and the unit-torus character $\xi_{0,f}^{-1}$ of R23. For a positive rational determinant matrix use the classical slash
$$
 (F|_1 g)(\tau)=\det(g)^{1/2}(c\tau+d')^{-1}F(g\tau),\quad
     g=\begin{pmatrix}a&b'\\c&d'\end{pmatrix},
$$
where the square root is positive.

There are two global statements about this particular section. Its complex conjugate is a single fixed rational isogeny translate. A finite algebraic linear combination of its Tate-normalized rational-cusp Cauchy integrals equals the archimedean logarithm, with the Kronecker normalization, of the very same fixed unit $U_\ell$ that occurs in [R28](R28-alternate-cm-induction-and-fixed-nonzero-katz-value.md). All cusp weights are given in (4) below. This is an existence and construction of a fixed functional, with no numerical choice of a tame translate required. At the ordinary refinements of the same eigenpacket there is also a coefficient-equivariant Cauchy transform of Ferrara's genuine cuspidal-divisor symbols. Its parity at the two Gaussian $p$-adic poles is determined below.

## An exact real structure of the fixed section

Put $F^\star(\tau)=\overline{F(-\bar\tau)}$, $g_\ell=\iota(u)$ using R23's rational torus embedding, and $v=\bar u/u$. Then for some $C\in\overline{\mathbf Q}^{\times}$, $|C|=1$,
$$
                    F^\star=C\,F|_1g_\ell .                       \tag{1}
$$
Here equality holds as holomorphic functions on the entire upper half-plane, or on a common level for the two functions. To prove it, let $A_m=[Z^m]F(\tau(Z))/(1-Z)$ with $Z=(\tau-i)/(\tau+i)$. The [exact fourth-order and signed-square theorem](R25-order-four-theta-germs-and-full-hadamard-squares.md) supplies $A_4\ne0$, $A_m=0$ for $4\nmid m$, and $L_b(m)L_d(m)\ge0$ for $4\mid m$. The last assertion follows from the rational square ratio when $L_b(m)\ne0$ and is immediate otherwise. By the bilinear identity R23 (5), for every $A_m\ne0$, $A_m^2/A_4^2$ is $(u/\bar u)^{m-4}$ times a strictly positive real number. Thus $\bar A_m/A_m=Dv^m$ with $D=(\bar A_4/A_4)v^{-4}$. The relation $\bar A_m=Dv^mA_m$ also holds for every zero coefficient.

The coefficients of $F^\star$ in this disk are $\bar A_m$, since $-\overline{\tau(Z)}=\tau(\bar Z)$. The matrix $g_\ell$ fixes $i$ and $-i$, acts on $Z$ by $vZ$, and has $c\tau(Z)+d'=u(1-vZ)/(1-Z)$. Therefore $A_m(F|_1g_\ell)=(\sqrt\ell/u)v^mA_m$. Analytic continuation gives (1) with $C=D u/\sqrt\ell$. The expansions of $(F^\star/\bar\Delta_\infty)=(F^{\rm T})^\star$ and $(F|_1g_\ell)/\Delta_\infty=F^{\rm T}|_1g_\ell$ have algebraic coefficients at rational cusps by the $q$-expansion principle on a common full level and the rational isogeny correspondence (the determinant square root in the slash is algebraic). Since $\bar\Delta_\infty/\Delta_\infty=-1$, comparison of matching nonzero coefficients proves that $C$ is algebraic in the original frame as well. Its modulus is one. One can absorb it by one algebraic rescaling if desired, using $s/\bar s=C$ (take $s=1+C$ if $C\ne-1$, and $s=i$ otherwise). We retain the original $F$ and $C$.

Write $J_F(P,Q;w)=\int_P^Q F(\tau)\,d\tau/(\tau-w)$ on a chosen complex path, with any endpoint singularity understood only where the integral converges. Put $\epsilon z=-\bar z$ and $A z=g_\ell\epsilon z$. Then $A$ is an antiholomorphic involution because $g_\ell\iota(\bar u)=\ell I$. On the transported paths, (1) gives
$$
 \overline{J_F(P,Q;w)}
   =\frac{C\sqrt\ell}{c\epsilon w+d'}\,
       J_F(AP,AQ;Aw).                                            \tag{2}
$$
Indeed complex conjugation first replaces $F$ by $F^\star$ and each point by its $\epsilon$ image. For any $g$ the elementary difference formula for $g\tau-gw$ gives
$g^*(F(z)\,dz/(z-gw))=((cw+d')/\sqrt{\det g})(F|_1g)(\tau)d\tau/(\tau-w)$. In particular (2) has multipliers $C\sqrt\ell/u$ at $i$ and $C\sqrt\ell/\bar u$ at $-i$. By R25 the apparent pole at the base point $i$ is removable for this section.

## The determinant support of the actual finite vector

The adelic equality
$$
                  \eta(\det h)\,\varphi(h)=\varphi(h)             \tag{3}
$$
holds pointwise. Twisting by $\eta\circ\det$ preserves the cuspidal representation, by $\mathrm{AI}_{\mathbf Q(i)/\mathbf Q}\vartheta\otimes\eta\simeq\mathrm{AI}_{\mathbf Q(i)/\mathbf Q}\vartheta$ and global multiplicity one. Check its specific vector. Choose intertwiners for this self-twist in the local smooth realizations. At the finite good places the unramified twist preserves the spherical line. At $2$ and the exceptional $3$ it preserves the character on the full Gaussian torus since $\eta(Nt)=1$; there is just one such line in the local principal series by R23 §2. At $\ell$ the local character $\eta_\ell$ is identically trivial, so its local intertwiner is scalar on the full representation and preserves the chosen Kirillov vector. The archimedean intertwiner preserves the one-dimensional lowest positive rotation type. Thus the global twist is proportional to the same pure tensor. On the positive determinant identity component the pointwise multiplier is one and $F$ is nonzero by R25. This proves (3). In particular the positive archimedean component of a translate with $\eta_f(\det h_f)=-1$ is identically zero.

## A specified finite functional for the fixed unit

Write $N_0=4\ell^2$, the conductor of $\pi$ computed in R28. Take $K_0=K_1(N_0)$, the finite compact subgroup with last row congruent to $(0,1)$ modulo $N_0$, and $K(N_\theta)$ any principal level fixing R23's vector. The $K_0$-fixed line in the finite representation is the newvector line by [Casselman, *On some results of Atkin and Lehner*, §§1 and 3](https://doi.org/10.1007/BF01428197). Its normalized identity component $f_{\rm new}$ has first Fourier coefficient one.

There is a finite adele $h$, trivial outside $\{2,3,\ell\}$, such that Haar probability averaging $\pi(h)\varphi$ over $K_0$ gives a nonzero vector. Indeed at each of the exceptional primes the translates of the given nonzero vector span the irreducible local representation. Averaging onto the newvector line cannot kill them all. Choose one translate with nonzero average at each such prime and take their product. The other components are already normalized up to a common constant. This also gives a selection rule if representatives are wanted: enumerate rational matrices densely at the finitely many local places and take a tuple for which the first Fourier coefficient of the finite average below is nonzero. Local smoothness and the existence just proved guarantee termination.

Put $U=K_0\cap hK(N_\theta)h^{-1}$, $M_0=[K_0:U]$, and choose representatives $k_j$ for the cosets $k_jU$. The average is exactly $M_0^{-1}\sum_j\pi(k_jh)\varphi$. Write $k_jh=r_jk'_j$ with $r_j\in\mathrm{GL}_2^+(\mathbf Q)$ and $k'_j\in\mathrm{GL}_2(\widehat{\mathbf Z})$. Such a decomposition follows by taking an oriented rational basis for the rational lattice defined by the finite lattice $k_jh\,\widehat{\mathbf Z}^{\,2}$. Discard $j$ if $\eta_f(\det k'_j)=-1$, by (3) and $\eta_f(\det r_j)=1$.

For each remaining $j$ choose $t_j\in\widehat{\mathcal O}_{\mathbf Q(i)}^\times$ with $Nt_j=\det k'_j$. At split and unramified inert primes the norm on units is surjective. At $2$ the norm group is the kernel of the local quadratic character $\eta_2$ by the local norm theorem, and elements with unit norm are units. Since $\eta_v$ is trivial on units at every other finite place, (3) is exactly the missing condition at $2$. Now $k'_j\iota(t_j)^{-1}\in\mathrm{SL}_2(\widehat{\mathbf Z})$. By surjectivity of reduction of $\mathrm{SL}_2(\mathbf Z)$ modulo $N_\theta$, choose $\gamma_j\in\mathrm{SL}_2(\mathbf Z)$ reducing to this element. Normality of the principal subgroup gives $k'_j=\gamma_j\iota(t_j)w_j$ with $w_j\in K(N_\theta)$.

Set $g_j=(r_j\gamma_j)^{-1}=\left(\begin{smallmatrix}a_j&b_j\\c_j&d_j\end{smallmatrix}\right)$ and $s_j=\xi_{0,f}(t_j)^{-1}$. Left rational automorphy, the chosen right unit-torus character, and the right principal level show that the identity component of $\pi(k_jh)\varphi$ is exactly $s_j F|_1g_j$. Define $A_h=[q]M_0^{-1}\sum_j s_j F^{\rm T}|_1g_j$. It is algebraic by the $q$-expansion principle, and nonzero by the choice of $h$. The original period-one average has first coefficient $\Delta_\infty A_h$. The sum is over retained indices. Therefore $f_{\rm new}=(M_0\Delta_\infty A_h)^{-1}\sum_j s_j F|_1g_j$.

Let $U_\ell$ and $e_\ell$ be exactly the unit and number of roots of unity of R28, using its chosen infinite-place absolute value $|\cdot|_v$. Then
$$
 \boxed{\displaystyle
 -\frac{1}{e_\ell}\log |U_\ell|_v
   =\frac1{M_0\Delta_\infty A_h}\sum_j s_j\sqrt{\det g_j}\,
       \int_{g_j0}^{g_j\infty}\frac{F(w)\,dw}{d_jw-b_j}.}        \tag{4}
$$
The path is the image under $g_j$ of the vertical geodesic from $0$ to $i\infty$. The homogeneous denominator covers $d_j=0$: it is then the nonzero constant $-b_j$ and the initial cusp is infinity. To check each weight in (4), substitute $w=g_j z$. One has $d_j w-b_j=(\det g_j)z/(c_jz+d_j)$, giving exactly the factor $\sqrt{\det g_j}$. Every integral converges: at both rational cusps the transformed form is cuspidal and decays exponentially in the corresponding cusp parameter, which dominates the elementary factor from the denominator.

The Mellin integral for $f_{\rm new}$ is entire and at zero equals
$\int_{0}^{i\infty} f_{\rm new}(\tau)d\tau/\tau=\lim_{s\to0}(2\pi)^{-s}\Gamma(s)L(s,f_{\rm new})$. Its primitive standard $L$-function is $L(s,\lambda_\ell)$ from the induction over $J_\ell=\mathbf Q(\sqrt{-\ell})$ in R28. This has a simple zero at $0$, so the integral equals $L'(\lambda_\ell,0)$. R28, using [Ferrara, Theorem 2.11](https://mathweb.ucsd.edu/~jferrara/pAdicStarkRankOne.pdf), identifies this derivative with the left side of (4). No unnormalized complex modulus or extra factor of two has been substituted. In particular the functional of the one section on the right is nonzero. Equivalently the algebraic linear combination with the $A_h$ denominator applied to the unscaled period-one integrals is $-\Delta_\infty e_\ell^{-1}\log|U_\ell|_v$. Applied to $F^{\rm T}$ it gives $-e_\ell^{-1}\log|U_\ell|_v$. Equation (4) uses rational cusps and the complex Mellin integral.

## What the isogeny does to an ordinary flag

For every sufficiently large $p\equiv3\bmod4$ the spherical representation at $p$ has $a_p=0$ and unit roots $\alpha,\beta$ with $\beta=-\alpha$, $\alpha=\pm1$. Write $K_p^0=\mathrm{GL}_2(\mathbf Z_p)$, $I_p$ for the upper triangular Iwahori, and $e_K,e_I$ for Haar probability averaging. The matrix $g_\ell=\iota(u)$ belongs to $K_p^0\setminus I_p$ since $p\nmid\ell\operatorname{Im}(u)$. There are two $I_p$ double cosets in $K_p^0$, with respective Haar masses $1/(p+1)$ and $p/(p+1)$. For every $I_p$-invariant vector $v$ this gives
$$
 e_I\pi(g_\ell)v=\bigl((p+1)e_Kv-v\bigr)/p .                    \tag{5}
$$
The same formula holds for its inverse at $p$.

Let $v_0$ denote the spherical vector, and let $V_pv_0$ denote its adjacent-vertex translate with the usual classical scaling, corresponding to $f(\tau)\mapsto f(p\tau)$. Both are $I_p$-invariant with the upper triangular convention: one can take at $p$ a scalar multiple of $\pi(\operatorname{diag}(1,p))v_0$. Its spherical projection is zero, because $e_K\pi(\operatorname{diag}(1,p))e_K$ is proportional to the spherical Hecke operator of eigenvalue zero. Use $v_\alpha=v_0-\beta V_pv_0$ and $v_\beta=v_0-\alpha V_pv_0$. Formula (5) yields
$$
 e_I\pi(g_\ell)v_\alpha
   =\frac{p-1}{2p}v_\alpha+\frac{p+1}{2p}v_\beta                 \tag{6}
$$
and the same formula with $\alpha,\beta$ interchanged. This is the actual local re-projection of the fixed rational isogeny; the spherical and adjacent-vector eigenvalues are $1,-1/p$. The two ordinary symbol periods need independent normalizations until compared.

## A coefficient-equivariant Cauchy transform at the two Gaussian poles

Use Ferrara's coordinates in [§§3.1–3.2, Definition 3.6, and Remark 4.5](https://mathweb.ucsd.edu/~jferrara/pAdicStarkRankOne.pdf). For $D$ a rational cuspidal divisor and $\mu=\Phi(D)$ in the weight $-1$ distribution module, define $\mathcal C_\mu(z)=\mu(h_z)$, $h_z(x)=1/(x-z)$, on $z\in\mathbf C_p\setminus\mathbf Q_p$. The function $h_z$ is locally analytic on $\mathbf Z_p$. On compact subdomains separated from $\mathbf Z_p$, its local power series in $z$ converges in the locally analytic function space, giving the rigid analytic transform. For $\delta=\left(\begin{smallmatrix}a&b'\\c&d'\end{smallmatrix}\right)\in\Sigma_0(p)$,
$$
 \mathcal C_{\mu|_{-1}\delta}(z)=\frac{1}{d'-cz}\,
             \mathcal C_\mu\left(\frac{az-b'}{d'-cz}\right).       \tag{7}
$$
This follows by inserting Ferrara's action $(a+cx)^{-1}h_z((b'+d'x)/(a+cx))$. Thus composing coefficient modules with $\mathcal C$ gives an equivariant map of the rational-cusp modular symbols, including their Hecke sums. This statement uses the whole $\mathbf Z_p$ coefficient space; restriction to $\mathbf Z_p^\times$ is made only for the Mellin evaluation.

Ferrara's Stark symbol is $\Phi^-_\alpha$, and the divisor $D_0=\{0\}-\{\infty\}$ is fixed by $\iota_0=\operatorname{diag}(1,-1)$. Its weight $-1$ action on functions is $h(x)\mapsto h(-x)$. Therefore $\mu=\Phi^-_\alpha(D_0)$ is odd. Because $h_i(-x)=-h_{-i}(x)$, its Cauchy transform satisfies $\mathcal C_\mu(i)=\mathcal C_\mu(-i)$ over $\mathbf Z_p$ and also over its units. This is an equality for the entire minus symbol. In the particular Teichmüller component that Ferrara evaluates, write $n=p-1$ and $e_jh(x)=n^{-1}\sum_{\zeta\in\mu_n}\zeta^{-j}h(\zeta x)$. A finite geometric sum gives $e_jh_z(x)=z^{n-1-j}x^j/(x^n-z^n)$ for $0\le j<n$. Since $(\pm i)^n=-1$, on units
$$
       e_{n-1}h_i=e_{n-1}h_{-i}
              =x^{-1}\frac{x^{p-1}}{1+x^{p-1}}.                  \tag{8}
$$
Ferrara's specialization $s=0$ in Definition 4.4 tests exactly $x^{-1}\nu^{-1}(x)$ for $p$-power-order $\nu$. Thus (8) specifies the extra function in a projected cusp Cauchy value relative to those Stark specializations.

For precision, the ordinary symbol evaluations here are bounded measures. To see this directly, finitely many Manin divisors generate the rational cusp-divisor group over $\mathbf Z[\Gamma]$ by the continued fraction decomposition and finite index. The distributions on these generators are bounded on the Banach space of rigid analytic functions on the closed unit disk. Acting by any $\gamma\in\Gamma\subset\Sigma_0(p)$ on that disk preserves the unit ball in its Tate algebra, also for weight $-1$, since $a+cx$ is a unit there and the substituted variable has norm at most one. Thus there is a uniform bound for the same Banach-dual norm on all integral cuspidal divisors (finite integer sums use the ultrametric inequality). Iterating $U_p\Phi=\alpha\Phi$ expresses $\Phi(D)(h)$ as $\alpha^{-r}\sum_{j\bmod p^r}\Phi(\delta_jD)(h(j+p^r x))$ with $\delta_j=\left(\begin{smallmatrix}1&j\\0&p^r\end{smallmatrix}\right)$. This first gives a uniform bound for all residue-disc masses, because the test of a residue disc leaves just one summand with test $1$. For locally analytic $h$ and large $r$, the Tate norms of $h(j+p^r x)-h(j)$ tend uniformly to zero by its power-series expansions on a fixed finite residue partition. Since $|\alpha|_p=1$, the iterated formula identifies $\Phi(D)(h)$ with the limit of its bounded-measure Riemann sums. This proves the assertion, including at weight $-1$.

Consequently the projected cusp quantity (8), after division by any nonzero Ferrara reference moment, is determined by the same ratios of projected Stark logarithms of Theorem 5.13 on its split $J_\ell$ progression. Indeed the bounded measure $x^{-1}\mu$ on units can be pushed to $1+p\mathbf Z_p$ by $x\mapsto\langle x\rangle$. The extra function in (8) factors through that map. Fourier inversion on each finite quotient recovers its locally constant integrals from the character moments, and uniform approximation gives the continuous integral. Even if only nontrivial $p$-power characters are used, they determine the total mass: $p^r$ times the mass above the identity of $(1+p\mathbf Z_p)/(1+p^{r+1}\mathbf Z_p)$ is the sum of all character moments at that level and tends to zero by boundedness, giving the trivial moment as the negative limit of the sums of nontrivial moments. No nonvanishing of the value of the single extra function follows from nonvanishing of character moments.

The original [R27](R27-inert-signed-central-slope-and-actual-cauchy-period.md) integrates from a canonical CM lift to its first cyclic $p$-quotients in the supersingular disk. There all nodes are zeros of $B$, so their $p$-adic period ratio $X=tU/B$ is infinite, with period parameter $\tau_{\rm per}=-i$, whereas the center has $\tau_{\rm per}=i$. This does not identify either of these $p$-adic period values with the complex upper-half-plane period ratio of an individual algebraic quotient. Formulas (4) and (7) use rational cuspidal divisors. Rational Hecke matrices preserve $\mathbf P^1(\mathbf Q)$, so those Hecke maps alone do not carry its cusp divisor to the CM divisor in R27. The fixed cusp logarithm and the ordinary sign computation do not prove nonvanishing of the divided integral in R27 at infinitely many primes.

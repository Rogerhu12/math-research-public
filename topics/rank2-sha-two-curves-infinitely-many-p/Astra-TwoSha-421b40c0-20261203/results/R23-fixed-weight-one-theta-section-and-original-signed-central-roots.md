# R23 — One fixed weight-one theta section selects coherent signed roots of the original two central ratios

**已证明；中间进展。** The conclusions retain the original central ratios and give no infinite-prime nonvanishing claim.

Use either $(d,b,\ell)=(137,1,137)$ or $(219,3,73)$, so $d=b\ell$. Write $K=\mathbf Q(i)$ and $\psi_u$ for the Gaussian Grossencharacter of $E_u:y^2=x^3-u^2x$ with the original primary convention. Let
$$
 L_u(m)=L_K(\bar\psi_u^{\,2m+1},m+1).
$$
These are the **central** values of the two original matched pairs. At $m=j(p+1)$ the registered [full radial theorem, §§1 and 4](../../Astra-ShaPair-4ec5e805-20261203/results/R5-all-short-central-weights-determine-one-square.md) gives a rational square
$$
                  R_m^2=\ell^{m+1/2}L_d(m)/L_b(m).               \tag{1}
$$

There is a fixed algebraic weight-one cuspidal section $F_\theta$ of principal level dividing $4b\ell$ (a larger fixed common fine level is harmless), evaluated at the same marked square CM curve as the original weight-one reference $F_b$. Let $\kappa_{\theta,m}$ and $\kappa_{b,m}$ be their coefficients in the same frame $q(t)X(t)^m$ with $X=tU/B$. For one chosen Gaussian prime $\mathfrak l\mid\ell$ set $u=\bar\psi_b(\mathfrak l)$, so $u\bar u=\ell$. There is a fixed nonzero algebraic scalar $c$ such that, for $m\ge0$, $4\mid m$ and $L_b(m)\ne0$,
$$
 \boxed{\quad
        \left(c\,\bar u^{\,m}\frac{\kappa_{\theta,m}}{\kappa_{b,m}}\right)^2
                    =\ell^{m+1/2}L_d(m)/L_b(m).\quad}            \tag{2}
$$
This is a square of the single displayed quantity in a fixed number field. At every index where (1) is a square in $\mathbf Q$, (2) belongs to $\mathbf Q$ before squaring: the square root itself is rational. Its sign is selected by the one section and one calibration, not assigned independently at the varying indices. Interchanging the CM labeling conjugates the Gaussian scale and the associated test vector.

## 1. Fixed dihedral form and the varying twist

Choose a quartic character $\alpha:\mathbf F_\ell^\times\to\mu_4$. For the two split components $x,y$ of a Gaussian residue modulo $\ell$, set $\theta((z))=\alpha(x/y)$ for ideals prime to $\ell$. This is independent of a generator: Gaussian units have component ratio $1$ or $-1$, and $\alpha(-1)=1$ since $\ell\equiv1\bmod8$. Class number one defines the finite Hecke character. It has conductor one at both split primes, is unramified elsewhere, satisfies $\theta^c=\theta^{-1}$, and $\theta^2=\chi_\ell\circ N$, since $(x/y\,|\,\ell)=(xy\,|\,\ell)$. Its restriction to rational ideles is trivial: at split places the two characters are inverse, at nonsplit odd rational primes the ideal of a rational integer has ratio one, at $2$ the unramified character on the rational uniformizer is likewise one, and the infinity character is trivial. Its order four gives the cuspidal weight-one dihedral form $\pi=\operatorname{AI}_{K/\mathbf Q}\theta$ with central character $\eta=\chi_{-4}$.

Write $\rho=\bar\psi_b/|\bar\psi_b|$ in idele notation, so $\rho(\mathfrak q)=\bar\psi_b(\mathfrak q)/\sqrt{N\mathfrak q}$ at good ideals. Its restriction to rational ideles is $\eta$: the unitary automorphic induction for the elliptic curve has trivial central character, and the determinant of quadratic induction is $\eta$ times this restriction. Equivalently this follows from the primary Gaussian formula, with the quadratic norm twist trivial on rational ideles. For $n=2m+1$ put
$$
                    \xi_m=\rho^n\theta^{-1}.
$$
Then $\xi_m|_{\mathbf A_\mathbf Q^\times}=\eta=\omega_\pi^{-1}$ and $\xi_m(t^c)=\xi_m(t)^{-1}$ because $\eta$ is trivial on idele norms. Base change of $\pi$ is $\theta\boxplus\theta^{-1}$, so the finite primitive Euler products give the exact equality
$$
       L(1/2,\pi_K\otimes\xi_m)=L_b(m)L_d(m).
$$
Here $\rho^n\theta^{-2}$ is the normalized $\bar\psi_d^n$ since $n$ is odd. The archimedean character of $\rho$ is $z/|z|$ under the finite-ideal convention just given. With $\iota(x+iy)=\left(\begin{smallmatrix}x&-y\\y&x\end{smallmatrix}\right)$ the vector of positive holomorphic right type $n$ transforms under $\iota(e^{it})$ by $e^{-int}$, cancelling $\xi_{m,\infty}=e^{int}$. Both the finite choice of inverse character on the torus and this CM type enter the construction.

## 2. A fixed finite test that absorbs the complete torus orbit

At every unexceptional prime take the spherical newvector, normalized by its Whittaker value one. The standard $K$-torus embedding preserves $\mathbf Z_v[i]$, so this vector transforms under $\mathcal O_{K,v}^\times$ by the required inverse character, trivial there.

At $v=2$ and also at $v=3$ if $b=3$, the local $\theta_v$ is unramified and conjugation invariant. It is a norm pullback of an unramified $\mu$ on $\mathbf Q_v^\times$ (choose an unramified root of its uniformizer value if needed). Thus $\pi_v=\operatorname{Ind}(\mu,\mu\eta_v)$ in the normalized principal series. It is irreducible: the ratio of the two inducing characters is the nontrivial quadratic $\eta_v$, not $|\cdot|^{\pm1}$. On $4\mid m$ the entire local character $\xi_{m,v}$ is fixed. At $3$ its unit character has order at most two and $3$ is a rational uniformizer. At $2$ the finite Gaussian unit character has order at most four, and $(1+i)^2=2i$ with $\rho(2)=\eta_2(2)$ and $\rho(i)$ of order at most four. Thus the value on $1+i$ has order dividing eight; $n\equiv1\bmod8$ fixes it. The $2$-adic conductor exponent on $K$ is at most three; the unramified quadratic twist used for $b=3$ over $K$ does not increase it.

The nonsplit torus acts transitively on $\mathbf P^1(\mathbf Q_v)$ with stabilizer $\mathbf Q_v^\times$, so $G_v=B_vK_v^\times$, $B_v\cap K_v^\times=\mathbf Q_v^\times$. For $b_0=\left(\begin{smallmatrix}r&*\\0&s\end{smallmatrix}\right)$ choose the vector
$$
      V_v(b_0t)=|r/s|_v^{1/2}\mu(r)(\mu\eta_v)(s)\xi_{m,v}(t)^{-1}.
$$
Central compatibility makes it well defined in the induced model. It spans the $\xi_{m,v}^{-1}$ line; every such vector is determined by its value at one. For $k\in\mathrm{GL}_2(\mathbf Z_v)$ with bottom row $(c_1,d_1)$ take $t=d_1+i c_1$. The bottom row of $k\iota(t)^{-1}$ is $(0,1)$ and its upper-left diagonal is $\det(k)/(c_1^2+d_1^2)$. At $2$ the valuation of $t$ in $K_2$ is at most one, since $c_1,d_1$ are primitive; if both are odd then $v_2(c_1^2+d_1^2)=1$. Congruence of rows modulo $4$ fixes $\xi_2(t)$, as the quotient of the new and old $t$ lies in $1+(1+i)^3\mathcal O_{K,2}$, and preserves the other factors. At $3$ the norm of a primitive row is a unit and congruence modulo $3$ suffices. This proves the stated principal levels $4$ and $3$ for the actual vectors. These choices avoid any assumption of a special tame Schwartz formula for a ramified dyadic extension.

At the split prime $\ell$ choose the component $w=\mathfrak l$. In diagonal coordinates write $\pi_\ell=\operatorname{Ind}(\vartheta,\vartheta^{-1})$ with $\vartheta=\theta_w$. Its central character is trivial. Then $\vartheta\xi_{m,w}=\rho_w^n$ is unramified and $\vartheta^{-1}\xi_{m,w}$ has conductor one because $\vartheta^2$ is the ramified quadratic character, up to the fixed uniformizer normalization. Take the **full** Kirillov function
$$
                     W(y)=\vartheta(y)|y|_\ell^{1/2}
                                      1_{\mathbf Z_\ell}(y).
$$
It is independent of $m$. On the diagonal unit torus it has the inverse $\xi_m$ character. It is precisely the one-unramified-constituent vector of [Hsieh, (3.9), pp.725–726](https://ftp.gwdg.de/pub/misc/EMIS/journals/DMJDMV/vol-19/24.pdf), with
$\Psi(s,W,\xi_{m,w})=L(s,\pi_\ell\otimes\xi_{m,w})$ for unit mass on $\mathbf Z_\ell^\times$. One can realize it by twisting $\pi_\ell$ by the extension of $\vartheta^{-1}$ on units that is trivial on $\ell$. The twist has one unramified character and a conductor-one newvector; untwisting its newform Whittaker function gives the displayed $W$. This exhibits invariance under the principal subgroup $K(\ell)$. The split change of basis taking $\iota(\mathcal O_{K,\ell})$ to the diagonal order is integral invertible and preserves this principal subgroup. Take the orientation and matrix $\varsigma_\ell$ of Hsieh's (2.1), §3.4, with different of $\mathbf Q$ equal to one. In particular the construction keeps the full split Euler factor.

These local lines define a fixed weight-one algebraic cusp section up to a common scalar. For details, the dihedral newform has algebraic Fourier coefficients, finite sums of roots of unity. At $\ell$ the just described twist and untwist may be performed using a global Dirichlet character of conductor $\ell$ extending the required unit character; alternatively the local newvector and its twists lie in the same algebraic smooth Hecke realization. At the compact tori the projection onto the fixed-character line is, on a smooth vector, a finite average with algebraic character coefficients after Haar probability normalization. Some fixed translate of a nonzero local newvector has nonzero projection since its translates span the irreducible representation and the target line is nonzero. The other finite spherical factors are unchanged by these local operations. Fixed adelic translates and finite averages of the algebraic newform are algebraic sections on a common finite-level modular curve by the finite-level Hecke correspondences and the $q$-expansion principle. This supplies one algebraic choice of the global vector, proportional by a single scalar independent of $m$ to the pure Whittaker normalization. Its finite principal level divides $4b\ell$ by the local calculations. We call the resulting section $F_\theta$.

Let $\varphi_m$ be the vector with this finite part and the $m$-fold normalized holomorphic weight raise of the lowest archimedean vector. On all finite unit tori the character of the vector is $\xi_{m,f}^{-1}$; the archimedean product is invariant as checked above. Hence the global toric integrand $t\mapsto\varphi_m(\iota(t))\xi_m(t)$ is invariant on the right under $\widehat{\mathcal O}_K^\times K_\infty^\times$. It is invariant on the left under $K^\times$. Since $h(K)=1$, the double quotient is one point. Consequently the **complete** toric period is the volume of the fixed torus quotient times $\varphi_m(1)$. This is a single evaluation of the weighted finite section, not an identification of an arbitrary individual summand of a ray-class trace with its period.

## 3. Bilinear Waldspurger and the surviving split phase

We use [Hsieh, Proposition 2.1, pp.719–721](https://ftp.gwdg.de/pub/misc/EMIS/journals/DMJDMV/vol-19/24.pdf), the general bilinear form of Waldspurger's identity for $\mathrm{GL}_2$ and a torus. Its left hand side is $P_{\xi}(\varphi_1)P_{\xi}(\varphi_2)$ and its local bilinear forms involve the rational torus normalizer $J$ with $J^2=1$ and $tJ=Jt^c$. Taking the same vector twice yields $P_\xi(\varphi_m)^2$, without complex conjugation. This uses Proposition 2.1 itself, not the squarefree-ramification assumptions of a later global interpolation result in that paper.

At a nonsplit exceptional place the local bilinear factor is a fixed nonzero scalar. Indeed the bilinear pairing $b_v$ transforms under simultaneous translation by $g$ through $\omega_\pi(\det g)$, hence is invariant on the torus since $\eta(Nt)=1$. It is nondegenerate. The eigenline of character $\xi_v^{-1}$ is one-dimensional as above, and its inverse-character eigenline is $\pi(J)$ of that line because $\xi(t^c)=\xi(t)^{-1}$. Compact-torus averaging, modulo the fixed center, shows that the two lines pair perfectly under $b_v$. Their local toric integral is this nonzero pairing times the nonzero quotient volume and the fixed zeta normalizations. The local $L$-factor and character are fixed on $4\mid m$. At the good finite places the normalized unramified factors are one.

At $\ell$, [Hsieh, Lemma 3.4 and Proposition 3.5, pp.728–730](https://ftp.gwdg.de/pub/misc/EMIS/journals/DMJDMV/vol-19/24.pdf) with the full $W$ give the normalized local factor
$$
 \epsilon(1/2,\pi_\ell\otimes\xi_{m,w},\psi_{\rm add})\,
                 \xi_{m,w}(-1)^{-2}.
$$
Here the additive character has conductor zero, $\omega_{\pi,\ell}=1$ and the different generator of $\mathbf Q_\ell$ is one. The last factor is fixed (indeed one). There is one unramified constituent and one ramified constituent of conductor one. If $m_0\equiv0\bmod4$, passing from $m_0$ to $m$ multiplies both by the unramified character $\rho_w^{2(m-m_0)}$. The unramified epsilon factor stays one; Tate's unramified twist rule on the conductor-one constituent multiplies the epsilon factor by the value of that twist at $\ell$. For example this follows by writing the unramified twist as $|\cdot|^t$ and using the conductor power $\ell^{-(s-1/2)}$ in $\epsilon(s,\chi,\psi_{\rm add})$. Since $\rho_w(\ell)=u/\sqrt\ell$, the ratio of split local factors is exactly
$$
                         (u/\bar u)^{m-m_0}.                     \tag{3}
$$
The phase is not replaced by its complex absolute value.

The archimedean factor for the holomorphic normalized raise at weight one is $8(m!)^2/(4\pi)^{2m+2}$ by Hsieh's Proposition 3.3, with his (3.6)–(3.8), valid for the limit of discrete series. For our $\vartheta=i$ the fixed CM point is $\tau=i$. Hsieh's $\varsigma_\infty$ in §3.4 is then $\iota(i)$, so evaluation there multiplies $\varphi_m(1)$ by $e^{-i(2m+1)\pi/2}=-i$ on $4\mid m$; its square is a single constant in (5). In classical holomorphic notation the normalized raise is $\delta_k=(2\pi i)^{-1}(\partial_\tau+k/(\tau-\bar\tau))$. At the identity the two Lie directions in Hsieh's $V_+$ give $2kF+4iF'$ on a holomorphic weight-$k$ vector, so $\widetilde V_+=-V_+/(8\pi)$ gives the indicated normalization.

Put $Z_{\rm per}=(\tau-i)/(\tau+i)$ and for a weight-one form $F$ in the period-one frame define
$$
        A_m(F)=[Z_{\rm per}^m]\,
             F(\tau(Z_{\rm per}))/(1-Z_{\rm per})
          =\frac{(-4\pi)^m}{m!}\,\delta_1^m F(i).                 \tag{4}
$$
To verify the last identity, expand $\tau=i+2iZ_{\rm per}/(1-Z_{\rm per})$. The coefficient is $\sum_{j=0}^m\binom mj(2i)^jF^{(j)}(i)/j!$, which is also the stated iterated Maass–Shimura derivative by induction, differentiating with $\bar\tau$ held fixed. Hence the entire $m!$ and $4\pi$ dependence cancels when the bilinear period formula is expressed using $A_m(F_\theta)^2$. From (3), for all $4\mid m$ with nonzero values used as denominators at $m_0$,
$$
 \frac{A_m(F_\theta)^2}{A_{m_0}(F_\theta)^2}
  =(u/\bar u)^{m-m_0}
          \frac{L_d(m)L_b(m)}{L_d(m_0)L_b(m_0)}.                 \tag{5}
$$
The common nonzero normalization from the choice of the finite vector, compact toric pairings and volume cancels in the ratio.

## 4. Reference row, algebraicity and the original signed block

Pull the fixed section back to the same marked square curve as $F_b$, augmenting the fixed level to include both sections. Use the same invariant differential, fine marking and CM type for the two evaluations. The [original algebraic central-coefficient calculation, (3)–(5)](../../../rank2-sha-infinitely-many-p/results/R1082-the-first-two-resonances-of-the-actual-isogeny-row-are-two-central-cm-jets-of-linear-weight.md) gives for every weight-one section $\kappa_{F,m}=Z_{\rm per}'(0)^m A_m(F)/k(0)$, for the common chart and frame scalars. In particular the ratio of the two $\kappa$'s is the ratio of the corresponding $A_m$'s when its denominator is nonzero. For the original reference the same calculation and [the independent $219/3$ central comparison](../../Astra-ShaPair-4ec5e805-20261203/results/R4-e219-e3-matched-central-squareclasses-and-original-row.md) give
$$
       A_m(F_b)=C_b f_b(f_b/\bar f_b)^m L_b(m),\qquad
               f_b=(1+i)^3 b,\quad C_b\ne0
$$
with fixed smoothing and period-one section convention. The fourth-root factor raised to $m$ is one on the chosen residue class. All $\kappa$'s for these fixed data belong to one number field by the algebraic marked-frame recursions. Restricting the reference's fixed full level or transporting the CM labels amounts to choosing those same data on the common fine cover.

Choose a single sufficiently large inert $p_0$ and set $m_0=p_0+1$. [Greenberg's bounded-conductor theorem on the actual powers](../../Astra-ShaPair-4ec5e805-20261203/results/R1-greenberg-nonvanishing-of-the-four-fixed-central-values.md) gives nonzero $L_d(m_0)$ and [the matched reference theorem](../../Astra-ShaPair-4ec5e805-20261203/results/R5-all-short-central-weights-determine-one-square.md) gives nonzero $L_b(m_0)$ and rational $R_{m_0}\ne0$. Thus the two calibration evaluations are nonzero by the bilinear formula and its verified local factors. Set $T_m=\kappa_{\theta,m}/\kappa_{b,m}$ and fix either rational sign of $R_{m_0}$, defining
$$
                c=R_{m_0}/(\bar u^{m_0}T_{m_0}).
$$
Divide (5) by the squared reference ratio. Since $\ell=u\bar u$ this gives (2), including zero numerators. At a radial index put $R_m^\theta=c\bar u^m T_m$. Then $R_m^\theta\in\mathbf Q$ since its square equals the square of an existing rational root. Only the single common calibration sign remains.

There is a signed consequence at every sufficiently large inert $p$. Let $M=p+1$ and use $1\le j\le p-1$. Then
$$
 \boxed{\quad R_{jM}^\theta/p\equiv
      j\ell^{\,j-1} R_M^\theta/p\pmod p.\quad}                  \tag{6}
$$
Indeed $F_\theta(0)=0$ since $L_d(0)=L(E_d,1)=0$ and the bilinear formula at $m=0$ has finite nonzero local factors. The fixed algebraic tame section is integral on its good fine chart outside finitely many primes; $c$ and $\bar u$ are units there. Use the actual prime-to-$p$ Gaussian isogeny operator $\mathcal T$ of the original radial theorem with the congruence on its multiplier enlarged to the fixed common marking. This is achieved by the same Chinese remainder choice, prime to the fixed tame level. On $qX^n$ it has eigenvalue $\eta_n$. As in R5 take the integral product $Q(\mathcal T)$ killing exactly the nonmultiples of $M$ through $(p-1)M$, with $Q(\eta_{jM})$ sharing a nonzero residue $Q_0$. The filtered fixed integral series starts in degree $M$, with coefficient $Q(\eta_M)\kappa_{\theta,M}$, so $\kappa_{\theta,M}$ is integral. For $e^M=p$ the reduction of $p^{-1}(Q(\mathcal T)F_\theta)(ey)$ is just $Q_0\bar\kappa_{\theta,M}y^M$: every higher raw degree has strictly positive valuation after this scaling. In the reference chart R5 gives $S=\overline{B(ey)}=1+c_b y^M$, $W=y/S$, $T=W^M$, $S=(1-c_bT)^{-1}\bmod T^{p+1}$, where $c_b\in\mathbf F_p^\times$. Multiplying the displayed reduction by $S$ and changing to $W$ gives $Q_0\bar\kappa_{\theta,M}(S^2-S)/c_b$. Coefficient comparison proves
$$
         p^{j-1}\kappa_{\theta,jM}
            \equiv j c_b^{j-1}\kappa_{\theta,M}\pmod p .
$$
The scaling initially gives the coefficient congruence modulo the maximal ideal of the ramified extension. Both normalized coefficients lie in its unramified base field, where this ideal contracts to $p\mathcal O$, as in R5. The original reference has $p^j\kappa_{b,jM}\equiv a_0c_b^j$ with $a_0\ne0$. Dividing the two formulas and using $\bar u^{p+1}\equiv\ell\bmod p$ gives (6). Original finiteness at a prime with $v_p(R_M)=1$ follows from the registered comparison. The signed relation supplies no proof that this valuation occurs for infinitely many primes, and only addresses the specified radial block.

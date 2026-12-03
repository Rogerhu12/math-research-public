# R67 supplement. A divided elliptic norm at the original mark

Use the genuine maps $f_s=f_{s,1}+i f_{s,2}$ and elliptic curves $A_s/\mathbf Q$ of R67, $s=1,\ell$. We work at one of the two original $b$-charts and outside a fixed finite set of inert primes. All relative data and marked coefficients are transported together to the chosen target. The construction places the original next numerator digit in the tangent space of the actual constant elliptic curve. The input curve to the finite flat norm retains its marked Gauss–Manin coordinate.

## The fixed normal function and its Frobenius displacement

After multiplying by a fixed integer $d_0>0$, the map
$$
 P(x)=d_0\big(f_{s,1}(x)+[i]f_{s,2}(x)-f_{s,1}(O)-[i]f_{s,2}(O)\big)
$$
is a true morphism to $A_s$, based at $0_{A_s}$ on the chosen component. Choose the endomorphism $[i]:(x,y)\mapsto(-x,iy)$, so its pullback on the original $\omega_s=dx/(2y)$ is $i\omega_s$. Thus $\log_{\omega_s}P=d_0J_s$ as actual local germs. In particular this keeps the coefficient embedding selected by R67. The integral multiple $d_0$ is a unit at the primes under consideration.

Here $J_s=O(t^4)$ in the original chart. For completeness, use $\beta=1+i\in I^\times$. At $2$ the original finite vector is an eigenvector of the entire local torus with character $\xi_{s,0,2}^{-1}$. At every other finite place $\beta$ is a unit and the finite unit type acts by $\xi_{s,0,v}^{-1}$. The total eigenvalue is 1 since $\xi_{s,0,\infty}$ is trivial and $\beta$ is principal. By left invariance under its rational matrix the resulting archimedean identity is the genuine weight-two differential pullback, with no additional scalar for a differential. The center $i$ is fixed and the Cayley tangent rotates by $\beta/\bar\beta=i$ or its inverse. Integration based at that center therefore gives $J_s(iX)=J_s(X)$. This argument uses the adelic action, irrespective of whether the degree-two map alone fixes a chosen fine-level marking. The same result for the $4\mid m$ coefficients, if desired, follows by applying the fixed fourth-root projector to that actual function on a common finite level. In particular $P$ has contact of order at least four with zero in its formal group parameter.

Let $W=W(k)$ at a sufficiently large inert prime, with $k$ perfect and containing the marked residue coefficients. Write $\phi$ for the $t\mapsto t^p$ Witt lift on the smooth base, pulling to the fine cover wherever it is étale. All that is needed globally is the fixed affine open where the marked cover is étale over this base; in its $p$-adic completion the lift extends by formal étaleness. One may invert the finitely many defining branch functions there: their images under the Witt lift are units in this completion. As $A_s$ is defined over $\mathbf Q$, application of $\phi^2$ to the coordinates gives another genuine point $P^{\phi^2}$. In characteristic $p$ its reduction is the absolute $p^2$-power on the coordinates of $\bar P$. The elliptic curve is defined over $\mathbf F_p$, with $a_p=0$ at these inert primes. Its Frobenius-square endomorphism equals $[-p]$, by the elliptic Frobenius polynomial. Consequently
$$
                 Q_p=[p]P+P^{\phi^2}\equiv 0_{A_s}\pmod p .             \tag{1}
$$
This is the Frobenius displacement of the actual section defining the fixed 1-motive $[\mathbf Z\xrightarrow{1\mapsto P} A_s]$. This 1-motive remains defined at a collision $P=0$. We do not identify a choice of its raw crystalline matrix entry without a frame. Instead (1) is an explicit point: its formal parameter belongs to $pR$ on the indicated completed affine ring $R$. The integral formal-group invariant differential, integrated coefficientwise, has denominators at degree $j$ dividing $j$. Thus
$$
                   L_p=p^{-1}\log_{\omega_s}Q_p\in R.                   \tag{2}
$$
On the original mark the formula is $L_p=d_0(J_s(t)+J_s^{\sigma^2}(t^{p^2})/p)$, with the simultaneous twist on the coefficients. Indeed $\phi$ in the transported étale branch applies Witt Frobenius to the coefficients and sends $t$ to $t^p$; the marked branch above $t=0$ is its unique lift with the indicated level data. The low germ of $L_p$ through degree $p^2-1$ is precisely $d_0J_s(t)$. In particular it gives actual integral two-digit data rather than an arbitrarily chosen primitive of a reduced differential. With $\omega=P^*\omega_s$ one has $dL_p=\omega+\phi^{2*}\omega/p$, so $d\bar L_p=\bar\omega$ on this affine open. A nonzero value of this differential elsewhere does not imply the marked conclusion below.

## The marked mixed tangent of a true elliptic norm

Take the integral normalized relative elliptic Frobenius matrix $\mathcal M=\Phi_{\mathcal D}(t)\Phi_{\mathcal D}(0)^{-1}$ of R64, now in the same original $b$-chart. On the completed marked local ring the ratio
$$
                      y=\mathcal M_{12}/\mathcal M_{11}
$$
is an integral uniformizer, with $y(0)=0,\ y'(0)=1$. Its characteristic-zero expansion satisfies $y=X+O(t^p)$ by R64's horizontal Frobenius identity. The coefficient extraction needed here is therefore exact:
$$
                     [y^{p+1}]J_s(t(y))=j_{s,p+1}.                      \tag{3}
$$
Indeed the inverse changes by $O(y^p)$, and substitution in a series of order at least four only changes terms of degree $p+3$ and higher. In particular this operation does not use a choice of the high nonintegral coefficients of $X$ as a global lift. Both (2) and (3) can be used integrally to their stated order. Write $\mathcal P(z)=P(t(z))$ for the resulting true elliptic formal point in this $y$-chart.

Use two formal parameters $\epsilon,Y$ and the degree-$p$ finite flat map $z^p=Y$ between the marked disks (the standard relative Frobenius lift in this integral coordinate). Its elliptic norm, with a translation in the fixed tangent direction, is
$$
              N_\epsilon(Y)=\sum_{\zeta^p=1}^{A_s}\mathcal P(\zeta z+\epsilon),
                         \qquad z^p=Y.                                 \tag{4}
$$
It is a genuine integral formal point of $A_s(W[[Y,\epsilon]])$. In fact over $W[\mu_p][[z,\epsilon]]$ all summands lie in the formal group and can be added with its integral group law. Replacing $z$ by $\zeta z$ permutes the factors, so only powers of $z^p$ remain. Their coefficients lie in $W$ by the Galois symmetry of the sum and integral descent. This argument also keeps the multiplicity of the nonétale special fiber. One can work over the fixed $W$ for these two parameter disks; interpreting the map as a relative Frobenius lift uses the simultaneous twist on the target coefficient field.

In the ring $W[\epsilon,Y]/(\epsilon^2,Y^2)$ form the four-corner elliptic difference
$$
              N_\epsilon(Y)-N_\epsilon(0)-N_0(Y)+N_0(0).                \tag{5}
$$
Since it vanishes on each axis it canonically belongs to
$\operatorname{Lie}(A_s/W)\otimes_W(\epsilon Y)W$. Pair with $\omega_s$ and denote its scalar coefficient by $n_{s,p}\in W$. This is the fixed Lie line of the actual target and a mixed first-order reading in two variables. In characteristic zero apply the actual formal logarithm to (4): if $d_0J_s(t(z))=\sum a_m z^m$, its coefficient of $\epsilon Y$ is
$$
                n_{s,p}=p(p+1)a_{p+1}
                         =d_0p(p+1)j_{s,p+1}.                           \tag{6}
$$
Indeed the coefficient linear in $\epsilon$ is $\sum_{m\ge1}m a_m z^{m-1}\sum_{\zeta^p=1}\zeta^{m-1}$, and the $Y$-coefficient is its $z^p$-coefficient. On the square-zero mixed ideal the invariant logarithm is just the tangent pairing. Thus (6) is an equality for the integral point (5), including both indicated factors. It is also the tangent of the usual root-of-unity Frobenius operation on curves in an elliptic formal group. The varying curve and its $\epsilon$-derivative are input to that operation, even though its output Lie line is fixed.

For large inert $p$, R67 gives $j_{1,p+1}\ne0$; it is integral by (2),(3). In the original normalization, R67 and R23 identify $(c_e\bar u^{p+1}j_{\ell,p+1}/j_{1,p+1})^2=R_{p+1}^2$, with both displayed prefactors fixed local units. The original rank-two divisibility $v_p(R_{p+1})\ge1$ yields $j_{\ell,p+1}\in pW$. Under an infinite usual primary group R33 gives the stronger $v_p(R_{p+1})\ge2$, hence $j_{\ell,p+1}\in p^2W$. In particular the first additional digit is the honest divided tangent
$$
        \frac{n_{\ell,p}}{d_0p^2(p+1)}\bmod p
                  =\frac{j_{\ell,p+1}}p\bmod p .                        \tag{7}
$$
A nonzero (7) proves usual finiteness and forces $j_{1,p+1}$ to be a unit. This implication uses the original $R_{p+1}$ and does not assume a reference unit in advance.

## The lifted coordinate is visible in the second digit

The special-fiber elliptic formal group and the full reduction of the coordinate do not determine the selected divided tangent. This can be checked on the same actual nonzero $J_\ell$, while keeping $P$ fixed. Let $a\ge4$ be the first index with $j_{\ell,a}\ne0$; it exists by R67. For sufficiently large $p$ its value is a unit. As $a$ is fixed, (3)'s coordinate comparison also gives $[y^a]J_\ell=j_{\ell,a}$, with all lower coefficients zero. For any $c\in W$, replace the integral uniformizer by
$$
                          \widetilde y=y+pc\,y^{p+2-a}.
$$
For $p$ large this has the same unit tangent and exactly the same special-fiber series. Inverting and substituting in $J_\ell$ gives
$$
 [\widetilde y^{p+1}]J_\ell
            =[y^{p+1}]J_\ell-pc\,a\,j_{\ell,a}\pmod {p^2}.             \tag{8}
$$
Only the term of degree $a$ contributes to the change at that index. Thus the first forced vanishing survives, while the next digit changes by $-\bar c\,\bar a\,\bar j_{\ell,a}$, which ranges over $k$. If $j_{\ell,4}\ne0$ one may take the simple perturbation $y+pc\,y^{p-2}$. These perturbed uniformizers are not the prescribed normalized relative Frobenius coordinate; the latter was fixed in (3). Formula (8) identifies why retaining that mixed-characteristic jet is essential.

For the same reason, the fact that the constant supersingular elliptic curve has a rank-two Dieudonné module over the perfect residue field does not alone compute (7). Over the square-zero $\epsilon$-ideal, subtraction of $\mathcal P(z)$ from $\mathcal P(z+\epsilon)$ is the additive Lie tangent paired with the actual invariant derivative $d(\log_{\omega_s}\mathcal P)/dz$. The $\epsilon$-coefficient of the norm is the trace of that particular derivative, as the exact computation of (6) shows. Two lifts agreeing on the entire special fiber in (8) have the same such characteristic-$p$ elliptic data and different divided outputs.

The fixed normal function, both integral relative Frobenius columns, and the constant target $A_s$ enter this construction. The local finite flat transfer in (4) still has degree $p$, and the input coordinate comes from the divided relative Frobenius at that prime. Formula (7) does not identify its value with the unweighted Frobenius on a fixed bounded-rank number-field motive or prove its nonzero reduction at infinitely many primes.

## Literature scope

The explicit displacement in (1)–(2) is consistent with Alexandru Buium, *Differential calculus with integers* (2013), [arXiv:1308.5194, Theorem 2.5](https://arxiv.org/pdf/1308.5194), which computes the differential of an order-two arithmetic character for a noncanonical elliptic curve descending to $\mathbf Z_p$: $p\,d\psi=(\phi^{*2}-a_p\phi^*+p)\omega$. Our supersingular target has $a_p=0$. The argument above proves the particular displacement and its integral marked germ directly. The character identity supplies no assertion that the coefficient in (7) is nonzero as $p$ varies.

James Borger and Arnab Saha, *Isocrystals associated to arithmetic jet spaces of abelian schemes*, Advances in Mathematics 351 (2019), 388–428, [arXiv:1712.09346v3, Theorems 9.6–9.7](https://arxiv.org/pdf/1712.09346), construct an integral module of rank two for the noncanonical elliptic case. Their comparison with de Rham cohomology is explicitly not compatible with the usual crystalline Frobenius (p. 33). Its existence therefore does not identify our prescribed lifted-coordinate coefficient with a fixed crystalline matrix entry. Formula (8) gives a direct obstruction to discarding the lift in this particular construction.

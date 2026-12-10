# The two exact CM vanishing orders for the cubic own-prime regulator

Status: **Proved**.

Under the full-image assumptions and markings of [the ordinary-unit regulator theorem](R2119-the-ordinary-unit-regulator-and-the-exact-possible-deep-own-prime-valuation.md), the order bound in its integral $J$ test can be replaced by **$m=1,\ R_0=0$** at every own-prime defect three or six. After ordering the two character sums, $Y_-(T)$ has a simple zero, $Y_+(T)$ a double zero, and

$$
 R_1=\frac{[T^2]Y_+(T)}{[T]Y_-(T)}\ne0 .

$$
With a threshold $D$ depending only on $p$ and the finite local entry, every original deep point on this entry has

$$
       \nu+\theta=v_p(A_+/A_-)-v_p(R_1),\qquad
       T=V^{-1}\!\left((A_+/A_-)/R_1\right),                       \tag{1}

$$
where $V(T)=R(T)/R_1$ is a computed analytic isometry on the indicated disk. Thus one marked field and integral branch give at most **one** deep $J$ on an entry even at the field-independent threshold. The right side uses the difference of the two separate unit-logarithm valuations. A small or incompatible value excludes this whole deep branch. At defect four the method also proves that **each** of the two sums has a simple zero; both first derivatives are nonzero. It does not identify the first nonconstant coefficient of their quotient in that case.

## The pure derivatives of the actual marked neighbors

This computation is in characteristic zero at the auxiliary CM center of the normalized short equation. The CM order is $\mathcal O=\mathbf Z[\zeta_3]$ or $\mathbf Z[i]$, and $p$ is inert. These orders, their class groups and their unit groups in this calculation refer only to the center; the rotation field of the actual non-CM curve can be different. Choose a complex embedding of the algebraic center, its labeled torsion and character values. Up to homothety its period lattice is $\mathcal O$, since both orders have class number one. Its lines are lines in $\mathcal O/p$; the good CM Cartan is multiplication by that field. The local marking identifies its projective Cartan with the full marked rotations, as in the regulator theorem (a rotation of order greater than two specifies the Cartan). Thus each label weight in (2) there is $\kappa(\alpha\bmod p)/\kappa(u_0)$, where $\kappa$ is one of the two faithful multiplicative characters of the pair, trivial on $\mathbf F_p^\times$, $H=\mathbf F_p(\alpha\bmod p)$, and $H_0=\mathbf F_p u_0$. The common phase will be retained.

Use the complex disk deformation $h_w(z)=z+w\bar z,\ |w|<1$ and $\Lambda_H=\mathcal O+\mathbf Z u/p$ for any integral lift $u$ of a basis of $H$. This deforms the source and all target lattices by the same real-linear map, giving the marked quotients with differential $dz$ pulled back to $dz$. The period ratio of the deformed oriented basis $(1,\tau)$ is $(\tau+w\bar\tau)/(1+w)$, of nonzero derivative at zero. Hence $w$ is a local uniformizer on the geometrically marked full-level curve. Denote the area of $\mathcal O$ by $A$. The weight-sum of the holomorphic logs of $\Delta(h_w\Lambda_H)/\Delta(h_w\mathcal O)$, each divided by its value at zero before applying the log, is the complex germ corresponding to $Y_\kappa$. In fact the ratios are the identical algebraic discriminant functions. The orders of a zero are invariant under the local change between $w$ and the short-equation uniformizer $T$. In $T$ the coefficients are algebraic, so these orders persist under the original $p$-adic embedding. Higher coefficients in arbitrary coordinates are not identified this way.

For a planar lattice $\Lambda$ put $E(\Lambda,s)=\sum_{0\ne z\in\Lambda}(\operatorname{area}(\Lambda)/|z|^2)^s$, initially $\operatorname{Re}s>1$. Kronecker's first limit formula has constant term at $s=1$ equal, up to a universal additive constant, to

$$
             -(\pi/6)\log\big(\operatorname{area}(\Lambda)^6
                                          |\Delta(\Lambda)|\big).

$$
The residue is $\pi$, independent of the lattice. This normalization follows from $\Delta(\mathbf Z+\tau\mathbf Z)=(2\pi)^{12}\eta(\tau)^{24}$; see C. L. Siegel, *Advanced Analytic Number Theory*, Chapter I §1 Theorem 1 and §2, [Tata Institute edition, 1961](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr23.pdf). In a pure holomorphic derivative the area contributes zero since it varies by $1-w\bar w$, and the log absolute value contributes one half the corresponding holomorphic derivative.

The shape derivatives commute with continuation and evaluation of the finite part at $s=1$. For completeness Mellin-transform the covolume-one Gaussian theta function of each lattice. Split the integral at one and apply Poisson summation on the lower part. Both remaining integrals over $[1,\infty)$, after removal of the constant vectors, converge exponentially with all fixed-order shape derivatives on a neighborhood of $w=0$; the positive real parts of the norms and of their dual forms have a common lower bound there even after complexifying the two variables $w,\bar w$ separately. The subtracted pole terms of the covolume-one form are independent of shape. This gives the asserted continuation of each derivative, including the angular sums used below.

For $n\ge1$, the coefficient of $w^n\bar w^0$ in the deformed summand of $E$ is

$$
 (-1)^n(s)_n/n!\;(\bar z/z)^n
                    (\operatorname{area}(\Lambda)/|z|^2)^s .

$$
Indeed the two linear factors in the norm are $1+w\bar z/z$ and its conjugate. Since $p\Lambda_H=\{\alpha\in\mathcal O:\alpha\bmod p\in H\}$, the weighted sum over all the target lattices is, apart from the explicit factor $(-1)^n(s)_n(pA)^s/(n!\kappa(u_0))$,

$$
 S_{\kappa,n}(s)
 =\sum_{\substack{0\ne\alpha\in\mathcal O\\p\nmid\alpha}}
       \kappa(\alpha\bmod p)(\bar\alpha/\alpha)^n|\alpha|^{-2s}.      \tag{2}

$$
The terms $\alpha\in p\mathcal O$ cancel because the full nontrivial weight sum is zero; every other $\alpha$ belongs to its unique residue line. This also removes the source-lattice logarithm. Hence the $n$-th holomorphic Taylor coefficient of the weighted logarithm in $w$ is

$$
                \frac{-12(-1)^n pA}{\pi\,\kappa(u_0)}
                                      S_{\kappa,n}(1).               \tag{3}

$$
No value of an analytic continuation at an interior critical zero is assumed.

## The unit character and nonvanishing on the boundary

If $\kappa(\epsilon)(\bar\epsilon/\epsilon)^n\ne1$ for some $\epsilon\in\mathcal O^\times$, multiplying every $\alpha$ by that unit makes (2) zero. Otherwise (2) is $|\mathcal O^\times|L^{(p)}(s,\psi)$ for the unitary Hecke character

$$
         \psi((\alpha))=\kappa(\alpha\bmod p)(\bar\alpha/\alpha)^n

$$
on ideals prime to $p$. This is well-defined by precisely the unit condition and class number one. It has angular infinity type with $n>0$; its square also has nontrivial angular type. The omission of the prime over $p$ is fixed in all Euler products. The value $L^{(p)}(1,\psi)$ is nonzero. Here it follows directly: the calculation of (2) by shape derivatives makes $L^{(p)}(s,\psi)$ and $L^{(p)}(s,\psi^2)$ holomorphic at one, using $(\kappa^2,2n)$ for the latter, with $\kappa^2$ still nontrivial. For real $\sigma>1$,

$$
     \zeta_\mathcal O^{(p)}(\sigma)^3
        |L^{(p)}(\sigma,\psi)|^4 |L^{(p)}(\sigma,\psi^2)|\ge1 .

$$
The logarithm is a sum over prime powers with nonnegative numerator $3+4\cos x+\cos 2x=2(1+\cos x)^2$. The imprimitive Dedekind zeta has a simple pole, also given by the unweighted Epstein formula and class number one. A zero of $L^{(p)}(s,\psi)$ at one would make the product tend to zero. Thus every Taylor order permitted by the unit condition has nonzero coefficient in the indicated complex disk parameter.

For the Eisenstein center $\mathcal O^\times=\mu_6$, the two faithful weights restrict to the two inverse nontrivial characters on $\mu_6/\{\pm1\}$. This uses the faithful character of the order-$p+1$ rotation group on its order-three subgroup, independent of which complex embedding of the weights was chosen. The unit condition therefore gives respectively $n=1,2\bmod3$. The two first nonzero positive orders are exactly one and two. Both constants vanished already by the CM symmetry. For the Gaussian center both weights restrict nontrivially to the order-two group $\mu_4/\{\pm1\}$, so the allowed $n$ are all odd. This proves the two simple zeros there. In the cubic case the regulator quotient has first nonconstant degree one with zero constant, giving (1) on the field-independent disk of the regulator construction. It yields a unique specified parameter at that threshold. It does not force the valuation of the varying ordinary regulator ratio to be uniformly bounded with $p$.

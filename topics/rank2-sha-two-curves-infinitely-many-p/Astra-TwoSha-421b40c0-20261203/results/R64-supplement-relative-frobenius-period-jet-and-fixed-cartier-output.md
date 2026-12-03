# R64 supplement. The relative Frobenius period jet and a fixed space for the central Cartier output

Keep R64's $d(t)=1-ct^2,\ F=F_\theta,\ B,T=tU,\ h=H_p/H_p'(0),\ b_<=[B]_{\le p-3}\bmod p$, at either original marked square center $O$ and any sufficiently large inert $p$. We identify the **same** $b_<$ in the relative Frobenius of the fixed elliptic family. We then remove every moving Hasse pole from a global double-Cartier realization of the original evaluation. The first step uses the characteristic-zero Frobenius matrix before its low coefficients are reduced.

### The two period columns in relative Frobenius

Put $E_t:y^2=x^3-b^2x+t$, take $H=H^1_{\mathrm{dR}}(E_t)$, and let $\nabla$ be its Gauss–Manin connection. In a neighborhood of $O$ take $e_1=\omega=dx/(2y)$ and $e_2=\nabla_{\partial_t}\omega$. These give a basis: the two original periods of $e_1$ and their derivatives have nonzero determinant $1/d(t)$, already at $O$. They are algebraic sections and after excluding a fixed finite set of primes are an integral basis on the formal neighborhood of $O$. The pole of the second-kind differential used to represent $e_2$ does not mean $e_2$ is outside the proper-curve de Rham module. One may equally use the usual algebraic basis $\omega,x\omega$ and the change of basis over the base localized at the discriminant. The fixed determinant $e_1\wedge e_2$ at $O$ is a unit multiple of a polarization generator for all sufficiently large $p$.

The periods are evaluations of dual horizontal vectors. For a positive-slope integral Frobenius convention use $\mathcal D=H^\vee\otimes\det H$, with its induced connection and Frobenius; the wedge pairing identifies it with $H$. Trivialize the determinant factor by its horizontal generator which equals $e_1\wedge e_2$ at $O$. In fact that generator is $d(t)e_1\wedge e_2$. The scalar Picard–Fuchs equation of R63 gives $\nabla_{\partial_t}e_2=(5c/(36d))e_1+(2ct/d)e_2$, hence $\nabla(d(t)e_1\wedge e_2)=0$. In the evaluation coordinates $(\lambda(e_1),\lambda(e_2))$ using this horizontal determinant frame, a fundamental matrix normalized at $O$ is precisely
$$
       P(t)=\begin{pmatrix}B&T\\B'&T'\end{pmatrix},\qquad
       P(0)=1,\qquad \det P(t)=1/d(t).
$$

Take $W=W(k)$ for a finite perfect residue field of the chart and lift Frobenius on the formal base by Witt Frobenius on $W$ and $t\mapsto t^p$. Denote by $\Phi_{\mathcal D}(t):\sigma^*\mathcal D\to\mathcal D$ the matrix of the genuine relative degree-one crystalline/rigid Frobenius, with the dual and determinant just specified, in these same coordinates. We use the standard relative Frobenius and its horizontality for a smooth proper Weierstrass family over the discriminant complement. For the explicit relative rigid realization in precisely such one-parameter curves see A. G. B. Lauder, *Ranks of elliptic curves over function fields*, §§7.2, 8.1 and 8.3, in particular Proposition 8.5 for the connection; here $a(t)=-b^2,\ b(t)=t$, and $O$ is a good fiber. The fine marking is prime to $p$ and only pulls this family back; the Frobenius calculation is on its original $t$-chart. [Primary paper](https://people.maths.ox.ac.uk/lauder/papers/Lauder-EC-LMS-Apr8.pdf)

Set $A=\Phi_{\mathcal D}(0)$. The following identity in characteristic zero is independent of any convention for ordering the two CM Frobenius units:
$$
 \Phi_{\mathcal D}(t)=P(t) A P^\sigma(t^p)^{-1},\qquad
                \Phi_{\mathcal D}(t)A^{-1}\equiv P(t)\pmod {t^p}.       \tag{1}
$$
Indeed the columns of $P^\sigma(t^p)$ are horizontal for the pulled-back connection. Applying the actual horizontal Frobenius gives horizontal columns with initial matrix $A$. Uniqueness for the regular differential system over $\operatorname{Frac}(W)[[t]]$ proves the first formula. The second follows because $P^\sigma(t^p)$ is $1+O(t^p)$. Specifically, truncate the **upper left entry** on the left through degree $p-3$, then reduce: this gives the exact $b_<$ of R64. The upper right entry similarly yields the required low jet of $T$. The $p$-integrality required for those scalar jets follows from the R63 recursion. Equation (1) does not assert integrality of the whole normalized relative Frobenius as a morphism of crystals.

For its orientation at $O$, the automorphism covering $t\mapsto-t$ has $(x,y)\mapsto(-x,iy)$. Naturality of $\nabla$ gives eigenvalues $i,-i$ on $e_1,e_2$ respectively at $O$. The inert Frobenius is semilinear, so it interchanges these eigenlines. On $H$ its first column is divisible by $p$: on reduction the crystalline map is the de Rham Frobenius pullback and kills the Hodge differential, since $d(x^p)=0$. It has determinant $p$ times a unit by the perfect cup pairing and degree $p$ of Frobenius on the elliptic curve, and preserves the integral crystalline lattice. Its matrix therefore has the form $A_H=\left(\begin{smallmatrix}0&u\\pv&0\end{smallmatrix}\right)$ with $u,v$ units. In the stated dual-determinant basis, $A=\det(A_H)A_H^{-{\rm t}}=\left(\begin{smallmatrix}0&-pv\\-u&0\end{smallmatrix}\right)$. The first source column gives the $T$-initial direction $(0,1)$ after a unit, while the second gives the $B$-initial direction $(1,0)$ after division by $p$ and a unit. The horizontal determinant frame was chosen to agree with the evaluation-basis determinant at $O$. Thus the basepoint inverse in (1) costs at most one factor of $1/p$, and the actual low scalar jets just extracted have the original unit normalizations. This argument uses divisibility at the special fiber only.

### A double Cartier image with bounded poles at fixed points

Let $\bar X$ be the smooth compactification of the fixed fine curve in good reduction. Denote absolute Cartier by $\mathcal C$. Form
$$
 \Omega_{p,F}=t^{p^2-2p}\bar F\,b_<\,h^{p-2}\frac{dt}{d(t)},\qquad
                  \xi_{p,F}=\mathcal C^2\Omega_{p,F}.                     \tag{2}
$$
Both factors $b_<,h$ in (2) are now polynomials, so there are no Hasse poles. At $O$ the expression is $t^{p^2-p}(h/t)^p\omega_{p,F}$ with R64's actual $\omega_{p,F}$ regular. Since $h/t=1+O(t^2)$, one obtains
$$
       \left(\frac{\xi_{p,F}}{dt}(O)\right)^{p^2}
       =[t^{p^2-1}]\Omega_{p,F}/dt
       =[t^{p-1}]\omega_{p,F}/dt=\bar\kappa_{F,p+1}.                    \tag{3}
$$

Here is a uniform divisor bound which also accounts for the poles of the algebraic frame. Over a fixed number field containing the markings take $D_\infty=(t)_\infty$ on the compact fine cover. Choose a fixed effective divisor $D_0$ bounding the poles of $\bar F\,dt/d(t)$ after good reduction, for either row or for any member of a fixed finite space of original-frame sections. Enlarge the finite set of excluded primes so these divisors and the fixed support spread out. The polynomial factor preceding $\bar F\,dt/d(t)$ in (2) has degree
$$
      (p^2-2p)+(p-3)+(p-2)\deg h < 2p^2.
$$
Thus $\operatorname{poles}(\Omega_{p,F})\le 2p^2D_\infty+D_0$. At any point where the input pole order is at most $m\ge1$, the Laurent formula for double Cartier gives output pole order at most $1+\lfloor (m-1)/p^2\rfloor$. A regular input gives regular output. For all sufficiently large $p$, one may therefore use the fixed effective divisor
$$
          D=2D_\infty+\operatorname{Supp}(D_\infty+D_0).
$$
In particular $\xi_{p,F}\in H^0(\bar X_k,\Omega^1(D_k))$, the reduction of a bounded-dimensional fixed space (after shrinking the base, cohomology and base change holds for this fixed coherent sheaf).

In relative notation the double trace of $F_{\bar X/k}^2$ takes values on $\bar X^{(p^2)}$ with divisor $D^{(p^2)}$, and is evaluated at $O^{(p^2)}$ using the transported parameter $t^{(p^2)}$. Writing absolute Cartier over perfect $k$ identifies this with (2) by inverse Frobenius on coefficients; the $p^2$-power in (3) restores the scalar in the specified original residue field. Thus a nonrational marking or coefficient is never silently fixed by Frobenius. At one application of Cartier the same local operation is the dualizing-sheaf Frobenius trace evaluated on the fiber $k[t]/(t^p)$: in the local basis $1,t,\ldots,t^{p-1}$ it extracts the coefficient of $t^{p-1}dt$.

Equations (1)–(3) give a fixed geometric source for both original low period columns and a fixed finite-dimensional target for the final Cartier differential. The actual multiplication in (2), including $h^{p-2}$, the indicated jet of the normalized relative Frobenius, and selection of the original center, is part of the operation. Identifying its scalar with a fixed matrix coefficient of a single absolute rational motive across primes, or proving that it is nonzero for infinitely many $p$, requires a further comparison. The pointwise implication for the original usual primary groups is exactly R64's (2).

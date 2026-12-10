# Every prescribed rotation at one pole, with many common central characters

**Proved.** Let $p$ be a sufficiently large actual exceptional prime of a non-CM rational $E$ and suppose $J=j(E)$ has a pole. Fix **any** character $\phi_0$ of the actual Cartan $C=\mathbf F_{p^2}^\times$; denote its scalar restriction by $\alpha_0$. Thus even the ratio of a weight to its Frobenius conjugate can be prescribed, with no primitivity or smoothness assumption. Put
$$
             \phi_\beta=\phi_0(\beta\circ N),\qquad
             \alpha_\beta=\alpha_0\beta^2,\qquad
             N=N_{\mathbf F_{p^2}/\mathbf F_p}.
$$
As $\beta$ varies over all characters modulo $p$, at least
$$
                         \left\lceil\sqrt{(p-1)/2}\right\rceil-4   \tag{1}
$$
values have $\operatorname{ord}(\alpha_\beta)>2$ and the following simultaneous property.

* For odd $\alpha_0$, the weight $\phi_\beta$ is detected on **every** non-CM weight-two newform of level $3p$ and every weight-two newform of level $9p$, with character $\alpha_\beta\chi_{-3}$.
* For even $\alpha_0$ it is detected on **every** non-CM weight-two newform of level $9p$ with character $\alpha_\beta$ supercuspidal at 3.

Here detection means a nonzero logarithm in the corresponding normalizer block, allowing its three-label to vary. There are at least half as many distinct central characters. The same assertion holds for either ordering of a Frobenius pair. The bound is for **each given column** of the rotation by center array. An estimate for the number of weights at each fixed center would not imply it.

## The exact zero set of the second transform

Use one fixed pole $q$ and the same compatible Tate labeling and residue embedding as in [the simultaneous angular support theorem, §§1–2](R2119-square-root-simultaneous-angular-support-on-a-whole-principal-family.md). For the even case use the maps of [the even resolvent theorem, §1](R2119-the-even-resolvent-and-positive-zeros-through-the-tame-order-four-obstruction.md). Their cusp calculation only needs the conductor and local type of the form. It does not require the hypotheses there on the Galois image at 3 or on the sign fields. The same applies to the odd level $3p$ label space before restricting its three-type: use the whole principal space at three. Fix the transverse generator and quotient at three. At $p$ write $z=1+y\sqrt b$, $b$ a nonsquare, for representatives of all scalar lines except the missing one. In the residue field, the Fourier coefficient of the normalized first term at $\phi_\beta$, divided by the unit $p-1$, is
$$
 \sum_{y\in\mathbf F_p}
   \phi_\beta(z)^{-1}\alpha_\beta(1-by^2)\,\zeta^{by}
       =\sum_{y\in\mathbf F_p}\phi_0(1-y\sqrt b)\,
                              \zeta^{by}\beta(1-by^2),             \tag{2}
$$
where $\zeta$ is a primitive $p$-th root. The identity follows from $z\bar z=1-by^2$ and scalar restriction. This one calculation is common to the whole family at the indicated center.

Group the right side by $v=1-by^2$ and write it as $\sum_v h(v)\beta(v)$. Put $\chi$ for the quadratic character of $\mathbf F_p^\times$. We have the exact description
$$
           h(1)=1,\qquad h(v)\ne0\ \Longleftrightarrow\
                       \chi(1-v)=-1\quad(v\ne1).                   \tag{3}
$$
Indeed the two terms for $y\ne0$ and $-y$ cannot cancel: their phase ratio has order $p$, and the remaining ratio including a minus sign has order dividing $p^2-1$. These orders remain distinct upon reduction because $q\ge2p-1$ is prime to $p(p^2-1)$.

## A translated diagonal minor

Let $m$ be the number of $\beta$ for which (2) is nonzero. All ranks here are over the algebraic closure of the residue field, not over $\mathbf C$. Fourier inversion on the multiplicative group of order $p-1$ writes $h$ as a linear combination of $m$ characters. Set
$$
       X=\{u\in\mathbf F_p\setminus\{0,-1\}:\chi(u)=-\chi(u+1)\}.
$$
Then $|X|=(p-1)/2$ by the bijection $u\mapsto u/(u+1)$ onto the nonsquares. Form two matrices indexed by $x,y\in X$:
$$
             B_{x,y}=h(x/y),\qquad
             D_{x,y}=h((x+1)/(y+1)).
$$
Each has rank at most $m$, since a character of a ratio separates the row and column. The diagonal entries of each are one. Off the diagonal the two elements
$$
                    \frac{y-x}{y},\qquad\frac{y-x}{y+1}
$$
have opposite quadratic characters. Thus by (3) the **entrywise** product is the identity matrix. Multiplying out the two rank-one expansions gives at most $m^2$ rank-one terms for this product. Consequently
$$
                            m^2\ge(p-1)/2.
$$
At most four possible $\beta$ have $\alpha_0\beta^2$ of order dividing two. Removing them proves (1) by the first-term lifting argument of the simultaneous angular support theorem: the nonzero residue logarithm detects the indicated algebraic block on every form at once. The kernel of $\beta\mapsto\beta^2$ has order two, proving the assertion about centers.

## Consequences on the original curves

For an even reference choose $\phi_0$ to be **any** prescribed character $\lambda$ of the true projective group. The normalized Artin factor at $p$ is then always $\operatorname{Ind}_K\lambda$, independent of the varying $\beta$. In particular in the order-four situation of the even resolvent theorem, for every prescribed $\lambda$ of order greater than two and all the successful $\beta$, every indicated form has
$$
             L((f\otimes\beta^{-1})\otimes
                     (\operatorname{Ind}_K\lambda)\otimes T,1)=0
$$
with positive sign and irreducible Artin tensor. This includes any prescribed faithful character, not just large-order characters selected after $f$.

For an odd reference in [the noncube sign theorem](R2119-the-unique-local-sign-obstruction-on-original-octahedral-three-types.md), the same conclusion on the level $9p$ family holds with $\operatorname{Ind}_K\phi_0$ dualized and with the detected dual spin, whenever the sign test is positive. Indeed the character of the norm used in (2) is the restriction of the determinant twist, which transfers to $f$. The twist is unramified at three and leaves both local tests unchanged. For example, when the wild image at 3 on $E[p]$ is nontrivial and the spins are wild, prescribe **any** odd reference trivial on the order-three subgroup. For rational cubes with distinct rotation fields, [the level $3p$ theorem](R2119-all-individual-principal-systems-of-level-three-p-on-original-rational-cubes.md) and the independent three-projectors of the simultaneous angular support theorem give both positive three-inductions for every such prescribed odd reference and every successful $\beta$.

This reverses the order of choice of the $p$-direction and the central character. It does not assert that every pair in the array occurs.

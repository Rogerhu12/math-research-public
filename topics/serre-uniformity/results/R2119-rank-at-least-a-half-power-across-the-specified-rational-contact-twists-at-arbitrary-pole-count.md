# Half-power rank from the specified rational contacts at arbitrary pole count

Let $E/\mathbf Q$ be non-CM with sufficiently large actual exceptional prime $p$ and **nonintegral** $J=j(E)=A/B$ in lowest terms, $B>1$. Set $H=h(J)$ and $s=\omega(B)$. Let $K$ be the actual Cartan sign field, with character $\varepsilon$. Use the one [exact $2p$ graph](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md) for this curve. For each polarization remaining in the [first local term theorem](R2119-the-exact-first-local-term-of-the-rational-contact-at-every-true-pole.md) take the actual rational point
$$
       S_\lambda=[2]f'(D_\lambda)\in E^{\delta_\lambda}(\mathbf Q),
          \qquad \delta_\lambda=\tau_\lambda\rho_\lambda\varepsilon .
$$
Here $D_\lambda$ is the difference, in either order, of the contacts on the unique rational bitangent, with its twists, and $f'$ is the third homomorphism there. Let $\mathcal X$ be the set of **distinct** characters occurring, and $F$ the compositum of their quadratic fields (allowing a trivial character).

**Theorem (proved).** The actual points $S_\lambda$ span rank at least $p^{1/2-o(1)}$ in
$$
                        \bigoplus_{\delta\in\mathcal X}
                                      E^\delta(\mathbf Q).
$$
In particular $\operatorname{rank} E(F)\ge p^{1/2-o(1)}$. There is no hypothesis on $s$, on the class number of $K$, or on the nonvanishing of the graph boundaries. The exponent assertion means a lower bound $\gg_\eta p^{1/2-\eta}$ for every $\eta>0$.

If $s\le p^{1/10-\epsilon}$ for any fixed $\epsilon>0$, the images of these points also span dimension at least $p^{1/2-o(1)}$ in the reduction of the displayed direct sum modulo $p$. They give this many independent actual Kummer classes in the direct sum of the indicated twist cohomologies. No identification of classes in different summands is used.

## 1. Many distinct simultaneous depths

Write $h_q=-v_qJ$ at each $q\mid B$. Then $p\mid h_q$ and $q\ge2p-1$, by [the pole calculation, §3](R2119-thirteen-lifted-bitangents-force-the-pole-mass-to-split-in-both-actual-fields.md). Put
$$
                    N=B^{1/p}=\prod_{q\mid B} q^{h_q/p}.
$$
For each $\lambda$ above let $a_\lambda=\min(\lfloor n/2\rfloor,l_1,l_2)$ in the graph notation. This is a positive integer. For **every** $q\mid B$ the first local term theorem gives a Tate parameter $u_{\lambda,q}$ of $S_\lambda$ with
$$
                  v_q(u_{\lambda,q}-1)=a_\lambda h_q/p .            \tag{1}
$$
Inverting the parameter preserves the valuation. The elliptic curves here are the stated rational twists and all have the same $j$-invariant. In a common Tate identification for any one twist at a pole, the only possible ambiguity in the elliptic isomorphism is sign, since $J\ne0,1728$.

The number of polarizations is $p^{1/2+o(1)}$ by the exact spectrum, the class-number formula and Siegel. The exceptions in the first local term theorem cost $O_\eta(p^\eta)$ for every $\eta>0$. For a fixed depth $a_\lambda$ one of the three numbers $k_{12},k_{13},k_{23}$ must equal one of
$$
                        4a_\lambda+1,\quad4a_\lambda+3,\quad2a_\lambda.
$$
Writing the three numbers as $w,x,y$ we have $2p=wx+wy+xy$. For each specified $w$, $(x+w)(y+w)=2p+w^2$ has only $p^{o(1)}$ possibilities by the divisor bound, since all entries are positive and of polynomial size. They determine the reduced form up to boundedly many choices: they are its three numbers $s',r-s',t-s'$ for reduced matrix with diagonals $r,t$ and off-diagonal $-s'$. Thus there are $p^{1/2-o(1)}$ distinct depths.

Take one point per distinct depth and then a largest residue class of depths modulo $L=\lceil\log p\rceil$. We retain $m=p^{1/2+o(1)}$ points with depths spaced by at least $L$. Their heights satisfy
$$
                         \widehat h(S_\lambda)\ll pH .              \tag{2}
$$
Indeed the [uniform contact height](R2119-nonzero-graph-isogeny-boundaries-at-the-actual-contacts-and-two-matched-rational-points.md) gives $\widehat h_{\lambda}(D_\lambda)\ll H$. The third coefficient on the original product is $2p$, and $f'$ is $2p$ times the third coordinate on a geometric lift to this product. This proves (2) by positivity and quadraticity.

## 2. Coefficient divisibility and packing

Group the retained points by character. In one group with $m_\delta$ points suppose a nontrivial integral relation holds. Let $\lambda_0$ have the smallest depth among its nonzero coefficients and $a$ be its coefficient. All the local representatives in (1) are principal units. Their product with the exponents of the relation must equal one, since no nontrivial Tate period has valuation zero. At any $q\mid B$ we have
$$
 v_q(u_{\lambda_0,q}^{a}-1)
                      =a_{\lambda_0}h_q/p+v_q(a).
$$
This follows directly by the binomial expansion, since $v_q(u_{\lambda_0,q}-1)\ge1$ and $q$ is odd. A power prime to $q$ preserves the valuation and taking a $q$-th power increases it by exactly one. All other factors differ from one by elements of valuation at least $(a_{\lambda_0}+L)h_q/p$. Consequently
$$
                           N^L\mid a .                             \tag{3}
$$
This proves that all $N^{L m_\delta}$ linear combinations with coefficients in $\{0,\ldots,N^L-1\}$ are distinct.

The group has no nonzero rational torsion, as a rational prime-order isogeny is excluded for every twist by Lemos's theorem for this actual exceptional pair, as used in the contact height theorem. In the norm $\sqrt{\widehat h/H}$, every nonzero point in the lattice generated by these $S_\lambda$ has norm $\gg1$ **independently of $s$**. To see this, each point in the lattice is a product of principal units at every pole, hence has normalized Tate valuation zero there. If $\log B\ge H/2$, apply the Fejér estimate of [the pole-mass argument, §1](R2119-thirteen-lifted-bitangents-force-the-pole-mass-to-split-in-both-actual-fields.md) with a sufficiently large fixed number $R$ of terms. It gives
$$
           R\log B\ll R^3\widehat h(X)+H+R
$$
for each nonzero lattice point $X$, with absolute constants, proving the bound. Otherwise $\log^+|J|_\infty>H/2$. The same argument there with an integer $1\le j\le20R$ approximating the normalized imaginary coordinate at infinity gives
$$
            R\log^+ |J|_\infty\ll R^5\widehat h(X)+H+R .
$$
The fixed $R$ proves the assertion again. Here $H\ge p\log(2p-1)$.

Let $r_\delta$ be the rank in this group. By (2) the combinations are in a ball of radius $O(m_\delta N^L\sqrt p)$. Packing balls of fixed positive radius gives
$$
 N^{L m_\delta}\le(1+C m_\delta N^L\sqrt p)^{r_\delta},\qquad
              r_\delta\ge(1-O(1/\log p))m_\delta ,
$$
since $N\ge2p-1$ and $m_\delta\le p^{1/2+o(1)}$. Sum over the groups. Upon untwisting into $E(F)\otimes\mathbf Q$ the images for distinct $\delta$ belong to distinct character spaces, proving the assertion over $F$.

## 3. Reduction modulo the exceptional prime

For this step we need a lower bound in the **saturation** as well. Every nonzero point in $E^\delta(\mathbf Q)$ satisfies
$$
                   \widehat h(X)/H\gg(s+1)^{-5}.                   \tag{4}
$$
Indeed some rational place has $\log^+|J|_v\ge H/(s+1)$. At that one place use the same approximation with $j\le20R$ and the second Fejér inequality above with $\log^+|J|_v$ on the left. It applies equally at finite poles by the periodic Bernoulli lower bound. Choose $R=\lceil C_0(s+1)\rceil$ for a sufficiently large absolute $C_0$. The error $O(R)$ is absorbed since $H\ge ps\log(2p-1)$, proving (4).

Choose $r=r_\delta>0$ independent retained points and let $\Lambda$ be their integral span and $\Lambda_0$ its saturation in the rational group. Let $d$ be their rank modulo $p$. Then $p^{r-d}\mid[\Lambda_0:\Lambda]$ by elementary divisors, since the saturation injects on reduction into the ambient group. Hadamard's inequality gives $\operatorname{covol}(\Lambda)\le(C\sqrt p)^r$. By (4) and packing, the covolume of $\Lambda_0$ is at least $(c (s+1)^{-5/2}/\sqrt r)^r$ using an inscribed cube in the packing ball. Hence
$$
         d\ \ge\ r\left(1-\frac{\log(C'\sqrt{pr}\,(s+1)^{5/2})}{\log p}\right).
$$
For $s\le p^{1/10-\epsilon}$ and $r\le p^{1/2+o(1)}$ the parenthesis is at least $(5/2)\epsilon-o(1)$ whenever the range is nonempty. Summing gives the second assertion by injectivity of Kummer on each quotient.

The field $F$ is specified by actual contact and Torelli characters. Its degree need not be bounded. A rank argument allowing arbitrary quadratic twists without the contact conditions would not rule out this result.

# One reducible line from two binary sums in the dyadic sign module

**Theorem (proved).** Let $p\ge7$, $p\equiv3\bmod4$, and let $\alpha$ be a nontrivial odd-order character modulo $p$. Fix a reduction into $k=\overline{\mathbf F}_2$, write $\chi=\bar\alpha^2$ and $G=\mathbf F_p^\times/\{\pm1\}$. Define, using representatives $1\le a\le p-1$,
$$
  f(a)=\frac{a(a-p)}2\bmod2,\qquad
                 b(\rho)=\sum_{a\in G}\rho(a) f(a).
$$
Suppose
$$
              \chi(2)\ne1,\qquad b(\chi)b(\chi^{-1})\ne0 .          \tag{1}
$$
Then the weight-two trivial-character eigenpackets of exact level $4p^2$, dyadic sign type and principal pair $\alpha,\alpha^{-1}$ at $p$ contain **exactly one complex line** with reducible semisimplified residual representation at the chosen reduction. We count one line per packet in the fixed Hurwitz residue model. This is a dimension statement for the entire simultaneous primary component.

## 1. The supersingular space and the twist

Use the sign module of [the Hurwitz construction](R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md). Put $V_\alpha$ in the model of functions $v$ on nonzero vectors with $v(cx)=\alpha(c)^2v(x)$ and $\pi(g)v(x)=\alpha(\det g)v(g^{-1}x)$. Choose the dyadic residue character so that the condition on the $H$-line is $v(hx)=\eta(h)v(x)$, where $\eta$ reduces to the inverse square of the action on invariant differentials of the supersingular elliptic curve in characteristic two. This is a nontrivial character of the residue field units. The choice is harmless since the two conjugate residue characters give the same characteristic-zero packets. The lattice reduces to the full space of functions satisfying these conditions in $k$. Indeed a stabilizer of a direction in $H$ has odd order since its involutions have no eigenline for $p\equiv3\bmod4$. The scalar consistency relations at a fixed direction have odd order and therefore do not change under reduction. Lift on orbit representatives.

Let $X=X_1(p)_k$ be the compact modular curve, $\omega$ its differential bundle, $\Sigma$ the reduced supersingular divisor. The resulting space is $H^0(\Sigma,\omega^2)_\chi$ for diamond action by scaling the marked point. We spell out the Hecke comparison with [Serre's supersingular description, equations (2)–(3)](https://aghitza.github.io/publications/translation-serre-letter-tate.pdf). In characteristic two there is one supersingular curve up to isomorphism with endomorphism order the Hurwitz order. Fix an identification of its $p$-torsion with the quadratic plane and a differential. The scalar of pullback on the differential gives a homomorphism $\rho$ from the order to $k$ factoring through $\mathbf F_4$ (on local units it is a residue embedding). A section at a point marked by $x$ therefore has precisely the equivariance $v(hx)=\rho(h)^{-2}v(x)$.

At an odd prime $q\ne p$ take norm-$q$ representatives $y$ modulo right units, so that $\bar y$ (quaternion conjugate) runs modulo left units through the quotient isogenies of degree $q$. In the class formula the operator sums $\eta(y)\pi(y)$ over these representatives, since the unit sum completes the right orbits. The evaluation argument is $y^{-1}x=q^{-1}\bar y x$. Thus the scalar from the principal model is $\bar\alpha(q)^{-1}$ after homogeneity, and the residue factor $\eta(y)=\rho(\bar y)^2$ is exactly the pullback factor for weight two. Since $1/q=1$ in $k$, the Hurwitz operator is $\bar\alpha(q)^{-1}$ times the geometric $T_q$. The possible reducible trace is $\bar\alpha(q)+\bar\alpha(q)^{-1}$ by the class field calculation in [the dihedral exclusion, §2](R2119-excluding-every-dihedral-residue-in-characteristic-two-by-the-tame-cubic-good-reduction-field.md), which in the reducible case uses only the odd inertia order. Conversely equality at all such $q$ implies that semisimplification by Chebotarev and Brauer–Nesbitt, since determinant is one. We must therefore count the primary component for
$$
                        T_q=1+\chi(q)\qquad(q\nmid 2p).              \tag{2}
$$

## 2. Two forms from a Weierstrass coordinate

For a nontrivial character $\tau$ of $G$ define on the open modular curve the weight-two section
$$
          F_\tau(E,P)=\sum_{a\in G}\tau^{-1}(a)x(aP)\,\omega_E^2 ,
$$
where $x$ and $\omega_E$ come from a Weierstrass equation. The additive change of $x$ cancels, its scaling cancels that of the differential, and $x(-P)=x(P)$. It has diamond character $\tau$. All formulas here are in characteristic two. At the Tate cusp $P=\zeta_p$ write $G_\tau=\sum_{a\in\mathbf F_p^\times}\tau^{-1}(a)\zeta_p^a$, a unit by the Gauss sum identity. The standard Tate series for $x$ gives
$$
       E_\tau=F_\tau/G_\tau
            =b(\tau)+\sum_{n\ge1}\sum_{d\mid n}d\,\tau(d)\,q^n,      \tag{3}
$$
with characters extended by zero at multiples of $p$. Indeed the positive terms of $x(u)$ after dropping a common constant are $\sum_{j,d\ge1}d(u^d+u^{-d})q^{jd}$ and the constant term is $u/(1-u)^2$. For $X$ a nontrivial $p$th root,
$$
            \sum_{a=1}^{p-1}\frac{a(a-p)}2 X^a
                         =-pX/(1-X)^2
$$
by taking a cyclic second difference. Substitution in the constant term and pairing $a,-a$ in this identity gives $G_\tau b(\tau)$, since $-p=1$ in $k$. The same second-difference identity makes the calculation valid without dividing by two in $k$.

At the opposite cusp the Fricke transform of $F_{\tau^{-1}}$ has expansion, up to a nonzero scalar,
$$
                     E'_\tau=\sum_{n\ge1}
                        \sum_{d\mid n}d\,\tau(n/d)\,q^n.             \tag{4}
$$
In fact quotient the Tate curve by $\mu_p$; the resulting parameter is $q^p$, the dual marking is $q$ up to the fixed choice of generator, and the differential factor is a unit. In the $x$-series for $q^a$ the exponents are $d j$ for $j>0$ congruent to $a$ or $-a\bmod p$, with coefficient $d$. This proves (4) and holomorphy at all cusps, which are in the two diamond orbits over zero and infinity. Fricke squared is a diamond and scalar unit. Hence the two forms $E_\chi,E'_\chi$ have independent cusp constants under (1), on opposite orbits. The coefficient of $q$ is one in each, and their coefficients of $q^2$ are $1,\chi(2)$ respectively. Both are eigenforms of (2) by the ordinary prime-to-level Hecke expansion formula, including the constant term. The same statements hold for $\chi^{-1}$ and for $\chi^2$, since squaring acts on $b$ by Frobenius.

## 3. An eigenvector bound using differentials

Write $M_i(\tau)=H^0(X,\omega^i)_\tau$ and $S_i(\tau)$ for its cuspidal subspace. Denote the Hasse invariant by $A$; its weight is one, its expansion one, and its divisor is $\Sigma$ with simple zeros. We use these standard geometric facts as in [Serre's letter](https://aghitza.github.io/publications/translation-serre-letter-tate.pdf) and [Edixhoven, §4](https://arxiv.org/abs/math/0312019).

Suppose $f_0\in M_i(\tau)$ for $i=1,2$, $\tau\ne1$, has zero coefficients at all positive indices prime to $2p$. Then $d(f_0/A^i)$ has expansion in $dq/q$ supported on multiples of $p$. This differential is zero. Here are details of the level argument. Pull it to a fixed Weil-pairing component of $X(p)$ by the map with cusp parameter substitution $q\mapsto q^{1/p}$. This is the composition of the full-level change $S$, forgetting to $\Gamma_1(p)$, and Fricke, corresponding to $\tau_{\rm an}\mapsto\tau_{\rm an}/p$ in complex uniformization. These prime-to-characteristic maps and their cusp expansions specialize to $k$. The result is invariant under the lower unipotents (conjugated from the upper unipotents by $S$), and still transforms by a nontrivial diagonal character, possibly inverted. Its expansion is invariant under the upper unipotents $q^{1/p}\mapsto\zeta_p q^{1/p}$, so the differential itself is invariant by injectivity of local expansion on the connected component. The unipotents generate $\mathrm{SL}_2(\mathbf F_p)$, contradicting the nontrivial character unless the differential vanishes. The map is separable, so the original differential vanishes too.

Thus $f_0/A^i$ is a square in the function field. For weight one its root has no poles by the simple-zero bound, so $f_0=0$ by the character. For weight two one obtains $f_0=g^2$ with $g\in M_1(\tau^{1/2})$, multiplying the rational square root by $A$. The square root of the character is unique in the odd group of characters.

In any fixed weight-one prime-to-$2p$ eigenspace with nontrivial diamond, the first coefficient is injective: if it is zero, all coefficients prime to $2p$ vanish by the Hecke relations, and the preceding argument applies. For an eigenvector of (2) in $M_2(\chi)$ with first coefficient zero, the square root just constructed is a weight-one eigenvector with the square-root system, since $q$ is one in $k$ for odd $q$ and the Hecke formula commutes with squaring with the character squared. Hence the eigenspace in weight two has dimension at most two. Equations (3)–(4) span it. The independent constants imply that $S_2(\chi)$ has no such eigenvector and consequently no such primary component, since the commuting algebra acts over an algebraically closed field. The same holds at the inverse character for its corresponding system.

## 4. The primary dimension

The constant-term quotient of $M_2(\chi)$ has dimension at most two by the two cusp orbits. Thus its (2)-primary space has dimension exactly two. Multiplication by $A$ injects $M_1(\chi)$ equivariantly into $M_2(\chi)$, since $q=1$ in the coefficient field at all Hecke primes considered. The weight-one primary space has dimension at most one: its image has to be in the span of (3)–(4), which is an eigenspace, and we proved first-coefficient injectivity. It has dimension one because $E'_{\chi^2}-E_{\chi^2}$ is nonzero and supported on even indices including the possible constant; its holomorphic square root by §3 is the required eigenform.

Finally the restriction sequence for the Hasse divisor has the segment
$$
     M_1(\chi)\xrightarrow{A} M_2(\chi)
         \longrightarrow H^0(\Sigma,\omega^2)_\chi
                       \longrightarrow H^1(X,\omega)_\chi .
$$
Diamond projection is exact because $-1$ acts trivially in characteristic two and $|G|$ is odd. By Kodaira–Spencer and Serre duality the last space is dual to $S_1(\chi^{-1})$, with $T_q$ transposed to $\langle q\rangle^{-1} T_q$ by reversing the isogeny correspondence (powers of $q$ are one in $k$). A contribution to (2) would therefore give $1+\chi^{-1}(q)$ on the inverse character. This is excluded by Hasse injection into $S_2(\chi^{-1})$. Exactness on primary parts gives dimension $2-1=1$ on the supersingular divisor. The integral Hurwitz lattice of §1 counts characteristic-zero lines by this dimension, by lifting the simultaneous Hecke idempotent over a complete DVR. This proves the theorem.

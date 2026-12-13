# Each native old residue has the full cyclic augmentation space on a nontorsion translate and its integer moment is never a full power

Fix $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $W\in A(K)$ of infinite order, and $L=K(A[90])$. Write $\mathcal U$ for the old points of exact $\mathcal O_K$-annihilator $(90)$. With the normalization of [the native logarithmic differential](2026-12-13-the-exact-weil-pairing-and-the-absolute-opposite-zeta-index-from-the-same-division-quotient-that-recovers-the-native-unit-measure.md), the native residues $r_{U_d}=t(d)/90$ are all nonzero with denominators fixed. For good split $p=\pi\bar\pi$, write $N=p^b$, $\alpha=\pi^b$, $F_b=L(A[N])$, take $T\in A[N]$ primitive in both CM components, and set
$$
 B(Z)=\Psi_\alpha(Z)/\Psi_{\bar\alpha}(Z),\qquad
 B_{U,j}=B(W+U+[j]T),\qquad j\in\mathbf Z/N .
$$
The CM division functions have leading terms $\alpha t^{1-N}$ and $\bar\alpha t^{1-N}$, where $t=-x/y$. All statements hold simultaneously for both orientations, all sufficiently large $p$, and every $b\ge1$. The threshold depends only on the fixed data.

## The private differences and their depths

For each $U\in\mathcal U$ and each $k\ne0$ of additive order $p^a$, there is an exterior place $w$ of $F_b$ at which the entire integer valuation row is
$$
  \big(\operatorname{ord}_w B_{V,j}\big)_{V,j}
       =d_{U,k}(e_{U,0}-e_{U,k}),\qquad
  1\le d_{U,k}\ll_{W,L} \frac{p^a}{a\log p}<p^a.                 \tag{1}
$$
Here the vectors on the right are standard coordinate vectors. In particular each row with $k$ of order $p$ is a $p$-unit multiple of the indicated difference, at **every** depth. The rows require only primes of good reduction prime to $90p$.

To prove this, apply [Verzobio, Theorem 1.7](https://doi.org/10.1007/s40993-021-00267-9), with zero translation, to the fixed nontorsion point $R=W+U\in A(L)$. In the Eisenstein PID a primitive divisor for the index $\pi^a$ gives a place $v$ at which $\widetilde R$ has exact annihilator $(\pi^a)$: a proper annihilator divisor would supply a generator of smaller norm. Fixed exceptional places contribute to fixed smaller multiples, so can all be discarded. A study place cannot be such a divisor. Indeed $[90]R=[90]W$ reduces in $A(\mathbf F_p)$, whose order is prime to $p$ for all sufficiently large split $p$. The rational point $(0,15)$ has order three, and the Hasse interval contains no positive multiple of $3p$ for large $p$. Reduction of $[90]R$ would have order $p^a$ at a candidate study place. The primitive divisor bound is uniform in $a$ since the theorem has only finitely many exceptional indices and $\mathcal U$ is fixed.

Over $L$ the CM action on $A[\pi^b]$ contains the full scalar unit group at large $p$, by ordinary inertia at $\pi$. Indeed $L/K$ is unramified there, the étale character is unramified, and the connected character on inertia is cyclotomic by the Weil pairing. At $v$ both factors of $A[N]$ reduce injectively. Choose a place of $F_b$ over $v$ such that $[k]\widetilde T_\pi=-\widetilde R$. The possible values of $[k]\widetilde T_\pi$ form the full orbit of order $p^a$ points; scalar units lift through every depth and the other component of $T$ stays primitive.

For $V\ne U$, the fixed nonzero old component $V-U$ survives reduction, so $\widetilde{W+V+[j]T}$ never belongs to either $p$-power axis. For $V=U$ it belongs to the $\pi$-axis exactly at $j=0$, to the $\bar\pi$-axis exactly at $j=k$, and equals $O$ at neither. At good $v\nmid p$ the zero along each relevant nonzero kernel point of the division function is simple with the normalized isogeny a formal unit. Both depths therefore equal
$$
       d_{U,k}=\operatorname{ord}_v t([N]R)
              =\operatorname{ord}_v t([\pi^a]R).
$$
The division field is unramified at $v$, so the displayed integers are also the normalized $w$-orders. The second equality follows by applying endomorphisms prime to the residue characteristic. The residue field has at least $(p^{a/2}-1)^2$ elements by Hasse. The fixed global height bound for the $x$-coordinate of $[\pi^a]R$ gives
$$
   d_{U,k}\log Nv \ \le\ [L:\mathbf Q]\big(p^a\widehat h(R)+O_A(1)\big).
$$
The canonical height is unchanged by old torsion translation. This proves (1), including the strict last inequality after a single enlargement of the prime cutoff.

## The exact kernel at every old label

For each $U$, the product $\prod_{j\bmod N}B_{U,j}$ is a root of unity. In fact $\prod_j B(Z+[j]T)$ is constant as a rational function. The images of $A[\alpha]$ and $A[\bar\alpha]$ on $A/\langle T\rangle$ are the same subgroup, each mapped there injectively. The divisors therefore cancel, including the common origin term. To determine the absolute values of the constant use a local Néron function $\lambda_v$ for $O$. The identity
$$
    \log|B(Z)|_v=\lambda_v([\bar\alpha]Z)-\lambda_v([\alpha]Z)
$$
follows by comparison of divisors and the expansions at $O$. In the two division formulas the additive constants depend only on $N$ and the choice of local normalization, since $t([\alpha]Z)\sim\alpha t(Z)$ and $\Psi_\alpha\sim\alpha t^{1-N}$, and likewise for $\bar\alpha$. At an archimedean place integrate the sum of this identity over the complex torus. Its logarithmic poles are integrable; translations and the two isogenies preserve normalized Haar measure under pushforward. At a finite place pass to good reduction, possible because $A$ has integral $j$. Choose $Z$ whose reduction has nonzero order prime to $p$. All the $[\alpha](Z+jT)$ and $[\bar\alpha](Z+jT)$ then have nonidentity reduction, so their good-model local heights agree. The constant has absolute value one everywhere and is a root of unity by Kronecker. Its order is prime to $p$. The full diagonal scalar $(2,2)$ in the split CM action fixes $\langle T\rangle$ and this constant. It acts by the fourth power on $\mu_{p^b}$ by the Weil pairing, and hence has no nontrivial fixed $p$-power root of unity for $p>3$ (the latter follows already on $\mu_p$). In particular the constant $C_T$ has an $N$th root $c_T$ in the same field. For the unweighted single old label let $H(Z)=\prod_{j=0}^{N-1} B(Z+jT)^j$. Then $H(Z+T)/H(Z)=B(Z)^N/C_T$. The action $(Z,y)\mapsto (Z+T,yB(Z)/c_T)$ on $y^N=H(Z)$ is defined over $F_b$ and has exact order $N$, since its $N$th iterate multiplies $y$ by $C_T/c_T^N=1$. This implements diagonal translation on the Kummer cover without extending coefficients.

Consequently the full integer relation lattice of the $B_{U,j}$ modulo roots of unity consists exactly of the rows constant in $j$ for each $U$. Indeed each private row in (1) forces equality of the coefficients at $(U,0)$ and $(U,k)$. At a study marking the same description holds for **algebraic** relations between the logarithms. A rational logarithmic relation, cleared of denominators, gives a product with zero study logarithm. In a finite local field such a product is a root of unity times a rational power of $p$, after raising to a fixed positive power. Its exterior valuations vanish. The private rows force constancy, and the root-of-unity products give the converse. Baker–Brumer then gives the asserted kernel after scalar extension to $\overline{\mathbf Q}$. In particular
$$
 \sum_{U\in\mathcal U}r_U\sum_{j\bmod N}c_j\log_p B_{U,j}=0
       \quad\Longleftrightarrow\quad c_j\ \text{is constant in }j       \tag{2}
$$
for every algebraic row $(c_j)$. The same statement holds for every nonzero old row. For $b=1$ the map from the labelled product lattice into $F_1^\times/\mu(F_1)$ has $p$-saturated image: use the $p$-unit rows in (1) as a left inverse over $\mathbf Z_p$ after omitting one redundant column per old point. The same left inverse exists on the differences detected by the order-$p$ labels in every higher layer.

## A genuine global obstruction modulo the full depth

Choose ordinary integer lifts $a_U$ of the original residues modulo $\pi^b$ at the specified split embedding (or of any old integral row with a unit entry). Then the element
$$
             \mathcal M_b(W)=
          \prod_{U\in\mathcal U}\prod_{j=0}^{N-1}
                       B(W+U+[j]T)^{a_U j}                          \tag{3}
$$
has no $N$th root in $F_b$, even up to a root of unity. For any $U$ with $p\nmid a_U$ and any $k\ne0$ of order $p^a$, its exterior valuation from (1) is $-a_U k d_{U,k}$. Its $p$-valuation is at most $(b-a)+(a-1)=b-1$. This works for every choice of integral representatives, and in particular for the actual nonzero original old residues. The obstruction survives extension of ramification degree prime to $p$ at that place. At $b=1$ every nonconstant mod-$p$ angular row is detected by a unit pivot.

## Private poles of the original logarithmic differential itself

Write $D$ for differentiation against the fixed invariant differential and set
$$
     U_\alpha(Z)=\sum_{U\in\mathcal U}r_U D\log B(U+Z)
        =\alpha t(\alpha)^{-1}G([\alpha]Z)
             -\bar\alpha t(\bar\alpha)^{-1}G([\bar\alpha]Z).
$$
The old relabelling gives the factors $t(\alpha)^{-1}$ and $t(\bar\alpha)^{-1}$. At the private place of (1), extend unramified if necessary to lift the reduction of $R=W+U$ to the unique $H\in A[\alpha]$ with that reduction. Then $H+kT$ belongs to $A[\bar\alpha]$, by injectivity of prime-to-residue-characteristic torsion reduction. In the common parameter $z=t(W+U-H)$ the two exceptional logarithmic differentials have integral Laurent expansions beginning $1/z$ and $-1/z$; all other terms are integral. The unit multiplying a division function at its simple zero has integral logarithmic derivative, by good reduction away from its degree. The order of $z$ equals $d_{U,k}$. For coefficients $c_j$ integral at this place with $c_0-c_k$ a unit we obtain
$$
   \operatorname{ord}_w\!\left(\sum_{j\bmod N}c_j
                   (D^m U_\alpha)(W+jT)\right)=-(m+1)d_{U,k},
           \qquad 0\le m<\operatorname{char} k_w .                    \tag{4}
$$
The valuation is taken unramified-normalized upon adjoining the coefficients if necessary, or equivalently extended with $\operatorname{ord}_w z=d_{U,k}$. The coefficient of $z^{-m-1}$ is $(-1)^m m!r_U(c_0-c_k)$; the invariant derivation is $(1+O(z))d/dz$ with integral power series. Old denominators and residues are units at the exterior place. At $k=1$ this proves (4) for the **actual integer moment** $c_j=j$, for every nontrivial additive character of $\mathbf Z/N$, and for every multiplicative character on its units extended by zero. These tests all work at the same place. In the additive case $1-c_1$ is a unit away from $p$.

When the original $W$ is rational, the residue characteristic of this same witness for $k=1$ is at least $(p^{b/2}-1)^2$. Indeed $[90]W$ has exact CM annihilator $(\pi^b)$ in reduction and belongs to $A(\mathbf F_\ell)$ for the underlying rational prime $\ell$. Its ordinary group order is $p^b$, whence Hasse gives the bound. Consequently the entire displayed range of consecutive jets through every $m<(p^{b/2}-1)^2$ is nonzero at the same fixed original rational translate, simultaneously for the indicated spectra and depths.

For the integer row the difference at the original center is exact. The old function obeys $G(-Z)=G(Z)$ and $G(O)=0$. Hence $U_\alpha$ is even and $U_\alpha(O)=0$. As $j$ ranges over $\mathbf Z/N$, $[\alpha j]T$ runs through the entire $\bar\alpha$-kernel and $[\bar\alpha j]T$ runs through the entire $\alpha$-kernel. The prime-to-old-conductor distribution relation for the old function gives zero for both unweighted traces at $O$, each being a scalar times $G(O)$. Pairing $j$ with $N-j$ gives the exact identity
$
    \sum_{j=0}^{N-1} j\,U_\alpha([j]T)
      =\frac N2\sum_{j=1}^{N-1} U_\alpha([j]T)=0 .                \tag{5}
$
Thus the same integer angular differential that has a genuine private pole at every fixed rational nontorsion translate vanishes exactly at the original center. The nonlinear native weight in a fixed tame component cannot be replaced there by this integer representative.

The non-torsion $W$ supplies the exterior places. When $W=O$, the prime-to-$p$ old component survives at every such place and the same proof supplies none. The distinction already occurs in the generic Kummer cover for (3): at a point $H\in A[N]$ in the $U$-translate, write $H=[i]T_\pi+[j]T_{\bar\pi}$. The exponent of the divisor of the $U$-factor at $Z=-U+H$, modulo $N$, is $a_U(i-j)$. Its horizontal ramification is visible whenever $i\ne j$ and $a_U$ is a unit. Thus the global non-power certificate on this translate does not identify the value at $O$ or its original ordinary derivative.

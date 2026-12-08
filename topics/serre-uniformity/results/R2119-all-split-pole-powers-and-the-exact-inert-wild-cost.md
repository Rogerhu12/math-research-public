# R2119 — All split pole powers and the exact wild cost at an inert pole

Let $p>37$ be an actual nonsplit Cartan prime of a non-CM $E/\mathbf Q$, let $q$ be a genuine pole, and retain $C,R,e_q,M=\mathbf Q(\zeta_3)$ and the absolute field $D=M(B_1[5])$ of [the two-class-field result](./R2119-two-ordinary-class-groups-with-one-fixed-cm-auxiliary-field.md). Set $F_{q,i}=\mathbf Q(C[q^i])$ for $i>0$ and $F_{q,0}=\mathbf Q$. Fix $1\le j\le e_q$. Write $d_q=-v_q(j(E))>0$ and $d_{q'}=d_q/q^{v_q(d_q)}$. We have $q\ge2p-1>3$. Write $Y=D\mathbf Q(E[t])$, with $6q^j\mid t$. The division model identifies $C$ with $B_1$ over $\mathbf Q(E[6])$, and $D$ gives $B_1$ good reduction everywhere.

## 1. The full ordinary quotient at every split pole

Suppose $q$ splits in $M$. Then $YF_{q,j}/Y$ is unramified and cyclic. At $q$ the good ordinary $B_1$ has its $q$-divisible group split by the two idempotents of $\mathcal O_M\otimes\mathbf Z_q$. The two summands have height one and their special fibers are the connected and the étale factors. The height-one étale factor has trivial inertia; the other factor acts on inertia by the $q$-adic cyclotomic character by the determinant. Thus over $\mu_{q^j}$ the torsion at level $j$ is unramified. This applies at both primes over $q$, with the two lines interchanged. There is good reduction away from $q$. The group of $YF_{q,j}/Y$ belongs to the split norm-one torus on $C[q^j]$, because $\mu_{q^j}\subset Y$. That torus is cyclic for odd $q$. In the split case no factor from $d_q$ or $q^2-1$ is needed in $t$.

The next calculation also applies in the inert case once the CM level has been made unramified. Let $Y$ be a finite subfield of $\mathbf Q(E_{\rm tors})M^{\rm ab}$ containing $D$, $\mathbf Q(E[6])$ and $\mu_{q^j}$. Suppose $YF_{q,j}/Y$ is unramified. Put
$$
             b=\max\{0\le i\le j:F_{q,i}\subseteq Y\}.
$$
Its group $H$ acts via the norm-one torus modulo $q^j$. This torus is cyclic also for inert $q$: reduction gives the cyclic residue norm-one group of order $q+1$, lifted by Teichmüller, and on principal units the logarithm identifies the norm kernel with a rank-one trace-zero $\mathbf Z_q$-lattice modulo $q^j$.

Take the rational $q$-primitive $S_q$ of the ordinary-class theorem. The actual splitting field $N=YF_{q,j}(q^{-j}S_q)$ is everywhere unramified over $Y$ and has
$$
 1\longrightarrow V_j=C[q^j]\longrightarrow\operatorname{Gal}(N/Y)
                    \longrightarrow H\longrightarrow1 .
$$
The full kernel follows from [persistence of the marked quotient](./R2119-actual-ordinary-class-quotients-throughout-the-original-division-tower.md). For a generator $h$ of $H$, $(h-1)V_j=q^bV_j$. If $b<j$, in the inert case the multiplier $h-1$ has valuation exactly $b$ in the unramified quadratic order; in the split case write $h=(x,x^{-1})$, and $x-1,x^{-1}-1$ have the same exact valuation. This includes $b=0$. For $b=j$, $h=1$. As $H$ is cyclic a lift of its generator and the abelian normal subgroup $V_j$ generate the extension group. Its derived subgroup is precisely $(h-1)V_j$: it contains those commutators and the quotient by that subgroup is abelian. Consequently
$$
 \mathrm{Cl}(Y)\twoheadrightarrow C[q^b],\qquad
 \mathrm{Cl}(\operatorname{Hilb}(Y))\twoheadrightarrow C[q^{j-b}].          \tag{1}
$$
For the first quotient use the actual mark at level $b$, since $F_{q,b}\subset Y$; its full degree and unramifiedness are preserved. For the second, $N\cap\operatorname{Hilb}(Y)$ is the maximal abelian subextension of $N/Y$, as $N/Y$ is unramified. Hence the Hilbert class field retains the entire derived subgroup, abstractly $C[q^{j-b}]$. At exponent zero the group is trivial. For different $q$ the resulting quotients are simultaneous on each class group by coprime degrees. In particular, for split poles with $j_q\le e_q$ we have $\prod q^{2j_q}\mid h(Y)h(\operatorname{Hilb}(Y))$, with the indicated two-dimensional quotients on the separate layers.

## 2. The intersection with the entire original torsion at an inert pole

Let $q$ be inert in $M$ and put $K=\mathbf Q_q^{\rm nr}$ in a fixed algebraic closure of $\mathbf Q_q$. Regard $D$ and the original division fields locally under an embedding. Because $B_1$ has good reduction at $q\ne5$ and $M$ is unramified there, $D\subset K$. The good model at $q$ is supersingular. Denote $C_j^{\rm loc}=K(B_1[q^j])$. Then
$$
 C_j^{\rm loc}\cap K(E_{\rm tors})
                 =C_1^{\rm loc}\,K(\mu_{q^j}) .                           \tag{2}
$$
In particular if $q^j\mid t$ and $(q^2-1)d_{q'}\mid t$, retaining $6\mid t$, we have
$$
                    [KYF_{q,j}:KY]=q^{j-1}.                             \tag{3}
$$
This is the ramification index in the indicated local base change. It cannot be reduced further by increasing the original division level. Without the two specified inclusions one still has the lower bound for $6\mid t$.

On the height-two formal group of $B_1$, the linear coefficient of $[q](T)$ is $q$, those in degrees $2,\ldots,q^2-1$ are divisible by $q$, and the degree $q^2$ coefficient is a unit. At nonzero $q$-torsion the parameter has valuation $1/(q^2-1)$. If $0<v(x)<1/(q^2-1)$ then $v([q]x)=q^2v(x)$, as the degree $q^2$ term is uniquely smallest. A point of exact order $q^i$ with $i>1$ must be below this threshold: at or above it its image under $[q]$ has valuation strictly greater than the threshold or is zero, which cannot be that of a point of exact order $q^{i-1}$ by induction. Thus primitive $q^j$-torsion has valuation $1/((q^2-1)q^{2j-2})$. All torsion specializes to zero on the supersingular curve in characteristic $q$. A field of definition over $K$ must therefore have ramification index at least $(q^2-1)q^{2j-2}$, as $v(K^\times)=\mathbf Z$. These valuations can be computed in finite extensions of the complete $\mathbf Q_q$. The inertia action commutes with $\mathcal O_M$ and lies in $(\mathcal O_M/q^j)^\times$, of exactly this order. It follows that $C_j^{\rm loc}/K$ has the full indicated abelian group. Its $q$-primary part has exponent $q^{j-1}$ by the principal unit logarithm in the unramified quadratic order.

For the other side of the intersection let $z$ be the original Tate parameter, of valuation $d_q$, and include the at-most-quadratic twisting field. Over $K$ the full original torsion is contained in the normal field
$$
 U=K(\mu_{q^\infty},\ z^{1/n}\ (n\ge1),\ \sqrt{d_0}),
$$
where $d_0$ is a twisting parameter and compatible radical choices are made. The field $K$ contains all prime-to-$q$ roots of unity. Every finite abelian $q$-extension of $K$ contained in $U$ lies in $K(\mu_{q^\infty})$. Indeed the kernel $A=\operatorname{Gal}(U/K(\mu_{q^\infty}))$ injects as a closed subgroup of $\widehat{\mathbf Z}(1)\times C_2$, by the ratios of the compatible radical conjugates and the sign on $\sqrt{d_0}$. It is abelian. Its pro-$q$ Sylow subgroup embeds in the $q$-coordinate $\mathbf Z_q(1)$, all its other coordinates being trivial. Conjugation on that coordinate by a lift $h$ of a cyclotomic automorphism is multiplication by $\chi_q(h)$, as follows by applying $h$ to the root-of-unity ratios; the scalar twisting character contributes no $q$-part. The map on the cyclotomic quotient is onto $\mathbf Z_q^\times$, as $K$ is unramified and the cyclotomic extensions are totally ramified. Choose $h$ with $\chi_q(h)-1$ a $q$-adic unit. Its commutators with the pro-$q$ subgroup exhaust that subgroup. A map to any finite abelian $q$-group therefore kills it and all the prime-to-$q$ components of $A$ as well. It factors through the cyclotomic quotient, as claimed.

The $q$-primary subfield of the abelian intersection in (2) is now a cyclic cyclotomic $q$-extension of exponent at most $q^{j-1}$. Its order is at most $q^{j-1}$, and its prime-to-$q$ degree is at most $q^2-1$. Conversely $C_1^{\rm loc}$ is in the indicated finite original level by the tame Tate-parameter calculation of the preceding note, and the original Weil pairing supplies $K(\mu_{q^j})$. Both fields are in $C_j^{\rm loc}$; the former has degree $q^2-1$ and the latter contributes its entire $q^{j-1}$-part. The lower degrees meet both upper bounds, proving (2). For the specified $t$ the same lower field is already in $KY$, giving (3). Passing to the maximal unramified field computes the inertia index on completions of the corresponding finite global fields.

## 3. A fixed-curve wild factor attaining the local lower degree

The exact wild obstruction can be supplied by a cyclic field using the fixed curve $B_1$ alone. For an inert $q$ let $A_{q,j}/M$ be the quotient field of $M(B_1[q^j])/M$ cut out by
$$
 x\longmapsto {\rm pr}_q(x/\bar x),\qquad x\in(\mathcal O_M/q^j)^\times ,
$$
where $\operatorname{pr}_q$ projects to the $q$-primary factor of the norm-one group. The global CM image over $M$ is the entire group above because its local inertia at $q$ already is. The formula is onto the cyclic group of order $q^{j-1}$: on the norm-one $q$-subgroup it is squaring, an automorphism. Complex conjugation acts by inversion on the quotient, so $A_{q,j}$ is normal over $\mathbf Q$ and contained in $M^{\rm ab}$. It is unramified away from $q$ over $M$: inertia away from $q$ on $B_1[q^j]$ is finite of order dividing 24 and the quotient is a $q$-group with $q>37$. The unique place of $M$ at $q$ is totally ramified in $A_{q,j}$.

Put $Y_1=YA_{q,j}$ with $t$ as in (3). Then $Y_1F_{q,j}/Y_1$ is unramified everywhere. Over $KY$ the remaining local action in (3) is in norm-one principal units, since the cyclotomic determinant and residual level are already fixed. The projection just displayed detects it injectively by squaring. Thus $A_{q,j}$ supplies exactly the missing degree $q^{j-1}$. Any finite auxiliary extension removing this local ramification after $KY$ must have degree at least $q^{j-1}$, since after unramified base change its compositum must contain $C_j^{\rm loc}KY$. Formula (1) now applies at all depths on $Y_1$ and $\operatorname{Hilb}(Y_1)$. For a finite list of inert poles one may adjoin the product of the corresponding fixed-curve cyclic factors once. Split poles require none.

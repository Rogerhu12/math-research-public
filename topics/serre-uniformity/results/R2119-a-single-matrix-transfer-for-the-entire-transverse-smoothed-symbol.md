# A single matrix transfer and exact vanishing of all transverse smoothed symbols

Use the notation of [the prime-to-$p$ isogeny theorem for the zero-digit symbols](R2119-the-isogeny-identity-and-automatic-vanishing-of-the-entire-shallow-hilbert-test.md). In particular $p>37$, $E/\mathbf Z_p$ has good supersingular reduction in a short equation, and $n>5$ is an auxiliary prime different from $p$. In the notation of Sharifi and Venkatesh (SV), with coefficients in $\mathbf Z[1/30]$, write the basic edge as
$$
       Z_n(P,Q)=\{\theta(P),\theta(Q)\}
                    -\operatorname{Nm}\{\theta'_C(P),\theta'_C(Q)\}.
                                                                    \tag{1}
$$
The norm chooses the cyclic subgroup $C$ of order $n$. In particular
$\operatorname{div}\theta=n^2[O]-[E[n]]$ and $\operatorname{div}\theta'_C=n[C]-[E[n]]$. For $d\ge1$ put $L_d=\mathbf Q_{p^2}(E[p^d])$.

**Theorem (proved).** For any $P_d$ of order $p^d$ and any nonzero $X,Y$ in
$$
                      \mathbf Z P_d+E[p],
$$
the value of $Z_n(X,Y)$ under the $p$-Hilbert symbol of $L_d$ is zero, writing the exponent additively. This holds on every rational good supersingular lift. It applies to the raw value of (1), before any passage to classes modulo boundaries. The assertion concerns the indicated smoothed combination and by itself makes no claim of higher-level vanishing for arbitrary individual pairs of coordinate ratios.

The proof also gives an exact transfer from offsets of order $p^b$ down to level $b$ when the two target points there form a basis. It uses a single matrix of determinant a power of $p$.

## 1. The first-level raw value

We use SV, [*Eisenstein cocycles in motivic cohomology*](https://doi.org/10.1112/S0010437X24007322), Compositio Math. **160** (2024), 2407–2479, with numbering from [arXiv:2011.07241v2](https://arxiv.org/pdf/2011.07241v2). Use the auxiliary level $Y=Y_1(p)_{\mathbf Q}$ and the big cocycle on the square of the universal elliptic curve. No division by the level is used. For the values at the auxiliary point of level $p$ recall that changing that point does not change either theta function with the given coefficients. Indeed the ratio has constant divisor zero on the fibre and is fixed by trace under $[2]$, so is killed by $3$. Both functions are even. In particular a Galois action on the auxiliary point causes no additional scalar in (1). All the $C$ are already defined over $\mathbf Q_{p^2}$ by scalar Frobenius on the good fibre.

At level one use the formal labels $P_v$, $v\in k=\mathbf F_{p^2}$. Denote the exponent of (1) at $P_v,P_w$ by $b(v,w)\in\mathbf F_p$. Inertia gives
$$
            b(uv,uw)=u^{p+1}b(v,w),\qquad u\in k^\times.
$$
The unramified involution fixing the uniformizer $\lambda$ with $\lambda^{p^2-1}=p$ sends $P_v$ to $P_{v^p}$ and acts on $\mu_p$ by inversion, so
$$
                            b(v^p,w^p)=-b(v,w).                     \tag{2}
$$
This uses rationality of the equation and the whole sum over the $C$. In particular it kills the contribution of terms proportional to $v^{p+1}-w^{p+1}$, without assuming that the theta values have zero cyclotomic or valuation component.

Put $\mathfrak d(v,w)=vw^p-v^pw$ and fix the scalar $\Gamma_0$ from §3 of the prime-to-$p$ isogeny theorem. With $\beta$ the Cartier coefficient, the normalization of §4 of that theorem on independent labels is exactly
$$
                        A(v,w)=\frac{\Gamma_0^p}{\beta\mathfrak d(v,w)}
                                             b(v,w) .
$$
Indeed the norm projector fixes the raw edge and the Frobenius subtraction doubles it by (2). Formula (9) there is an identity of functions, before removing the constants. By the proved vanishing of the determinant map $F$ it gives
$$
                  A=\rho A_Z,\qquad Z=X^2Y^{p-1}-X^{p-1}Y^2,\qquad
        A_Z(v,w)=\frac{Z(v,w)-Z(v^p,w^p)}{\mathfrak d(v,w)}           \tag{3}
$$
with $\rho\in\mathbf F_p$. In applying this computation no transcendence assumption on the invariant is needed. The raw calculation uses just theta divisors on the given curve, its cyclic quotients, and their first-level Kummer components. It is also possible to specialize by approximation with transcendental invariants, since the finite torsion sections, the theta values modulo the auxiliary constants, and the Hilbert exponents are continuous locally. More directly the exact relation on this edge follows from the big cocycle by pullback on the regular open as in §2 below.

The big cocycle with the conjugation used there vanishes on $T=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$, so the basic edge $A$ satisfies the exact Manin relation $(1+U+U^2)A=0$, with $U(X,Y)=(Y,-X-Y)$. This also follows by the triangle identity for the three big edges. But direct expansion using $(X+Y)^p=X^p+Y^p$ gives
$$
            (1+U+U^2)Z=3(X^pY-XY^p),\qquad
            (1+U+U^2)A_Z=-6 .
$$
Hence $\rho=0$. This proves $b(v,w)=0$ on every independent pair. The dependent case also vanishes since a reflection fixing the common generating point fixes both labels and inverts $\mu_p$. This proves the first-level assertion, including the possible extra terms of (1).

## 2. A single determinant transfer

On the universal square use the complex and its fixed part $K^{(0)}$ of SV (6.8). By SV Lemma 6.2.1 the residue map on $K_2^{(0)}$ is injective. The definition uses invariance under scalar pushforwards $[r]_*$ for almost all primes $r$. Let $a(v)$ be the endpoint in $K_1^{(0)}$ associated by SV (6.14) to a primitive column $v\in\mathbf Z^2$. We write $e_1,e_2$ for the two standard columns. By SV Lemmas 6.3.1, 6.4.4 and 6.4.5,
$$
              \partial Z_n=a(e_1)-a(e_2),\qquad
         \partial(g^* Z_n)=a(v_1)-a(v_2)
$$
for $g\in\mathrm{SL}_2(\mathbf Z)$ with columns $v_1,v_2$. Endpoints ignore a simultaneous choice of sign for the column because of evenness.

For $m\ge1$ prime to $n$ and an arbitrary integer $a$, put $b=\gcd(m,a)$ and
$$
     \gamma:(X,Y)\longmapsto (mX,Y-aX),\qquad
                   v=\binom{a/b}{m/b}.
$$
Then
$$
                \boxed{\quad\partial(\gamma_* Z_n)
                                  =a(e_1)-a(v).\quad}              \tag{4}
$$
In this formula the integer $a$ in $\gamma$ is separate from the endpoint notation $a(v)$.

We give the endpoint check including noncoprime $m,a$. On a component where the first input equals an $n$-torsion point $R$, the first endpoint is a function $f_R$ of the second input, coming from
$\delta\boxtimes\theta-\operatorname{Nm}(\delta'\boxtimes\theta'_C)$
with $\delta=n^2[O]-[E[n]]$ and $\delta'=n[C]-[E[n]]$. Three properties will be used.
* $f_{uR}=f_R$ for $u$ prime to $n$, since membership in each $C$ is unchanged.
* $f_R$ is invariant under translation by $R$, by the shear invariance in SV Lemma 6.4.4.
* $f_R$ is fixed by pushforward under multiplication by any integer prime to $n$, using the trace property of the theta functions in SV (6.10)–(6.11) and evenness.

These properties may be checked after splitting the torsion over a finite extension of the generic base, since equality of functions with $30$ inverted descends by injectivity for multiplicative groups. The second endpoint has the same description with the two inputs exchanged. On the first endpoint $\gamma$ permutes its torsion labels by $m$ and translates the free coordinate by $-aR$, so it sends that endpoint to itself. For the second choose a second column $(u,w)^t$ completing $v$ to a determinant-one matrix $g$, thus $aw-mu=b$. In the two coordinates on the target given by multiplication of its row by $g$, the composite map is
$$
                     (X,Y)\longmapsto ((m/b)Y,-bX+wY).
$$
On $Y=R$ it permutes the labels by $m/b$ and acts on the free coordinate by multiplication by $-b$ followed by translation by $wR$. The trace property deals with the possibly nontrivial degree $b^2$ on this coordinate, so no degree factor remains. The pushed second endpoint is therefore $g^*a(e_1)=a(v)$, proving (4).

Choose any unimodular path from $e_1$ to $v$ with successive primitive columns of determinant one, changing signs of columns as needed. Such a path is given by the Euclidean algorithm. Let $g_i$ be the matrices of successive columns. Since $\gamma_*$ commutes with scalar pushforwards and every $g_i^* Z_n$ is trace fixed, the residue injection and (4) give the actual identity in $K_2^{(0)}$
$$
                      \boxed{\quad\gamma_* Z_n=\sum_i g_i^* Z_n.\quad} \tag{5}
$$
For parallel endpoints the path may be empty. This calculation uses a single isogeny of the square, without a sum over matrix representatives.

For specialization at a pair $(P,Q)$ of $p$-power torsion with all the indicated inputs nonzero, each symbol on the right is regular. On the left we require the same property for every point of $\gamma^{-1}(P,Q)$. The map is finite étale over characteristic zero, so we may remove the image of the closed exceptional locus for (1), and restrict to the intersection with the regular locus of the right side. On this regular open both sides of (5) lie in motivic $H^2(-,\mathbf Z[1/30](2))$ and agree there by injection into the field group as in SV (6.8). Thus (5) pulls back at the desired actual point. Finite étale base change identifies the specialized left side with transfer from the fibre algebra. This argument includes algebraic invariants, and works equally for the triangle identity used in §1.

## 3. Transfer of the local exponents

For $1\le j<d$ use the map in (4) with $m=p^{d-j}$. Put $P_j=mP_d$, and choose $R\in E[p^j]$ such that $P_j,R$ form a basis. At $(P_j,R)$ all unimodular edges on the right of (5) have independent nonzero inputs. The fibre consists of the pairs
$$
                (X,aX+R),\qquad [m]X=P_j .
$$
Both inputs are nonzero since $R$ is independent of $P_j$. By [the Lubin–Tate action on the good model](R2119-one-fewer-lifting-digit-for-all-transverse-point-field-symbols.md), $L_d/L_j$ has degree $p^{2(d-j)}=m^2$ and its Galois group acts simply transitively on the $m^2$ preimages of $P_j$. In particular the fibre algebra is a single copy of $L_d$, and $\mu_p\subset L_j$. If $h_i(X,Y)$ denotes the Hilbert exponent of (1) over $L_i$, the norm and local invariant formulas give
$$
          h_d(P_d,aP_d+R)=
                      \sum_i h_j\big((P_j,R)g_i\big).              \tag{6}
$$
Indeed after fixing the same primitive root on both sides, the Hilbert map is the norm-residue map followed by the local Brauer invariant. That invariant carries a corestriction to the invariant over the extension field, with no extra factor. Thus (6) is valid even though the fibre degree is divisible by $p$.

Taking $j=1$ proves the claimed vanishing on pairs of this form by §1. Now if one of $X,Y$ in the theorem is primitive, interchange them if necessary and use that one as $P_d$. The other is $aP_d+R$ for a first-level offset. If the offset is a multiple of $P_1$ then both points are scalar multiples of $P_d$. The reflection fixing $P_d$ inverts $\mu_p$ and fixes the evaluated edge, so it is zero. Otherwise (6) applies. If neither is primitive, both points already belong to $L_{d-1}$ and so does the edge, using an auxiliary point of level $p$ there. Its restriction to $L_d$ has zero Hilbert exponent by the degree formula, since $p\mid [L_d:L_{d-1}]$. This proves all cases.

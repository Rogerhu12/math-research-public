# Vélu isogenies, Artin characters and the forty-eight original torus embeddings

Work on the original positive-density ray $q=13\bmod24$, $(73/q)=-1$, with the fixed bad primes excluded. Use the 48 triples $M=A i+B j+D k$ of squared norm 219 and $A>0$, with the old marks $c(M)$ of [R3, §§1–3](../../Astra-ShaPair-c9c9d1e4-20261205/results/R3-the-four-colours-and-original-219-brandt-product.md). We identify their four labels $0,i,j,k$ with $0,1,\omega,\omega^2$ in $\mathbf F_4$, where $\omega^2+\omega+1=0$. The addition is the additive group of $\mathbf F_4$.

For every one of the $q+1$ original lines and every nontrivial character of these four labels, between 8 and 40 of the 48 original $M$'s reverse that character on carrying the line to its $M$-translate. The count holds on **each line**. The corresponding factors in the complete product pair off by an exact formula in $\mathbf F_q^\times$. We give the isogenies, the Artin covers, the formula on all factors and a finite certificate for the bounds. All the transport signs are read with the same point of a fixed finite group. No distribution assumption on the $q+1$ moving lines is necessary.

## The supersingular curve and its normalized isogenies

Let $S:y^2+y=x^3$ over $\mathbf F_4$. Write
$$
 \tau_r(x,y)=(x+r,y+r^2x+\omega),\qquad r\in\{1,\omega,\omega^2\}.
$$
Take $i=\tau_1,\ j=\tau_\omega,\ k=ij=\tau_{\omega^2}$. They square to $[-1](x,y)=(x,y+1)$, and $ji=-ij$. Multiplication of $x$ by $\omega$ cycles the three directions. These give the Hurwitz order with the indicated axes: in the rational Hamilton algebra the cyclic conjugation has unit lifts $\pm(1+i+j+k)/2$, up to choosing its inverse. The algebra is the full rational geometric endomorphism algebra by the dimension bound for an elliptic curve. Adjoining the indicated half-integral unit gives a maximal order. The group law yields $[2](x,y)=(x^4,y^4+1)$, so all these endomorphisms are defined over $\mathbf F_4$ and Frobenius is $-[2]$. See also [Elkies, notes on automorphisms and endomorphisms in characteristics two and three](https://abel.math.harvard.edu/~elkies/M223.24/index.html).

For an odd-order cyclic subgroup $D$, let
$$
 P_D(X)=\prod_{T\in(D-\{O\})/\{\pm1\}}(X+x(T)),\qquad
 \Sigma(D)=\sum_T x(T)\in\mathbf F_4 .
$$
Frobenius preserves $D$. For an individual pair of abscissa $a$, the increments in the normalized Vélu map are
$$
 (x+a)^{-2},\qquad a^2(x+a)^{-2}+(x+a)^{-3}.
$$
Indeed the two addition slopes differ by $1/(x+a)$; substituting both slopes in the group law gives these increments. The quotient equation is $Y^2+Y=X^3+n$, $n=(|D|-1)/2$ in $\mathbf F_2$. This follows from Vélu's coefficients $a'_4=0,a'_6=n$, or by substituting the displayed increments and expanding at the origin. Translation of $Y$ by a constant in $\mathbf F_4$ identifies either quotient equation with $S$, preserving $X$. These are the paired form of Vélu's actual quotient map. [Vélu, C. R. Acad. Sci. Paris 273 (1971), 238–241, formulas (7)–(11)](https://aghitza.github.io/publications/translation-velu.pdf)

For a line $C\subset S[q]$ we have $n=0$ in the coefficient field, and use the displayed map itself, denoted by $\phi_C:S\to S$. Put $t=x/y$. Since $x=t^{-2}+t+O(t^4)$, the increments in $x,y$ start respectively with $\Sigma(C)^2x^{-4}$ and $\Sigma(C)^2x^{-2}$. Consequently
$$
 \phi_C(t)=t+\Sigma(C)^2t^8+O(t^9).                              \tag{1}
$$
In the formal group the difference between $\phi_C$ and the identity has the same order as $\phi_C(t)-t$, since subtraction has a unit first derivative. Its inseparability degree is at least 8. Thus $q+1-\operatorname{Tr}(\phi_C)$ is a multiple of 8. The real coordinate of $\phi_C$ is $3\bmod4$; the Hurwitz coordinates are integers, and its three imaginary coordinates are even by the norm modulo 8. It follows that $\beta_C=-\phi_C$ is the original normalized quaternion of norm $q$ with this kernel. In particular there is no choice of a final curve automorphism in (1).

Write $\beta_C=a+2b i+2c j+2e k$. To compute the coefficient in (1), use $\phi_C-1=[2](-(a+1)/2-b i-c j-e k)$. The formal group law has no quadratic term because $a_1=0$; the scalar multiplication series have no quadratic term, and $\tau_r(t)=t+r^2t^2+O(t^3)$. The parenthesized endomorphism has zero linear term and quadratic coefficient $b+\omega^2 c+\omega e$. The leading term of doubling is $t^4$. Thus the actual label of the original line is
$$
                    h(C)=\Sigma(C)=b+\omega c+\omega^2e.             \tag{2}
$$
This is R3 (5), including the quotient by $(1,1,1)$. The same argument for a prime $73=1\bmod8$ uses $\phi_D=+\beta_D$ and $(a-1)/2$ in place of the preceding scalar. Formula (2) for the 73-lines is unchanged.

For $\ell\in\mathbf F_4^\times$ let $\chi_\ell(v)=(-1)^{\operatorname{Tr}_{4/2}(\ell v)}$. The sign $\chi_\ell(h(C))$ is the product of the Artin signs for $z^2+z=\ell x$ at the closed abscissas of $C^\times/\{\pm1\}$. Equivalently pull back this cover to $S$. If the degree-$f$ Frobenius of an abscissa takes $T$ to $-T$, use the canonical lift $(T,z)\mapsto(-T,z)$ to return to the original fibre before reading the sign. Taking Frobenius twice at such a point would lose that sign. At the origin subtract the Artin–Schreier coboundary of $\sqrt{\ell}/t$ from $\ell x$. The remaining principal part is $\sqrt{\ell}/t$, with Swan conductor 1 and Artin conductor 2. Riemann–Hurwitz gives genus two. In fact setting $Y=y+z^3+z^2+z$ gives the common model
$$
             Y^2+Y=z^5+z,\qquad x=(z^2+z)/\ell .
$$
The other elliptic quotient is $S_\ell:(y+z)^2+(y+z)=x^3+\ell x$, with five points over $\mathbf F_4$. The two elliptic pullbacks give an isogeny from $S\times S_\ell$ to the Jacobian with 2-primary kernel. Indeed the norm back to the source on each diagonal is doubling, and the cross terms vanish since the shared quotient is the rational $x$-line. This retains the entire odd-order torsion.

## The old marks and the actual determinants

Put $U_M=(3M-1)/2$. This is an integral Hurwitz endomorphism of degree $493=17\cdot29$ and trace $-1$. Its restriction to the connected group scheme $S[4]$ satisfies $U_M^2+U_M+1=0$. The old weight on $C$ is
$$
 4\#\{u\in\operatorname{Aut}(S):u^2+u+1=0,\
             \phi_C U_M|_{S[4]}=u\phi_C|_{S[4]}\}-1.                 \tag{3}
$$
Indeed $1/\sqrt{73}=3\bmod8$ for the R3 choice; its conjugation test is exactly the congruence modulo $4\mathcal O$ in (3), since $\phi_C$ is invertible there. On a supersingular curve in characteristic two this means equality of the formal series modulo $t^{16}$, not testing four-torsion geometric points. Two units congruent modulo 4 are equal by the norm bound. Their trace condition singles out precisely the listed order-three units.

Here is also a quick integral way to verify the finite marks. Use $g=1,1+2i,1+2j,1+2k$ and test the eight $u=(-1+s_1i+s_2j+s_3k)/2$, $s_i=\pm1$. Locally at 2, divisibility by 4 in the maximal order is equivalent to $16\mid\operatorname{Nrd}$. Writing $\mathbf v$ for the imaginary vector of $gM\bar g$, expansion of $\operatorname{Nrd}(gU_M-ug)$ gives the congruence $\mathbf s\cdot\mathbf v=9\operatorname{Nrd}(g)\bmod32$. Among the 48 marks the shape $(5,5,13)$ has label zero. For $(1,7,13)$ and $(7,7,11)$ the label is the axis of the largest absolute coordinate. One can test the three displayed triples directly: for $g=1$ the test is the signed sum above; for $g=1+2i$ replace $(A,B,D)$ by $(5A,-3B-4D,4B-3D)$, and use cyclic permutations for the other axes. Independent sign changes give the same test (or conjugate by a coordinate unit and use $c(-M)=c(M)$); the same tests cover axis permutations. Each label occurs twelve times.

Choose the usual split matrix model for the Hamilton algebra on $S[q]$ and a generator of $\mu_q$ giving its determinant as the Weil-pairing logarithm. This is possible since the representation of $\mathcal O/q$ on $S[q]$ is its standard two-dimensional module and the Weil pairing is perfect. Let $v_C$ be a nonzero vector on $C$ and put
$$
 W_M(C)=\log_{\zeta_q} e_q(v_C,Mv_C)\in\mathbf F_q^\times.
$$
The determinant cannot vanish since $(-219/q)=-1$. The row $(X,Y)\mapsto(-Y,X)^{\rm tr}$ sends right multiplication by $M$ to left multiplication by $\bar M=-M$; the left kernel of the R3 generator is sent to the kernel of its conjugate, with the identical label. Thus $F_M(X,Y)=-W_M(C)$ in these coordinates. Changing the common pairing generator or the vector $v_C$ multiplies all 48 factors on that line by the same scalar. Their exponents sum to zero. In particular this realizes the **exact** complete product as
$$
 \mathcal B_q=\prod_{\ell\ne0}\ \prod_M\ \prod_C
       W_M(C)^{\chi_\ell(c(M))\chi_\ell(\Sigma(C))}.                 \tag{4}
$$
Equations (2)–(4) use the same curve and the two factors of its group scheme $S[4q]$.

## Transport through the fixed kernels

For any of the 48 marks let $D_M=\ker M$. If $C'=MC$, the factorization of $\phi_{C'}M$ through $\phi_C$ gives a genuine separable endomorphism $M_C$ of degree 219 with kernel $\phi_CD_M$; applying the construction to $C'$ gives $M_{C'}=-\overline{M_C}$. In fact $M^2=-219$ and $M^2C=C$. The differential of $M$ is 1 as all three imaginary coordinates are odd. Its abscissa map therefore has the form
$$
       x(MT)=x(T)+r_M+\left(P'_{D_M}/P_{D_M}\right)^2(x(T))
$$
for a constant $r_M$. This follows by composing the normalized Vélu map with the origin-preserving isomorphism to $S$; differential one forces the abscissa multiplier to be one. The even number $(q-1)/2$ kills $r_M$ on summing over $C$. Interchanging the two abscissa sums in the paired Vélu formula proves the exact identity
$$
 \begin{split}
 d_M(C)&=\Sigma(MC)+\Sigma(C)\\
       &=\sum_{T\in C^\times/\pm}
                 \left(P'_{D_M}/P_{D_M}\right)^2(x(T))
          =\Sigma(\ker M_C)+\Sigma(D_M).                              \tag{5}
 \end{split}
$$
All evaluations are disjoint on the indicated ray. Thus the reversal of $\chi_\ell$ is an Artin symbol of the fixed rational function $\sqrt{\ell}\,P'_{D_M}/P_{D_M}$ on the original abscissa orbit. The square can be removed in this last assertion by invariance of the absolute trace under squaring. Equivalently, the two abscissa sums before squaring are the logarithmic derivative at $Z=0$ of $\operatorname{Res}_X(P_C(X),P_{D_M}(X+Z))$.

These fixed data retain the old torus labels. Write $D_M=A_M\oplus B_M$ for its lines at 3 and 73. Every primitive 219-abscissa occurs in only one of the 48 kernels. Indeed kernels that coincide give $N=uM$ for some Hurwitz unit $u$. Purity forces the imaginary part of $u$ to be perpendicular to the odd triple of $M$. No one coordinate vanishes and no signed sum of its three coordinates vanishes, leaving only $\pm1$. For the product of the twelve kernel polynomials in each old label, the logarithmic derivative has 1300 simple poles: 864 primitive abscissas, 432 of order 73 and four of order 3. In the product of all 48 the order-3 poles cancel, 864 order-73 poles survive, and all 3456 primitive abscissas survive. The small incidence counts are verified below. Each individual reduced Artin function has its own primitive simple poles, so no nonempty binary sum of these 48 functions with the same nonzero scalar is a geometric Artin–Schreier coboundary.

For any lines $A\subset S[3]$, $B\subset S[73]$ the only required kernel sum is
$$
                 \Sigma(A\oplus B)=s(B)+x(g_B A),\qquad
             s(B)=\Sigma(B),\quad g_B=\phi_B.                          \tag{6}
$$
Here $x(A)$ means the abscissa of either nonzero point on the line. For a proof, compose the normalized degree-73 Vélu map with the degree-3 Vélu map for $g_B A$. The first abscissa has expansion $x+s(B)^2x^{-4}+O(x^{-6})$, and the second adds $(x+x(g_B A))^{-2}$. The $x^{-4}$ coefficient in the composite is the square of the claimed quantity. It is the same coefficient as in the single quotient by $A\oplus B$, since two resulting identifications with $S$ of differential one differ in abscissa only by a constant. Alternatively this follows directly by summing the paired formulas on the three cosets of $B$.

Identify $S[3]$ using the basis $(0,0),i(0,0)$. The abscissas at slopes $0,1,2,\infty$ are $1,\omega,\omega^2,0$, and the matrices of $i,j$ are respectively
$\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$,
$\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)$.
At 73 choose the matrix model with $i=\operatorname{diag}(27,-27)$ and $j=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. The determinant of $\phi_C$ on each two-dimensional module is $q$, by the Weil pairing. On the ray in question its projective residue $g=(g_3,g_{73})$ therefore belongs to
$$
       \mathrm{PSL}_2(\mathbf F_3)\ \times\
       \bigl(\mathrm{PGL}_2(\mathbf F_{73})-\mathrm{PSL}_2(\mathbf F_{73})\bigr).
$$
If $K(A,B)$ denotes the right side of (6), then **simultaneously for all 48** we have
$$
       d_M(C)=K(g_3A_M,g_{73}B_M)+K(A_M,B_M).                        \tag{7}
$$
Thus $g$ only transports fixed points and 74 fixed isogenies suffice for every $q$. The finite bound in the opening paragraph follows by computing the three sign counts from (7) on the entire indicated product. In each character's histogram there are eight group elements at each endpoint 8 and 40, and 269600 at the central value 24. These frequencies count the ambient finite product. The per-line bound uses only membership in that product.

Here is the effect on the actual multiplicative factors. For each $M$, $C\leftrightarrow C'=MC$ has no fixed lines. Fix a choice of $v_C$ on each line once for the whole product, and write $Mv_C=k_{M,C}v_{C'}$. The Weil multiplier is 219, so $W_M(C')=219 W_M(C)/k_{M,C}^2$. Pick either representative of each two-element orbit. In (4), its two original factors are the following single factor, with exponent $\chi_\ell(c(M))\chi_\ell(\Sigma(C))$:
$$
 \begin{cases}
          k_{M,C}^2/219,&\chi_\ell(d_M(C))=-1,\$$2pt]
          219 W_M(C)^2/k_{M,C}^2,&\chi_\ell(d_M(C))=+1 .
 \end{cases}                                                         \tag{8}
$$
This includes the original scale on every surviving factor. The finite calculation forces both possibilities to occur for every row. Formula (8) leaves the product over the positively transported Weil readings and the indicated scalar factors to be evaluated. It gives no unbounded odd-primary order for $\mathcal B_q$.

## Finite certificate

The following Python 3 code uses $1,2,3$ for $1,\omega,\omega^2$, with bitwise XOR for addition. Slopes are $(z,1)$ and the final index denotes $(1,0)$.

~~~python
from collections import Counter
from itertools import product

def act(mat, z, p):
    a,b,c,d = mat
    u,v = (1,0) if z == p else (z,1)
    x,y = (a*u+b*v)%p, (c*u+d*v)%p
    if y:
        return (x*pow(y,-1,p))%p
    return p if x else -1

def matrix(g,p):
    a,b,c,d = g
    if p == 3:
        return (a+c-d,-b+c+d,b+c+d,a-c+d)
    return (a+27*b,-c-27*d,c-27*d,a-27*b)

def kernel(g,p):
    mat = matrix(g,p)
    return next(t for t in range(p+1) if act(mat,t,p) == -1)

rows = []
for a,b,d in product(range(1,15),range(-14,15),range(-14,15)):
    if a*a+b*b+d*d != 219:
        continue
    axes = [abs(a),abs(b),abs(d)]
    label = 0 if sorted(axes) == [5,5,13] else 1+axes.index(max(axes))
    m = (0,a,b,d)
    rows.append((label,kernel(m,3),kernel(m,73)))

assert len(rows) == 48
for h in range(4):
    r = [(a,b) for label,a,b in rows if label == h]
    assert sorted(Counter(a for a,b in r).values()) == [3]*4
    assert len(set(b for a,b in r)) == 12
assert Counter(Counter(b for _,a,b in rows).values()) == {1:24,2:12}
assert len(set((a,b) for _,a,b in rows)) == 48

fixed = {}
for a,b,c,d in product(range(-7,9,4),range(-8,9,2),
                       range(-8,9,2),range(-8,9,2)):
    if a*a+b*b+c*c+d*d == 73:
        g = (a,b,c,d)
        s = (b//2%2) ^ (2*(c//2%2)) ^ (3*(d//2%2))
        fixed[kernel(g,73)] = (s,matrix(g,3))
assert len(fixed) == 74
abel = (1,2,3,0)
def K(a,b):
    s,g = fixed[b]
    return s ^ abel[act(g,a,3)]
assert all(Counter(K(a,b) for label,a,b in rows if label == h)
           == {0:3,1:3,2:3,3:3} for h in range(4))

def matrices(p, want_square):
    squares = {j*j%p for j in range(1,p)}
    for a in (1,0):
        for b in (range(p) if a else (1,)):
            for c,d in product(range(p),repeat=2):
                det = (a*d-b*c)%p
                if det and (det in squares) == want_square:
                    yield (a,b,c,d)

# Precompute the twelve small actions and all 74 possible large images.
look = []
for g in matrices(3,True):
    look.append([[K(act(g,a,3),j)^K(a,b) for j in range(74)]
                 for _,a,b in rows])
assert len(look) == 12
old73 = [b for _,a,b in rows]
hist = [Counter(),Counter(),Counter()]
for mat in matrices(73,False):
    images = {b:act(mat,b,73) for b in set(old73)}
    tgt = [images[b] for b in old73]
    for table in look:
        counts = Counter(row[t] for row,t in zip(table,tgt))
        for j,(a,b) in enumerate(((2,3),(1,2),(1,3))):
            hist[j][counts[a]+counts[b]] += 1
assert hist[0] == hist[1] == hist[2]
D = hist[0]
assert (min(D),max(D),D[8],D[40],D[24],sum(D.values())) == (
        8,40,8,8,269600,2333664)
~~~

The standalone finite certificate is [r124-velu-artin-transport-certificate.py](../scripts/r124-velu-artin-transport-certificate.py). The complete ambient enumeration was also independently reconstructed in JavaScript, with the same three histograms and endpoints. Root separately checked the quaternion normalization, connected-four-torsion test, every scalar in (8), and the primary Vélu formulas.

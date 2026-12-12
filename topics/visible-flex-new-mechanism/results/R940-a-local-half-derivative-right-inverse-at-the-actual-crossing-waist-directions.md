# Crossing asymptotic directions give a local right inverse at the actual diagonal waist

**Proved.** Simultaneous linearization with a free common metric has a right inverse on a small open patch even at a particular failure of principal symbol surjectivity. Two positions can have a common asymptotic line there. A Poisson bracket replaces pointwise inversion and costs half a derivative. This works simultaneously for all five or all nine of the exact waist germs already used in the closed-disk estimates. It works for the local analytic germs from the seventeen-position input too. It does not address the continuum of times or assert that the whole closed sphere has the required bracket property.

## Local statement

Let $F_i$ be a finite family of smooth immersed patches in the same two material coordinates, with metrics $g_i$ and signed second forms $S_i$ chosen so normal variation by $w_i$ contributes $2w_i S_i$. Consider
$$
 \mathcal L_i(V,w,h)=\mathcal L_{V_i}g_i+2w_iS_i-h .
$$
Here $V_i$ is a tangent vector field, $w_i$ a scalar and $h$ one symmetric tensor shared by all positions. Use a fixed Euclidean coordinate norm and rotation $J_0$ by a quarter turn. For $\xi\ne0$ put
$$
 v=J_0\xi/|\xi|,\qquad p_i=|\xi|\,S_i(v,v).
$$
At the point in question assume that for each $\xi\ne0$ there are at most two vanishing $p_i$. When two vanish require $\{p_i,p_j\}\ne0$. Multiplying a principal symbol by a smooth nonzero factor leaves this last test unchanged at simultaneous zeros. These are local hypotheses on the given positions.

There is a smaller neighborhood where arbitrary smooth symmetric tensor errors on a slightly larger neighborhood can be solved for by a linear right inverse. For every $s\ge0$ in half-integer steps the solution satisfies
$$
 \sum_i\big(\|V_i\|_{H^{s+1/2}}+\|w_i\|_{H^{s-1/2}}\big)
       +\|h\|_{H^{s-1/2}}\le C_s\sum_i\|f_i\|_{H^s}.             \tag{1}
$$
One can take the right side after multiplication by a fixed cutoff supported in the larger patch and equal to one on the smaller one. No vanishing boundary data are imposed. The estimate concerns an interior right inverse. It cannot by itself be used to glue solutions by cutting off the output.

## Local energy estimate

Extend coefficients smoothly to a flat auxiliary torus, keeping their values on a neighborhood of the point. Let $\Lambda=(1-\Delta)^{1/2}$. Form the first-order matrix $A$ by replacing $w,h$ by $\Lambda w,\Lambda h$ in the displayed operator. All adjoints below use fixed Euclidean components and Lebesgue measure. We use the scalar and matrix symbol calculus of Michael Taylor, [*Pseudodifferential Operators*, Four Lectures at MSRI, 2008](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/msripde.pdf), Part I §§2–4,7–8. We include the energy and regularity arguments.

In the principal symbol, the two tangent columns at each position span all forms with zero value on $(v,v)$. Indeed these columns give $\xi\otimes z+z\otimes\xi$ up to the factor $i$, with arbitrary $z$ since $g_i$ is invertible. After eliminating these components the remaining rows have one diagonal column $2p_i$ each and the same scalar functional $-|\xi|h(v,v)$ in every row. The other two common columns can be made zero in these rows by a smooth basis change. With no more than one zero there is a smooth full row pivot locally. Near a double zero eliminate every other row and use the common column to eliminate one more. Subtracting the two exceptional rows leaves a single row with entries $2p_i,-2p_j$. All changes here are by smooth homogeneous degree-zero invertible matrices, with pivot blocks taken as $|\xi|$ times identities. For instance the common pivot row can be cleared in the normal columns using the ratios $2p_\ell/|\xi|$ and the other nonzero diagonal pivots.

Quantize these basis changes microlocally. Errors are order zero and hence bounded in $L^2$. On the adjoint side, all but one component have a first-order elliptic estimate. For the last component $u$ one controls the two scalar operators $P,Q$ with symbols $p_i,p_j$. They may be made selfadjoint up to order-zero changes. In a smaller cone the real principal symbol of $\pm i[P,Q]$ is strictly positive of order one for a choice of sign. On a microlocalization to this cone factor its positive principal symbol as the square of an elliptic symbol of order $1/2$. Thus
$$
 c\|u\|_{H^{1/2}}^2
 \le |\langle i[P,Q]u,u\rangle|+C\|u\|_2^2
 \le \|Pu\|_2^2+\|Qu\|_2^2+C\|u\|_2^2 .
$$
In this localized inequality the order-zero remainder and separated-cutoff errors are bounded by the squared $L^2$ norm of the original input. Equivalently insert a slightly larger cutoff equal to one on the microsupport, quantize the square root there and use its elliptic inverse on the smaller support. The principal square cancels and the remaining operator has order zero there. The same localized inverse argument applies to the matrix basis changes. A finite conic cover exists by compactness of the unit covectors at the point and these estimates persist on a common neighborhood. Commuting a cutoff through $A^*$ costs order zero. Summing gives for a spatial cutoff $\psi$ equal to one near the point
$$
 \|\psi T\|_{H^{1/2}}\le C(\|A^*T\|_2+\|T\|_2).                \tag{2}
$$

## Removing any kernel locally and solving

Add auxiliary output columns $\chi\Lambda$ to $A$ where $\chi$ vanishes near the point and equals one outside a small ball where $\psi=1$. Write $P T=(A^*T,\Lambda(\chi T))$ for the augmented adjoint. From (2) and ellipticity outside that ball we have
$$
                  \|T\|_{H^{1/2}}\le C(\|PT\|_2+\|T\|_2).
$$
For a sufficiently small ball the kernel in the graph completion of smooth inputs is zero. Otherwise take balls shrinking to the point and normalized elements of their respective kernels. Each satisfies $A^*T=0$, $\chi T=0$ and is supported in its ball. Equation (2), whose constant is independent of the small ball, bounds them in $H^{1/2}$. Compactness in $L^2$ gives a norm-one limit supported at a single point, impossible. For the chosen fixed $\chi$, compactness now removes the $L^2$ term by the same contradiction argument in the graph completion. The completion embeds in distributions with the indicated value of $P$ because $P$ is closed in its maximal distributional domain.

Solve $P^*PT=f$ weakly by the coercive form $\langle PT,PT'\rangle$, using a cutoff of $f$ as in the statement. Then $T\in H^{1/2}$ and $PT\in L^2$, bounded by $C\|f\|_{H^{-1/2}}$. The following gives regularity with the claimed loss. For $a=1/2,1,3/2,\ldots$ use a selfadjoint scalar Fourier multiplier $J_\delta=\Lambda^a\exp(-\delta\Lambda)$ on every component. Uniformly for $\delta>0$ the first and second commutators $[P,J_\delta]$, $[[P,J_\delta],J_\delta]$ have orders $a,2a-1$ respectively. This follows from the product rule for symbols, since the multiplier is scalar and its symbols are uniformly bounded in order $a$. The identity
$$
 \|PJ_\delta T\|_2^2=\operatorname{Re}\langle f,J_\delta^2T\rangle+
 \|[P,J_\delta]T\|_2^2-
 \operatorname{Re}\langle PT,[[P,J_\delta],J_\delta]T\rangle
$$
follows by expansion and the weak equation. The last two terms are bounded in absolute value by $C_a\|T\|_{H^a}^2$ by pairing $H^{a-1}$ with $H^{1-a}$. The first is bounded by $C\|f\|_{H^{a-1/2}}\|J_\delta T\|_{H^{1/2}}$. Apply coercivity, absorb and pass to the limit. This gives $T\in H^{a+1/2}$ and $PT\in H^a$ by induction, using the first commutator once more. The components $A^*T$ give the solution after applying $\Lambda$ to the normal and common components. The auxiliary columns vanish on the smaller neighborhood. This proves (1) and smoothness for smooth input. In particular the auxiliary operator required no boundary condition on the actual surfaces.

## The crossings at the prescribed waist

Use the local analytic exact immersions for the central metric at the equator, expressed in common Fermi coordinates $s=\sigma C\phi$ on the waist and inward unit distance $r$. At $r=0$ the metric has Euclidean components and zero first derivatives since the planar waist is geodesic and arclength parametrized. Write
$$
 S_i=\begin{pmatrix} k_i&h_i\\ h_i&l_i\end{pmatrix},\qquad
 k_i=q_i/(\sigma C),\quad h_i=0,\quad l_i=K/k_i,\quad
 K=J/\sigma^2 .
$$
The formulas for $k_i,h_i,l_i$ here are waist traces. The [prescribed analytic germ](./R940-the-sign-changing-waist-has-a-uniform-exact-annulus-for-the-prescribed-central-disk-metric.md) can be taken on both sides locally by analytic continuation of the upper germ, using $k_i\ne0$. This proof concerns those smooth germs. It makes no higher regularity assumption on the reflected $C^2$ join.

At $\phi=\pi/4$ an independent position and its time reflection have the same $k$. Suppose $K<0$, their difference derivative $D=\partial_s(k_i-k_j)$ is nonzero and the other independent turns differ from theirs. The common null lines are generated by $v_0=(\beta,1)$, $\beta=\pm\sqrt{-K}/k$. Write $\Delta$ for the difference between the two forms. On the waist $\partial_s\Delta h=0$ and $\partial_s\Delta l=\beta^2D$ at the point. By Codazzi, $\partial_r\Delta k=0$ and $\partial_r\Delta h=\beta^2D$. Differentiating Gauss gives $\partial_r\Delta l=0$, since $K_r$ is common. Consequently
$$
   \partial_{v_0}\big[(S_i-S_j)(v_0,v_0)\big]=4\beta^3D\ne0       \tag{3}
$$
with the vector held fixed in these coordinates. At a common characteristic the two $\xi$ derivatives of the symbols agree and are a nonzero multiple of $v_0$. Indeed $S_i v_0$ is nonzero and perpendicular to $v_0$, and differentiating $J_0\xi$ rotates back by a quarter turn. The Poisson bracket is therefore a nonzero multiple of (3). At this point each null line belongs only to the corresponding reflected pair because the independent positive turns are distinct. The middle disk alone has each of its two lines. Thus (1) applies to the simultaneous family, with no removal of an exceptional longitude or characteristic cone.

## Reproduction on the actual controls

The data for this test are the exact binary64 entries from the following generators. Use the scale and turn convention of the [five disks](./R940-five-full-thick-spheres-with-one-center-metric-at-49-5-ppm.md) and [nine disks](./R940-nine-whole-thick-disks-at-499-ppm-and-their-exact-common-waist-motion.md).

* Five positions use [script](https://github.com/Rogerhu12/math-research-public/blob/f1519b64f508e3e3afaa2184675f8a6c90ae713e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f1519b64f508e3e3afaa2184675f8a6c90ae713e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48924537590, archive 16597598153 SHA-256 a3ebb4fb0a46a86af667f82e0815cf944d053fb2e5a916adfabdd909cf167c8d, pivot-1.npz.
* Nine positions use [script](https://github.com/Rogerhu12/math-research-public/blob/a046a9aa1dfd3c1018f20656a0311591f7bb85b5/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a046a9aa1dfd3c1018f20656a0311591f7bb85b5/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48923701320, archive 16597482992 SHA-256 ba7284d771701f643829c8dfe27190f310b0ea989d9562824705db894afaba87, pivot-4.npz.
* Seventeen positions use [script](https://github.com/Rogerhu12/math-research-public/blob/eb0f8d5d9d1c2079766b7ba762477e2dd6704178/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/eb0f8d5d9d1c2079766b7ba762477e2dd6704178/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48932042987, archive 16600086573 SHA-256 fad7e5d01e0619bb986432f6276e5362b39d607fcd2115370d8d4a848a382ea7, pivot-3.npz. The further independent blocks are 2,6,11,16, each with twelve free turns. Only a neighborhood of the diagonal is used. There the turns are positive and the central metric is analytic by its first-span formula. The vanishing mixed entry, vertical radial speed and common waist acceleration law give exactly the initial data above. The germ follows by solving Gauss for $l=(K+h^2)/k$ and Codazzi for $k_r,h_r$ on the analytic upper side. This uses no global bound for this output.

At the diagonal $q=1+\sum_{j\ {\rm even}}(-1)^{j/2}w_j$. Its derivative difference with its quarter reflection in the angle variable is $d=-4\sum_{j\ {\rm odd}} j(-1)^{(j-1)/2}w_j$. Thus $D=d/(\sigma C)^2$. Here are the **floors after multiplying by one million**. Separation is over distinct independent blocks including the middle, the last column over the noncentral independent blocks only.

|positions|$-J$|minimum $q$|minimum separation|minimum absolute $d$|
|---:|---:|---:|---:|---:|
|5|430925|574666|105867|3806943|
|9|713312|522664|3282|8374113|
|17|444998|433360|5978|2621544|

The following script checks the input digests and computes these four integers with rational arithmetic.

```python
# Usage: python verify.py pivot-1.npz pivot-4.npz pivot-3.npz
from fractions import Fraction as Q
from pathlib import Path
import numpy as np, hashlib, sys
def table(file,digest,ids):
    assert hashlib.sha256(Path(file).read_bytes()).hexdigest()==digest
    data=np.load(file,allow_pickle=False)
    x=[Q(float(a)) for a in data["x"]]
    def take(n):
        nonlocal x
        q,x=x[:n],x[n:]
        assert len(q)==n
        return q
    take(1)
    J=sum((-1)**i*t for i,t in enumerate(take(8)))
    take(1)
    c=[Q(0)]*12
    c[1::2]=take(6)
    take(1+41*42)
    w={18:c}
    for i in ids:
        w[i]=take(12) if i!=9 else [Q(float(data["rows"][9,0]))]+take(11)
        take(2+41*84)
    assert not x
    q={i:1+sum((-1)**(j//2)*a for j,a in enumerate(u,1) if j%2==0)
        for i,u in w.items()}
    d={i:-4*sum(j*(-1)**(j//2)*a for j,a in enumerate(w[i],1) if j%2)
        for i in ids}
    sep=min(abs(a-b) for i,a in q.items() for j,b in q.items() if i<j)
    result=[-J,min(q.values()),sep,min(map(abs,d.values()))]
    assert all(t>0 for t in result)
    print(len(ids)*2+1,*[int(t*10**6) for t in result])
table(sys.argv[1],"7442f440f3364199756dea97867fc3c75685aedf8080d0a3b83676fd350e55ac",[0,9])
table(sys.argv[2],"0c6abc4ad551e2c1bd25681901cd5465aa415f6798281731481a9661becf136c",[0,9,14,4])
table(sys.argv[3],"3ad625aa350f0408b60da92c38245fff10f91a4bc0d835a37107c69ffc2c0f6a",[0,9,14,4,2,6,11,16])
```

This controls a local simultaneous linear equation with the metric among the unknowns. It does not solve the equation with the metric held fixed. For a continuous clock several different times can have the same line, and uniform estimates on time derivatives, global solvability, nonlinear convergence and the physical tests remain open.
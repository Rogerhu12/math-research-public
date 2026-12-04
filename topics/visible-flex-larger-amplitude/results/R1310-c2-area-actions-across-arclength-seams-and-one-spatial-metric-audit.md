# R1310 — C² area-circle actions across true arclength seams and a single whole-surface error for all phases

**Proved.** This is a constructive regularity and all-time metric lemma for one actual closed surface. It does not solve the remaining shoulder equations or supply a change of the unregistered image.

## 1. Hypotheses and construction

Let $X:M\to\mathbb R^3$ be a $C^2$ embedding of a material sphere. Away from its poles use the cylinder coordinates $(s,u)\in(s_-,s_+)\times\mathbb R/(2\pi\mathbb Z)$. Assume:

1. $X$ is $C^3$ up to the boundary on each of finitely many closed meridional strips. The two one-sided formulas have the same full $C^2$ traces at their common latitude. Piecewise smoother formulas are allowed.
2. The actual meridians have unit speed, $E=|X_s|^2=1$, on every strip. At each latitude where a third derivative may jump, $F=\langle X_s,X_u\rangle=0$.
3. On an actual collar of each pole the induced metric is $ds^2+r(s)^2du^2$. Here $u$ is the usual angle of a genuine material polar chart; the physical polar surface need not be a surface of revolution.

Put
$$
G=|X_u|^2,\qquad a=\sqrt{G-F^2}>0,\qquad
\bar a(s)=\frac1{2\pi}\int_0^{2\pi}a(s,v)\,dv,
$$
and, on the universal angular cover,
$$
\Theta(s,u)=\frac1{\bar a(s)}\int_0^u a(s,v)\,dv.
$$
Define
$$
\Phi_\tau(s,u)=
\left(s,\Theta(s,\cdot)^{-1}\bigl(\Theta(s,u)+\tau\bigr)\right).
\tag{1}
$$
Then $\Phi$ is a jointly $C^2$, $2\pi$-periodic circle action on the entire sphere, including the actual seams and poles. Its maps are diffeomorphisms. The embeddings $X_\tau=X\circ\Phi_\tau$ depend continuously on $\tau$ in the strong $C^2$ topology.

## 2. Why the actual area density is C²

The issue is not resolved by simply saying that $X$ is $C^2$: a general induced area density need only be $C^1$. Unit speed and the orthogonal seam remove exactly the potentially discontinuous term.

Since the $C^2$ traces match, the values of $X_u,X_{su},X_{uu},X_{ss}$ on a seam are common functions of $u$. The one-sided $C^3$ regularity lets us differentiate these common trace functions tangentially. In particular $X_{ssu},X_{suu},X_{uuu}$ have matching one-sided traces. Hence
$$
G_{ss}=2|X_{su}|^2+2\langle X_u,X_{ssu}\rangle,
$$
$$
G_{su}=2\langle X_{uu},X_{su}\rangle
       +2\langle X_u,X_{suu}\rangle,\qquad
G_{uu}=2|X_{uu}|^2+2\langle X_u,X_{uuu}\rangle
$$
match across the seam, and $G$ is $C^2$.

The function $F$ is globally $C^1$, piecewise $C^2$, with bounded one-sided second derivatives. For $i,j\in\{s,u\}$,
$$
\partial_{ij}(F^2)=2F_iF_j+2F F_{ij}.
$$
The first term has matching traces. The second tends to zero at the seam because $F=0$ there. Consequently $F^2$, then $G-F^2$, and finally its positive square root $a$, are $C^2$ across every nonpolar seam. No equality of the third normal derivatives is needed.

Integration gives $C^2$ functions $\bar a,\Theta$, and
$\Theta_u=a/\bar a>0$. Also
$\Theta(s,u+2\pi)=\Theta(s,u)+2\pi$.
The parameter-dependent inverse function theorem therefore gives the global circle inverse in (1) as a $C^2$ map. On either actual polar collar, $a=r(s)=\bar a(s)$, so $\Theta=u$ exactly. Formula (1) is ordinary angular rotation in its genuine Cartesian material polar chart and thus extends through the pole. Composition proves joint $C^2$ regularity of $X_\tau$. Compactness of $M$ makes all spatial derivatives through order two uniformly continuous in $\tau$, which proves the stated strong topology assertion.

## 3. Four genuine material quadrants

If the actual density has the two meridional symmetries
$$
a(s,-u)=a(s,u)=a(s,\pi-u),
$$
all four quadrant integrals are equal. Thus
$\Theta(s,k\pi/2)=k\pi/2$, and the actual phase $\tau=\pi/2$ cyclically permutes the four cardinal material labels on every latitude. In this symmetric case one may use
$$
\Theta(s,u)=\frac{\pi}{2}
 \frac{\int_0^u a(s,v)\,dv}{\int_0^{\pi/2}a(s,v)\,dv}
$$
on a quadrant and extend it periodically. Without those symmetries the whole-circle normalization in Section 1 is the required formula.

This pays the phase hypothesis of the existing mirrored-eight-point estimate in [R1243](R1243-an-oblique-spherical-spindle-disk-on-a-thick-nonconvex-closed-comparison.md). It does not by itself pay that estimate's actual mark coordinates or the whole diameter bound.

## 4. A fixed metric and the exact all-time supremum

Let $I=X^*e$. Define one positive-definite $C^1$ reference tensor
$$
\bar g=\frac1{2\pi}\int_0^{2\pi}\Phi_\tau^*I\,d\tau.
\tag{2}
$$
The regularity claimed here is $C^1$; the hypotheses do not imply a smooth metric. Positivity follows pointwise because every integrand is positive definite. The circle group law and a change of integration variable prove
$\Phi_\sigma^*\bar g=\bar g$.

For each $\sigma$, $d\Phi_\sigma$ is an isometry between the tangent spaces equipped with $\bar g$. Therefore the relative eigenvalues at $p$ of
$
\Phi_\sigma^*I-\bar g=\Phi_\sigma^*(I-\bar g)
$
equal the relative eigenvalues of $I-\bar g$ at $\Phi_\sigma(p)$. Surjectivity gives the exact identity
$$
\sup_{p\in M}
 \left\|\bar g^{-1/2}(\Phi_\sigma^*I-\bar g)\bar g^{-1/2}\right\|_{\rm op}
=
\sup_{p\in M}
 \left\|\bar g^{-1/2}(I-\bar g)\bar g^{-1/2}\right\|_{\rm op}
\tag{3}
$$
for **every** $\sigma$. In $(s,\Theta)$ coordinates, (2) is simply the angular average of the actual full $2\times2$ metric matrix, including its mixed entry. This is a continuous integral identity, not an assertion that an arbitrary discrete average is exact.

If the right side of (3) is certified at most $\epsilon$, the same fixed $\bar g$ has that error on the whole surface at all phases. Also $X_\sigma(M)=X(M)$, so embedding, diameter and reach are the same at all phases. These conclusions follow from the actual action, without a separate temporal sample argument.

For subsequent fixed-input refinement, the chosen $X$, material chart, phase interval and representation of $\bar g$ must be held fixed. Redesigning the surface or rechoosing (2) after each design step is a search, not the refinement required by the topic.

## 5. What fixed-latitude area reparametrization cannot replace

Suppose in addition $F(s,0)=0$ on a meridional symmetry line. Write $W=\Theta_u=a/\bar a$, $V=\Theta_s$. The actual metric in $(s,\Theta)$ has
$$
C=I_{\Theta\Theta}
 =\bar a^2\left(1+\frac{F^2}{a^2}\right),\qquad
B=I_{s\Theta}=\frac F W-VC,\qquad \det I=\bar a^2.
$$
If this particular action is an exact isometry, $B,C$ are independent of $\Theta$. At $u=0$, $C=\bar a^2$; hence $F=0$ everywhere. Further, $\Theta(s,0)=0$ implies $V(s,0)=0$, so $B=0$ everywhere and $V=0$. Since $\Theta=u$ on the real polar collar, it follows that $\Theta=u$ throughout, and $G=\bar a(s)^2$ is already radial in the native coordinates. The converse is immediate.

Thus the hard unit-speed gauge is compatible with genuine rotational solutions, while the full moving world must still solve its remaining native mixed and angular metric equations. A frozen nonrotational shoulder is not made exactly rotational by normalization alone. Formula (3) can certify all-time *approximate* error after that actual spatial field has been computed.

Finally the family in this lemma has $\delta_{\rm E}=0$, because its image is fixed. A noncongruent image-changing attachment must separately preserve the same metric, actual $C^2$ seams and whole reach. No completion of the topic is claimed.

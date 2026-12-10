# Common flat continuations of both moving rims of the smooth pinned annuli

Use the [original spatially closed physical two-turn annulus](R634-closing-the-spatial-period-on-the-physical-two-turn-annulus.md) and the [independent open-patch families](R634-independent-rigid-motions-on-open-patches-of-the-true-two-turn-annulus.md) on its unchanged negative region. There is one enlarged compact annulus and one enlarged metric on which this same family extends as a continuous family of $C^2$ exact isometric embeddings. Each true root is now strictly in the interior, with a genuinely flat collar on the exterior side of a positive parameter-independent width. The shape immediately outside is constructed from the actual moving rim for every parameter, including the nonanalytic pinned middle inputs. The extension chooses the metric outside the two turns. It does not claim the R607 positive wings are solved.

## The common exterior and its two sets of rulings

Work at either true root and let $y$ be meridian arclength increasing outward from the old compact annulus, with root value $y=0$. Put $a=w(0)>0$ and $\mu=w_y(0)$. On the new side prescribe
$$
 g=dy^2+(a+\mu y)^2d\theta^2 .
$$
It is flat. Its metric and first two derivatives agree at the join with the original warped metric, since $w_{yy}=-Kw=0$ at the true root. It is fixed for the entire family.

Let $\Gamma(\theta)$ denote a member's true spatial rim, $T=\Gamma'/a$, $C$ the outward unit meridian and $N$ its original oriented unit normal. All derivatives marked by a prime are in the original angular coordinate. Write $q=II(T,T)\ne0$, $m=-II(C,T)/q$. The shape form has rank one there by Gauss, so $D=C+mT$ spans its kernel. The rim derivative rules are
$$
 C'=\mu T+a\,II(C,T)N,\qquad T'=-\mu C+aqN,\qquad
 D'=-\mu m C+(\mu+m')T .
$$
Develop the material exterior locally in a fixed plane, with corresponding root position $\bar\Gamma$ and orthonormal $\bar C,\bar T$. A single-valued global planar developing map is unnecessary. Its vectors obey the same tangential derivative formulas without any normal terms. Write $\bar D=\bar C+m\bar T$. In this developed chart the rays $\bar\Gamma+s\bar D$ are the material geodesics starting at the rim with the indicated slope. Denote the abstract material point by $\psi(\theta,s)$. Into space send that point by
$$
    X(\psi(\theta,s))=\Gamma(\theta)+sD(\theta).
$$
These local formulas are intrinsic on the material side, agree on all overlaps, and are periodic. The angular and ruling derivative columns, for both the material planar rays and the space rays, have coefficients
$$
  -s\mu m C+[a+s(\mu+m')]T,\qquad C+mT
$$
in their respective orthonormal pairs. Thus the full first fundamental form agrees exactly. The transverse determinant, with its sign chosen positive at the root, is
$$
   J=a+s[\mu(1+m^2)+m'] .
$$
At $s=0$ it equals $a$ independently of angle or motion, and the material outward velocity has $y_s=1$. Compactness makes $\psi$ a single angular chart on a uniform small collar: at each sufficiently small fixed $y$, invert $s\mapsto y$ and note that the remaining angular map has positive derivative, is periodic, and has degree one by continuity from $y=0$. The original [smooth real propagation](../notes/2026-12-10-e68bc6c3-R634-a-smooth-pinned-family-on-the-original-complete-negative-annulus.md) controls all fixed angular derivative orders continuously at the roots, including $m,m'$, for the compact family of middle data. This gives the same positive width in both polar directions for all sufficiently small parameters, with $a+\mu y>0$. The material charts and spatial formulas (and all angular derivatives of fixed order needed in them) depend continuously on the prescribed motions.

The unit normal equals $N(\theta)$ along each space ruling. The two second-form components involving the ruling velocity vanish; for the angular-angular component, $N'=-a q(T-mC)$ gives
$$
 II(\partial_\theta,\partial_\theta)=-N'\cdot X_\theta=a qJ,\qquad
 \kappa_{\rm nonzero}(s)=q(1+m^2)\,a/J .
$$
At the joint this second form agrees with the interior rank-one form in the full basis $(T,D)$. The positional and tangent traces match, as do the Christoffel symbols of the common metric. The Gauss formula for the second spatial derivatives then proves the extension is $C^2$ across the two seams in the actual common material coordinates. Shrinking both widths gives an embedded enlargement of the unperturbed compact band, by compactness and local invertibility at its edges. $C^1$ openness preserves embedding for the family. The same formulas and the true interior dependence give continuity of that family in $C^2$.

On any regular portion where the rays retain $y_s>0$ and $J>0$, each new latitude remains transverse to the null lines, so its angular normal curvature never vanishes. If $J$ tends to zero at a finite ray parameter, the displayed nonzero principal curvature diverges. For the unit spatial director $d=D/\sqrt{1+m^2}$, putting $\eta=\arctan m$ gives the useful angle identity
$$
 d'=(\mu+\eta')(-\sin\eta\,C+\cos\eta\,T).
$$
In particular $J=a+s(1+m^2)(\mu+\eta')$. This controls extension of the material chart directly from the true rim, even if the surface is not continued on its original positive metric.

## Gripping, Euclidean separation and the exterior boundary

The enlarged embeddings keep the same fixed open material patches, moving patches, and unregistered distance lower bound $|t|$ from a small normal translation at an interior center. Their diameter stays below $4.212$ and the joint diameter of the fixed patches exceeds $.883$ after decreasing the outer widths and parameter interval, by compactness and the strict margins on the original band. The modulo-Euclidean estimate $d_H\ge c|t|$ after optimal registration also passes to this family. Indeed the unchanged middle observations in its proof depend only on the two interior patches and on angular analyticity of the original reference belt. Any putative congruence of the enlarged compact annuli induces an isometry of the enlarged rotational metric, hence preserves or reverses its meridian arclength. Every latitude of the enlarged *original* surface is angularly analytic, also on its flat pieces by the explicit formula and the analytic inverse for $\psi$. The same fixed open middle interval excludes congruence. The finite observation argument gives a strictly positive linear constant for the enlarged annulus as well.

A normal-layer estimate with a strict margin also persists under sufficiently small collar extension. Identify the enlarged closed interval of latitudes with the original one by smooth increasing maps converging in $C^2$ to the identity and equal to the identity on the middle observations. The resulting reference embeddings converge in $C^2$ on this fixed annulus as the widths tend to zero, since the extension already has two matching jets at each root. Use the same compact $C^1$ openness for the product normal map as in the independent-patch proof. This gives injectivity of every surface-normal segment $|h|\le.127$ simultaneously in the enlarged true family. Outward conormals of the boundary require their separate reach test.

A further filling by an entirely flat disk is impossible. On an outer parallel the unit conormal directed into such a hypothetical disk is $+\partial_y$ and the curvature vector of its intrinsic unit tangent has component $-\mu/(a+\mu y)$ along this conormal. Gauss--Bonnet on any regular disk glued to the outside gives the necessary condition
$$
    \int_{\rm disk} K\,dA=2\pi(1+\mu).
$$
The original intrinsic positive wing from the corresponding pole to the root has $w_\ell(0)=1$ and $w_{\ell\ell}=-Kw<0$ at positive interior curvature, for meridian arclength $\ell$ increasing from that pole. Therefore $\mu=-w_\ell(\ell_R)>-1$. This positive required curvature is independent of how much of the new flat collar is used and applies even to disk metrics without rotational symmetry. A cap whose whole rim moves only rigidly is also excluded for any genuinely noncongruent member. A regular exterior parallel is transverse to the rulings, with nonzero angular normal curvature. The [curve-and-frame reconstruction at a turning rim](R634-each-turning-rim-detects-noncongruence-of-a-nearby-smooth-band.md) applies there: from a congruent aligned curve and the positive branch one recovers $T,C,N,II(T,T)$ and $II(C,T)$. Its null rays, both material and spatial, are then determined in the inward direction on the common flat collar, recovering the old rim by the inverse development; the cited turn uniqueness gives congruence on the whole negative annulus. These constraints leave open the construction of positively curved moving caps compatible with the family.

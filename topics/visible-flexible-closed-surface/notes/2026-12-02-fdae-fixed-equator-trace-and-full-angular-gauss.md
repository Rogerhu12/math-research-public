# The clamped equatorial two-jet, its exact position-trace kernel and a real 73-frequency successor

The earlier fixed-53d branch set every native quintic control whose closed support touches $q=1/2$ equal to zero. Here $q$ is continuous normalized true meridian arclength through the seam between the two curved charts. On actual d97e5482 all nine such controls, zero-based rows 252 through 260, vanish at every angular frequency and time slot. Therefore its entire added equatorial spatial two-jet vanishes. This remains so for any other native field subject to the identical nine-row constraints, with the same underlying 4492 physical parent and the same 53cc registration.

At the true equator, curved chart 0, material $v=1$, body longitude zero, direct interval jets give $-.856169313<K_g<-.856160175$ and $-1.221651450<K_X<-1.221556435$ throughout the time interval. Consequently no field in this clamped class is an exact realization of this fixed metric. At fixed time the strict gap also excludes a sufficiently small immersed spatial $C^2$ neighborhood of the stated field. The closure conditions and the visible-material requirement do not require this full two-jet clamp.

## The genuine seam freedom

The same single global Fourier/quintic correction is used on both sides of the true equator. Outward coordinates on both charts point away from the seam; their signed common meridian coordinate $q$ crosses $1/2$. Its spatial radius is computed using the true meridian integral. Degree five with multiplicity three gives $C^2$ across the knot. One-sided exact rational Bézier extraction in $q$ gives the following nonzero coefficients for the central point, with zero contributions from all other rows.

| Central native row | 255 | 256 | 257 |
|---|---:|---:|---:|
| Value | $1/6$ | $2/3$ | $1/6$ |
| First $q$ derivative | $-1280/3$ | $0$ | $1280/3$ |
| Second $q$ derivative | $2621440/3$ | $-5242880/3$ | $2621440/3$ |

The independently free profiles $(2,-1,2)$ and $(1,0,-1)$ span the entire exact zero-value trace, since there is precisely the relation $c_{255}+4c_{256}+c_{257}=0$ per angular scalar. The even profile fixes the first derivative and changes the second; the odd profile changes the first derivative. The physical correction in this note uses the even profile. Its amplitude is dyadic before multiplication by the integer pattern. The geometry consumer extracts both one-sided values, first derivatives and second derivatives with rational arithmetic at every native Fourier component of every time block, checks their equality, and checks that the value is exactly zero. It does not require either transverse derivative to vanish. A $C^2$ composition with the existing marking and rigid material phase preserves the same seam.

## A bounded physical second derivative

Let $V=X_x$, $U=X_u$, $n=V\times U$, $S=n\cdot n$, $L=n\cdot X_{xx}$, $M=n\cdot X_{xu}$ and $H=n\cdot X_{uu}$ on the incoming equator. The full-angle all-time directed enclosure of the chart-0 $H$ is contained in $[-12.691909,-2.686774]$ with the specified coordinate orientation. Thus the angular normal section is separated from zero. For a physical correction that fixes the equator value and first jet, the change of Gaussian curvature is exactly $H(n\cdot\Delta X_{xx})/S^2$. The shortest Cartesian vector giving the target curvature at a given longitude is
\[
 \Delta X_{xx}=n(K_g-K_X)S/H.
\]
Fit all three components of this vector in the actual cyclic Cartesian angular basis. Fitting only its scalar normal projection with tiny regularization produced the 77946a38 probe with scalar increment .00194311; the stronger regularization probe 9f829dac reduced that increment to .00000334684 but retained a .117352 held-out angular curvature error. Neither scalar fit is used as the parent of the vector fit.

The vector fit prolongs all 37 incoming harmonics to degree **73** by exact zero insertion. On 513 cyclic angular ordinates it fits the vector with a ridge $10^{-6}$ times its largest singular value, then writes the actual native dyadic controls. The largest physical scalar coefficient change is .00000202635. On 1031 independent shifted sector angles the observed maximum curvature error falls from .36534947157 to .00167040965.

For the actual **38f43166** position, the equator has a rigorous **all-angle, all-time** estimate
\[
 \sup_{t,u}|K_X(1,u,t)-K_g(1)|<.00183558469.
\]
The verifier uses the exact identity $q=1/2$ on the true seam. For each time the unnormalized numerator $(LH-M^2)-K_g S^2$ is a trigonometric polynomial of degree at most $8(d+1)$ with $d=75$ the maximum physical angular degree in the aggregate. It applies trigonometric Bernstein's second-derivative inequality at 6144 full-circle ordinates with cyclic symmetry, and separately bounds $S$ below by 13.13048. Directed bounds hold for the complete convex hull of the actual time controls. At body longitude zero the new actual curvature still lies between −.855077219 and −.854983263, so the equator has not been exactly repaired by this finite-frequency field.

The true closed trajectory is $C^2$ in space, embedded at every time, and preserves every original equatorial witness position. Its own chord transfer gives $D<3.695445146$, $\delta_{\rm mat}/D>.05012116938$ and endpoint image witness $>.15772870472$. The eleven retained complete spatial grids at nine time phases observed full Gram 1641.40648968 ppm, largest absolute principal curvature 2.675261725 and largest absolute Gauss mismatch .23279365491. The last maximum has moved off the equator. Own reach and full-domain isometry remain open.

## Reproduction

Use the `COMMON` array and `$P,$S` directories from the [preceding fixed-53d reproduction note](2026-12-02-fdae-fixed-multiband-physical-restoration.md); the d97e producer is in the [focal correction note](2026-12-02-fdae-fixed-focal-obstruction-and-physical-correction.md).

```sh
G=d97e54824b8e4010c8bf6e65495a23ac06f6043da481bca357482e50bd2a879d
F=38f431669ae30b1f8538a6c37b74c0d52020c42e52b3e8eaa15e1b5c1ce03c76
python -u "$S/fdae-r476-equator-gauss.py" "${COMMON[@]}" --field r476-band06/restored.npz --allow-field "$G" --out r476-band06/equator-directed.json --arc 2560 --angles 762 --test 0 1 0
python -u "$S/fdae-r476-equator-gauss.py" "${COMMON[@]}" --field r476-band06/restored.npz --allow-field "$G" --out r476-band06/equator-entire.json --arc 2560 --angles 6144 --whole-circle --test 0 1 0
python -u "$S/fdae-r476-equator-normal.py" "${COMMON[@]}" --warm r476-band06/restored.npz --allow-warm "$G" --out r476-equator03 --side-spans 1 --angles 513 --ridge .000001 --gain 1 --quant-bits 48 --angular-degree 73
python -u "$S/fdae-r476-equator-uniform.py" "${COMMON[@]}" --field r476-equator03/released.npz --allow-field "$F" --out r476-equator03/uniform.json --arc 2560 --angles 6144 --whole-circle --test 0 1 0
python -u "$S/fdae-r476-trace-embedding.py" "${COMMON[@]}" --original "$P/field.npz" --release r476-equator03/released.npz --out r476-equator03/geometry.json --arc 2560
python -u "$S/fdae-r476-streaming-sites.py" "${COMMON[@]}" --field r476-equator03/released.npz --allow-field "$F" --out r476-equator03/observer.json --times 9 --new-grid 1069 211 .6289 --curvature 2.665 --metric .00152 --gauss .04 --pool 120
```

The actual 38f physical archive SHA-256 is 69b4c49e35176656a404d749ba963c8223cf45d81251d09d04ec8ea2b9d40b13. The optional scalar variants use r476_equator_release.py with --side-spans 2 --ridge .000001 or --side-spans 1 --ridge .015 and the same angle/gain/quantization settings.

| Source | SHA-256 |
|---|---|
| r476_equator_gauss.py | 02198fc894199bac2a848d25a15ac7fca811fada500e7d9a77922ebd8055e865 |
| r476_equator_release.py | 804316b16017f8e569005eb5e1426dceb6950a23c35df47ef70143d063d7463d |
| r476_equator_normal.py | 21ac2681867596f34c14c70202c23d31e8c83a5a9fcbffa5feb0119f19b1b1dd |
| r476_equator_uniform.py | 5f5967b4b9ea4ad888fa8aedde95754f7fbe1c28b4c331d10ff801fde96bb0c8 |
| r476_trace_embedding.py | 762e23975b0f0f471d777202ead0404e647500731d383ad457d5b19c063f0a4f |
| r476_streaming_sites.py | 3c5899432b28efd8a7bbb9dec58a7dcf046837bdc3423217622116cc092f21d5 |

The new sources retain the exact hashes above and are published as `scripts/fdae-r476-*.py` with underscores changed to hyphens. All position and interval outputs are regenerated. The whole-equator position clamp used here will be released in the continuing solver: it is a convenience of this verified branch, not a completion requirement.

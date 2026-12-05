# One global ball preserves the two new hard polar caps and bounds both complete diameters

**Proved for the returned spatial definitions.** A height-dependent rigid rotation of each section lowers the two cap poles to heights $1.479$ and $1.381$. Each new complete body lies in a ball about a horizontal center of radius less than $1.546830$ or $1.546901$, respectively. Reflection in the waist plane preserves that ball. The full diameter bounds are $3.093660$ and $3.093802$, below the necessary $3.10$ ceiling imposed on the initial diameter by the fixed true waist. At these particular hard poses the remaining curvature, registration and normal-ball errors are large.

Start from the two raw worlds of run 47453251854. The previously fitted rigid-section headings of run 47457184210 serve only as inputs. The new polynomial center speed is changed to attain the lower pole height. With $s=|X-c|$, inner radius $s_0$ and width $w=1.535-s_0$, apply the identity for $s\le s_0$ and use the radial distance
$$s_0+w\,t(1+t^k)^{-1/k},\qquad t=(s-s_0)/w,$$
outside, with $k=2$ or $4$. Its radial derivative is $(1+t^k)^{-1-1/k}>0$, the second derivative matches continuously, and its range is below $1.535$. The spherical arc-length bounds for each small polar parameter cell, together with the exact polynomial rigid end pose, put the entire .82 cap below $1.507281$ and the entire .66 cap below $1.464498$ about their chosen centers. This takes 1656 and 687 certified cells. The corresponding identity radii are $1.5073372$ and $1.4649371$. The original protected shoulder satisfies the [previous origin-ball bound](../notes/R938-the-certified-origin-ball-and-the-sampled-focal-radius-of-the-68-protected-wide-shoulder-rings.md); translation of the ball center costs at most its horizontal displacement. Both original hard collars are preserved on open intervals.

Each subsequent vector patch is $N c q^2(1-v)_+^4/2$, where $q=a_s(s-s_*)+a_u\sin(u-u_*)$ and $v=(s-s_*)^2/w_s^2+2(1-\cos(u-u_*))/w_u^2$. By Cauchy–Schwarz, $q^2\le[(a_sw_s)^2+(a_uw_u)^2]v$, and $\sup v(1-v)_+^4=4^4/5^5$. These global bounds are summed for the actually admitted coefficients using exact dyadic arithmetic, with $|N|\le(1+|N|^2)/2$. All patches vanish on open hard end intervals. This proves the stated all-point size bounds without an angular or radial sampling assumption.

| Actual independent measurements | .82 cap | .66 cap |
|---|---:|---:|
| New complete bounded candidates / accepted patch steps | 26 / 4 | 12 / 3 |
| Reference meridian length / short crossing chain | 1.60723361 / 1.39986720 | 1.39025553 / .98180723 |
| Relative Gram error | .73163077 | .72568357 |
| Sampled diameter | 3.06099553 | 3.04690936 |
| Peak principal curvature magnitude | 6.602126 | 5.947530 |
| Negative / positive normal-ball penetration | .056751 / .002178 | .071786 / .028325 |
| Two thin-collar curvature peaks | 4.402725 / 5.155844 | 4.437506 / 4.325648 |

The two independent complete-grid curvature peaks occur in the interior, at old material meridian coordinates $.544794$ and $.562825$ and physical heights $.505529$ and $.549946$. The working maxima begin at $8.601522$ and $7.112282$ after the radial map. The selected clocks cleared 256 phase inequalities, the implemented full Gaussian bound, and two-ended mean screening. All six hard seam quantities agree with their current donor to $4.45\cdot 10^{-16}$ in the finite readings. No continuous tube guarantee follows from the size bound; the positive finite ball penetrations already rule out the required tube for these bodies in the constant-diameter material sweep. The stated diameter ceiling refers to the initial world or an image-preserving motion. A separate large motion can have a different terminal diameter.

[Official run 47458295470, job 145477219161](https://github.com/Rogerhu12/math-research-public/actions/runs/47458295470/job/145477219161), scientific runtime 30.734388 seconds. Summary 90261 bytes, SHA-256 `d760ae5618183f8d699831a4ef620dd1f1e25159141d1b14eff6a2bf5601f3f0`. Artifact 15905217338, 5248789 bytes, ZIP SHA-256 `3a983001084181ac756d4770658d517f0af46a7e58ebc1f3a6f6ce42ccb8b906`. [Spatial map and local curvature functions](../scripts/r938_keep_both_hard_donors_inside_a_global_diameter_bound_and_correct_the_true_curvature_on_local_material_patches.py), [settings](../computations/lower-the-full-rigid-receivers-into-the-waist-diameter-budget-and-reduce-the-true-local-principal-curvatures-20261205.json).

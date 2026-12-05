# Four interior material positions force a positive physical change in any thick realization of the sixteen-layout spindle

**Status.** The four configurations below give strict necessary motion for every one-ppm thick realization that keeps their material correspondences. The input coordinates are the archived binary64 centers. The inequalities are outward certified for the specified closed balls around those centers. This includes any evaluation or registration uncertainty that fits inside the stated ball. A change of material correspondence requires a new comparison.

Consider a future family of closed connected surfaces with reach at every time at least one tenth its initial diameter. Suppose the first fundamental forms are between $(1-\epsilon)g$ and $(1+\epsilon)g$ for one metric on the material surface. Intrinsic distances between the same two labels in two frames then differ by a factor at most $k=\sqrt{(1+\epsilon)/(1-\epsilon)}$. Let $a$ and $b$ with $a>b$ be their two observed Euclidean chords. If each of the four positions moves at most $h$, the long chord is at least $a-2h$. If a separately witnessed initial chord of length $d$ also keeps its two endpoints within $h$, the new reach is at least $r=(d-2h)/10$. Whenever $b+2h<2r$, the short-chord reach inequality gives an intrinsic path of length at most $2r\arcsin((b+2h)/(2r))$ in that new frame. This bound decreases with $r$. Thus the following strict inequality excludes the entire joint ball of positions

$$a-2h>k\,2r\arcsin\big((b+2h)/(2r)\big).$$

Alternatively set $r=0.25459$ throughout by retaining the two established hard initial poles. This version only needs four free positions. At $h=0$, with $L=2r\arcsin(b/(2r))$, a necessary condition is $\epsilon\ge(a^2-L^2)/(a^2+L^2)$. The reach assumption applies to each proposed closed realization.

| Source time | Frame with longer chord | Initial reach witness | Long / short chord | Lower bound for $\epsilon$ at the centers | Excluded ball radius, $\epsilon=10^{-6}$ |
|---:|---|---|---|---:|---:|
| 1 | source | initial chord $>7.09140093$ | .4523912989 / .4298704915 | $>.03519458$ | $4093838/2^{30}$ |
| 0 | middle | initial chord $>7.09140093$ | .4456402922 / .4213944089 | $>.04070648$ | $4656925/2^{30}$ |
| 1 | source | fixed hard poles | .2019882081 / .1918602312 | $>.02643439$ | $1359876/2^{30}$ |
| 0 | middle | fixed hard poles | .1593063216 / .1506334859 | $>.04087799$ | $1673641/2^{30}$ |

The binary input for the second row consists of two source points at material chart addresses $(1.1226943174653679,.01896810658771196)$ and $(1.62396,.2560694389341115)$ on layout 2. Their registered addresses on the true middle are $(1.1221225897475564,.018643089641982438)$ and $(1.6231744734193427,.2554356840711459)$. The archived initial diameter witnesses on this same layout have point indices 7602 and 2414. For the fourth row the two source indices are 1354 and 1421 on layout 8. The machine-readable receipt gives every physical coordinate and its corresponding chart address, as well as strict interval residuals after applying each radius.

The search read four complete arrays from run 47524013925. It compared 5,138 candidate pairs, made 8,129 middle-position queries and reused each stored source frame. It did not solve a PDE or vary a shape. The local spectrum chose candidate directions for discovery. Each final conclusion uses only positions and the stated hard diameter information. These windows quantify a physical correction required at specified labels when testing further deformations. They do not exclude changes of both position and registration outside those windows.

**Reproduction.** Official run 47526419137, job 145693852603, trigger `4102ec1870b51d1671efc727235d7c85dd8800a0`, source blob `39c0b5bad379f6275da6385277e3483fa85c4a52`. The 160-bit directed inequalities, exact dyadic ball numerators and all winning physical centers are in artifact 15935830175, 9,515 bytes, SHA-256 `84a86de1aba927139105b75287545d3f43a462405e8deed9baf44bfb741e7475`. Its summary has 51973 bytes and SHA-256 `e6c929b66c1e87b93efc9eb9d7dd76dd93a29e9139b54172ed7b48816a824baf`. The two-pole bound and exact material-pole convention are given in the earlier endpoint construction. The short-chord comparison is the reach metric-distortion theorem of Boissonnat, Lieutier and Wintraecken.

[Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47526419137) · [Parent sixteen-layout result](../notes/2026-12-05-47524013925-changing-the-three-saved-spindle-sections-reduces-the-metric-error-and-the-sixteenth-layout-detects-a-bending-excess.md)

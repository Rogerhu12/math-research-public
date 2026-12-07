# A single support direction can price every length of two unprescribed geodesic flights

Suppose a pair of material points $p,q$ have initial spatial difference $\Delta$ and unit normals $n_p,n_q$. An upper bound $M$ on their possible later chord may come either from all actual images or from a path in their already prescribed common metric. At two future endpoints reached by initial flights of lengths $l_p,l_q$, the chord/arclength argument based on these two hard marks alone can demand no more than
$$
 2r\sin\left(\min\{\pi/2,(M-l_p-l_q)_+/(2r)\}\right).
$$
Indeed the later hard chord minus the two material lengths is a lower bound on intrinsic distance. The reach theorem turns that lower bound into the displayed required Euclidean separation at the initial flight endpoints. The small material distortion factor is to be included when applying this to an approximate metric. The rest of this calculation uses the exact metric, which gives the stronger demand for this purpose.

Fix one world direction $w$ of length one and write $\alpha_i=\arccos|w\cdot n_i|\in[0,\pi/2]$. Either departing tangent may be selected arbitrarily in its tangent plane. For a unit-speed spatial curve with curvature at most $1/r$, there is always a steering in its initial plane with $w$ (or with $-w$, on the other end) attaining projected progress at least
$$
 r\big[\cos\alpha_i-\cos\max\{\alpha_i-l_i/r,0\}\big].
$$
The most unfavorable allowed initial projection is $-\sin\alpha_i$. Turn toward the favorable direction at speed $1/r$ until the projected velocity reaches zero, then continue with that perpendicular velocity. If the given initial tangent is less unfavorable, use the shorter turn or an immediately nonnegative projected velocity. Unit-speed piecewise circular/straight paths attain these support bounds, with arbitrarily close smooth controls possible whenever strict margins are used. This is a statement about the allowed curvature controls on each flight separately.

Put $a=\min(\alpha_p,\alpha_q)$, $b=\max(\alpha_p,\alpha_q)$, $C=a+b-M/r$. It suffices to check $v\in[\max(0,C),a+b]$. For each $v$ put $v_1=\min(a,v/2)$ and $v_2=v-v_1$. If
$$
 {\Delta\cdot w\over r}\ \ge\
 \max_v\left[\cos v_1+\cos v_2+
   2\sin\min\{\pi/2,(v-C)/2\}-\cos a-\cos b\right],
$$
then for every two initial tangents and every two flight lengths there are independent allowed spatial curves whose endpoint distance meets the demand. Lengths beyond $r\alpha_i$ need no separate test: they do not increase the demand, while the same lower projection is available. For fixed total remaining angle $v$ the cosines sum is maximal when the two residual angles are as equal as their bounds allow. This gives exactly $v_1,v_2$. On the unsaturated first piece the sole interior critical point is $(\pi+C)/2$, and on the unsaturated second piece it is $(\pi+2a+C)/3$. On a saturated piece the cosine sum decreases. It suffices to evaluate the two endpoints, the breakpoints $2a,C+\pi$, and the two candidate critical points in their respective pieces. Including clipped extra candidates gives the same maximum.

For a pair with $\max_{\sigma,\eta=\pm1}|\Delta+r(\sigma n_p+\eta n_q)|\ge4r$, one fixed supporting direction already guarantees distance $2r$ for every choice of the two flight lengths; this is the simpler far-pair corollary. The scalar formula also uses the reduced demand at intermediate lengths. The existence of independently steered curves is a sufficient way to pass this particular pairwise exclusion strategy. It supplies neither a surface containing both curves nor a common metric on a closed completion. By contrast, an *upper* bound on all actual flight endpoints that falls below the demanded separation gives a genuine exclusion. [Physical exclusion by two actual mandatory geodesics](R940-two-unprescribed-geodesics-rule-out-every-closed-completion-of-the-large-side-positive-exit-disk-in-either-normal-orientation.md)

### New candidate disks

A search over sixteen values each of $C$ and $d$ in the polar two-harmonic family tested positive outlet cuts, both choices of outward orientation, the initial two-inward-ball lower radius, full 32-mark $O(3)$ Procrustes movement, both independent free-flight lengths at several positive values, and ordinary opposite-center prices. Run **47765585596** tested 3,204 radius/normal choices after the outlet and amplitude cuts. The 16 surviving rows represent nine distinct parameter/orientation combinations. Four actual $97\times256$ six-jet fields were retained. At $(C,d,P)=(.26,.23,1.7112417071)$ the first flight-price margin was $.07468$ at $r=.31030$, the marked RMS was $1.03376$, $K_b=.04112$, and $k_{\min}\simeq.0150$. At $(.31,.27,1.5794045777)$ the respective values were $.07578$, $.29137$, $.94653$, $.18924$ and $.06029$. These finite prices identify new physical inputs for stronger testing. [Search and field source](../scripts/r940_search_new_positive_exit_donors_with_both_unconstrained_tangent_flights_before_selecting_any_lower_cap.py) · [Continuous flight-length kernel](../scripts/r940_test_all_two_ended_flight_lengths_on_the_real_new_positive_outlets_before_constructing_a_closure.py)

### Complete flight lengths on the four saved disks

Run **47767045176** applied the preceding formulas to the saved world fields, using 25 radial stations and 128 initial angles. For each disk and radius the kernel priced 2,692,608 pairs. Each pair was allowed all destination angles, bounded using sampled chords and the true arc-speed bound. The table records the higher work radius. An unresolved short pair means the selected sufficient supporting directions leave a gap. The final column counts actual violations found by quadratic acceleration upper bounds on the sampled tangent flights. Bounds between the registered initial stations require further certification.

| $C$ | $d$ | $r$ | Far support | Finite-angle support | Short unresolved | Long unresolved | Actual violations found |
|---|---|---|---:|---:|---:|---:|---:|
| 0.26 | 0.23 | 0.310300 | 1275110 | 1038606 | 378892 | 0 | 0 |
| 0.31 | 0.27 | 0.291370 | 1266010 | 1047856 | 378742 | 0 | 0 |
| 0.18 | 0.198 | 0.331011 | 1356644 | 976136 | 359828 | 0 | 0 |
| 0.22 | 0.23 | 0.314160 | 1301992 | 1018320 | 372296 | 0 | 0 |

At the lower tested radius of each disk the long unresolved count and the observed violation count were also zero. The favorable long-pair results leave local material geometry and the whole closure to be checked together. The 32-mark calculation uses the complete set of 32 azimuths in the Procrustes comparison.

The four native JSON outputs, listed by their actual artifact names, are

```text
actual-all-length-prices-1 16036877565 968 sha256:38e22ec04ae6c15e61724015ce358ae7f5b9601a386324479c7b3c0637c190cc
actual-all-length-prices-3 16036696560 965 sha256:118f9059acdd37bd5ae3fb034188bd6da6a5e8b4a3cf31719a25651719750d77
actual-all-length-prices-0 16036408738 969 sha256:37f189a09c4d1843b5bb592c1c3120f099bc0359ffcdbe15fb94404ea1df4688
actual-all-length-prices-2 16035599968 971 sha256:0f5b56d19c60f6a39045f04113bc24ecb78184e6c0716d78b7850ac08f9c90ab
```

# A wider cutoff and a shorter material phase on the R1384 belt

Use the same $r_0$, $\omega=1/5$, $c=18/5$, $L=1/50$ and meridian $r=r_0+\omega(1-\cos(cs))/c$ as [R1384](../results/R1384-a-sixth-power-waist-with-a-certified-material-gap-and-two-moving-sectors.md). Fix $B=1.02$. The new $\pi$-periodic reflected waist has $\phi' = 1/5 + (2\pi/5)w\cos^6(q)/I_w$, $I_w=\int_0^{\pi/2}w\cos^6q\,dq$. On the first quadrant $w$ is a nonincreasing smooth cutoff equal to one through $.72$ and zero from $B$. The specific computational input uses $u=(q-.72)/(B-.72)$ and $w=\beta(1-u)/(\beta(1-u)+\beta(u))$ in the transition, with $\beta(t)=\exp(-1/t)$ for $t>0$. Freeze that literal choice in each refinement. This changes the waist of the original R1384 construction.

The full closed-angle hard belt on $|s|\le L$ has the same metric, principal-curvature bound $c$ and reach $1/c$ as in R1384. In fact $I_w\ge I(.72)$ with $I(x)=\int_0^x\cos^6q\,dq$, so $\kappa_\Gamma<3.382$. The original comparison rectangle, continuation and injection argument then apply unchanged. The far-pair chord estimate used only convexity, the same waist curvature bound and the angular split $.88$. A genuine rotating sector survives about the short axis and its antipode; the characteristic speed is less than $4.59$ there. The unmarked belt still attains meridional curvature $c$.

## A material witness for a phase shorter than a quarter-turn

Write $(a,0)$ and $(0,b)$ for the long and short tips. Compare the two material labels $q_\ell=.22$ and $q_\ell+\pi$ on $s=0$ between phases $0$ and $h=\pi/2-.49$. Their final angular positions are $\pi/2-\delta$ and its antipode with $\delta=.27$. If $P,-P$ and $P',-P'$ are the corresponding endpoint positions centered on the waist origin, the mean squared residual of any $O\in O(3)$ and translation $t$ is $|OP-P'|^2+|t|^2$. The largest material residual bounds $\big||P|-|P'|\big|$ from below.

For every allowed cutoff the turn $\phi$ dominates $q/5+(2\pi/5)I(\min(q,B))/I(B)$, by the monotone density comparison of R1384. Sine and cosine of the latter on the quadrant yield respectively lower and upper left-sum bounds on $a/r_0$ and $b/r_0$. At the long tip the unit tangent is in the positive short-axis direction. After arclength $t$ its turn lies in $[0,Ct]$, $C=3.382$, where $C r_0 q_\ell<\pi/2$. Thus both coordinates of $P$ are positive and are bounded below by
$$a-\frac{1-\cos(Cr_0q_\ell)}{C},\qquad
  \frac{\sin(Cr_0q_\ell)}{C}.$$
The final point belongs to the exact circular short-axis sector. If $R=r_0/\omega$, its squared radius is $b^2+2R(R-b)(1-\cos(\omega\delta))\le b^2+r_0^2\delta^2$.

The [directed checker](../computations/6b811939_wide_waist.py) reuses the R1384 integer arithmetic and encloses all circular functions on their original Taylor domain by computing $\sin(6q)=2\sin(3q)\cos(3q)$. Its 512 cells and outward integer square roots give $a>1.14078257896$, $b<.45994817664$, $|P|>1.09668164254$, $|P'|<.51512753280$, and a material lower bound greater than $.58155410974$. It uses $.8591$ for the long-axis loss and short-point radius estimate, and $.859$ for the positive short-axis displacement. For comparison, running the same complete checker with $(B,q_\ell,\delta)=(.90,.12,.14)$ or $(.96,.17,.21)$ gives $.65995416972$ and $.62321649538$ respectively. The selected wider input gives more space for smoothing the transition while preserving the material budget.

## Conditional completion from a static receiver

Suppose a closed connected embedded $C^{2,1}$ receiver contains this belt, its entire induced metric admits the material angular isometry action extending the belt shift, and its reach is strictly greater than $D/10$. Place the two marks of [R1383](../results/R1383-a-finite-rotational-sector-reduces-a-macroscopic-movie-to-one-static-closure.md) at opposite material positions centered at $s_0=.001$ and $q_0=(\pi-h)/2$. Use halfwidths $.0002$ in $s$ and $.002$ in $q$. For the complete phase interval $0\le t\le h$ the central angular trajectory stays in $[B,\pi-B]$ by a margin greater than $.01039816$ at both ends. The two source disks and their entire characteristics fit because $.0012(4.59)+.002<.00751$. Each marked patch follows its own true rigid sector, and the time-independent marked metric agrees with the receiver on their open material collars. The two isolated exceptional centers have distance $2|o+\mathrm{Rot}_{\omega t}v|$ with $o,v\ne0$; this varies on every phase interval of positive length. Hence the resulting strongly $C^2$ family has positive image separation for some pair of times. The marked patches miss $s=0$; all four label positions above are retained. Compact uniform $C^2$ stability and the strict initial margin preserve the required reach and diameter inequality for sufficiently small marks. Curvature $c$ still occurs off both marks, so the resulting $D_0\le 10/c$ and $\delta_{\rm mat}/D_0>.20935$. The two full polar connections and the strict thickness of a closed static receiver are still open.

## Complete source and independent reproduction

The first published complete Python source is 2,429 bytes, Git blob `99f7b169d7dae0dd539309fe8bbe2901668dc6e4`, SHA-256 `92e26a104d67cbd28cad64fdcde32b11453b6d15bcd8d76a1f83e2c572c03130`. It imports the adjacent complete R1384/R1385 arithmetic source, Git `c87ad47a2d4ada0e4996af00195bd15d049610d9`, SHA-256 `f6f9e65af85642459bef93047c8e5e71b0b05d8f5db7d75c71eaace79d0bd60d`. Root ran those literal files with Python and exit 0 and reproduced all three 512-cell rows. The selected radius-gap integer is `58155410974740619308` at scale `10^20`.

A separate [complete JavaScript implementation](../computations/6b811939_wide_waist_independent.js) uses scale `10^24`, 1,024 cells, a separately directed Machin series for pi, signed floor/ceiling arithmetic, Taylor remainders and integer square roots. Root executed it both in the independent V8 runtime and through the native Node command, with identical complete output. Its first published source is 3,016 bytes, Git `da871b500faadd863f708dfa501e09f290e52563`, SHA-256 `28a7f12c9594824254c626df1e8c69484d3bc70f28700d48ed54bf6720650b3e`.

| B | Independent gap lower integer at scale 10^24 | Window half-clearance lower integer |
|---|---:|---:|
| .90 | 661248675684658092707153 | 15398163397448309615586 |
| .96 | 624484353282523283363691 | 15398163397448309615586 |
| 1.02 | 582793951050061216239648 | 10398163397448309615586 |

Both complete programs run without generated seeds:
```bash
python3 computations/6b811939_wide_waist.py
node computations/6b811939_wide_waist_independent.js
```

These are strict bounds on the stated belt and its conditional material witness. The proof does not turn a numerical shoulder, an unclosed cap pair or a sampled normal-chord test into the missing closed receiver.

## Waist variables for the full polar matching equation

The hard metric can be kept fixed while varying the waist. Put $b_0=.72$ and add to $\phi'$ any smooth reflected turn-speed perturbation $e$ supported in $[0,b_0]$ on the first quadrant, with quadrant integral zero and $\|e\|_\infty\le .05$. Choose the even extension at the symmetry axes. Where the perturbation can act, $w=1$, $A\ge.8$ and $A\cos^6 b_0>.05$. Thus $\phi'+e\ge\omega$ everywhere and the exact short circular sectors are unchanged up to their location in space. The new waist curvature is less than $2.955/.859<3.441$. The R1384 lower characteristic barrier remains greater than $1/3.441-.301(.02)>.28459>1/c$. The long-separation Schur bound is at least $(2/3.441)\sin(3.441(.859)(.88)/2)-c(.02)^2>.55869>2/c$. The near-pair proof and the original upper comparison barrier use the same hard metric. Hence the full new hard belt has the same curvature and reach bounds.

Since $\delta\phi(q)=\int_0^q e$ vanishes at both ends of its support, $|\delta\phi(q)|\le.05\min(q,b_0-q)$ there. A quadrant point has coordinates $r_0\int_q^{\pi/2}\sin\phi$ and $r_0\int_0^q\cos\phi$. The two integrals partition the quadrant, so the Euclidean displacement of each point is at most $r_0\int|\delta\phi|\le.8591(.05)b_0^2/4$. The two-radius witness decreases by at most $.011133936$. The extended checker gives a perturbed material lower bound $.57042017374740619308$ before division by $D_0$. These waist variables may therefore enter the full shoulder–cap equations while retaining the rigid sectors and a strict geometric margin.

Both extended complete verifiers were independently executed by root, with native exit 0. The 512-cell Python integer gap after both-label losses is 57042017374740619308 at scale 10^20. The independent 1024-cell JavaScript kernel gives barrier 284593193839000290613193, far chord after transverse drift 558692478798442971888859, loss upper bound 11133936000000000000000 and remaining gap 571660015050061216239648, all at scale 10^24. These verify the entire permitted perturbation class; an actual numerical design must additionally verify its own continuous sup bound and zero integral. The preceding source identities refer to the unperturbed programs at commit a9da9561e77129ae44f5636d8466405405254656.

Current complete computations/6b811939_wide_waist.py: 3335 bytes, Git 4ff179f4ea255fe3e0cc4301c90524a488aa3c76, SHA-256 38256a974c2495209e7b656082475712578b15cf82a4659d01ae7178e7a67758.

Current complete computations/6b811939_wide_waist_independent.js: 3701 bytes, Git 05de1df4a5c3f61542e9f80a0afe988b7dff5196, SHA-256 7a1ee8abe2b803b55bf57114f58f58d6ae0b6380273c514c5902f4db57ec226e.

## Actual public returns

The first two wide-waist programs completed public run 47795106556/job 146546778639 on 2026-12-07 at 09:56 UTC. Its actual pull/read commit was 42429e6ef318db9578c428ffdd29163e35b47f3f; all three README differences were empty. Root inspected the returned source checks and all three Python/JavaScript result rows. The 99f7/da871 source pair reproduced the numbers above. Artifact 16048444596 contains 10 files, 2,860 ZIP bytes, with uploader SHA-256 e12257e8e7d17c9af5805919d69acb782f8f916c58dca9964fdd3e5ab27793d6.

The full waist-variable extensions then completed public run 47795547671/job 146548282632 at 09:59 UTC. Actual pull/read f43b8a709e448e36b18aae952f00df389ceaa844 again gave three empty README differences. The 4ff179/05de1 source identities were authenticated; Python 3.14.4 and Node 22.23.5 reproduced both the unchanged base rows and all additional perturbation barriers, chord, loss and gap bounds. Artifact 16048693832 contains 10 files, 3,044 ZIP bytes, uploader SHA-256 ed3de4c564cdee74c90365febf6ce96905d21d2d46aeb92df0307ad51e474ab8. Both receipts use actual job stdout and artifact metadata; no separate local ZIP download is claimed.

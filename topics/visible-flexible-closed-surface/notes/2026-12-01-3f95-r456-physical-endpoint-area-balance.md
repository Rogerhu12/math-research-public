# Equal endpoint areas on a complete physical family with the R453 initial metric

Let $X_\tau$, $0\le\tau\le1$, be the precise R453 family with full physical digest `56068180b6287e7441fd8de105dd050d167ec7a41bfb9a2abecaff470f28428e` and initial form `03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8`. Write $A_0,A_1$ for the areas of its two complete endpoint images. Define an actual new closed family by
$$
 Y_\tau=\big[1+\tau(\sqrt{A_0/A_1}-1)\big]\,X_\tau .
$$
The square root is defined by the two true continuum integrals from R456. The source below encloses it using their certified bounds. Replacing the scale by the middle of an interval would define a different family.

Quadratic scaling of area gives ${\rm area}(Y_1)={\rm area}(Y_0)$ exactly. R456 gives
$$
 1.00000724462279<\sqrt{A_0/A_1}<1.00000831331409 .
$$
Every scale in this family is at least one. Dilation multiplies the reach by exactly the scale, so every phase remains embedded with reach at least .367. At the initial phase the complete physical map and its metric are unchanged, and its diameter remains at most 3.6685086914405443.

The R452 native exterior has twice the maximum position norm below 3.687449916231. This holds through its rotation, and the fixed inner walls and all marked disks have smaller norm. R453 adds a displacement of norm at most .0286017243704817 at every material point and phase. Thus $|X_\tau|<1.873$. Changing the terminal map in the displayed formula moves each material label by less than $1.873(1.00000831331409-1)$. The triangle inequality, before taking the infimum over all Euclidean registrations, carries the R453 material lower bound .18679374 to a strict bound .18677816. Each distinguished endpoint chord changes by at most twice the displacement. All four Hölder exponents continue to identify their points under positive dilation. The original comparison for every distinguished endpoint chord exceeds .00007187, so every one still changes by more than .00004072. The endpoint images cannot be congruent and compactness gives $\delta_E>0$.

The spatial first form is exactly the old first form multiplied by the square of the phase scale. If $U=.0048320357126238$ is the R453 all-phase operator error, the new upper relative eigenvalue is bounded by $(1.00000831331409)^2(1+U)$; the lower one remains at least $1-U$. The new all-time error is below .00484875 relative to the same fixed metric. This is an absolute enclosure. No strict Gram improvement is established. Equal area is proved here for the two complete endpoint surfaces. Uniform area equality for every phase would require the different law $Y_\tau=\sqrt{A_0/A_\tau}\,X_\tau$.

The exact source is `scripts/3f95_r262_r456_endpoint_area_balance.cjs`. Run it with Node's standard library; it checks the displayed margins by integer products. The physical and geometric inputs are R452, R453 and R456. In particular R456 used run `46650152409`, job `142651843427`, whose decoded log SHA-256 is `b37f5cde978f1cccdc34a1cbf8ac895390e04b4d778c234a3b3c8327765e74b4`.

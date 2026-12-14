# R3594. A complete accurate arc on the closer initial sphere

On the fixed R3526 initial surface replace the last three levels of R3590 over $[a,b]=[.622,5/8]$, with binary64 clocks. The full sphere now has error below $.009991295$ ppb throughout this interval. Keep all thirteen accurate prescribed maps of these levels and the eleven strict whole-motion comparisons of the entire sequence.

Use the R3539 formula with $Z_a,Z_b$ replaced by the R3538 and R3562 maps. Keep the seven R3438 piece-35 interior fields from 16674295526. For the three additional fields use `correction[1,1:4]` of 16704242112 from [49178524553](https://github.com/Rogerhu12/math-research-public/actions/runs/49178524553). Their endpoint arrays are exactly the old fourth fields, with the two common-reference increments added separately and interpolated affinely. The reference is the unchanged row zero of R3526.

[49181149994](https://github.com/Rogerhu12/math-research-public/actions/runs/49181149994) repeats R3539 against this actual reference, using all $1836+1190$ cells. At multiplier $100100000000$ both signs pass with margins above $4.4294\cdot10^{-7},.025667$. Degree 12 and the directed tangent remainder $\eta<6.4222\cdot10^{-16}$ give the stated bound, including the rational motion.

[49181151310](https://github.com/Rogerhu12/math-research-public/actions/runs/49181151310) uses degree 28 with raw remainder below $1.169\cdot10^{-51}$. The twelve displacement columns have paired mass below $1.008$. All $1836+1204$ cells pass both curvature signs at $3.02378$, with regular stretch above $.21753,.81765$ and margins above $.0003709,.00002145$. Relative to R2151, position and regular derivative costs are below $.000102,.000986,.002647$. Thus the R3179 support test gives embedding and reach above $.3307$. The marked half-distance decreases from above $.95184670$ to below $.94982709$, by more than $.00201961$, at rate between $.672197$ and $.674212$ along the direct arc.

Use the existing outward join before $a$ and return after $b$. Confine these to the old plateaus as in R3542. Replace the intervening old excursions by the direct arc. Both joins cost below $.035511$ ppb. If the earlier common neighborhoods are desired, use the endpoint blending of R3539 inside the interval. Their strict accuracy and curvature margins persist on sufficiently short neighborhoods. This optional blending need not retain the displayed speed bounds.

The witnesses for $W_4$, R3514 and R3530 lie strictly inside piece 36 and are untouched. Their upper bounds also persist, since the new arc and joins lie below every bracket. All earlier comparisons and all endpoints are retained. The old interval peak, with its pose joins chosen inside the original plateaus, is above
$$
 \frac{.21826772-1/39.2}{1+10^{-9}/39.2}>.1927575
$$
by R3539 and the initial-metric transfer. The new interval therefore has a strict drop exceeding $.18276$ ppb. This is an interval improvement, with the whole-motion peak still above tolerance.

SHA-256 of the fit, the Gram reports and the geometry reports, shoulder first

    9f052ecd9a6313bfce7d71b5ba3006f8c8ad76f4ea4b330dadab125344a35c96
    c24c8b7800218bb372717a02eb04b6ed3189032790a1f8d864d63d1bec5ce924
    2eb359170a66a1312aba889e564d05dba43f4a1348002ffd10ca840e89b4da2e
    7fd53a02a6eb7a983b59559871c0810476fba9372f47455e6a4b9bf52aff2fb5
    d0778d78acb93fa8c0ddccdf9811cc3a7c51b4ae4639fc331567568e7cf7a82a

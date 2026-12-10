# The actual moving front and its returning characteristic

Use [contact.py](../scripts/r1637/contact.py) with Python 3.12, NumPy 2.2.6, python-flint 0.8.0 and CONTACT_ARC=0. All twenty original constants are the binary inputs of the R1607 physical motion. The angular label $31/25$ is rational. The lower edge has the original binary coordinate $z=-b$. Use 128-bit Arb arithmetic.

The only nonlocal input to the sign comparison is the continuous closure branch already certified by [R1628](2026-12-10-r1628-physical-areas-and-directed-variation.md). At times $0,12/16,14/16$ take the original binary centers 0, 12 and 14 of that wall calculation enlarged by $1/400$ in both directions. The entire intermediate strip on $[12/16,14/16]$ lies in the hull of its endpoint enclosures because the intervening linear center at $13/16$ lies between them. No differentiability of the center curve in time is used here.

For $D=1+z^2\tau^2$ evaluate
$$
 A=\kappa D-z\tau',\qquad
 A_q=\kappa_qD+2z^2\kappa\tau\tau'-z\tau'' .
$$
The same material angle is used at every time. The three evaluations for $A$ are endpoint intervals. Both $h$ and the center are full closed intervals in the fourth evaluation for $A_q$. Thus a strict change in sign of $A$ produces at least one zero, and **every** such zero on this time interval has the asserted angular crossing sign.

The sign in the mixed entry uses $y$ increasing into the side to be filled. In this convention $\partial_y=-\partial_z$ on the continued ruling and $X_{qy}=\tau H$. Reversing the angular coordinate would reverse both the mixed entry and the derivative of the angular normal curvature, preserving the return test.

|quantity|directed lower endpoint|directed upper endpoint|
|---|---|---|
|tau|`[0.071840639364802848968494896420374954111 +/- 1.03e-40]`|`[0.071840639364802848968494896420374954178 +/- 4.89e-40]`|
|t1|`[-5.5153338059997530884392568206327342595 +/- 3.65e-38]`|`[-5.5153338059997530884392568206327342594 +/- 4.62e-39]`|
|t2|`[-2.3236624042949856641722859527323481790 +/- 3.47e-38]`|`[-2.3236624042949856641722859527323481778 +/- 3.57e-38]`|
|initial|`[2.0703084587578207904532930694897316323 +/- 2.75e-38]`|`[2.0753086239994748214319727264721535073 +/- 2.75e-38]`|
|left|`[0.17274158386416867671836348772673632257 +/- 1.98e-39]`|`[0.17774174911309866531122657061247851007 +/- 1.98e-39]`|
|right|`[-0.087715402489659970026387620830444656239 +/- 2.74e-40]`|`[-0.082715237240729981433524537944702468739 +/- 2.74e-40]`|
|slope|`[0.34774063587363849284453612237469949777 +/- 1.28e-39]`|`[0.73592026032682548167510252862469949777 +/- 1.28e-39]`|

Run 48629396918. Selectors in increasing order.

contact.json SHA-256

- 0 143c1a4d2e6350dfc6b0f50fbe7a9e0844c3727838c882ed94e0b7baac870193

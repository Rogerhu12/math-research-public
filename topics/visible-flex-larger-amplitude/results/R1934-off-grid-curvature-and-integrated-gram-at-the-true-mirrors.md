# R1934. Independent curvature and metric checks after resolving the mirrors

**Numerical partial result.** All four independent developments now have sampled shoulder principal magnitudes below 3.014 at their prescribed intermediate chord. The remaining metric errors are substantial, and one of the failures is a large error of the separately varied cap. The cap used in this numerical search must not be substituted for the proven R1878 disk.

Use [R1922](R1922-reconstructed-principal-curvatures-and-off-grid-material-defects.md) at the same physical parameters and phases. Replace the two rows for the mixed and angular defects $e$ by $e\sqrt{1+(e/.00035)^2}$ separately. Their derivative factors are $2w-1/w$ for the corresponding square root $w$. Interpolate the reconstructed first derivatives $H,R$ and evaluate them and the three second derivatives on $3(n_x-1)+1$ Lobatto abscissas and $3n_q+1$ equally spaced angles **including both mirrors**. Use the same component parities as before. The curvature threshold is now 2.921 with weight .18. For an active sample, tensor products of interpolation and derivative rows contract the two curvature gradients first, then multiply the resulting weights into the derivatives of the reconstructed fields. This avoids tabulating all five vector jets with all control derivatives on that dense grid.

Run 48764956998, WORD=0, PART=waist. From the topic directory `python scripts/r1934/source.py > coupled.py` reconstructs the program from [the edit](../scripts/r1934/source.py) and the R1922 and R1910 sources. Use the R1910 dependency setup and SECTION 0 through 3. The four input states come from the four R1922 archives at their last accepted updates. Control orders are unchanged. Base fit grids are $44\times63$ for the shoulder, $25\times63$ for the disk in sections 0–2 and $53\times81$, $31\times81$ in section 3. Independent field checks use the R1922 sizes with the shifted angular samples. The independent full position grids are $141\times384$ and $161\times448$ respectively. Both normalized differential errors at $2\cdot10^{-7}$ were below $5\cdot10^{-11}$. Every requested step was accepted.

| Section | Phase | Regularization | New steps | Returned half chord | Mixed | Angular | Max absolute principal | Disk equation |
|---|---|---|---|---|---|---|---|---|
| 0 | 1/2 | .012 | 25 | 1.00001929 | .00055161 | .00064079 | 2.91923 | .13554 |
| 1 | 1/8 | .010 | 25 | 1.24901427 | .00051422 | .00043623 | 2.91463 | .07672 |
| 2 | 1/24 | .006 | 25 | 1.30434657 | .00030213 | .00015672 | 2.91532 | .05190 |
| 3 | 1/2 | .004 | 30 | 1.00001897 | .00041237 | .00037950 | 2.94752 | .29132 |

The physical principal peak in section 3 moves to $(x,q)\simeq(.07831,.15427)$. The angular error there is maximized on the mirror $q=0$ at $x\simeq1.16570$. On the independently sampled disk at that phase a principal magnitude computed from the trial height also exceeds 3.16. Thus the weight change and off-grid curvature control address a specific failure on the shoulder while leaving the disk condition very far from a successful solve. Even the smaller of the two metric defects on the finest half-phase development exceeds one ppm by more than two orders of magnitude. There is no uniform reach or time conclusion from these samples.

Uncommitted output archives by section with SHA256

- 16512336567  1773ed057202208dcddfb5320ab5a3e2776ddd4890606f7105f63cd3f79c57d7
- 16512476324  754b2bbbe44b02ef6d53582ee92f60a680c13105eb146df60065ded758816162
- 16511977056  715929a2c26cbecbc1999342561743eea9dc8047e2b3790732dccacd69a5721a
- 16512876741  4f74d8066fe9f3669382693019a53ea39de6d92dc655a07b9bc3358c0937903e

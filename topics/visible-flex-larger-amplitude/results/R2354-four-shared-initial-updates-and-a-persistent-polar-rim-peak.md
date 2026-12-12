# R2354. Four shared initial updates and a persistent polar rim peak

**Four new initial maps, kept separate.** Use the complete R2246 physical position solver on top of an earlier full set of coefficients. Interpolate the preceding corrections by the R2266 not-a-knot cubic in time, evaluating the initial and moving corrections in their own spaces. Include two individual moving prediction solves with dampings $8\cdot10^{-12}$ and $1.7\cdot10^{-13}$. Now solve for a further shared physical initial displacement in the indicated normal tile space and independent full moving positions. Use the full eight block diagonals, one waist constraint, quadratic reprojections and R2230 curvature rows. The last three shared step exponents are $2.4,2.8,3.3$. Audit against the actual **twice adjusted initial embedding**, with 7 interior probes per cell at shift .173 and $4L+9$ interior angular probes plus axes.

|Preceding section|New initial space|Moving space|Knot factor|Positive clocks|Peak ppb|Peak at .703125|Max RMS ppb|Max curvature|Max shift from R2151 in microunits|
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
|R2246-3|20,14,12|140,98,56|.61|22|.339485|.236004|.045098|3.014068|74.091|
|R2246-3|18,12,13|162,108,60|.83|21|.248671|.229624|.026514|3.014022|80.270|
|R2230-0|22,14,13|154,98,57|.65|21|.342506|.213369|.029878|3.014019|47.847|
|R2246-5|19,13,11|152,104,58|.70|25|.274597|.198275|.052103|3.014182|72.770|

Peaks are rounded measurements. For $n$ positive clocks use the eight fixed times $.015225383132953851,5/256,.51953125,1,.31640625,.703125,.814,.99475$ and the $n-8$ interior cosine nodes of order $n-7$. Each group peaks at time 1 on the polar disk on the same mirror $\pi/2$, at normalized radii .996684, .996857, .997534 and .997595 respectively. The second map goes slightly past the .000080 position screen in R2194. All four still require whole-time refinement and their own global geometric transfer. In particular changing the initial map cannot count as a level of R2298.

[rebuild.py](../scripts/r2354/rebuild.py) prints the solver from the tracked inline Python of commit `ee1c919d78fcd853b316e0a4645d128f58fb9a76` using explicit line changes. Fetch this commit when using a shallow checkout. Use the R2162 environment, SECTION 0 through 3. Pass --cold to the printer to regenerate from the preceding sections. The actual continuations restored 4, 5, 4 and 2 completed joint steps respectively and finished seven in each group. The four input ZIP identities are in the printer. Inner NPZ SHA-256, then [returned ZIPs](https://github.com/Rogerhu12/math-research-public/actions/runs/48922288809) in order:

~~~text
58c17de82483e90a7466a15645f6b54111a040bf5a16ca29c1550827c9d8a961
b80d847f8511afc7a3eb2390a969ec2595be22b4f657ebff24875712b7cc6b7a
ededd533627ec52c08285e69e8e9b3fe00bf0d5ce29f7b7714595cf40e76bcbc
fb7edd62b219529b35cb171066f6da9ffa93a0f1838a4ba83e79e65e6459152b
Stairs2 0 16596258362 511f1671e696dadb086076fabf7340c50719f41026eef353586e3719dbbf9728
Stairs2 1 16595668723 56b3f093e0e7d024e52e212daeaad8ad88ae87441b6cc2a8565c525842e668bf
Stairs2 2 16596536329 bfab9bedd26b250c45c66133da8818679e9be83801863a265c806e15613f9622
Stairs2 3 16597740621 d5c7230608b58af8c3510986a761a9eca21faf14ccdda21ab36ae4b0ca82c805
~~~

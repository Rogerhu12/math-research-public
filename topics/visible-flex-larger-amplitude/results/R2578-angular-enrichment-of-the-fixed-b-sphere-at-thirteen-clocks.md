# R2578. Angular enrichment of the fixed B sphere at thirteen clocks

**The fifth position solve first passes $.01$ ppb at a nonzero B clock on the shifted sampling rule.** Keep exactly the R2530 B initial position and higher-grid fourth layer. Reallocate the enrichment of R2554 to $(459,320,105)$, with angular modes up to 209. At the first time the relative spectral peak measured on this grid changes from $.010421$ to $.009638$ ppb. The maximizing point of the new position has shoulder coordinate $x=1.62425148$ and $q=.66523774$. The disk peak there is below $.004243$ ppb. A bound on every material point requires a separate calculation.

Time|R2530 on new grid|New peak|New RMS
---:|---:|---:|---:
0.015225383132953851|0.010421|0.009638|0.003263
0.31640625|0.043365|0.024257|0.002513
0.51953125|0.028515|0.027273|0.002302
0.622|0.079495|0.034605|0.003532
0.697|0.051038|0.038888|0.004001
0.703125|0.039618|0.039367|0.004567
0.735|0.032392|0.031782|0.003553
0.776|0.026892|0.026150|0.004205
0.856|0.028648|0.028775|0.002778
0.916|0.030780|0.030818|0.005571
0.951|0.031898|0.032062|0.002882
0.972|0.032669|0.032803|0.010887
1|0.033572|0.033659|0.008448

Use the same knot insertion order, exclusion ratio and eight full solves as R2554. Count 320 interior angular points with five radial probes per span for the solve and 429 with seven probes for reconstruction. Both include the two axes and radial ends. The shifts are $.5$ and $.683$. The table uses ppb throughout, with Frobenius RMS in the last column. The largest peak now comes at $.703125$ and exceeds the largest peak of the more radial R2554 allocation. The later disk cluster persists at $r/R=.7407572742$, with the $.972$ RMS alone still above $.01$ ppb. Neither budget dominates on the full set of times.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/2202e77a9018f19115bf973c731c76ac6b90059a/.github/workflows/larger-6b811939-exact-nested-shoulder-and-disk-enrichment.yml) · [Public run 48948465052](https://github.com/Rogerhu12/math-research-public/actions/runs/48948465052). Parts 7 through 13 use the times of 0 through 6 in R2554, respectively. Part, position NPZ SHA-256, artifact ID and ZIP SHA-256 follow.

~~~
7 4f7a67e285f48139d082cb6de27792c2efdc05a2f19a3f8667814528e300ace1 16607582859 27871622f838dfb6520599f2bf3bd4accb396783b1bee558bc37733b5f29a1fd
8 9ce45781f186f4141e8da53027e18820011a711d9a58997783f74f0b91b4296c 16608610586 bf46084976b21e11e016f945c967fe39bab575224ca10a9417d0960f1af5e13c
9 4697bc13be5cb08096b50b1bfa8eb780bebf70feca0d455a0e39c467cfde3577 16607906672 4f3638d9ba4653fb1250cded140a0b7035fa54ccd0db9841a4fee3fad46dfa6a
10 49335f3c2c2628d6335d9720a7bbe9073716552bb65cc2b6a1ee8e619d9769e3 16607839672 704ef84005685914e759acbd47a26ad2ab003d8892010acc6157cb426e1c52a4
11 ed2135bb75e0ae45e2cebf4a029668f10ed7ed86fe75cfca84710db902171669 16608347687 09d8743e14dcc4190b84dbc751d68801a5221d4b65725cefa2d6ebbb5c6cfb19
12 29fb6fb17f09faa2a80348aee9b25ac45f59a002f597fd389caf2d5e2309bfcf 16608947278 77dcd44ad6a3e489b2c68634eeabad773f6329195637a23d0547ad3d9ae0f991
13 3d81933da9e08e49e9ffbaca7bbfd2dae1eeccdc26f70cb8cf03c6be617f0d53 16609210332 e7abdc715801cb1d2b654a9f13b4bfc3e2c4475163aaf00d4d4e95efc209e8e8
~~~

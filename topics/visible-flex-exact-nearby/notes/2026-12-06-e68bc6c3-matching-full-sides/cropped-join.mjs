import {amended} from "./donor.mjs";

await amended("side-ann-join.mjs","d86de3cd7d959f61013d6ce4e431948facbe8efd8a3efeb62cbaec22cf5ed2e5",[
 ["ordered[0].first!==0","ordered[0].first!==ordered[0].firstRequired"],
 ["r.total!==ordered[0].total","r.total!==ordered[0].total||r.firstRequired!==ordered[0].firstRequired"],
 [
  "p[1]<I(\".001\")[0]",
  "p[1]<I(\".0151\")[0]"
 ]
]);

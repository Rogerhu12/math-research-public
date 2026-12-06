import {amended} from "./donor.mjs";
const early=process.env.R422_MATERIAL==="-1";
const charge=early?"I(\".000004695776\")":"I(\".00001004677628\")";
await amended("side-wide-prices.mjs","76fa6cd8b57d36544d5bf77836d10f4f01b663d08ab108ee344918bad4ea3d64",[["I(\".000575\")",early?"I(\".000835\")":"I(\".00073\")"],["I(\".00001004677628\")",charge]]);

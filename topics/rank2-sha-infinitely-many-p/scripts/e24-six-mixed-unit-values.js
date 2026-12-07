"use strict";

const {
  orbit, rotate, addPoints, negatePoint, D, elem, div, equal, inverse,
  mul, one, power, zero
} = require("./e24-primitive-orbit-steinberg-certificate.js");

const point = addPoints(D, [zero, one]);
const weights = [2, 1, -1, -2, -1, 1];
const expected = [[1, 1], [41, 56], [56, 15], [0, 70], [41, 30], [11, 41]];
const expectedOrders = [6, 420, 420, 6, 420, 420];
const orders = [];

for (let i = 0; i < 6; i++) {
  const P = rotate(point, i);
  let value = one;
  for (const T of orbit) {
    for (let j = 0; j < 6; j++) {
      const difference = addPoints(P, negatePoint(rotate(T, j)));
      if (!difference || equal(difference[0], zero) || equal(difference[1], zero)) {
        throw new Error("mixed mark meets the support of W");
      }
      const W = div(power(difference[1], 2), power(difference[0], 3));
      const factor = weights[j] < 0 ? inverse(W) : W;
      value = mul(value, power(factor, Math.abs(weights[j])));
    }
  }
  if (!equal(value, elem(...expected[i]))) throw new Error("mixed value");
  let order = 1;
  while (order <= 5040 && !equal(power(value, order), one)) order++;
  if (order !== expectedOrders[i]) throw new Error("mixed multiplicative order");
  orders.push(order);
}
console.log(JSON.stringify({ values: expected, orders }));

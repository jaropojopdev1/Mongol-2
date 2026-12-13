const scores = [85, 90, 78, 92, 88];

const total = scores.reduce((sum, score) => sum + score, 0);
const average = total / scores.length;

console.log("Average:", average);

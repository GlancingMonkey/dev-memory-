// JavaScript 예시 — 배열 메서드 · 객체 · 반복문

function sumEven(arr) {
  // 배열에서 짝수만 더한다
  let total = 0;
  for (let i = 0; i < arr.length; i++) {
    if (arr[i] % 2 === 0) total += arr[i];
  }
  return total;
}

function capitalizeWords(sentence) {
  // 각 단어의 첫 글자를 대문자로 바꾼다
  return sentence
    .split(' ')
    .map((word) => word.charAt(0).toUpperCase() + word.slice(1))
    .join(' ');
}

function groupByLength(words) {
  // 단어를 글자 수별로 묶는다
  const groups = {};
  for (const word of words) {
    const key = word.length;
    if (!groups[key]) groups[key] = [];
    groups[key].push(word);
  }
  return groups;
}

function countDown(n) {
  // n부터 1까지 거꾸로 센 배열을 재귀로 만든다
  if (n <= 0) return [];
  return [n, ...countDown(n - 1)];
}

const findMax = (nums) => {
  // 가장 큰 수를 찾는다
  let best = nums[0];
  for (const n of nums) {
    if (n > best) best = n;
  }
  return best;
};

module.exports = { sumEven, capitalizeWords, groupByLength, countDown, findMax };

/** Scroll hold, then a short blend into the next chapter. */
export function chapterAim(spans, scroll, hold = 0.72) {
  const last = spans.length - 1;
  if (last < 0) return 0;
  let aim = 0;
  for (let i = 0; i < spans.length; i++) {
    const { start, end } = spans[i];
    if (scroll < start || scroll >= end) continue;
    const span = end - start || 1;
    const u = (scroll - start) / span;
    const blend = u <= hold ? 0 : Math.min(1, (u - hold) / (1 - hold));
    aim = i + (i < last ? blend : 0);
  }
  if (scroll >= spans[last].end) aim = last;
  return aim;
}

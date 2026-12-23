/** Cho các phần tử hiện dần lên, cái sau trễ hơn cái trước một chút. Bỏ qua nếu máy tắt hiệu ứng. */
export function reveal(elements: Iterable<Element>, stagger = 45): void {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  [...elements].forEach((el, i) => {
    el.animate([{ opacity: 0, transform: 'translateY(10px)' }, { opacity: 1, transform: 'none' }], {
      duration: 320,
      delay: i * stagger,
      easing: 'cubic-bezier(0.2, 0.7, 0.2, 1)',
      fill: 'backwards',
    });
  });
}

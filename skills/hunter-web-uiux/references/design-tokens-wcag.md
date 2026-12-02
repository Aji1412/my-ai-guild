# Design Tokens & WCAG AA

- Consume `shared/brand_tokens.json` (`primitive` -> `semantic` -> `component`) instead of inventing one-off hex colors.
- Minimum contrast: `4.5:1` for normal text, `3:1` for large headings and UI controls.
- Use semantic HTML5 landmarks (`<header>`, `<nav>`, `<main>`, `<section>`, `<footer>`), real `<button>`/`<a>`, and keyboard focus rings.
- Respect `@media (prefers-reduced-motion: reduce)` for all CSS/JS animations.

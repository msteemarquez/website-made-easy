# Font pairs

All free from Google Fonts. Pick one pair, paste its link into every page's `<head>` (replacing the Manrope link), and set the two font lines and the weight in `tokens.css`.

| Feel | Headings | Text | `--display-weight` | Link to paste |
| --- | --- | --- | --- | --- |
| Modern and clean (default) | Manrope | Manrope | 600 | `https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap` |
| Quiet luxury | Cormorant Garamond | Manrope | 500 | `https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Manrope:wght@400;500;600;700&display=swap` |
| Editorial | Playfair Display | Inter | 500 | `https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;1,500&family=Inter:wght@400;500;600;700&display=swap` |
| Warm and friendly | Fraunces | Instrument Sans | 500 | `https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500&family=Instrument+Sans:wght@400;500;600;700&display=swap` |
| Bold and confident | Bricolage Grotesque | Instrument Sans | 700 | `https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Instrument+Sans:wght@400;500;600;700&display=swap` |
| Crisp professional | Montserrat | Source Sans 3 | 600 | `https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700&family=Source+Sans+3:wght@400;600;700&display=swap` |
| Classic and calm | DM Serif Display | DM Sans | 400 | `https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@400;500;600;700&display=swap` |

In `tokens.css`, for example for Quiet luxury:

```css
--font-display: "Cormorant Garamond", Georgia, serif;
--font-body: "Manrope", system-ui, sans-serif;
--display-weight: 500;
--display-tracking: -0.01em;   /* serif headings need less tightening */
```

Serif headings: set `--display-tracking` between `-0.01em` and `-0.02em`. Sans headings: `-0.03em` to `-0.045em`.
If the client has brand fonts that aren't on Google Fonts, put the font files in `site/assets/fonts/` and add `@font-face` rules at the top of `site/assets/site.css`.

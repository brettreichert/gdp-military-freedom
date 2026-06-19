# Overleaf setup

Upload the entire `paper/` folder to Overleaf (or sync via Git).

## Compile

Set main document to `main.tex` and compile with pdfLaTeX + BibTeX.

## Figures

Copy these from `../output/` into `paper/figures/`:

- `plot_marginal_effects_freedom.png`
- `plot_faceted_freedom_2022.png`
- `plot_grouped_slopes_2022.png`

```bash
mkdir -p paper/figures
cp output/plot_marginal_effects_freedom.png paper/figures/
cp output/plot_faceted_freedom_2022.png paper/figures/
cp output/plot_grouped_slopes_2022.png paper/figures/
```

## Structure

| File | Role |
|------|------|
| `main.tex` | Full article outline with section stubs |
| `tables/regression_main.tex` | Main results table |
| `references.bib` | Starter bibliography (expand) |
| `figures/` | Upload PNGs here |

## Next writing steps

1. Fill the abstract (last)
2. Expand Section 2 (literature) with 15--25 sources
3. Add threat/conflict controls to robustness
4. Decide target journal (e.g., *Journal of Peace Research*, *Defence and Peace Economics*, *International Studies Quarterly*)

# Potion Problem Documentation Project

## Overview
This project contains mathematical documentation for the "Potion Problem" - a probability puzzle that elegantly demonstrates how the expected value equals Euler's number (e).

## Key Files

### Documentation
- `elegant_solution.md` - English version of the mathematical explanation
- `elegant_solution-ja.md` - Japanese version (日本語版)
- `elegant_solution.html` - Modern HTML version with MathJax rendering (English)
- `elegant_solution-ja.html` - HTML version with proper LaTeX notation (Japanese)

### LaTeX Files (for PDF generation)
- `elegant_solution.tex` - English LaTeX source
- `elegant_solution-ja.tex` - Japanese LaTeX source (requires pdflatex with CJK support)
- `elegant_solution-ja-xelatex.tex` - Japanese LaTeX source for XeLaTeX

### Utilities
- `fix_unicode_math.py` - Python script to convert Unicode math notation to LaTeX

### Reference Documentation
- `数学論文に引用すべき正確な参考文献の包括的調査結果.md` - Comprehensive reference survey
- `学術論文の参考文献一覧：ベストプラクティスに基づく包括的な出典表記.md` - Academic reference list

## Mathematical Content
The problem explores:
- Probability theory and stopping times
- The Irwin-Hall distribution
- Connection to Euler's number through factorial series
- Formal verification in Lean 4

## Technical Notes

### HTML Generation
- Uses MathJax 3 for beautiful mathematical rendering
- Responsive design with Cambria Math font
- Fixed Unicode mathematical symbols issue by converting to proper LaTeX notation

### Unicode Math Fix
The original markdown files used Unicode subscripts (₁, ₂, etc.) which don't render properly in MathJax. The corrected HTML files use proper LaTeX notation:
- Unicode subscripts (₀₁₂₃₄₅₆₇₈₉ₙₘᵢₖ) → LaTeX (_0, _1, etc.)
- Mathematical symbols (τ, Ω, ∑, ∫) → LaTeX commands (\tau, \Omega, \sum, \int)

### Building PDFs
- English: `pdflatex elegant_solution.tex`
- Japanese: `xelatex elegant_solution-ja-xelatex.tex` (requires Noto CJK fonts)

## Recent Updates
- Created HTML versions with modern CSS and MathJax support
- Fixed mathematical notation issues in Japanese HTML
- Added proper references with DOI links
- Implemented responsive design for mobile devices
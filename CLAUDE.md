# Potion Problem Documentation Project

## Overview
This project contains mathematical documentation for the "Potion Problem" (媚薬問題) - a probability puzzle that elegantly demonstrates how the expected value equals Euler's number (e). The main theorem **E[τ] = e** has been formally verified in Lean 4 without any sorries in the core proof.

## Document Workflow

### Primary Workflow: TeX → Markdown → HTML

**LaTeX files are the authoritative source** for this project. All edits should be made to the TeX files, with Markdown and HTML generated automatically.

```bash
# Basic conversion commands
pandoc -f latex -t markdown --mathjax elegant_solution-ja.tex -o elegant_solution-ja.md
pandoc -f markdown -t html5 --mathjax --standalone elegant_solution-ja.md -o elegant_solution-ja.html

# Or use the automated script
./tex_to_workflow.sh elegant_solution-ja.tex [output_base_name]
```

## Key Files

### LaTeX Source Files (Primary Documents)
- `elegant_solution.tex` - English LaTeX source (complete)
- `elegant_solution-ja.tex` - Japanese LaTeX source (complete, 576 lines) **[RECOMMENDED]**
- `elegant_solution-ja-xelatex.tex` - XeLaTeX variant (incomplete, only 85 lines)

### Generated Documentation
- `elegant_solution.md` - English Markdown (generated from TeX)
- `elegant_solution-ja.md` - Japanese Markdown (generated from TeX)
- `elegant_solution.html` - English HTML with MathJax
- `elegant_solution-ja.html` - Japanese HTML with MathJax

### Utilities
- `fix_unicode_math.py` - Python script to convert Unicode math notation to LaTeX
- `tex_to_workflow.sh` - Automated TeX → MD → HTML conversion script

### Reference Documentation
- `数学論文に引用すべき正確な参考文献の包括的調査結果.md` - Comprehensive reference survey
- `学術論文の参考文献一覧：ベストプラクティスに基づく包括的な出典表記.md` - Academic reference list

## Mathematical Content

### Core Results
- **Main Theorem**: E[τ] = e (expected hitting time equals Euler's number)
- **PMF Formula**: P(τ = n) = (n-1)/n! for n ≥ 2
- **Connection**: Telescoping series to factorial series ∑(1/n!) = e

### Formal Verification in Lean 4
The proof has been **completely formalized without sorries** in the core modules:
- `Basic.lean` - Core PMF definitions
- `FactorialSeries.lean` - Factorial series convergence
- `ProbabilityFoundations.lean` - PMF properties and summability
- `SeriesAnalysis.lean` - Telescoping series proof
- `Main.lean` - Executive summary combining results

Note: `IrwinHallTheory.lean` contains 4 sorries related to advanced geometric interpretations, but these are not required for the main theorem.

## Technical Notes

### Conversion Tools
- **pandoc 3.1.3**: Primary tool for TeX ↔ Markdown conversion
- Preserves Japanese text, mathematical notation, and theorem environments
- MathJax compatibility maintained throughout the pipeline

### Mathematical Notation
- LaTeX notation is preserved in Markdown ($...$, $$...$$)
- MathJax 3 renders mathematics in HTML output
- Unicode mathematical symbols are converted to LaTeX commands for compatibility

### Building PDFs
```bash
# Standard Japanese PDF (recommended)
pdflatex elegant_solution-ja.tex

# Alternative with XeLaTeX (requires Noto CJK fonts)
xelatex elegant_solution-ja-xelatex.tex

# English PDF
pdflatex elegant_solution.tex
```

## Best Practices

1. **Always edit the TeX files** - They are the authoritative source
2. **Use pandoc for conversion** - Maintains consistency and quality
3. **Test mathematical rendering** - Verify MathJax output after conversion
4. **Version control** - Track changes in TeX files, regenerate MD/HTML as needed

## Recent Updates
- Established TeX-first workflow with automated conversion pipeline
- Achieved sorry-free formal verification of main theorem in Lean 4
- Fixed mathematical notation issues with Unicode to LaTeX conversion
- Implemented responsive HTML design with MathJax 3 support
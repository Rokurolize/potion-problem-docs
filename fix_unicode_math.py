#!/usr/bin/env python3
import re

def fix_unicode_math(content):
    """Convert Unicode mathematical subscripts/superscripts to LaTeX notation"""
    
    # Unicode subscripts to LaTeX
    subscript_map = {
        '₀': '_0', '₁': '_1', '₂': '_2', '₃': '_3', '₄': '_4',
        '₅': '_5', '₆': '_6', '₇': '_7', '₈': '_8', '₉': '_9',
        'ₙ': '_n', 'ₘ': '_m', 'ᵢ': '_i', 'ₖ': '_k'
    }
    
    # Unicode superscripts to LaTeX
    superscript_map = {
        '⁰': '^0', '¹': '^1', '²': '^2', '³': '^3', '⁴': '^4',
        '⁵': '^5', '⁶': '^6', '⁷': '^7', '⁸': '^8', '⁹': '^9',
        'ⁿ': '^n', 'ᵏ': '^k', '∞': '\\infty'
    }
    
    # Fix subscripts
    for unicode_char, latex in subscript_map.items():
        content = content.replace(unicode_char, latex)
    
    # Fix superscripts - need to be careful with ^∞
    content = content.replace('^∞', '^{\\infty}')
    for unicode_char, latex in superscript_map.items():
        if unicode_char != '∞':  # Already handled above
            content = content.replace(unicode_char, latex)
    
    # Fix specific patterns that need braces
    # Multiple subscripts/superscripts need braces
    content = re.sub(r'_(\d+)', r'_{\1}', content)
    content = re.sub(r'\^(\d+)', r'^{\1}', content)
    
    # Fix subscript/superscript combinations like S_n-1
    content = re.sub(r'S_n-1', r'S_{n-1}', content)
    content = re.sub(r'T_n-1', r'T_{n-1}', content)
    content = re.sub(r'u_(\d+)', r'u_{\1}', content)
    content = re.sub(r'm_(\d+)', r'm_{\1}', content)
    content = re.sub(r'U_(\d+)', r'U_{\1}', content)
    content = re.sub(r'ω_(\d+)', r'\\omega_{\1}', content)
    
    # Fix fractions with complex denominators
    content = re.sub(r'Vol\(Δ_n-1\)', r'Vol(\\Delta_{n-1})', content)
    
    # Fix special math symbols
    content = content.replace('Δ', '\\Delta')
    content = content.replace('ω', '\\omega')
    content = content.replace('Ω', '\\Omega')
    content = content.replace('τ', '\\tau')
    content = content.replace('σ', '\\sigma')
    content = content.replace('∑', '\\sum')
    content = content.replace('∫', '\\int')
    content = content.replace('∈', '\\in')
    content = content.replace('ℕ', '\\mathbb{N}')
    content = content.replace('ℝ', '\\mathbb{R}')
    content = content.replace('ℱ', '\\mathcal{F}')
    content = content.replace('≥', '\\geq')
    content = content.replace('≤', '\\leq')
    content = content.replace('∞', '\\infty')
    
    return content

# Read the HTML file
with open('/home/ubuntu/workbench/projects/potion-problem-docs/elegant_solution-ja.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Apply fixes
fixed_content = fix_unicode_math(content)

# Write the corrected file
with open('/home/ubuntu/workbench/projects/potion-problem-docs/elegant_solution-ja-corrected.html', 'w', encoding='utf-8') as f:
    f.write(fixed_content)

print("Fixed Unicode math notation in HTML file.")
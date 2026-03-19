"""Insert section 7.3 into Paper 12 v2 document.xml — fixed version"""

path = 'C:/Users/selin/AppData/Local/Temp/paper12_v2_unpacked/word/document.xml'

with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Strategy: find "Table 5" caption, then find the NEXT <w:pBdr> after it
table5_marker = 'Table 5. Complete force predictions across the merkabit series.'
table5_idx = content.find(table5_marker)
if table5_idx == -1:
    print("ERROR: Could not find Table 5")
    exit(1)
print(f"Found Table 5 at char {table5_idx}")

# Find the <w:pBdr> divider AFTER Table 5 (before Section 8)
divider_idx = content.find('<w:pBdr>', table5_idx)
if divider_idx == -1:
    print("ERROR: Could not find divider after Table 5")
    exit(1)

# Go back to find the <w:p> that contains this divider
divider_p_start = content.rfind('<w:p>', table5_idx, divider_idx)
print(f"Found divider paragraph at char {divider_p_start}")
print(f"Context: ...{content[divider_p_start:divider_p_start+100]}...")

# Verify Section 8 comes after
sec8_idx = content.find('8. Conclusion', divider_p_start)
print(f"Section 8 at char {sec8_idx} (should be shortly after {divider_p_start})")

new_section = """    <w:p>
      <w:pPr>
        <w:pStyle w:val="Heading2"/>
        <w:spacing w:before="280" w:after="140"/>
      </w:pPr>
      <w:r>
        <w:rPr>
          <w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/>
          <w:b/>
          <w:bCs/>
          <w:color w:val="2E75B6"/>
          <w:sz w:val="28"/>
          <w:szCs w:val="28"/>
        </w:rPr>
        <w:t xml:space="preserve">7.3 The Complete Gauge Boson Identification</w:t>
      </w:r>
    </w:p>
    <w:p>
      <w:pPr><w:spacing w:after="160"/><w:jc w:val="both"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t xml:space="preserve">The four electroweak gauge bosons can now be located exhaustively within the architecture. Three live inside PSL(2,7); the fourth lives in the Eisenstein substrate.</w:t></w:r>
    </w:p>
    <w:tbl>
      <w:tblPr>
        <w:tblW w:w="9360" w:type="dxa"/>
        <w:tblBorders>
          <w:top w:val="single" w:sz="4" w:space="0" w:color="999999"/>
          <w:left w:val="single" w:sz="4" w:space="0" w:color="999999"/>
          <w:bottom w:val="single" w:sz="4" w:space="0" w:color="999999"/>
          <w:right w:val="single" w:sz="4" w:space="0" w:color="999999"/>
          <w:insideH w:val="single" w:sz="4" w:space="0" w:color="999999"/>
          <w:insideV w:val="single" w:sz="4" w:space="0" w:color="999999"/>
        </w:tblBorders>
        <w:tblLayout w:type="fixed"/>
      </w:tblPr>
      <w:tblGrid>
        <w:gridCol w:w="1000"/>
        <w:gridCol w:w="3360"/>
        <w:gridCol w:w="1000"/>
        <w:gridCol w:w="4000"/>
      </w:tblGrid>
      <w:tr>
        <w:tc><w:tcPr><w:tcW w:w="1000" w:type="dxa"/><w:shd w:val="clear" w:fill="2E75B6"/></w:tcPr><w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:b/><w:bCs/><w:color w:val="FFFFFF"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>Boson</w:t></w:r></w:p></w:tc>
        <w:tc><w:tcPr><w:tcW w:w="3360" w:type="dxa"/><w:shd w:val="clear" w:fill="2E75B6"/></w:tcPr><w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:b/><w:bCs/><w:color w:val="FFFFFF"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>Location</w:t></w:r></w:p></w:tc>
        <w:tc><w:tcPr><w:tcW w:w="1000" w:type="dxa"/><w:shd w:val="clear" w:fill="2E75B6"/></w:tcPr><w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:b/><w:bCs/><w:color w:val="FFFFFF"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>Count</w:t></w:r></w:p></w:tc>
        <w:tc><w:tcPr><w:tcW w:w="4000" w:type="dxa"/><w:shd w:val="clear" w:fill="2E75B6"/></w:tcPr><w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:b/><w:bCs/><w:color w:val="FFFFFF"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>Property</w:t></w:r></w:p></w:tc>
      </w:tr>
      <w:tr>
        <w:tc><w:tcPr><w:tcW w:w="1000" w:type="dxa"/><w:shd w:val="clear" w:fill="F2F7FB"/></w:tcPr><w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:b/><w:bCs/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>W&#x207A;</w:t></w:r></w:p></w:tc>
        <w:tc><w:tcPr><w:tcW w:w="3360" w:type="dxa"/><w:shd w:val="clear" w:fill="F2F7FB"/></w:tcPr><w:p><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>Half 1 of Weinberg 26</w:t></w:r></w:p></w:tc>
        <w:tc><w:tcPr><w:tcW w:w="1000" w:type="dxa"/><w:shd w:val="clear" w:fill="F2F7FB"/></w:tcPr><w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>13</w:t></w:r></w:p></w:tc>
        <w:tc><w:tcPr><w:tcW w:w="4000" w:type="dxa"/><w:shd w:val="clear" w:fill="F2F7FB"/></w:tcPr><w:p><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t xml:space="preserve">Order-3, Z&#x2083;-boundary</w:t></w:r></w:p></w:tc>
      </w:tr>
      <w:tr>
        <w:tc><w:tcPr><w:tcW w:w="1000" w:type="dxa"/></w:tcPr><w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:b/><w:bCs/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>W&#x207B;</w:t></w:r></w:p></w:tc>
        <w:tc><w:tcPr><w:tcW w:w="3360" w:type="dxa"/></w:tcPr><w:p><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>Half 2 of Weinberg 26</w:t></w:r></w:p></w:tc>
        <w:tc><w:tcPr><w:tcW w:w="1000" w:type="dxa"/></w:tcPr><w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>13</w:t></w:r></w:p></w:tc>
        <w:tc><w:tcPr><w:tcW w:w="4000" w:type="dxa"/></w:tcPr><w:p><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t xml:space="preserve">Algebraic inverse of W&#x207A; under C</w:t></w:r></w:p></w:tc>
      </w:tr>
      <w:tr>
        <w:tc><w:tcPr><w:tcW w:w="1000" w:type="dxa"/><w:shd w:val="clear" w:fill="F2F7FB"/></w:tcPr><w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:b/><w:bCs/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>Z</w:t></w:r></w:p></w:tc>
        <w:tc><w:tcPr><w:tcW w:w="3360" w:type="dxa"/><w:shd w:val="clear" w:fill="F2F7FB"/></w:tcPr><w:p><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t xml:space="preserve">Fix(C) &#x2229; binary stratum</w:t></w:r></w:p></w:tc>
        <w:tc><w:tcPr><w:tcW w:w="1000" w:type="dxa"/><w:shd w:val="clear" w:fill="F2F7FB"/></w:tcPr><w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>2</w:t></w:r></w:p></w:tc>
        <w:tc><w:tcPr><w:tcW w:w="4000" w:type="dxa"/><w:shd w:val="clear" w:fill="F2F7FB"/></w:tcPr><w:p><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t xml:space="preserve">Order-2, self-conjugate, 12/26 coupling</w:t></w:r></w:p></w:tc>
      </w:tr>
      <w:tr>
        <w:tc><w:tcPr><w:tcW w:w="1000" w:type="dxa"/></w:tcPr><w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:b/><w:bCs/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>&#x03B3;</w:t></w:r></w:p></w:tc>
        <w:tc><w:tcPr><w:tcW w:w="3360" w:type="dxa"/></w:tcPr><w:p><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t xml:space="preserve">Z&#x2083; grading automorphism</w:t></w:r></w:p></w:tc>
        <w:tc><w:tcPr><w:tcW w:w="1000" w:type="dxa"/></w:tcPr><w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>&#x2014;</w:t></w:r></w:p></w:tc>
        <w:tc><w:tcPr><w:tcW w:w="4000" w:type="dxa"/></w:tcPr><w:p><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t xml:space="preserve">Outside PSL(2,7), Eisenstein substrate</w:t></w:r></w:p></w:tc>
      </w:tr>
    </w:tbl>
    <w:p>
      <w:pPr><w:spacing w:before="60" w:after="200"/><w:jc w:val="center"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:i/><w:iCs/><w:color w:val="555555"/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr><w:t xml:space="preserve">Table 6. Complete electroweak gauge boson identification.</w:t></w:r>
    </w:p>
    <w:p>
      <w:pPr><w:spacing w:after="160"/><w:jc w:val="both"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:b/><w:bCs/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t xml:space="preserve">The Z boson. </w:t></w:r><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t xml:space="preserve">The Z boson is self-conjugate (Z = Z&#x0304;), so it must be fixed by charge conjugation C. Theorem 2 proved that C has zero fixed points on the 26 Weinberg elements, so the Z cannot live in the W&#xB1; sector. The fixed set Fix(C) contains 8 elements with orders {1, 2&#x2075;, 4&#xB2;}. Of these, 5 lie in the binary stratum and zero in the Weinberg sector. Excluding the identity, the 4 non-trivial binary candidates split into two pairs: an order-2 pair preserving 12/26 Weinberg elements (same conjugacy class, size 21), and an order-4 pair preserving only 4/26 (conjugacy class size 42). The order-2 pair couples to the W sector imperfectly &#x2014; precisely the Weinberg mixing picture: the Z boson couples to W&#x207A;W&#x207B; but not at full strength, because it is a mixture of the neutral W&#xB3; and the hypercharge boson B. The Z is the order-2 subspace of Fix(C) &#x2229; binary.</w:t></w:r>
    </w:p>
    <w:p>
      <w:pPr><w:spacing w:after="160"/><w:jc w:val="both"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:b/><w:bCs/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t xml:space="preserve">The Z mass. </w:t></w:r><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t xml:space="preserve">From the Weinberg relation m_Z = m_W / cos &#x03B8;_W with sin&#xB2;&#x03B8;_W = 3/13:</w:t></w:r>
    </w:p>
    <w:p>
      <w:pPr><w:spacing w:before="140" w:after="140"/><w:jc w:val="center"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:b/><w:bCs/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t xml:space="preserve">m_Z = 47v&#x221A;13 / (144&#x221A;10) = 91.63 GeV</w:t></w:r>
    </w:p>
    <w:p>
      <w:pPr><w:spacing w:after="160"/><w:jc w:val="both"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t xml:space="preserve">against the measured 91.19 GeV &#x2014; a 0.48% match. The ratio m_Z/m_W = &#x221A;(13/10) is exact within the architecture.</w:t></w:r>
    </w:p>
    <w:p>
      <w:pPr><w:spacing w:after="160"/><w:jc w:val="both"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:b/><w:bCs/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t xml:space="preserve">The photon. </w:t></w:r><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t xml:space="preserve">PSL(2,7) is simple with trivial centre, so no non-identity element acts trivially on all strata. The photon cannot be a group element. The only elements preserving all three strata simultaneously are the six S&#x2083; stabiliser elements, but these permute the Weinberg halves non-trivially. The photon is the Z&#x2083; grading automorphism itself: the structure e &#x21A6; &#x03C9;&#x1D4F;e that assigns electric charge &#x03C9;&#x2070;, &#x03C9;&#xB9;, &#x03C9;&#xB2; to the three colour sectors. It lives in the Eisenstein lattice &#x2124;[&#x03C9;] outside PSL(2,7). Physically: the photon is the gauge boson of U(1)_EM, the unbroken diagonal subgroup after electroweak symmetry breaking.</w:t></w:r>
    </w:p>
    <w:p>
      <w:pPr><w:spacing w:after="160"/><w:jc w:val="both"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:b/><w:bCs/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t xml:space="preserve">Isolation of 47. </w:t></w:r><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t xml:space="preserve">The formula m/v = [N_c(h+4)&#x2212;1]/h&#xB2; was tested across N_c = 1,...,5 and Coxeter numbers h = 2,...,30. The only match to a known particle mass occurs at (N_c = 3, h = 12): the W boson at 0.02%. No other (N_c, h) pair produces any Standard Model mass within 10%. The numerator sequence 16N_c &#x2212; 1 = {15, 31, 47, 63, 79} follows Mersenne structure at N_c = 1, 2, 4 but 47 breaks the pattern &#x2014; the W boson mass sits at the unique non-Mersenne slot. The formula is architecturally singled out, not one point on a family curve.</w:t></w:r>
    </w:p>
    <w:p>
      <w:pPr><w:spacing w:after="160"/><w:jc w:val="both"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:b/><w:bCs/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t xml:space="preserve">The hierarchy. </w:t></w:r><w:r><w:rPr><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t xml:space="preserve">The four electroweak bosons form a hierarchy from the continuous substrate to the discrete group:</w:t></w:r>
    </w:p>
    <w:p>
      <w:pPr><w:spacing w:after="40"/><w:ind w:left="720"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Consolas" w:cs="Consolas" w:eastAsia="Consolas" w:hAnsi="Consolas"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t xml:space="preserve">&#x03B3;  &#x2014; Z&#x2083; grading of &#x2124;[&#x03C9;]     (continuous, massless, outside PSL(2,7))</w:t></w:r>
    </w:p>
    <w:p>
      <w:pPr><w:spacing w:after="40"/><w:ind w:left="720"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Consolas" w:cs="Consolas" w:eastAsia="Consolas" w:hAnsi="Consolas"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t xml:space="preserve">Z  &#x2014; Fix(C) &#x2229; binary          (discrete pair, massive, neutral)</w:t></w:r>
    </w:p>
    <w:p>
      <w:pPr><w:spacing w:after="40"/><w:ind w:left="720"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Consolas" w:cs="Consolas" w:eastAsia="Consolas" w:hAnsi="Consolas"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t xml:space="preserve">W&#xB1; &#x2014; 13+13 Weinberg split     (discrete 13-sets, massive, charged)</w:t></w:r>
    </w:p>
    <w:p>
      <w:pPr><w:spacing w:after="160"/><w:ind w:left="720"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Consolas" w:cs="Consolas" w:eastAsia="Consolas" w:hAnsi="Consolas"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t xml:space="preserve">g  &#x2014; 36 order-7 Z&#x2083;-boundary    (E&#x2086; roots, massless in confinement)</w:t></w:r>
    </w:p>
"""

content = content[:divider_p_start] + new_section + content[divider_p_start:]

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"SUCCESS: Inserted section 7.3 ({len(new_section)} chars) before Section 8 divider")

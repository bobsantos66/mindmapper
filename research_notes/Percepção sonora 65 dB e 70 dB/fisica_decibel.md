# Physics of the decibel scale applied to 65 dB vs 70 dB (independent of perception)

Conventions used in these notes. "Computed" means I calculated it here (Python, double precision) from a formula that is itself cited; it is not a figure copied from a source. "Opened" means I fetched the page in this session. URLs listed are only those I actually fetched or saw in search results (search-only ones are labelled). Today = 2026-12-02.

## 1. Definitions (dB SPL, intensity level, power level) and why 20·log10 for pressure but 10·log10 for intensity/power

### Takeaway
All three levels are 10·lg of an energy-like (power-like) ratio. Intensity and power are already power quantities. Pressure is a field quantity, and intensity ∝ p², so 10·lg(p²/p0²) = 20·lg(p/p0). The factors are therefore the same physics, written differently.

### Cited Findings
- Sound pressure level: L_p = 20 log10(p/p0) dB, with p the RMS sound pressure; the usual reference in air is p0 = 20 µPa. Proper notation is L_p/(20 µPa) or L_p (re 20 µPa); "dB SPL" is common but not accepted by the SI. 1 Pa corresponds to about 94 dB. — [Wikipedia: Sound pressure](https://en.wikipedia.org/wiki/Sound_pressure) (opened; secondary source, which cites NIST SP 811 and ANSI S1.1-2013)
- In water a 1 µPa reference is used; the references are defined in ANSI/ASA S1.1-2013. — [Wikipedia: Sound pressure](https://en.wikipedia.org/wiki/Sound_pressure) (opened; I did not open ANSI S1.1 itself)
- Sound intensity level: SIL = (10 dB)·log10(I/I0), with I0 = 1 pW/m² when the threshold of hearing is the reference. Sound pressure level: SPL = (20 dB)·log10(p/p0), with p0 = 20 µPa. — [Understanding Sound, "Decibels (the math)" (Buffalo State College open textbook, CC BY 4.0)](https://pressbooks.pub/sound/chapter/decibels-the-math/) (opened)
- Why the factor differs: "The SIL of a sound always equals its SPL (unless you mix and match reference levels)... the 'extra' factor of two in the SPL equation exactly compensates for the square in I = p²/(ρc)." — [Understanding Sound](https://pressbooks.pub/sound/chapter/decibels-the-math/) (opened)
- Sound power level: L_W = 10 log10(P/P0) dB, with P0 = 1 pW. P0 is defined as the power of the reference intensity I0 = 1 pW/m² through A0 = 1 m². — [Wikipedia: Sound power](https://en.wikipedia.org/wiki/Sound_power) (opened)
- The same page derives L_W = L_p + 10 log10(A_S/A0), where A_S encloses the source. For a source over a reflecting plane at distance r this becomes L_W = L_p + 10 log10(2πr²/A0). The page marks one derivation step "citation needed". — [Wikipedia: Sound power](https://en.wikipedia.org/wiki/Sound_power) (opened)
- In a plane progressive wave, I = p²/z0 (z0 = characteristic specific acoustic impedance), and by definition I0 = p0²/z0. Hence ½·ln(I/I0) = ln(p/p0), which is the Np form of the 20·lg expression. — [Wikipedia: Sound power](https://en.wikipedia.org/wiki/Sound_power) (opened)
- Sound power P = A·p²/(ρc)·cosθ. Example given: SPL 85 dB (p = 0.356 Pa) in air with ρ = 1.2 kg/m³ and c = 343 m/s through 1 m² gives P ≈ 0.3 mW. — [Wikipedia: Sound power](https://en.wikipedia.org/wiki/Sound_power) (opened)
- HyperPhysics (R. Nave, Georgia State Univ.) gives the intensity-level form: dB = 10·log10(I/I0) above the standard threshold of hearing. It presents the decibel as a relative measure on a power-of-ten scale. — [HyperPhysics: Decibels](http://hyperphysics.phy-astr.gsu.edu/hbase/Sound/db.html) (opened; secondary source; the formula appears only as an image, but the surrounding text and the worked "10,000 times threshold = 40 dB" example confirm it)
- Standards: ISO 80000-8 second edition is dated 2020-02 and replaces the 2007 edition. Its stated scope is names, symbols, definitions and units for acoustics quantities. It states that lg means log10. — [ISO 80000-8:2020 preview, hosted by elstandard.se](https://elstandard.se/documents/preview/3293001) (opened; the free preview shows only the front matter, Section 4 and the contents, not Table 1 with the level definitions)
- Level definitions with dB, Np and B relations (1 dB = (1/20) ln10 Np) are given in Wikipedia and attributed to IEC 60027-3 and NIST SP 811. — [Wikipedia: Sound pressure](https://en.wikipedia.org/wiki/Sound_pressure) and [Wikipedia: Sound power](https://en.wikipedia.org/wiki/Sound_power) (opened)

### Inferences
- Computed: with p0 = 20 µPa and I0 = 1 pW/m², the two references are consistent only if ρc = p0²/I0 = (2×10⁻⁵)²/10⁻¹² = 400 Pa·s/m. Real air (ρ = 1.2, c = 343 gives ρc ≈ 412 Pa·s/m) differs slightly. So "SIL = SPL" holds to a few tenths of a dB at most. The 400 figure is my arithmetic, not a cited value.
- Computed: 1 Pa → 20 log10(1/2×10⁻⁵) = 93.98 dB, which matches the cited "≈94 dB".

### Gaps
- I could not open the text of ISO 80000-8 Table 1 or ANSI/ASA S1.1-2013 (paywalled). The definitions above are verified only through secondary sources (Wikipedia, which cites them, and the Buffalo State textbook).
- Edition status: the search results show an "ISO 80000-8:2020/PRF Amd 1:2025" draft and a Slovak catalogue entry for "Amd 1:2025". A Wikipedia link label says "ed-3". I did not open these, so I do not know whether a third edition exists as of 2026. I saw no evidence that the level definitions changed.
- No Kinsler, Everest or Rossing text was opened; the textbook-level confirmation comes only from the open Buffalo State book and Wikipedia.

## 2. Exact ratios for +5 dB; absolute pressure, intensity and power at 65 and 70 dB

### Takeaway
+5 dB means intensity or power × 10^0.5 = 3.162 (+216%), and pressure × 10^0.25 = 1.778 (+77.8%). In absolute terms, 65 dB SPL is about 0.0356 Pa RMS and 70 dB SPL about 0.0632 Pa RMS; the pressure difference is only about 27.7 mPa.

### Cited Findings
- Formulas used: L_p = 20 log10(p/p0) with p0 = 20 µPa — [Wikipedia: Sound pressure](https://en.wikipedia.org/wiki/Sound_pressure) (opened); SIL = 10 log10(I/I0) with I0 = 1 pW/m² — [Understanding Sound](https://pressbooks.pub/sound/chapter/decibels-the-math/) (opened).
- Rule of thumb: multiply intensity by 2 → +3 dB; multiply by 10 → +10 dB. — [Understanding Sound](https://pressbooks.pub/sound/chapter/decibels-the-math/) (opened)
- Cross-check from a separate source: a 85 dB SPL tone has p = 0.356 Pa. — [Wikipedia: Sound power](https://en.wikipedia.org/wiki/Sound_power) (opened). Computed with p = 20 µPa × 10^(85/20) = 0.3557 Pa, which agrees.

### Computed arithmetic (all from the formulas above)
- ΔL = 70 − 65 = 5 dB.
- Intensity or power ratio: I2/I1 = 10^(ΔL/10) = 10^0.5 = 3.1623.
- Pressure ratio: p2/p1 = 10^(ΔL/20) = 10^0.25 = 1.7783. Check: (1.7783)² = 3.1623.
- Percent changes: intensity +216.2%; pressure +77.8%.
- Absolute pressure (RMS):
  - 65 dB: p = 20 µPa × 10^(65/20) = 20×10⁻⁶ × 10^3.25 = 20×10⁻⁶ × 1778.28 = 0.035566 Pa (≈ 35.6 mPa).
  - 70 dB: p = 20×10⁻⁶ × 10^3.5 = 20×10⁻⁶ × 3162.28 = 0.063246 Pa (≈ 63.2 mPa).
  - Difference: 0.02768 Pa (27.7 mPa).
  - Context: 1 atm ≈ 101,325 Pa, so both pressures are about 3.5×10⁻⁷ and 6.2×10⁻⁷ of atmospheric pressure. I computed this from the standard value of atmospheric pressure, which I did not open.
- Intensity, using I0 = 1 pW/m²:
  - 65 dB: I = 10⁻¹² × 10^6.5 = 3.162×10⁻⁶ W/m² (3.16 µW/m²).
  - 70 dB: I = 10⁻¹² × 10^7 = 1.000×10⁻⁵ W/m² (10 µW/m²).
  - Difference: 6.84 µW/m².
- Power through a surface, using the relation P = A·I from the sound power page: through 1 m² the acoustic power is 3.16 µW at 65 dB and 10 µW at 70 dB. For any fixed geometry the ratio is the same 3.16.
- Real sources: an L_W (power level) difference of 5 dB is likewise a 3.16× power ratio (L_W = 10 log10(P/1 pW)). Whether L_p changes by 5 dB also depends on directivity, distance and room, since L_W = L_p + 10 log10(A_S/A0). — [Wikipedia: Sound power](https://en.wikipedia.org/wiki/Sound_power) (opened)
- Sanity check on 65 dB → 70 dB: 65 dB is 10^6.5 = 3.16×10⁶ times the reference intensity, and 70 dB is 10^7 = 10⁷ times.

### Inferences
- "70 dB has 3.16 times the acoustic energy flux of 65 dB" is exact for the same measurement point and weighting. "70 dB has 1.78 times the pressure amplitude" is the same statement in pressure terms. Neither implies the sound is "3.16 times louder"; loudness is a perceptual quantity outside this scope.
- Because the pressure differences are tiny in absolute terms (tens of mPa), the dB scale is the only practical way to compare these levels. Linear pressure numbers are awkward.

### Gaps
- I did not locate a primary-source table (NIST/NPL) with 65 dB and 70 dB in pascals; the Pa values are computed, not quoted.

## 3. dB SPL vs dB(A) vs dB(C); what changes for dBA (IEC 61672)

### Takeaway
dB SPL (flat/Z) is the unweighted RMS pressure level re 20 µPa. dB(A) and dB(C) apply standardized frequency filters (normalized to 0 dB at 1 kHz) before the level is computed. Two readings of "65 dB" and "70 dB" are only comparable if they use the same weighting. The 5 dB difference in energy terms holds within a single weighting, but a given real-world noise can have a different dBA and dB SPL value, so the physical pressure behind "65 dBA" is not fixed by that number alone.

### Cited Findings
- A-weighting is the most commonly used of a family of curves defined in IEC 61672:2003 and various national standards. It is abbreviated dB(A) or dBA. Measurements referred to a calibrated microphone are in dB SPL re 20 µPa. — [Wikipedia: A-weighting](https://en.wikipedia.org/wiki/A-weighting) (opened)
- IEC 61672 requires A-weighting to be fitted to all sound level meters. C-weighting is mandated at least for testing in precision (Class 1) meters. Z (zero) weighting was introduced in IEC 61672 (2003) to replace the flat or linear weighting, with a flat response from 10 Hz to 20 kHz ±1.5 dB. The old B and D weightings are no longer in the body of the standard. — [Wikipedia: A-weighting](https://en.wikipedia.org/wiki/A-weighting) (opened; one sentence on Z-weighting carries a "failed verification" tag on that page, so treat the ±1.5 dB tolerance as unverified)
- IEC 61672 defines A(f) and C(f) with tables and tolerance limits, and gives analytic functions: R_A(f) = 12194²f⁴ / [(f²+20.6²)·√((f²+107.7²)(f²+737.9²))·(f²+12194²)], A(f) = 20 log10 R_A(f) − 20 log10 R_A(1000) ≈ 20 log10 R_A(f) + 2.00 dB. R_C(f) = 12194²f² / [(f²+20.6²)(f²+12194²)], C(f) ≈ 20 log10 R_C(f) + 0.06 dB. — [Wikipedia: A-weighting](https://en.wikipedia.org/wiki/A-weighting) (opened)
- Current edition: IEC 61672-1:2013 "Electroacoustics – Sound level meters – Part 1: Specifications" (the IEC webstore listing says so). It specifies time-weighting, integrating-averaging and integrating sound level meters. — [IEC webstore listing, seen in search results only](https://webstore.iec.ch/en/publication/5708) (search snippet; page not opened). The ANSI adoption is ANSI/ASA S1.4-2014 Part 1 (R2019) — [ANSI preview, search result only](https://webstore.ansi.org/preview-pages/ASA/preview_ANSI+ASA+S1.4-2014+Part+1+IEC+61672-1-2013+(R2019).pdf?srsltid=AY6E962AB4Zjx06MdDkAG7xsiLgTcn0oKtzZPl2nP0UnraLAbfYThkjL) (snippet only).
- The Wikipedia SPL page says most sound level meters report A, C and Z weighted decibels and must meet IEC 61672 (it labels the edition "2013"). — [Wikipedia: Sound pressure](https://en.wikipedia.org/wiki/Sound_pressure) (opened)
- A-weighting is said to be based on the 40-phon equal-loudness curve, but research from the 1960s found pure-tone equal-loudness data not directly relevant to noise perception. — [Wikipedia: A-weighting](https://en.wikipedia.org/wiki/A-weighting) (opened; that sentence has a "citation needed" tag on the page)
- NIOSH expresses its occupational limit in A-weighted terms: REL = 85 dBA over an 8-hour day, with a 3 dBA exchange rate (each +3 dBA halves the allowable time). — [CDC/NIOSH: Noise-Induced Hearing Loss](https://www.cdc.gov/niosh/noise/about/noise.html) (opened; page dated Dec 2023 / reviewed Jan 2024; the 3 dBA exchange rate is stated in the figure caption)
- Wikipedia notes that WHO "safe listening" peak limits and EU Directive peak limits are expressed as C-weighted peak levels (e.g. 140 dB(C) peak WHO global standard). — [Wikipedia: Sound pressure, examples table](https://en.wikipedia.org/wiki/Sound_pressure) (opened; secondary, I did not open WHO or the Directive)

### Computed arithmetic (from the cited analytic formulas)
- Weighting values at octave-band centres (A / C, dB): 63 Hz −26.2 / −0.8; 125 Hz −16.2 / −0.2; 250 Hz −8.7 / 0.0; 500 Hz −3.2 / 0.0; 1 kHz 0.0 / 0.0; 2 kHz +1.2 / −0.2; 4 kHz +1.0 / −0.8; 8 kHz −1.1 / −3.0. These are values of the formula, not the standard's tabulated nominal values with tolerances.
- Example: a pure 125 Hz tone with L_p = 70 dB SPL reads about 70 − 16.2 = 53.8 dBA, but about 69.8 dBC. A pure 4 kHz tone at 70 dB SPL reads about 71.0 dBA.
- Consequence: "65 dBA" and "70 dBA" differ by 5 dB after weighting. Whether the underlying unweighted pressure also differs by 5 dB depends on whether the spectral shape stays the same between the two cases. For a broadband noise whose spectrum merely scales, it does.

### Inferences
- A "5 dB" comparison is physically unambiguous (×3.16 in intensity) only if both numbers share the same weighting, time weighting (F/S/Leq) and measurement point. For urban noise, dBA is typically a few dB below unweighted dB SPL because low-frequency content is attenuated. I computed the filter values but did not locate a cited statement of the typical A-to-Z offset for traffic noise.

### Gaps
- I did not open the IEC 61672-1:2013 text or the IEC webstore page; the 2013 edition is confirmed only via search-result snippets and Wikipedia. I did not find any evidence of a newer edition as of 2026, but I did not search specifically for one (the search returned only the 2013 edition and its adoptions).
- No source opened for a typical dBA vs dB SPL offset for common noise.

## 4. Adding decibels (two 65 dB sources; reaching 70 dB) and distance effect (inverse-square, 6 dB per doubling; distance for 5 dB)

### Takeaway
Levels add through intensity (energy): two equal 65 dB incoherent sources give 68.0 dB; three give 69.8 dB; about 3.16 equal sources are needed for exactly +5 dB (70.0 dB). In a free field, L_p changes by 20·log10(r1/r2): about 6.02 dB per doubling of distance, and a 5 dB change corresponds to a distance ratio of 10^0.25 = 1.778 (about 44% closer for +5 dB).

### Cited Findings
- For n incoherent sources: L_Σ = 10 log10(10^(L1/10) + ... + 10^(Ln/10)) dB. — [Wikipedia: Sound pressure, "Multiple sources"](https://en.wikipedia.org/wiki/Sound_pressure) (opened)
- Sound intensities add, levels do not. "Two 80 dB vacuums create a sound level of just 83 dB"; doubling intensity adds 3 dB; two identical 40 dB sources give 43 dB; reaching 110 dB from 80 dB needs 1000 such sources (×10 intensity per +10 dB). — [Understanding Sound](https://pressbooks.pub/sound/chapter/decibels-the-math/) (opened)
- Engineering Toolbox (search snippet) gives the same: two identical sources +3 dB, three sources +4.8 dB; cstiacoustics.com and sonitron.be (search snippets) say the same for two equal sources. — [Engineering Toolbox, search snippet only](https://www.engineeringtoolbox.com/adding-decibel-d_63.html); these are commercial/engineering sites, not opened.
- Inverse-proportional law: sound pressure ∝ 1/r, coming from the inverse-square law for intensity. When L_p1 is measured at r1, the level at r2 is L_p2 = L_p1 + 20 log10(r1/r2) dB. The measuring distance should always be stated when quoting a source's SPL, and 1 m is a common standard distance. — [Wikipedia: Sound pressure](https://en.wikipedia.org/wiki/Sound_pressure) (opened)
- HyperPhysics notes the inverse-square law can be used to estimate dB at another distance in an open area. — [HyperPhysics: Decibels](http://hyperphysics.phy-astr.gsu.edu/hbase/Sound/db.html) (opened)
- For an omnidirectional point source in free space, the L_W numerically equals the SPL at a distance of 0.2821 m (stated on the sound power page, citing a calculator site). — [Wikipedia: Sound power](https://en.wikipedia.org/wiki/Sound_power) (opened; secondary)

### Computed arithmetic
- Two equal 65 dB incoherent sources: L = 10 log10(2 × 10^6.5) = 65 + 3.01 = 68.01 dB.
- Three equal sources: 65 + 10 log10(3) = 65 + 4.77 = 69.77 dB. Four equal sources: 65 + 6.02 = 71.02 dB.
- Number of equal 65 dB sources for exactly 70 dB: N = 10^0.5 = 3.162. So the "~3.2 sources" figure is correct as a continuous quantity; in practice, three give 69.8 dB and four give 71.0 dB.
- Adding an extra, different source to one 65 dB source to reach 70 dB: required extra intensity = (3.162 − 1) × I(65 dB) = 2.162 × 3.16 µW/m² = 6.84 µW/m², which is itself a level of 10 log10(2.162) + 65 = 68.35 dB. Check: 65 dB + 68.35 dB sources → 10 log10(10^6.5 + 10^6.835) = 70.0 dB.
- 65 dB combined with another 70 dB source gives 10 log10(10^6.5 + 10^7) = 71.19 dB (not 135 dB, and not 70 + 65).
- Distance for +5 dB (free field, point source, same source): r2/r1 = 10^(−5/20) = 0.5623, i.e. moving about 43.8% closer. Going from 70 to 65 dB requires r2/r1 = 10^0.25 = 1.778, i.e. 77.8% farther. One doubling of distance: 20 log10(2) = 6.02 dB. A 5 dB drop corresponds to 2^(5/6.02) = 1.778 times the distance, which is the same figure.
- Example: if a source is 65 dB at 10 m, it is about 70 dB at 5.62 m. If it is 70 dB at 10 m, it is about 65 dB at 17.8 m.

### Inferences
- The "6 dB per doubling" rule applies only to free-field spherical spreading from a compact source, with no reflections, ground effect, atmospheric absorption or reverberant field. In rooms, the reverberant field limits the drop. Line sources (e.g. busy roads) follow roughly 3 dB per doubling; I did not cite a source for the line-source figure, so treat it as general acoustics knowledge, not a verified claim.
- The summation formula assumes incoherent sources. For perfectly coherent sources (same signal, in phase) pressures add and two 65 dB sources give 71.0 dB (20 log10 2 = +6.02 dB). I computed this; the Wikipedia page only gives the incoherent formula.

### Gaps
- Atmospheric absorption and ground-effect corrections were not researched. No ISO 9613-2 source was opened.
- Line-source (3 dB per doubling) and coherent-addition claims lack an opened source; they are labelled as computed or general knowledge.

## 5. Common misconceptions (linear reading of 65 vs 70)

### Takeaway
The numbers 65 and 70 are logarithmic levels. Their ratio (70/65 = 1.077, "7.7% more") has no physical meaning. The physically meaningful comparisons are the differences in dB, converted to intensity (×3.16) or pressure (×1.78).

### Cited Findings
- The scale is logarithmic: 10× intensity = +10 dB, ×2 = +3 dB; levels do not add arithmetically (two 80 dB vacuums are 83 dB, not 160 dB). — [Understanding Sound](https://pressbooks.pub/sound/chapter/decibels-the-math/) (opened)
- Decibels are a relative measure on a power-of-ten scale, designed so a wide intensity range maps to a small number range (threshold of hearing to the threshold of pain about ten trillion times). — [HyperPhysics: Decibels](http://hyperphysics.phy-astr.gsu.edu/hbase/Sound/db.html) (opened; secondary)
- The SPL value is meaningless without the measurement distance (for specific sources). — [Wikipedia: Sound pressure](https://en.wikipedia.org/wiki/Sound_pressure) (opened)
- The decibel scale has no true zero in physical terms: 0 dB SPL is merely 20 µPa (the reference), not zero pressure; the page also notes that levels below 0 dB are possible. — [Wikipedia: Sound pressure](https://en.wikipedia.org/wiki/Sound_pressure) (opened; I saw the line "lower limit of audibility is defined as SPL of 0 dB" but did not verify the negative-level claim separately, so use only the first half)

### Computed arithmetic
- Linear misreading: 70/65 = 1.0769, i.e. "7.7% (about 8%) more". Correct reading: +5 dB = ×3.16 in intensity (+216%), ×1.78 in pressure (+78%).
- Dividing the opposite way (65/70 = 0.929, "7% less") is likewise meaningless. The correct physical statement: 65 dB has 31.6% of the intensity of 70 dB (10^−0.5 = 0.316) and 56.2% of its pressure (10^−0.25 = 0.562).
- Adding levels linearly: 65 + 65 ≠ 130; the answer is 68 dB.

### Inferences
- Perceived "loudness" is a separate quantity. HyperPhysics states a rule of thumb that it takes about 10× the intensity to sound twice as loud, and gives a just-noticeable difference of about 1 dB — [HyperPhysics: Decibels](http://hyperphysics.phy-astr.gsu.edu/hbase/Sound/db.html) (opened). Applying that rule would imply ×2^(5/10) = ×1.41 for a 5 dB step (my arithmetic); that is a perceptual claim, outside the physics scope of this note, and the rule is only approximate. The report writer should keep it separate from the physical ratios.

### Gaps
- I did not find a source that explicitly documents the "70/65 = 8% louder" misreading; it is an illustrative misconception supplied in the task brief, not a sourced one.

## 6. Real-world examples near 65 and 70 dB (reputable sources only)

### Takeaway
Reputable official sources I opened give few direct 65/70 dB examples. The strongest ones are the US EPA's 70 dB Leq(24h) figure (an energy average, not a peak) and NIOSH's A-weighted benchmarks, which start higher (85 dBA). Other examples come from Wikipedia tables and must be treated as secondary.

### Cited Findings
- US EPA (1974 press release on the "Levels Document"): a 24-hour exposure level of 70 decibels is identified as the level of environmental noise that will prevent any measurable hearing loss over a lifetime; 55 dB outdoors and 45 dB indoors are identified as preventing activity interference and annoyance. The levels are energy averages over periods such as 8 or 24 hours, not single-event peak levels; occasional higher levels are consistent with a 24-hour average of 70 dB if enough relative quiet exists in the remaining time. — [EPA archive: "EPA Identifies Noise Levels Affecting Health and Welfare" (press release dated 2 April 1974)](https://www.epa.gov/archive/epa/aboutepa/epa-identifies-noise-levels-affecting-health-and-welfare.html) (opened). The underlying report is EPA 550/9-74-004; the search snippet also mentions a 5 dB margin of safety in the document ("This value is rounded to 70 dB to provide a slight margin of safety", from a DOE-hosted copy). — [DOE-hosted copy of EPA 1978 "Protective Noise Levels", search snippet only](https://www.energy.gov/documents/epa-1978-protective-noise-levels). I did not open the EPA PDF.
- NIOSH: 85 dBA is the REL (8 h). Sounds around 85 dBA often require raising the voice to be heard at 3 feet. Items at roughly 85–90 dBA: printing presses, lawn mowers, vacuums, power tools. At 95 dBA or more one likely has to shout at 3 feet (e.g. bulldozers, ambulance sirens, chain saws, bars/nightclubs, large sporting events). — [CDC/NIOSH: Noise-Induced Hearing Loss](https://www.cdc.gov/niosh/noise/about/noise.html) (opened). This page gives no examples at 65 or 70 dBA, so it only shows that 65 and 70 dBA lie 15 to 20 dB (a factor of 31.6 to 100 in intensity, computed) below the NIOSH REL.
- Wikipedia's "Examples of sound pressure" table (secondary; the entries cite underlying sources I did not open): a passenger car at 30 km/h at 10 m is 0.04–0.06 Pa, i.e. 65–70 dB SPL (cite [39] on the page, not opened); television (A-weighted, ambient) 75 dB; a WHO/ITU-T "Mode 2" sound allowance for sensitive users (40 h/week, A-weighted) 75 dB; the EPA maximum 70 dB. — [Wikipedia: Sound pressure](https://en.wikipedia.org/wiki/Sound_pressure) (opened)
- Sound power level example (note this is L_W, not SPL): "relatively quiet vacuum cleaner" 10⁻⁵ W = 70 dB re 1 pW; hair dryer 60 dB; the table is attributed to Engineering Toolbox. — [Wikipedia: Sound power](https://en.wikipedia.org/wiki/Sound_power) (opened; secondary; do not confuse L_W with SPL at a listener's position)

### Inferences
- Because EPA's 70 dB is an A-weighted-style long-term average (the press release does not say "dBA" explicitly; the level is described as "decibels"; I did not verify the weighting from the report text), it should not be quoted as an "instantaneous 70 dB" example.
- If the report writer wants everyday 65 vs 70 dB examples (conversation, traffic, appliances), they are not available from the official pages I could open; leave them out or cite them as secondary.

### Gaps
- The CDC page I tried for typical dB examples (`https://www.cdc.gov/hearing-loss/about/what-noises-cause-hearing-loss.html`) returned a 404 "page not found" and was not used. I did not find a replacement URL.
- I did not open any WHO document directly (WHO values are quoted only through Wikipedia). The EPA 1974 report PDF was not opened; I relied on the press release.
- No source was found that provides a verified, weighting-specific "typical" example precisely at 65 dBA versus 70 dBA from CDC, WHO or EPA.

## Source quality summary (for the report writer)
- Opened and used: Wikipedia (Sound pressure, Sound power, A-weighting; secondary but they cite NIST SP 811, ANSI S1.1-2013, IEC 61672 and IEC 60027-3), the Buffalo State "Understanding Sound" open textbook, HyperPhysics (Georgia State), CDC/NIOSH noise page, the EPA 1974 press release, and the front matter of the ISO 80000-8:2020 preview.
- Seen only as search snippets (not opened): IEC webstore listing for IEC 61672-1:2013, ANSI S1.4-2014 preview, Engineering Toolbox, cstiacoustics.com, sonitron.be, the DOE-hosted EPA 1978 copy, and ISO 80000-8 Amd 1:2025 mentions.
- Not accessed: ISO 80000-8 Table 1, ANSI S1.1-2013, IEC 61672-1 full text, Kinsler et al., Everest, Rossing (Springer Handbook), NIST SP 811 itself, NPL pages, and WHO documents.
- All arithmetic in this file was computed in Python (double precision) and rounded for display; the formulas used are those cited in each section.

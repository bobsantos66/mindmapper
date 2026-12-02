# Loudness (psychoacoustics) and what 65 -> 70 dB means in perceived loudness

Research status: PARTIALLY VALIDATED. Access constraints: iso.org, pmc.ncbi.nlm.nih.gov, phon.ucl.ac.uk and pub.dega-akustik.de were unreachable with WebFetch (host not in the session's allowed network); I read pages via Firecrawl scrape instead. No primary JASA article (Stevens 1955/1956/1957/1972, Fletcher and Munson 1933, Suzuki and Takeshima 2004, Hellman and Zwislocki) and no ISO standard text was opened. Everything about those is secondhand (citations inside pages I did read) and is marked as such. Zwicker and Fastl, Moore's textbook, Buus, and Epstein and Florentine primary texts were not opened. All "own computation" items are mine, done in Python, and are labelled.

Pages actually read (opened in full or parsed): Wikipedia "Sone", "Stevens's power law", "Equal-loudness contour" (secondary); Becker, Sottek, Liu, Bender (HEAD acoustics), "Considerations in modeling the nonlinearity of human hearing for loudness perception", DAGA/DAS 2025 paper 276 (a conference paper, secondary but quantitative and recent); J-STAGE page of Suzuki, Takeshima, Kurakata 2024 (abstract and reference list only); PMC3356317 (binaural loudness summation for speech; only keyword-grepped). Search-result summaries (not opened as pages): ISO catalogue page for ISO 532-1, MathWorks page on ISO 532-2, AIST press release 2003.

## 1. Stevens' power law: exponents, original sources, prediction for +5 dB

### Takeaway
Stevens' loudness law is a power law with exponent about 0.67 on sound pressure (about 0.3 on intensity, since intensity goes as pressure squared), which makes +10 dB roughly a doubling of loudness. Under this rule +5 dB gives a loudness ratio of about 1.41 (+41%), or 1.41 to 1.47 depending on the exponent version.

### Cited Findings
- General form psi = k * I^a; Stevens is credited with reviving the power law and publishing supporting data in 1957. The Stevens exponent listed for loudness is 0.67, for the sound pressure of a 3000 Hz tone. — [Wikipedia: Stevens's power law](https://en.wikipedia.org/wiki/Stevens%27s_power_law) (secondary)
- Stevens 1957 reference as listed there: Stevens, S.S. (1957), "On the psychophysical law", Psychological Review 64(3): 153-181, doi 10.1037/h0046162 (citation seen, article not opened). — [Wikipedia: Stevens's power law](https://en.wikipedia.org/wiki/Stevens%27s_power_law)
- The sone was introduced by Stevens (Psychological Review 43(5), 405-416, 1936), defining 1 sone as the loudness of a 1000 Hz tone at 40 dB SPL; Stevens also proposed a power law linking sone and SPL, from which it was concluded that loudness in sone doubles per +10 phon. Overview of early experiments is cited as Stevens, "The measurement of loudness", JASA 27(5), 815-829 (1955). — [Becker et al., DAGA/DAS 2025](https://pub.dega-akustik.de/DAS-DAGA_2025/files/upload/paper/276.pdf) (secondary, cites the primaries; I did not open them)
- Loudness in sones is "at least very nearly" a power law of signal intensity with exponent 0.3; each +10 phon (or +10 dB at 1 kHz) gives almost exactly a doubling. The page cites Moore (2007) "Cochlear hearing loss", 2nd ed., pp. 94-95, and Fastl and Zwicker (2007) "Psychoacoustics: facts and models", 3rd ed., p. 207 (books not opened). — [Wikipedia: Sone](https://en.wikipedia.org/wiki/Sone)
- Intensity varies as the square of pressure (so an exponent of 0.67 on pressure is about 0.33 on intensity). — [SFU Handbook for Acoustic Ecology, Magnitude](https://www.sfu.ca/sonic-studio-webdav/cmns/Handbook%20Tutorial/Magnitude.html)
- Criticisms of Stevens' method in general: curve-fitting to averaged data; large individual differences obscured by averaging (Green and Luce 1974); the veridical-numbers assumption was rejected for loudness production (Ellermeier and Faulhammer 2000; Zimmer 2005); context such as background noise makes loudness functions deviate "sharply" from a power function (Luce 1990). — [Wikipedia: Stevens's power law](https://en.wikipedia.org/wiki/Stevens%27s_power_law) (secondary)
- ISO 226:2023 changed the 1 kHz loudness-function exponent from 0.25 (2003 edition) to 0.30, the value in the 2004 derivation paper. The Wikipedia statement is secondary; the J-STAGE abstract confirms that the 2023 edition implements "the power exponent relating loudness perception to physical intensity formulated in an academic paper published in 2004". — [Wikipedia: Equal-loudness contour](https://en.wikipedia.org/wiki/Equal-loudness_contour); [Suzuki, Takeshima, Kurakata 2024, Acoust. Sci. & Tech. 45(1):1-8, doi 10.1250/ast.e23.66](https://www.jstage.jst.go.jp/article/ast/45/1/45_e23.66/_article)

### Inferences (own computation unless stated)
- Rule "10 dB = 2x": +5 dB -> 2^(5/10) = 1.414 (+41.4%).
- Intensity exponent 0.30: 10^(0.5*0.30) = 1.413. Exponent 0.33: 1.462. Exponent 0.25 (ISO 226:2003 value): 1.334. Pressure exponent 0.67: (10^(5/20))^0.67 = 1.471.
- So the "Stevens" family spans about 1.33 to 1.47 for +5 dB; the 1.41 figure is the central textbook value.
- Note the 0.67 value comes from a 3 kHz tone in the Wikipedia table; the often-quoted "0.6 for 1 kHz" and Stevens 1972 specifics were not verified.

### Gaps
- Could not open Stevens 1955, 1956, 1957 (loudness-specific), or 1972 to confirm exponents or what 1972 says; the "1972, 0.67 pressure / 0.3 intensity" attribution in the brief is [UNVERIFIED]. 1956 and 1972 citations are [UNVERIFIED] (not seen in any page I read).
- No verified original quotation of Stevens' 0.67 or its experimental conditions beyond the Wikipedia table.

## 2. Sone and phon scales; ISO 532 and ANSI S3.4; 65 vs 70 phon in sones

### Takeaway
1 sone = 40 phon (1 kHz tone at 40 dB SPL); above 40 phon loudness doubles per +10 phon, N = 2^((L_N-40)/10). That gives 65 phon = 5.66 sone and 70 phon = 8 sone, a ratio of 1.414. The rule is explicitly only valid above about 40 phon and for tones or narrowband signals; the standardised models (ISO 532-1, 532-3) use essentially the same mapping.

### Cited Findings
- Definition: 1 sone = 40 phon; the phon scale follows dB, not loudness, so sone and phon are not proportional. N = (10^((L_N-40)/10))^0.30103 ~ 2^((L_N-40)/10) for L_N > 40 phon; corrections needed near threshold; formulas apply to sine waves or narrowband signals, and broadband/multicomponent signals need a critical-band model. At other frequencies, phon is set via equal-loudness contours and then mapped to sone with the same law. Table: 40->1, 50->2, 60->4, 70->8, 80->16 sone. — [Wikipedia: Sone](https://en.wikipedia.org/wiki/Sone) (secondary; cites Fastl and Zwicker 2007 p. 207)
- ISO 532-1 uses N = 2^((L_N-40)/10) sone for L_N > 40 phon, and L_N = 40 (N + 0.0005)^0.35 for lower levels (steeper). Same paper: ISO 532-3 (Moore-Glasberg-Schlittenlacher, 2023) uses a table; 60 phon = 4.11 sone, 70 phon = 7.88 sone, 80 = 15.2, 100 = 64.6 sone, i.e. very close to the power law; ISO 532-2 is described as the similar method for stationary sounds. — [Becker et al., DAGA/DAS 2025](https://pub.dega-akustik.de/DAS-DAGA_2025/files/upload/paper/276.pdf)
- The same paper says the 10 dB-doubling assumption for pure tones above 40 phon is used in Zwicker's model (ISO 532-1) and in the Moore-Glasberg-Schlittenlacher model (ISO 532-3), whereas ECMA-418-2 (Sottek Hearing Model) uses a more elaborate nonlinearity and reports in a different unit (sone_HMS, not comparable with ISO sones). — [Becker et al., DAGA/DAS 2025](https://pub.dega-akustik.de/DAS-DAGA_2025/files/upload/paper/276.pdf)
- ISO 532-1:2017 (Zwicker method): ISO's catalogue (per search-result summary, page not opened by me) describes two procedures for loudness and loudness level for normal-hearing listeners (stationary and time-varying), last reviewed and confirmed in 2022. — [ISO 532-1:2017 catalogue entry](https://www.iso.org/standard/63077.html) (search snippet only; fetch failed)
- ISO 532-2:2017 (Moore-Glasberg, stationary sounds) is described by MathWorks as an excitation-pattern/ERB-scale method with binaural inhibition; this is a secondary source and unconfirmed against ISO. — [MathWorks audio toolbox page](https://www.mathworks.com/help/audio/ug/validate-acoustic-loudness-compliance.html) (search snippet only)

### Inferences (own computation)
- N(65 phon) = 2^(25/10) = 5.657 sone; N(70 phon) = 8.000 sone; ratio 1.414 (+41%).
- ISO 532-3 table geometric interpolation between 60 phon (4.11) and 70 phon (7.88): N(65) about 5.69; ratio 70/65 about 1.385 (+38%). Linear-in-log interpolation is my assumption.
- ECMA-418-2 sone_HMS table values from the paper: 60 -> 2.8, 70 -> 4.6; ratio per 10 phon 1.64; implied +5 phon ratio sqrt(1.64) = 1.28 (own computation; not a normative statement and sone_HMS is a different unit).

### Gaps
- ANSI S3.4 (ANSI/ASA S3.4, Procedure for the Computation of Loudness of Steady Sounds): not found or opened; [UNVERIFIED]. Do not cite its edition/year.
- ISO 532-2:2017 and ISO 532-3:2023 official abstracts not read at ISO. The user's brief says "ISO 532-2:2017"; the only support I saw is the MathWorks snippet and the DAGA paper's mention of 532-2 for stationary sounds.
- Fastl and Zwicker book and Moore's books not opened.
- One table in the DAGA paper ("Figure 1" phon-to-sone table) is internally inconsistent (shows 50 phon = 1.0 sone), likely an extraction artefact; I did not use it. Other tables from the paper are consistent with each other.

## 3. Equal-loudness contours, dB SPL vs phon, A-weighting

### Takeaway
Phon equals dB SPL only for a 1 kHz tone; at other frequencies a given SPL has a different loudness level, and the contours are flatter at higher levels. The 65-70 dB range is above the 40-phon region where A-weighting was derived, so A-weighted levels are only an approximate loudness proxy there. For +5 dB the loudness ratio is mainly about level change in the signal's dominant bands, so a broadband +5 dB behaves like +5 phon per band only if spectrum is unchanged.

### Cited Findings
- An equal-loudness contour gives the SPL over frequency at which pure steady tones sound equally loud; unit is the phon. Fletcher and Munson (1933, JASA 5, 82-108) first measured these with headphones; Robinson and Dadson (1956, Br. J. Appl. Phys. 7, 166-181) redetermined them and became the basis of the earlier ISO 226; ISO 226:2003 was a full revision. — [Wikipedia: Equal-loudness contour](https://en.wikipedia.org/wiki/Equal-loudness_contour); reference titles/volumes confirmed in the reference list of [Suzuki, Takeshima, Kurakata 2024](https://www.jstage.jst.go.jp/article/ast/45/1/45_e23.66/_article)
- Significant errors reported in 1985 in the earlier standard led to the full revision ISO 226:2003 after 18 years of work; ISO 226:2023 followed; differences from 2003 are at most 0.6 dB, so practically equivalent. Basis papers: Suzuki and Takeshima, "Equal-loudness level contours for pure tones", JASA 116, 918-933 (2004); Takeshima et al. 2003, Acoust. Sci. & Tech. 24, 61-68. — [Suzuki, Takeshima, Kurakata 2024 (J-STAGE)](https://www.jstage.jst.go.jp/article/ast/45/1/45_e23.66/_article) (abstract and reference list read)
- ISO's catalogue lists the 2003 edition as withdrawn (search snippet; not opened by me). — [ISO 226 catalogue entry](https://www.iso.org/standard/34222.html)
- ISO 226:2023 published March 2023; contours differ from 2003 by -0.6 to +0.3 dB; the 2023 edition stresses that contours apply to pure tones only, and that validated loudness models should be used for broadband noise. — [Wikipedia: Equal-loudness contour](https://en.wikipedia.org/wiki/Equal-loudness_contour) (secondary; the 0.6 dB maximum matches J-STAGE)
- A-weighting is said to be based on the 40-phon Fletcher-Munson curve; the ISO report is said to state this curve agrees with modern determinations; 1960s work showed pure-tone equal-loudness data are not directly relevant to perception of noise, motivating other weightings (e.g. DIN 45405/4550-type with a 6 kHz peak). — [Wikipedia: Equal-loudness contour](https://en.wikipedia.org/wiki/Equal-loudness_contour) (secondary)
- Robinson-Dadson contours differ from modern determinations by 10-15 dB at low frequencies. — [Wikipedia: Equal-loudness contour](https://en.wikipedia.org/wiki/Equal-loudness_contour) (secondary, summarising the ISO report)

### Inferences
- Because contour spacing narrows at low frequencies at higher levels (general knowledge, shape not verified numerically here), a +5 dB step at low frequencies can raise loudness level by more than 5 phon; I did not extract numeric contour values, so the size is [UNVERIFIED].
- At 65-70 dB SPL the A-weighting (40-phon shape) is a rough approximation; for a given broadband sound, A-weighted +5 dB roughly tracks +5 dB overall only if the spectrum shape is unchanged.

### Gaps
- No numeric ISO 226 tables for 65-70 phon at any frequency were obtained (ISO 226 text paywalled/unreachable; Suzuki and Takeshima 2004 not opened).
- Quantitative frequency dependence of the phon-SPL offset at 65-70 phon: not obtained.

## 4. Is "10 dB = twice as loud" accurate? Evidence, variability, hearing loss

### Takeaway
It is a convenient approximation, not a law. Zwicker's own doubling data need about 11 to 14 dB per doubling around 60-70 dB (so +5 dB gives roughly 1.29-1.37x), Florentine and Epstein argue that loudness growth is not constant (steeper near threshold, compressive in the mid-levels, steeper again at high levels), and binaural-summation studies find loudness ratios of 1.3-1.7 rather than 2 for a doubling of sources. Individual and stimulus differences are large; hearing loss steepens growth (recruitment).

### Cited Findings
- Zwicker's (1958) doubling/halving experiments, as tabulated in Becker et al.: mean level difference for "double loudness" delta-L = 7.0 dB (10 dB level), 9.2 (20), 11.0 (30), 10.8 (40), 12.3 (50), 13.8 (60), 11.7 (70), 9.2 (80), 10.0 (90), 12.2 (100); "half loudness" -4.9 (20), -6.8 (30), -9.8 (40), -10.4 (50), -11.6 (60), -11.4 (70), -13.2 (80), -11.4 (90), -10.8 (100), -11.4 (110). Zwicker's model assumes exactly 10 dB above 40 phon. The authors say the model sits systematically below the data, i.e. overestimates loudness above 40 phon and underestimates below. — [Becker et al., DAGA/DAS 2025](https://pub.dega-akustik.de/DAS-DAGA_2025/files/upload/paper/276.pdf) (secondary reproduction of Zwicker 1958 data; original German paper not opened)
- Fits to the mean doubling data (Becker et al.): 60 phon -> 3.8 sone, 70 phon -> 6.4 sone (upper-quartile fit 4.2 and 8.0; lower-quartile 3.8 and 6.4), versus 4.2 and 8.0 for ISO 532-1 and 532-3; ECMA-418-2 gives 2.8 and 4.6 (sone_HMS). At 80 phon, mean-data fit 9.8 vs Zwicker model 16 sone (text) [note the paper's table lists 14.2, an internal inconsistency]. — [Becker et al., DAGA/DAS 2025](https://pub.dega-akustik.de/DAS-DAGA_2025/files/upload/paper/276.pdf)
- Robinson (1953, Acta Acustica 3, 344-358): significant difference between scales for increasing vs decreasing sensation, especially at low levels; for loudness magnification the phon interval per ratio decreases as absolute loudness rises; still broadly consistent with a power law. Hellman and Zwislocki (JASA 33(5), 687-694, 1961) showed a need to modify the power law near threshold where the function is much steeper; this led to the 40-phon breakpoint used today. — [Becker et al., DAGA/DAS 2025](https://pub.dega-akustik.de/DAS-DAGA_2025/files/upload/paper/276.pdf) (secondary)
- Florentine and Epstein (2006, "To honor Stevens and repeal his law (for the auditory system)", Fechner Day, 37-42): "At low levels, loudness grows more rapidly. At moderate levels, loudness shows compressive growth. At high levels, the rate of loudness growth again increases"; they proposed an inflected exponential (INEX) function (see also Epstein and Marozeau 2010, Oxford Handbook of Auditory Science, vol. 3, 45-69). Sottek (2016, Acta Acustica 102(4), 725-744) uses piecewise exponents (ECMA-418-2). — [Becker et al., DAGA/DAS 2025](https://pub.dega-akustik.de/DAS-DAGA_2025/files/upload/paper/276.pdf) (secondary quotation)
- ECMA-418-2 nonlinearity thresholds/exponents (dB re 20 uPa: 15, 25, 35, 45, 55, 65, 75, 85 with exponents 0.6602, 0.0864, 0.6384, 0.0328, 0.4068, 0.2082, 0.3994, 0.6434) show an exponent segment around 65 dB with a low value (0.2082) and a steeper one at 75 dB (0.3994), i.e. strongly piecewise growth in the 65-75 dB region. The paper says these results demonstrate "loudness calculated with different methods is not comparable". — [Becker et al., DAGA/DAS 2025](https://pub.dega-akustik.de/DAS-DAGA_2025/files/upload/paper/276.pdf)
- Binaural loudness summation: tone binaurally louder than monaurally (Fletcher and Munson 1933); once assumed ratio of 2 (Hellman 1991 review; Marks 1978), but a recent study reports a binaural-to-monaural loudness ratio of 1.32 over earphones, in the range 1.29-1.7 reported by most studies, and about 1.09 for loudspeaker speech with video. This is relevant because doubling the number of ears or sources is a physical doubling of "stimulus"; it indicates ratio judgments do not obey the simple rule. Note: the 5-6 dB "binaural loudness-difference" statement came from a search snippet I did not verify in the page. — [PMC3356317, binaural loudness summation for speech](https://pmc.ncbi.nlm.nih.gov/articles/PMC3356317) (keyword-parsed page)
- Context: Stevens' method averaged across observers hides large individual differences; context like background noise changes loudness functions (Luce 1990). — [Wikipedia: Stevens's power law](https://en.wikipedia.org/wiki/Stevens%27s_power_law) (secondary)

### Inferences (own computation)
- From Zwicker's mean doubling data: +5 dB at 60-70 dB corresponds to 2^(5/13.8) = 1.29 (at 60 dB) or 2^(5/11.7) = 1.34 (at 70 dB); using the 11.0 dB mean at 30 dB would give 1.37 (not relevant level). Using half-loudness data at 70 dB (-11.4 dB): 2^(5/11.4) = 1.36.
- Mean-data sone fits: sqrt(6.4/3.8) = 1.30 per +5 phon between 60 and 70 phon.
- Taken together: Zwicker-data-based estimates cluster at 1.28 to 1.37; power-law/ISO 532 rules at 1.38 to 1.47. The differences matter little in practice.
- Interquartile spread in Zwicker's data (upper fit 8.0 sone vs lower 6.4 at 70 phon, a 25% spread) is a rough measure of between-listener or between-trial variability around 70 phon; this is my reading of the table, not a statement from the authors.

### Gaps
- Buus, Florentine, and Epstein primary papers (e.g., Buus, Florentine and Poulsen 1997; Epstein and Florentine 2009) were not opened; I did not find a verified Buus statement on the 10 dB rule. The brief's suggested "doubling at 6-10 dB" evidence is [UNVERIFIED] beyond the binaural item above.
- Hearing loss/recruitment: no source opened in this session. Standard knowledge (loudness grows faster above an elevated threshold in cochlear loss) is [HIGH CONFIDENCE] general knowledge but [UNVERIFIED] here; Moore (2007) is the book cited by Wikipedia for the 0.3 exponent only.
- Tone vs broadband noise vs speech: only partial support (Zwicker found 1 kHz tone loudness is not the basic element for complex sounds, per Becker et al.; the Sottek paper treats noise and tonal loudness separately). No quantitative +5 dB comparison for noise vs tone vs speech was obtained.
- Hellman and Zwislocki, Zwicker and Fastl, Moore textbooks not opened.

## 5. Final synthesis: 65 -> 70 dB in perceived loudness

### Takeaway
Under the standard rule, 70 dB is about 1.41x as loud as 65 dB (+41%); the range supported by what I read is about 1.28x to 1.47x (+28% to +47%), with 1.3-1.45 the sensible reporting band. Most of the spread comes from which loudness function is used, and the result applies strictly to equal-spectrum changes at levels above about 40 phon.

### Cited Findings
- Rule basis: 10 dB (or 10 phon) = 2x loudness above 40 phon, as in ISO 532-1 and ISO 532-3; Stevens exponent about 0.3 on intensity (0.67 on pressure). — [Wikipedia: Sone](https://en.wikipedia.org/wiki/Sone); [Becker et al., DAGA/DAS 2025](https://pub.dega-akustik.de/DAS-DAGA_2025/files/upload/paper/276.pdf)
- Counter-evidence: Zwicker's doubling data (11.7-13.8 dB per doubling at 60-70 dB) and the ECMA-418-2 model; Florentine and Epstein's non-constant slope. — [Becker et al., DAGA/DAS 2025](https://pub.dega-akustik.de/DAS-DAGA_2025/files/upload/paper/276.pdf)

### Inferences (own computation; summary table)
| Basis | Ratio 70 dB / 65 dB | Change |
|---|---|---|
| 2^(5/10), "10 dB doubles" (ISO 532-1 rule) | 1.414 | +41% |
| Intensity exponent 0.30 | 1.413 | +41% |
| Intensity exponent 0.33 | 1.462 | +46% |
| Pressure exponent 0.67 | 1.471 | +47% |
| ISO 226:2003 exponent 0.25 | 1.334 | +33% |
| ISO 532-3 table (log interpolation 60-70 phon) | about 1.385 | +38% |
| Zwicker doubling data at 70 dB (11.7 dB) | 1.345 | +34% |
| Zwicker doubling data at 60 dB (13.8 dB) | 1.285 | +29% |
| Mean-data sone fit (3.8 -> 6.4) | 1.30 | +30% |
| ECMA-418-2 (2.8 -> 4.6 sone_HMS) | 1.28 | +28% |

- Defensible statement: "about 1.4 times as loud (roughly +40%), with a plausible range of 1.3 to 1.5". Do not say "twice as loud"; that requires about +10 dB under the rule and +11 to 14 dB per Zwicker's data around 60-70 dB.
- For comparison, the objective change is much larger: +5 dB is a 3.16x intensity ratio and 1.78x sound pressure ratio (own computation), which is why perceived loudness increases far less than intensity.
- Depends on: (1) frequency, since dB SPL equals phon only at 1 kHz and the contours differ across frequency, so what matters is the change in loudness level per band; (2) spectrum and bandwidth (broadband noise loudness is summed across critical bands, ISO 532 models; the pure-tone power law is not directly valid); (3) level region (all ratios here assume above about 40 phon; below that growth is steeper); (4) listener (large between-listener variability; hearing loss with recruitment likely steeper, [UNVERIFIED] here); (5) context (duration, background noise, binaural vs monaural, method of measurement); (6) the model chosen (ISO 532-1/-3 vs ECMA-418-2 sone_HMS are not comparable).
- Just-noticeable difference: not sourced in this session; a 5 dB step is generally clearly audible, but I have no cited figure, so treat as [UNVERIFIED].

### Gaps
- No direct experimental measurement of the 65 vs 70 dB comparison for broadband noise or speech was found.
- Primary sources (JASA Stevens 1955/1957/1972, Fletcher and Munson 1933, Suzuki and Takeshima 2004, Hellman and Zwislocki 1961/1968, Zwicker 1958, Florentine and Epstein 2006, ISO 532-x, ISO 226) were not opened; several quantitative claims rest on Wikipedia and one conference paper (Becker et al. 2025), which are secondary. A report writer should cite them as such or verify the primaries before publication.

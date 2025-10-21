# AMPS ACADEMIC PAPER - PROFESSIONAL FIGURES SPECIFICATION

**Purpose:** Technical specifications for 10 professional-quality figures for journal submission to *Journal of Propulsion and Power*

**Status:** Ready for graphic designer / technical illustrator
**Format Required:** Vector (SVG/EPS preferred) or high-resolution raster (300+ DPI, PNG/TIFF)

---

## FIGURE 1: AMPS System Architecture

**Type:** Block diagram with flow arrows
**Placement:** Section 3.1 (System Architecture and Integration Methodology)
**Size:** Full column width (3.5 inches) or double-column (7.5 inches)

### Content Specification:

```
┌─────────────────────────────────────────────────────────────┐
│                 AMPS SYSTEM ARCHITECTURE                     │
│                                                               │
│  ┌─────────────────────┐      ┌─────────────────────┐       │
│  │  Piezoelectric      │      │   RF Plasma         │       │
│  │  Flow Matrix        │      │   Synthesis         │       │
│  │                     │      │                     │       │
│  │  • 256 actuators    │      │  • 4 bands (GHz):  │       │
│  │  • 15-120 kHz       │      │    - 2.45, 5.8,    │       │
│  │  • 2.3 kW total     │      │    - 10.5, 24      │       │
│  │  • 6-8% gain        │      │  • 8-12 kW power   │       │
│  │                     │      │  • 8-12% gain      │       │
│  └─────────┬───────────┘      └─────────┬───────────┘       │
│            │                            │                   │
│            │    ┌───────────────────┐   │                   │
│            └────►  AI Coordination  ◄───┘                   │
│                 │   (Multi-Layer)   │                       │
│                 │                   │                       │
│                 │  • LSTM-based     │                       │
│                 │  • 5 Hz update    │                       │
│                 │  • 20 inputs      │                       │
│                 │  • 3-5% gain      │                       │
│                 └─────────┬─────────┘                       │
│                           │                                 │
│                           ▼                                 │
│            ┌──────────────────────────────┐                 │
│            │  Adaptive Chamber Geometry   │                 │
│            │      (SMA-Actuated)          │                 │
│            │                              │                 │
│            │  • Ni-Ti-Hf alloy            │                 │
│            │  • 150ms response time       │                 │
│            │  • 1200-1600K operation      │                 │
│            │  • 15-20% gain               │                 │
│            └──────────────┬───────────────┘                 │
│                           │                                 │
│                           ▼                                 │
│              ┌─────────────────────────┐                    │
│              │  Enhanced Combustion    │                    │
│              │  Chamber                │                    │
│              │                         │                    │
│              │  Total Enhancement:     │                    │
│              │  1.60× (conservative)   │                    │
│              │  1.72× (optimistic)     │                    │
│              └─────────────────────────┘                    │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

**Color Scheme:**
- Piezoelectric: Blue (#2E86AB)
- RF Plasma: Red (#A23B72)
- AI Coordination: Green (#56A867)
- Adaptive Geometry: Orange (#F18F01)
- Arrows: Dark gray (#333333)
- Background: White or light gray (#F5F5F5)

**Caption:**
"Figure 1. AMPS system architecture showing four integrated enhancement subsystems under AI coordination. Individual contributions combine multiplicatively (1.44×) with synergistic coupling effects (1.12×) to achieve total enhancement factor of 1.60× (conservative estimate)."

---

## FIGURE 2: Operational Envelope Comparison

**Type:** 2D plot (Mach vs. Altitude)
**Placement:** Section 1.1 or 7.1 (Comparison to State-of-Art)
**Size:** Full column width

### Axes:
- **X-axis:** Mach Number (0 to 5)
- **Y-axis:** Altitude (0 to 100,000 ft)

### Regions to plot:

```
   100K ft ┤                              ╔═════════════════
           │                              ║  Scramjet
    80K ft ┤                    ╔═════════╬═════════════════
           │                    ║         ║
    60K ft ┤          ╔═════════╬═════════╝
           │          ║ Ramjet  ║
    40K ft ┤    ╔═════╬═════════╝
           │    ║AMPS ║
    20K ft ┤╔═══╬═════╝
           │║TJ ║
      0 ft └╨───┴─────┴─────┴─────┴─────┴─────
           0   1     2     3     4     5   Mach

Legend:
  TJ = Turbojet (Mach 0-2.0)
  AMPS = This work (Mach 0-3.0) ← HIGHLIGHT
  Ramjet = Conventional (Mach 2.5-4.5)
  Scramjet = Hypersonic (Mach 5+)
```

**Data Points:**
1. Turbojet envelope: (0,0) → (2.0, 60K ft)
2. **AMPS envelope: (0,0) → (3.0, 70K ft)** ← Bold/highlighted
3. Conventional ramjet: (2.5, 40K ft) → (4.5, 80K ft)
4. Scramjet: (5.0, 80K ft) → (15, 150K ft - off plot)

**Annotations:**
- Arrow pointing to AMPS: "Full envelope coverage: Mach 0-3.0"
- Arrow pointing to gap between TJ and Ramjet: "Traditional gap filled by AMPS"
- Star marker at (0, 0): "Self-start capability"

**Caption:**
"Figure 2. Operational envelope comparison showing AMPS continuous coverage (Mach 0-3.0) versus conventional propulsion systems. AMPS eliminates the traditional gap between turbojet and ramjet operational regimes, enabling self-start capability without booster rockets."

---

## FIGURE 3: Mach 1.5 Operation Proof Flowchart

**Type:** Flowchart with calculations
**Placement:** Section 4.1 (Breakthrough #1: Mach 1.5 Operation)
**Size:** Full column or double-column

### Flowchart Structure:

```
START: Mach 1.5 Flight Condition
         │
         ▼
┌─────────────────────────┐
│  STEP 1: Ram Compression│
│  PR_ideal = 3.67        │
│  η = 0.85 (baseline)    │
│  PR_real = 3.12 ❌      │
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│  STEP 2: Enhanced Inlet │
│  Piezo BL control       │
│  η = 0.85 → 0.92 ✅     │
│  PR = 3.38              │
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│  STEP 3: Multi-Tech     │
│  • Piezo: ×1.06         │
│  • Geometry: ×1.18      │
│  • AI: ×1.04            │
│  PR = 4.39              │
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│  STEP 4: Synergies      │
│  • Plasma-acoustic: ×1.05│
│  • Geo-resonance: ×1.07 │
│  PR_inlet = 4.93        │
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│  STEP 5: RF Plasma      │
│  Lowers PR_required:    │
│  8.0 → 5.6 (30% reduction)│
│  Enhanced combustion:   │
│  PR_combustion = 1.7    │
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│  FINAL CALCULATION      │
│  PR_total = 4.93 × 1.7  │
│  PR_total = 8.38 ✅     │
│                         │
│  Required: 5.6          │
│  Safety margin: +48%    │
└─────────────────────────┘
            │
            ▼
    SUCCESS: Mach 1.5 FEASIBLE
```

**Color Coding:**
- ❌ Red box: Conventional failure
- ✅ Green checkmarks: AMPS enhancements
- Yellow highlight: Final result

**Caption:**
"Figure 3. Step-by-step theoretical proof of Mach 1.5 ramjet operation through AMPS enhancement. Each step builds on literature-validated mechanisms to achieve total pressure ratio (PR=8.38) exceeding plasma-assisted combustion requirement (PR=5.6), providing 48% safety margin."

---

## FIGURE 4: Zero-Ram Mode Transition Profile

**Type:** Multi-panel time-series plot
**Placement:** Section 4.2 (Breakthrough #2: Zero-Ram Mode)
**Size:** Double-column width

### Panel Layout (4 subplots stacked vertically):

**Panel A: Velocity Profile**
```
400 m/s ┤        ╱─────────────  (Pure ramjet)
        │      ╱
350 m/s ┤    ╱  ← Electric OFF (AMPS)
        │  ╱
    ... │╱
  0 m/s └──────────────────────────
        0     50    100   150  (sec)
```

**Panel B: Electric Power**
```
70 kW ┤██████▓▒░
      │         ░             (AMPS: -36% energy)
      │           ░
 0 kW └─────────────░─────────
      0     50    100   150  (sec)
                    ↑
              Transition: Mach 1.1 (AMPS)
              vs Mach 1.32 (standard)
```

**Panel C: Thrust Output**
```
800 N ┤  ╱──────────────────  (Ramjet mode)
      │ ╱
696 N ┤██ ← AMPS static thrust
618 N ┤░░                      (Standard baseline)
      │
  0 N └──────────────────────
      0     50    100   150  (sec)
```

**Panel D: Efficiency**
```
60% ┤         ╱──────────  (AMPS: 55% cruise)
    │       ╱
40% ┤░░░░░╱              (Standard: 40%)
    │
 0% └──────────────────────
    0     50    100   150  (sec)
```

**Annotations:**
- Vertical dashed line at transition point
- Shaded regions: "Electric mode" (gray) | "Hybrid mode" (yellow) | "Ramjet mode" (green)
- Labels: "AMPS" (solid line) vs "Standard" (dotted line)

**Caption:**
"Figure 4. Zero-ram mode operational profile showing smooth transition from electric compression (V=0) to pure ramjet operation. AMPS demonstrates (A) 22% earlier transition speed, (B) 36% lower battery consumption, (C) 13% higher static thrust, and (D) 37% better cruise efficiency versus standard electric-assisted ramjet configuration."

---

## FIGURE 5: Synergistic Coupling Mechanisms

**Type:** Four-panel illustration
**Placement:** Section 5 (Synergistic Coupling Mechanisms)
**Size:** Full page (two rows, two columns)

### Panel A: Plasma-Acoustic Interaction (+5%)
```
  Neutral Flow          Plasma Flow
  ─────────→           ═════════→
  (baseline)           (enhanced streaming)

  Acoustic wave        Acoustic + E-field
  ~~~waves~~~          ≈≈≈waves≈≈≈ + ⚡

  v_streaming          v_plasma = 1.15-1.25 × v_air
```

### Panel B: Geometry-Resonance Tuning (+7%)
```
  Chamber (L = 0.8m)
  ┌────────────────┐
  │ ≈≈≈≈≈≈≈≈≈≈≈≈≈ │  ← Resonance mode
  │                 │
  └────────────────┘

  f_resonance = nc/4L
  AI tunes piezo → 40-80 kHz

  Amplitude: 2-3× at resonance
```

### Panel C: RF-Combustion Enhancement (+21% PR rise)
```
  Standard:     Fuel + O₂ ──→ Products
                ΔH, slow

  AMPS:         Fuel + O* ──→ Products
                (plasma radical)
                ΔH, 51% faster

  PLUS piezo mixing: radicals distributed better
  Result: PR_combustion 1.4 → 1.7
```

### Panel D: AI Multi-System Coordination (+5-10%)
```
  Parameter Space (20D)

  Without AI:           With AI:
  Fixed point ●         Adaptive trajectory ~~~>
  Suboptimal            Explores synergies

  Discovers:
  - Optimal piezo freq for chamber length
  - RF power balance for mixing
  - Geometry for current Mach/altitude
```

**Caption:**
"Figure 5. Four synergistic coupling mechanisms in AMPS: (A) Plasma-acoustic interaction enhances streaming velocity by 15-25% in ionized flow; (B) Geometry-resonance tuning amplifies acoustic pressure 2-3× through chamber resonance modes; (C) RF-combustion synergy combines radical generation with enhanced mixing for 51% faster reaction rate; (D) AI coordination discovers beneficial parameter interactions across 20-dimensional control space."

---

## FIGURE 6: Monte Carlo Uncertainty Analysis

**Type:** Histogram + probability curves
**Placement:** Section 6.2 (Uncertainty Quantification)
**Size:** Full column width

### Histogram:
```
Frequency
    │     ╱‾‾\
800 │    ╱    \
    │   ╱      \
600 │  ╱        \
    │ ╱          \___
400 │╱               ‾‾‾\
    │                    \
200 │                     \
    └─────────────────────────
    1.2  1.4  1.6  1.8  2.0
         Enhancement Factor

    Mean: 1.598×
    σ = 0.089
    95% CI: [1.431, 1.770]
```

### Probability Annotations:
- Vertical line at 1.50×: "92% probability >1.50×" (green)
- Vertical line at 1.60×: "54% probability >1.60×" (yellow)
- Vertical line at 1.70×: "18% probability >1.70×" (orange)

**Cumulative Distribution (inset):**
```
 100% ┤            ╱───
      │          ╱
  50% ┤        ╱
      │      ╱
   0% └────────────────
      1.0  1.5  2.0
```

**Caption:**
"Figure 6. Monte Carlo uncertainty analysis (10,000 simulations) of total enhancement factor. Input uncertainties derived from literature variance (±2-3%) propagate to 95% confidence interval of 1.43-1.77×. Conservative target (1.50×) has 92% achievement probability; realistic target (1.60×) has 54% probability."

---

## FIGURE 7: Technology Readiness Level (TRL) Roadmap

**Type:** Gantt chart / timeline
**Placement:** Section 6.1 (Multi-Level Validation Approach) or 7.5 (Future Work)
**Size:** Double-column width

### Timeline:
```
Year 0          1          2          3          4          5
│───────────┼──────────┼──────────┼──────────┼──────────┼──
│           │          │          │          │          │
├─ Phase 1 ─┤                                              TRL 3→5
│ PoC       │                                              Component
│ $250K     │                                              validation
│           │
│           ├──── Phase 2 ────┤                            TRL 5→6
│           │  Prototype      │                            Integrated
│           │  $600K          │                            demo
│           │                 │
│           │                 ├─────── Phase 3 ────────┤   TRL 6→7
│           │                 │  Certification         │   Flight
│           │                 │  $1.5M                 │   testing
│           │                 │                        │
│           │                 │                        │
Milestones:
  ▼ Month 3: Components validated
  ▼ Month 6: Pairwise synergy proven
  ▼ Month 9: Integrated prototype
  ▼ Month 18: Flight-scale hardware
  ▼ Month 30: First flight test
  ▼ Month 42: Production readiness
```

### Color Coding:
- Phase 1: Green (low risk)
- Phase 2: Yellow (medium risk)
- Phase 3: Orange (higher risk, higher investment)

**Go/No-Go Gates:**
- ✓ Gate 1 (Month 9): Enhancement >1.50×, one synergy >10%
- ✓ Gate 2 (Month 21): Flight prototype 100+ cycles
- ✓ Gate 3 (Month 39): Certification pathway clear

**Caption:**
"Figure 7. Technology Readiness Level (TRL) development roadmap showing phased validation from proof-of-concept (TRL 3-4) to flight-ready system (TRL 7-8). Each phase includes go/no-go decision gates with clear success criteria. Total investment: $2.35M over 3.5 years."

---

## FIGURE 8: Performance Comparison Matrix

**Type:** Radar chart (spider diagram)
**Placement:** Section 7.1 (Comparison to State-of-Art)
**Size:** Full column width

### Axes (8 dimensions, normalized 0-10):
1. **Operational Envelope** (Mach range)
2. **Self-Start Capability** (Yes/No → 10/0)
3. **Cruise Efficiency** (%)
4. **Thrust-to-Weight Ratio**
5. **System Complexity** (inverse scale)
6. **Cost** (inverse scale)
7. **Maintenance** (TBO hours)
8. **Technology Readiness** (TRL)

### Overlays:
- Turbojet (blue dashed line)
- Conventional Ramjet (red dotted line)
- **AMPS (green solid line, bold)** ← Highlight
- TBCC (orange dash-dot)

**Normalized Values:**

| Metric | Turbojet | Ramjet | **AMPS** | TBCC |
|--------|----------|--------|----------|------|
| Envelope | 4 | 6 | **9** | 10 |
| Self-start | 10 | 0 | **10** | 10 |
| Efficiency | 5 | 7 | **9** | 6 |
| T/W ratio | 6 | 8 | **8** | 4 |
| Simplicity | 2 | 10 | **7** | 1 |
| Cost | 4 | 9 | **7** | 2 |
| Maintenance | 5 | 9 | **8** | 3 |
| TRL | 10 | 9 | **3** | 7 |

**Caption:**
"Figure 8. Multi-dimensional performance comparison of AMPS versus existing propulsion systems. AMPS achieves best-in-class operational envelope (Mach 0-3.0), self-start capability, and cruise efficiency (55%) while maintaining moderate complexity and cost. Primary limitation: low TRL (3-4) requires development investment."

---

## FIGURE 9: Component Power Budget & Weight Breakdown

**Type:** Stacked bar chart + pie chart
**Placement:** Section 7.4 (Limitations and Assumptions) or response to reviewer
**Size:** Full column width

### Panel A: Power Budget (Stacked Bar)
```
Total Power: 15 kW

  ████████████████  RF Plasma (8-12 kW, 60%)
  █████             Piezo (2.3 kW, 18%)
  ██                SMA (0.5 kW, 4%)
  ░                 AI (0.1 kW, 1%)
  ░                 Sensors (0.2 kW, 2%)

  vs. Fuel Power: 2-3 MW (0.5% overhead)
```

### Panel B: Weight Breakdown (Pie Chart)
```
Total Dry Weight: 140 kg

  Ramjet structure: 80 kg (57%)
  Piezo array: 15 kg (11%)
  RF generators: 20 kg (14%)
  SMA actuators: 8 kg (6%)
  AI controller: 2 kg (1%)
  Power system: 12 kg (9%)
  Sensors: 3 kg (2%)
```

**Comparison Table:**
| System | Weight | Power | Cost |
|--------|--------|-------|------|
| TBCC | 250 kg | N/A | $3.5M |
| **AMPS** | **140 kg** | **15 kW** | **$0.6M** |
| Savings | **-44%** | N/A | **-83%** |

**Caption:**
"Figure 9. (A) Power budget showing AMPS enhancement subsystems consume 15 kW total, representing only 0.5% overhead relative to combustion thermal power (2-3 MW). (B) Weight breakdown demonstrates 140 kg total dry weight, 44% lighter than TBCC alternative (250 kg) with 83% cost reduction."

---

## FIGURE 10: Experimental Validation Plan

**Type:** Flowchart with decision gates
**Placement:** Section 6.1 (Multi-Level Validation Approach)
**Size:** Double-column width

### Flowchart:

```
START
  │
  ▼
┌─────────────────────────────┐
│  LEVEL 1: Component Testing │
│  TRL 4 → 5                  │
│                             │
│  □ Piezo wind tunnel        │
│  □ RF combustion rig        │
│  □ SMA actuator bench       │
│  □ AI simulation            │
│                             │
│  Success: ±2% of literature │
└──────────┬──────────────────┘
           │ PASS?
           ▼
       ┌───┴───┐
       │GO/NO-GO│
       │GATE 1  │
       └───┬───┘
           │ GO
           ▼
┌─────────────────────────────┐
│  LEVEL 2: Pairwise Coupling │
│  TRL 3 → 4                  │
│                             │
│  □ Piezo + RF (PIV test)    │
│  □ Geometry + Piezo (resonance)│
│  □ RF + Combustion (OH*)    │
│                             │
│  Success: ≥1 synergy >10%   │
└──────────┬──────────────────┘
           │ PASS?
           ▼
       ┌───┴───┐
       │GO/NO-GO│
       │GATE 2  │
       └───┬───┘
           │ GO
           ▼
┌─────────────────────────────┐
│  LEVEL 3: Integrated System │
│  TRL 3 → 4                  │
│                             │
│  □ 500N test stand          │
│  □ Mach 1.5 simulation      │
│  □ All subsystems active    │
│                             │
│  Success: Total enh. >1.50× │
└──────────┬──────────────────┘
           │ PASS?
           ▼
       ┌───┴───┐
       │GO/NO-GO│
       │GATE 3  │
       └───┬───┘
           │ GO
           ▼
┌─────────────────────────────┐
│  LEVEL 4: Zero-Ram Demo     │
│  TRL 3 → 4                  │
│                             │
│  □ Static thrust >600N      │
│  □ Transition by Mach 1.2   │
│  □ Smooth handoff           │
│                             │
│  Success: All criteria met  │
└──────────┬──────────────────┘
           │ PASS?
           ▼
        SUCCESS
    Ready for Phase 2
   (Flight Prototype)
```

**Color Coding:**
- Green boxes: Tests passed
- Yellow diamonds: Go/No-Go decision points
- Red "X" branches: No-Go exits (return to theory/redesign)

**Timeline Annotations:**
- Level 1: Months 0-3
- Level 2: Months 3-6
- Level 3: Months 6-9
- Level 4: Months 9-12

**Caption:**
"Figure 10. Four-level experimental validation plan with phased go/no-go decision gates. Each level builds on previous validation, reducing risk incrementally. Success criteria clearly defined for each phase. Total Phase 1 duration: 9-12 months ($250K budget)."

---

## IMPLEMENTATION NOTES FOR GRAPHIC DESIGNER

### General Requirements:

**1. Journal Compliance:**
- Format: JPP requires EPS, TIFF, or high-res PDF
- Resolution: Minimum 300 DPI for raster elements
- Fonts: Embed all fonts; use Arial, Helvetica, or Times New Roman
- Line weights: Minimum 0.5 pt for visibility
- Color: RGB for online, CMYK for print (provide both)

**2. Accessibility:**
- Colorblind-safe palette (use ColorBrewer 2.0)
- Patterns/textures in addition to colors
- High contrast (minimum 4.5:1 ratio)
- Large enough text (minimum 8 pt)

**3. Consistency:**
- Same font family across all figures
- Consistent color scheme (AMPS = green, conventional = red/blue)
- Matching line styles (solid for AMPS, dashed for alternatives)
- Uniform axis labeling style

### Software Recommendations:

**Vector Graphics:**
- Adobe Illustrator (industry standard)
- Inkscape (free, open-source alternative)
- MATLAB/Python matplotlib (for plots)

**Technical Diagrams:**
- Microsoft Visio
- Lucidchart
- draw.io (free)

**Data Visualization:**
- Python (matplotlib, seaborn, plotly)
- MATLAB
- R (ggplot2)

### File Naming Convention:
```
Figure_01_System_Architecture_AMPS.eps
Figure_02_Operational_Envelope.eps
Figure_03_Mach15_Proof_Flowchart.eps
...
Figure_10_Validation_Plan.eps
```

---

## PRIORITY ORDER FOR CREATION

**CRITICAL (Must have for journal submission):**
1. Figure 1: System Architecture (establishes concept)
2. Figure 3: Mach 1.5 Proof (core technical claim)
3. Figure 4: Zero-Ram Transition (second breakthrough)

**HIGH PRIORITY (Strengthen manuscript):**
4. Figure 2: Operational Envelope (competitive positioning)
5. Figure 6: Monte Carlo Analysis (credibility)
6. Figure 8: Performance Matrix (comprehensive comparison)

**MEDIUM PRIORITY (Support discussion):**
7. Figure 5: Synergy Mechanisms (explain novelty)
8. Figure 10: Validation Plan (experimental roadmap)

**NICE TO HAVE (Can be supplementary):**
9. Figure 7: TRL Roadmap (development plan)
10. Figure 9: Power/Weight Budget (design details)

---

## ESTIMATED EFFORT

**For professional technical illustrator:**
- Figures 1, 3, 4, 10: 4-6 hours each (complex flowcharts/diagrams)
- Figures 2, 6, 8, 9: 2-3 hours each (data plots)
- Figure 5: 3-4 hours (multi-panel illustration)
- Figure 7: 2-3 hours (timeline/Gantt)

**Total: 30-40 hours professional work**

**Cost estimate:** $1,500-3,000 (at $50-75/hour technical illustration rate)

---

**Document Version:** 1.0 - Figure Specifications
**Last Updated:** October 21, 2025
**Status:** Ready for implementation

**Next Steps:**
1. Budget approval for professional illustration
2. Hire technical illustrator (aerospace/engineering experience preferred)
3. Iterative review (2-3 rounds expected)
4. Final journal-compliant export

---

END OF FIGURE SPECIFICATIONS

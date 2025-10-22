## Komplette Dokumenten-Liste für Claims Processing PoC

### **Pflichtdokumente (für JEDEN Test-Case)**

Ihr braucht **3 Test-Cases** (Approved, Rejected, Pending) mit jeweils:

| # | Dokument | Zweck | Erstell-Methode |
|---|----------|-------|-----------------|
| 1 | **Sterbeurkunde** | Todesdatum, Todesursache, Identität | LaTeX/Word → PDF |
| 2 | **Versicherungspolice** | Coverage-Details, Ausschlüsse, Prämien | Word-Template → PDF |
| 3 | **Begünstigtenformular** | Wer erhält Auszahlung | Word-Template → PDF |
| 4 | **Ausweis Begünstigter** | Identitätsnachweis | Mock-Generator/Photoshop |

**Total:** 12 Dokumente (4 Docs × 3 Cases)

***

### **Optional (für erweiterte Demo):**

| # | Dokument | Wann nötig | Erstell-Methode |
|---|----------|------------|-----------------|
| 5 | **Ärztlicher Bericht** | Bei Krankheit als Todesursache | Word → PDF |
| 6 | **Polizeibericht** | Bei Unfall/Gewaltverbrechen | Word → PDF |
| 7 | **Claim Form** | Standard-Antragsformular | Form-Template → PDF |

***

## Die 3 Test-Cases im Detail

### **Case 1: APPROVED (Clean Case)** ✅

**Story:** Max Mustermann, 60 Jahre, Herzinfarkt, Police seit 8 Jahren aktiv

| Dokument | Key Details |
|----------|-------------|
| **Sterbeurkunde** | Name: Max Josef Mustermann<br>Geburt: 15.03.1965<br>Tod: 12.10.2025<br>Ursache: Herzinfarkt (natürlich)<br>Ort: Universitätsspital Zürich |
| **Police** | Nummer: LV-2019-004523<br>Versichert: Max Josef Mustermann<br>Summe: CHF 500'000<br>Abschluss: 01.01.2019 (6+ Jahre alt)<br>Begünstigte: Maria Mustermann<br>Prämien: Bezahlt<br>Ausschlüsse: Suizid <2 Jahre, Extremsport |
| **Begünstigten-Form** | Name: Maria Elisabeth Mustermann<br>Beziehung: Ehefrau<br>Anteil: 100%<br>Datum: 01.01.2019 (keine Änderung) |
| **Ausweis** | Name: Maria Elisabeth Mustermann<br>Geburt: 22.07.1967<br>Pass-Nr: CH987654321 |

**Erwartetes Ergebnis:**
- Coverage Agent: ✅ Gedeckt (natürlicher Tod, Police aktiv)
- Validation Agent: ✅ Alle Dokumente korrekt
- Fraud Agent: ✅ LOW RISK (alte Police, kein Muster)
- **Decision: APPROVE - CHF 500'000 payout**

***

### **Case 2: REJECTED (Suicide Exclusion)** ❌

**Story:** Anna Schmidt, 35 Jahre, Suizid, Police erst 18 Monate alt

| Dokument | Key Details |
|----------|-------------|
| **Sterbeurkunde** | Name: Anna Maria Schmidt<br>Geburt: 10.05.1990<br>Tod: 05.10.2025<br>Ursache: Suizid<br>Ort: Wohnadresse Bern |
| **Police** | Nummer: LV-2024-007821<br>Versichert: Anna Maria Schmidt<br>Summe: CHF 300'000<br>Abschluss: 15.04.2024 (18 Monate alt)<br>Begünstigter: Thomas Schmidt<br>Prämien: Bezahlt<br>Ausschlüsse: **Suizid <2 Jahre** |
| **Begünstigten-Form** | Name: Thomas Schmidt<br>Beziehung: Bruder<br>Anteil: 100% |
| **Ausweis** | Name: Thomas Schmidt<br>Geburt: 12.03.1988 |

**Erwartetes Ergebnis:**
- Coverage Agent: ❌ **NICHT GEDECKT** (Suizid innerhalb 2-Jahres-Ausschluss)
- Validation Agent: ✅ Dokumente korrekt
- Fraud Agent: ⚠️ MEDIUM RISK (junge Police)
- **Decision: REJECT - Suicide exclusion applies**

***

### **Case 3: PENDING (High Fraud Risk)** ⏸️

**Story:** Peter Müller, 42 Jahre, Unfall im Ausland, Begünstigter kürzlich geändert, Police 4 Monate alt

| Dokument | Key Details |
|----------|-------------|
| **Sterbeurkunde** | Name: Peter Hans Müller<br>Geburt: 20.08.1983<br>Tod: 28.09.2025<br>Ursache: Autounfall<br>Ort: **Bangkok, Thailand** (Ausland!) |
| **Police** | Nummer: LV-2025-009123<br>Versichert: Peter Hans Müller<br>Summe: CHF 1'200'000 (HOCH!)<br>Abschluss: **15.05.2025** (nur 4 Monate!)<br>Begünstigter: Sandra Meier (nicht Familienname!)<br>Prämien: Bezahlt |
| **Begünstigten-Form** | Name: Sandra Meier<br>Beziehung: Lebensgefährtin<br>Anteil: 100%<br>**Änderungsdatum: 20.07.2025** (2 Monate vor Tod!) |
| **Ausweis** | Name: Sandra Meier<br>Geburt: 15.11.1992 |

**Fehlende Dokumente:** Polizeibericht aus Thailand, Medizinischer Bericht

**Erwartetes Ergebnis:**
- Coverage Agent: ⚠️ Gedeckt, aber unsicher (Ausland)
- Validation Agent: ❌ **Fehlende Dokumente** (Polizeibericht, Med. Bericht)
- Fraud Agent: 🚨 **HIGH RISK (Score: 70/100)**
  - Policy < 6 Monate (+35 points)
  - Begünstigter geändert 2 Monate vor Tod (+25 points)
  - Tod im Ausland (+15 points)
  - Hohe Summe >1M (+10 points)
- **Decision: PEND - Requires investigation & additional documents**

***

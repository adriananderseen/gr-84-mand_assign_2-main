# Retningslinjer for bruk av kunstig intelligens

Formålet med retningslinjene er å maksimere læringsutbytte og sikre at teknologier som GitHub Copilot brukes som støtte – ikke som erstatning for egen forståelse.

## 1. Overordnet prinsipp

- KI skal kun brukes til å støtte idéutvikling, struktur og forbedring – aldri til å levere ferdige løsninger uten forståelse.
- Hver student skal kunne forklare alle deler av koden muntlig uten å lese fra KI‑forklaringer.

## 2. Transparens

- Alle ikke‑trivielle KI‑bidrag (≥ 3 linjer eller en hel funksjon) logges i `AI_LOG.md` (prompt → valgt kode → egne endringer → begrunnelse).
- KI‑generert startkode merkes med kort kommentar, f.eks.: `# KI-utkast, revidert av gruppe (begrunnelse: ...)`.
- Commits med KI‑basis prefix: `KI:` og forklarer menneskelige tilpasninger.

## 3. Tillatt KI-bruk

- Skjelett for funksjoner / klasser uten ferdig logikk.
- Forslag til alternative algoritmer eller datastrukturer (med egen evaluering).
- Refaktorering og forbedringsforslag etter at egen løsning finnes.

## 4. Begrenset / Ikke tillatt KI-bruk

- Fullstendige løsninger fra ett prompt basert på oppgavetekst.
- Akseptere kode som ingen kan forklare konseptuelt.
- Blind bruk av "optimalisering" uten enkel ytelse-/kompleksitetsvurdering.
- Skjult KI‑bruk (utelatt logg eller merking).

## 5. Prompteregler

- Ett tydelig mål per prompt.
- Gi kontekst: hva er allerede skrevet, hva ønskes spesifikt.
- Sett begrensninger: språk, kompleksitet, unngå unødige biblioteker.

## 6. Refleksjon ved innlevering

Inkluder i refklesjonen (siste oppgave i prosjektet) et kort avsnitt (≤ 200 ord):

- Hva lærte vi som KI ikke ga direkte?
- Hvor endret vi KI‑forslag og hvorfor?
- Hva valgte vi bevisst å gjøre manuelt?

## 7. Veilederkontroller

Veileder kan be: forklare flyt uten å lese; endre forutsetning (datastruktur); identifisere feilkilder og hvordan de oppdages. Manglende forklaringsdyktighet kan gi krav om revidering.

## 8. Etiske hensyn

- KI brukes ikke til å forfalske data eller simulere empiriske resultater som påstås ekte.
- Full åpenhet om KI‑bidrag.

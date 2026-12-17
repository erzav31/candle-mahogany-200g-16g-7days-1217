import os

ENTRY = "Mahogany-teakwood inspired kitchen candle (original blend, 1 jar): 200 g soy wax flakes, 16 g fragrance oil total (8% load: 6 g mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender), 1 cotton wick sized for a 70 mm jar, glued to the centre. 1) Melt wax in a double boiler to 75 C, never over direct flame. 2) Cool to 60 C, stir in fragrance 2 minutes. 3) Pour slowly into the warmed jar, tap out bubbles, centre the wick. 4) Cure 7 days before first burn; trim wick to 5 mm. Safety: burn on a heatproof surface, max 4 hours, never leave unattended or near curtains."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

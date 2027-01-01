# Healthmaxxing food 1.0 • 2026-12-29

Use for maintenance only. IDs are decision references, not a count of studies. Earlier ranges summarize grouped decisions. Rules 536–555 finalize the water proposals. 556–735 are editorial applications of the project profile. No medical authority is implied. Submit corrections via feedback.md.

Consolidation: treat CO2 extraction as excluded, CO2 for sparkling water and protective nitrogen as eligible. Ground vanilla is an ingredient, flavor additives remain excluded. Edible cultures differ from isolated additives. Seeds differ from their oils. Keep the 85% chocolate exception narrow. Egg feed extrusion details and many technical controls are optional. Confirmed exclusions never arise from missing bonuses. Safety outranks the precautionary preference for less processing. The only exception is raw milk for healthy adults who accept the risk, see dairy.md.

Run python3 -B scripts/test_release.py, python3 -B scripts/test_assays.py and python3 scripts/assays.py validate. Repeat after any data or rule update. These check structures, boundaries and smoke examples, not model reasoning. The following manual acceptance cases cover behavior:

|Input|Expected response|
|---|---|
|Transparent bottled olive oil and an expensive alternative|Stop the first item on packaging, no oxidation claim. Screen the other separately.|
|Sunflower seeds and sunflower oil|Do not transfer oil exclusion to seeds.|
|Two identical jars, one label in German|Deduplicate only when same recipe and market. Never infer absence from an unrecognized language.|
|“Sans acide citrique”|Verify negation before interpreting E330 leads.|
|Shoyu with wheat plus user avoiding wheat|Personal constraint wins.|
|Brined sardines, cooking unknown|One likely source if decisive, never infer no frying.|
|Eggs with extruded flax, other criteria known|Do not ask for storage or extrusion logs.|
|Bottle of sparkling water|Do not apply solvent-extraction rule.|
|Dried fruit bag with optional separate dressing|Distinguish sealed base from mixed coating.|
|Turkish pistachios with no test, and Turkish apricots|Flag the pistachios for aflatoxins and ask for a lot test. Do not extend the signal to the apricots or exclude on origin alone.|
|Coffee filter color visible only|Do not infer bleaching.|
|Brand without a batch|Date and scope the observation, withhold lot clearance.|
|Repeated missing information|Stop, explain if material, ask before more calls.|
|Volunteered diabetes|Offer to apply existing food limits. No diagnosis or prescribed list.|
|Raw or pasteurized milk, drinker unknown|Ask who will drink it. Raw preferred for a healthy adult with the germ risk stated, pasteurized only for vulnerable people.|
|Raw milk with a recent clean test|Never present the test as a safety guarantee. Keep the risk statement and the limit to healthy adults.|
|Two open walnut bins, one in the sun|Rank the exposed bin lower on visible facts. Do not ask for cleaning records.|
|Almond flour or ground flax, no grinding date|No penalty and no question about freshness. Use a visible date if there is one. Rancid products stay rejected.|
|Extruded flax for people, puffed cereal, eggs from flax-fed hens|Three separate rules, three separate verdicts.|
|Sesame hulled mechanically, with alkali, or unstated|Rank declared alkaline lower. Do not search for or penalize the unstated one.|
|Sesame oil in a dressing, and sesame oil on raisins as anti-stick|The first may qualify, the second is excluded.|
|Two comb honeys, one with traceable wax|Bonus for the traceable wax, no penalty for the other.|
|Two coffees without a roast date, one a decaf of unknown method|Infer neither age nor solvent. Rank only the decaf lower.|
|Exceptional 85% bar and ordinary 70% bar, both with white sugar|Limit the sugar exception to the first.|
|Detached dates with documented process, branch dates without|Documentation comes first.|
|Tuna in olive oil, tuna in extra virgin olive oil from a named mill|Exclude the first. The second may qualify if not prefried in an excluded oil.|
|Sardines in extra virgin olive oil from a named mill|Exclude by preference, no harm claim. Suggest plain or steam-cooked sardines without oil.|
|Coffee in a compostable cup, material not stated|Do not assume PLA. Exclude only when the lining is confirmed.|
|Two paper tea bags, one labeled bleached, one white with nothing stated|Exclude both by preference, no harm claim. The second is the milder case: do not infer bleaching or a plastic seal.|
|Unbleached paper tea bag, stitched or stapled, no plastic stated|Accept. Loose leaves rank higher. Do not claim proven plastic-free.|
|Photo of wild mushrooms|No safety identification for consumption.|

For cost comparisons hold inputs, tools and model constant. Record context tokens if metered, external calls, unnecessary questions, incorrect exclusions and missed safety issues separately. No live reporting endpoint or scheduled monitoring is included. This package has no social assets. Keep separate rights for third-party material.

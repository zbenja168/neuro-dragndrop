BRICK = {
    "brick_num": "wk02",
    "brick_title": "Week 2 Review",
    "week_review": 2,
    "games": [
        {
            "slug": "wk2_tracts_crossing_and_lesions",
            "title": "Long Tracts: What They Carry, Where They Cross",
            "subtitle": "Match each tract to what it carries, where it crosses and what a lesion does",
            "categories": ["Carries", "Crossing", "Lesion on one side gives"],
            "sources": [12, 13, 14, 19],
            "data": {
                "Fasciculus gracilis": {
                    "Carries": "Leg vibration, fine touch and position sense",
                    "Crossing": "Caudal medulla, after a relay in its nucleus",
                    "Lesion on one side gives": "Same-side vibration loss in the leg",
                },
                "Medial lemniscus": {
                    "Carries": "Second-order vibration and position axons",
                    "Crossing": "Already crossed, just below it in the medulla",
                    "Lesion on one side gives": "Opposite-side vibration loss in the limbs",
                },
                "Spinothalamic tracts": {
                    "Carries": "Second-order pain, temperature and itch axons",
                    "Crossing": "Already crossed, within the spinal cord",
                    "Lesion on one side gives": "Opposite-side pinprick loss below the level",
                },
                "Anterior white commissure": {
                    "Carries": "Decussating pain and temperature axons",
                    "Crossing": "Is itself the crossing site, in the cord",
                    "Lesion on one side gives": "Pinprick loss on both sides, in a cape",
                },
                "Lateral corticospinal tract": {
                    "Carries": "Motor commands for fine distal limb movement",
                    "Crossing": "Caudal medulla, at the pyramidal decussation",
                    "Lesion on one side gives": "Same-side spasticity and brisk reflexes below",
                },
                "Anterior corticospinal tract": {
                    "Carries": "Motor commands for axial and proximal muscles",
                    "Crossing": "At its target segment, ending on both sides",
                    "Lesion on one side gives": "Almost no deficit; the other side covers",
                },
                "Corticobulbar tract": {
                    "Carries": "Motor commands for cranial nerve nuclei",
                    "Crossing": "Brainstem; most nuclei get both hemispheres",
                    "Lesion on one side gives": "Opposite lower face droop, forehead spared",
                },
            },
        },
        {
            "slug": "wk2_nerve_fiber_types",
            "title": "Nerve Fibers: Who Carries What",
            "subtitle": "Match each fiber to its ending, its signal and its circuit or clinical tie",
            "categories": ["Ending or target", "Signal", "Circuit or clinical tie"],
            "sources": [14, 15, 17, 19, 20],
            "data": {
                "A-beta fibers": {
                    "Ending or target": "Low-threshold skin mechanoreceptors",
                    "Signal": "Touch and pressure",
                    "Circuit or clinical tie": "Rubbing a bruise recruits dorsal-horn inhibition",
                },
                "A-delta fibers": {
                    "Ending or target": "Nociceptor endings, thinly myelinated",
                    "Signal": "First pain: sharp, prompt, well localized",
                    "Circuit or clinical tie": "Thumbtack: the immediate jab before the ache",
                },
                "C fibers": {
                    "Ending or target": "Nociceptor endings, unmyelinated",
                    "Signal": "Second pain: dull, burning, delayed",
                    "Circuit or clinical tie": "Selective loss leaves the sting, not the burn",
                },
                "Group Ia afferent": {
                    "Ending or target": "Central region of the muscle spindle",
                    "Signal": "Speed of muscle stretch",
                    "Circuit or clinical tie": "Monosynaptic knee jerk; lost with an L4 root lesion",
                },
                "Group Ib afferent": {
                    "Ending or target": "Golgi tendon organ",
                    "Signal": "Tension in the contracting muscle",
                    "Circuit or clinical tie": "Inhibitory interneuron relaxes the loaded muscle",
                },
                "Alpha motor neuron": {
                    "Ending or target": "Extrafusal skeletal muscle fibers",
                    "Signal": "Final command to contract",
                    "Circuit or clinical tie": "Loss gives atrophy, fasciculations and areflexia",
                },
                "Visceral afferent neuron": {
                    "Ending or target": "Organ wall, such as bladder or heart",
                    "Signal": "Distension or ischemia of an organ",
                    "Circuit or clinical tie": "Shares a dorsal-horn cell with skin: referred pain",
                },
            },
        },
        {
            "slug": "wk2_weakness_cortex_to_nerve",
            "title": "Weak Legs: Cortex, Cord, Root or Nerve?",
            "subtitle": "Match each lesion to its weakness pattern, sensory findings and reflex clue",
            "categories": ["Weakness pattern", "Sensory findings", "Reflexes and telltale clue"],
            "sources": [13, 14, 16, 21, 25],
            "data": {
                "Anterior cerebral artery": {
                    "Weakness pattern": "Opposite leg, with face and arm spared",
                    "Sensory findings": "Numbness of the opposite leg",
                    "Reflexes and telltale clue": "Brisk leg reflexes with an upgoing toe",
                },
                "Middle cerebral artery": {
                    "Weakness pattern": "Opposite face and arm more than leg",
                    "Sensory findings": "Numbness of the opposite face and arm",
                    "Reflexes and telltale clue": "Brisk arm reflexes; language may suffer",
                },
                "Brown-Sequard syndrome": {
                    "Weakness pattern": "Same-side leg, spastic below the level",
                    "Sensory findings": "Same-side vibration, opposite pinprick loss",
                    "Reflexes and telltale clue": "Same-side brisk reflexes after a stab wound",
                },
                "Amyotrophic lateral sclerosis": {
                    "Weakness pattern": "Wasted hands plus spastic legs, spreading",
                    "Sensory findings": "Entirely normal sensation",
                    "Reflexes and telltale clue": "Fasciculations alongside Babinski signs",
                },
                "Subacute combined degeneration": {
                    "Weakness pattern": "Stiff legs with an unsteady gait",
                    "Sensory findings": "Vibration and position loss, Romberg positive",
                    "Reflexes and telltale clue": "Brisk knees and upgoing toes; low B12",
                },
                "Guillain-Barre syndrome": {
                    "Weakness pattern": "Symmetric, ascending from the legs over days",
                    "Sensory findings": "Tingling in the feet and hands",
                    "Reflexes and telltale clue": "Absent reflexes; CSF protein high, cells normal",
                },
                "Cauda equina syndrome": {
                    "Weakness pattern": "Flaccid leg weakness with low tone",
                    "Sensory findings": "Shooting leg pain with perineal numbness",
                    "Reflexes and telltale clue": "Absent ankle jerks; large central disc",
                },
                "Conus medullaris syndrome": {
                    "Weakness pattern": "Little or none; leg strength near normal",
                    "Sensory findings": "Symmetric saddle numbness, little leg pain",
                    "Reflexes and telltale clue": "Upper motor neuron signs possible; early bladder failure",
                },
            },
        },
        {
            "slug": "wk2_pain_and_mood_drugs",
            "title": "Week 2 Drugs: Target, Use and Trouble",
            "subtitle": "Match each drug to its target, its use and its signature problem",
            "categories": ["Target or class", "Use", "Signature problem"],
            "sources": [21, 22, 23],
            "data": {
                "Sertraline": {
                    "Target or class": "Blocks the serotonin transporter only",
                    "Use": "Depression, OCD or premenstrual dysphoric disorder",
                    "Signature problem": "Early nausea and loose stools; start low",
                },
                "Venlafaxine": {
                    "Target or class": "Blocks serotonin and norepinephrine transporters",
                    "Use": "Depression or generalized anxiety",
                    "Signature problem": "Raises blood pressure; missed doses cause withdrawal",
                },
                "Duloxetine": {
                    "Target or class": "Blocks serotonin and norepinephrine transporters",
                    "Use": "Depression plus diabetic nerve pain",
                    "Signature problem": "Liver injury; avoid with heavy alcohol use",
                },
                "Pregabalin": {
                    "Target or class": "Binds alpha-2-delta subunit of calcium channels",
                    "Use": "First-line for painful neuropathy; not a mood drug",
                    "Signature problem": "Sedation, dizziness and ankle swelling",
                },
                "Lidocaine": {
                    "Target or class": "Sodium channel blocker, less lipid-soluble amide",
                    "Use": "Infiltration for suturing; dental work",
                    "Signature problem": "Transient neurologic symptoms after spinal use",
                },
                "Bupivacaine": {
                    "Target or class": "Sodium channel blocker, more lipid-soluble amide",
                    "Use": "Nerve blocks and labor epidurals",
                    "Signature problem": "Ventricular dysrhythmia; give lipid emulsion",
                },
                "Benzocaine": {
                    "Target or class": "Sodium channel blocker, ester family",
                    "Use": "Topical throat spray before endoscopy",
                    "Signature problem": "Methemoglobinemia; give methylene blue",
                },
            },
        },
    ],
}

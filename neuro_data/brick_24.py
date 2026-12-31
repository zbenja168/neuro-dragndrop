BRICK = {
    "brick_num": 24,
    "brick_title": "Neuromuscular Blocking Agents (NMBAs)",
    "games": [
        {
            "slug": "nmba_pharmacokinetics",
            "title": "NMBA Onset, Duration and Clearance",
            "subtitle": "Sort each blocking agent by its onset, duration and route of elimination",
            "categories": ["Approximate onset", "Duration of action", "Main elimination route"],
            "data": {
                "Succinylcholine": {
                    "Approximate onset": "30 to 60 seconds, the fastest of the group",
                    "Duration of action": "5 to 10 minutes, very short",
                    "Main elimination route": "Hydrolysis by plasma butyrylcholinesterase"
                },
                "Rocuronium": {
                    "Approximate onset": "1 to 2 minutes, rapid for its class",
                    "Duration of action": "30 to 60 minutes, intermediate",
                    "Main elimination route": "Primarily hepatic and biliary"
                },
                "Cisatracurium": {
                    "Approximate onset": "2 to 4 minutes, the slowest listed",
                    "Duration of action": "30 to 60 minutes, intermediate",
                    "Main elimination route": "Hofmann elimination, independent of organs"
                },
                "Pancuronium": {
                    "Approximate onset": "2 to 3 minutes",
                    "Duration of action": "60 to 100 minutes or more, long lasting",
                    "Main elimination route": "Renal"
                }
            }
        },
        {
            "slug": "depolarizing_vs_nondepolarizing",
            "title": "Depolarizing vs Nondepolarizing Blockade",
            "subtitle": "Compare the two classes across mechanism, signs, reversal and typical use",
            "categories": [
                "Action at the Nm receptor",
                "Effect at the start of the block",
                "Response to added acetylcholine",
                "Typical clinical role"
            ],
            "data": {
                "Depolarizing (succinylcholine)": {
                    "Action at the Nm receptor": "Agonist that activates and then keeps it occupied",
                    "Effect at the start of the block": "Visible fasciculations before flaccid paralysis",
                    "Response to added acetylcholine": "Not reversed by raising transmitter levels",
                    "Typical clinical role": "Endotracheal intubation when the airway is urgent"
                },
                "Nondepolarizing (curoniums and curiums)": {
                    "Action at the Nm receptor": "Competitive antagonist that never opens the channel",
                    "Effect at the start of the block": "Flaccid weakness with no preceding twitching",
                    "Response to added acetylcholine": "Overcome by more transmitter at the junction",
                    "Typical clinical role": "Surgical paralysis and ICU ventilator management"
                }
            }
        },
        {
            "slug": "nmba_adverse_effects",
            "title": "Adverse Effects of Blocking Agents",
            "subtitle": "Match each adverse effect to the agent involved, its mechanism and the patient to avoid",
            "categories": ["Agent most involved", "Underlying mechanism", "Patient group to avoid or watch"],
            "data": {
                "Hyperkalemia of about 0.5 mEq/L": {
                    "Agent most involved": "Succinylcholine",
                    "Underlying mechanism": "Widespread myocyte depolarization with potassium efflux",
                    "Patient group to avoid or watch": "Already hyperkalemic, as in chronic kidney disease"
                },
                "Malignant hyperthermia": {
                    "Agent most involved": "Succinylcholine with a volatile inhaled anesthetic",
                    "Underlying mechanism": "Trigger in genetically susceptible individuals",
                    "Patient group to avoid or watch": "Family or personal history of the reaction"
                },
                "Postoperative muscle pain": {
                    "Agent most involved": "Succinylcholine",
                    "Underlying mechanism": "Brief contractions at the onset of the block",
                    "Patient group to avoid or watch": "Day-surgery patients who go home the same day"
                },
                "Tachycardia with raised blood pressure": {
                    "Agent most involved": "Pancuronium",
                    "Underlying mechanism": "Vagolytic action on the heart",
                    "Patient group to avoid or watch": "Cardiac patients who tolerate tachycardia poorly"
                },
                "Flushing with hypotension": {
                    "Agent most involved": "Nondepolarizing agents as a class",
                    "Underlying mechanism": "Histamine release plus autonomic blockade",
                    "Patient group to avoid or watch": "Patients who are already hemodynamically fragile"
                },
                "Anaphylaxis": {
                    "Agent most involved": "Succinylcholine and rocuronium most often",
                    "Underlying mechanism": "Rare severe hypersensitivity, either class possible",
                    "Patient group to avoid or watch": "Prior severe reaction during anesthesia"
                }
            }
        },
        {
            "slug": "reversal_and_monitoring",
            "title": "Reversing and Monitoring the Block",
            "subtitle": "Sort each tool or interaction by what it does, how it works and when it is used",
            "categories": ["What it does to the block", "How it works", "When it comes up"],
            "data": {
                "Neostigmine": {
                    "What it does to the block": "Reverses a competitive block",
                    "How it works": "Indirect acetylcholinesterase inhibitor raising transmitter",
                    "When it comes up": "Ending nondepolarizing paralysis after surgery"
                },
                "Sugammadex": {
                    "What it does to the block": "Reverses a block by removing the drug",
                    "How it works": "Binds the blocking molecule itself at the junction",
                    "When it comes up": "Only after rocuronium or vecuronium"
                },
                "Aminoglycosides": {
                    "What it does to the block": "Potentiates and prolongs the block",
                    "How it works": "Reduces transmitter release from the nerve terminal",
                    "When it comes up": "Weakness in a patient treated for infection"
                },
                "Volatile inhaled anesthetics": {
                    "What it does to the block": "Enhances blockade by nondepolarizing agents",
                    "How it works": "Adds to the relaxation produced by a given dose",
                    "When it comes up": "Maintenance of general anesthesia in theatre"
                },
                "Train-of-four stimulation": {
                    "What it does to the block": "Measures the depth of the block",
                    "How it works": "Four stimuli 0.5 seconds apart over the ulnar nerve",
                    "When it comes up": "Checking a ratio of 0.9 before extubation"
                }
            }
        }
    ]
}

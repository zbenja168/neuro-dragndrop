BRICK = {
    "brick_num": 9,
    "brick_title": "Synaptic Transmission",
    "games": [
        {
            "slug": "synapse_molecular_players",
            "title": "Molecular Players at the Synapse",
            "subtitle": "Match each component to where it sits, what it does, and its lecture hook",
            "categories": ["Where it sits", "What it does", "Lecture hook"],
            "data": {
                "Voltage-gated Ca2+ channel": {
                    "Where it sits": "Presynaptic membrane, next to the active zones",
                    "What it does": "Opens with terminal depolarization and admits the release trigger",
                    "Lecture hook": "Defect: depolarization preserved but ion entry reduced"
                },
                "Synaptotagmin": {
                    "Where it sits": "Synaptic vesicle, as the vesicle-associated sensor",
                    "What it does": "Binds Ca2+ and triggers membrane fusion",
                    "Lecture hook": "Couples the Ca2+ rise to exocytosis"
                },
                "SNARE complex": {
                    "Where it sits": "Bridges the vesicle and presynaptic membranes",
                    "What it does": "Brings the two membranes together for fusion",
                    "Lecture hook": "Disrupted by botulinum neurotoxin"
                },
                "Connexon": {
                    "Where it sits": "Aligned in the membranes of two adjacent cells",
                    "What it does": "Forms a gap-junction channel for direct ionic current",
                    "Lecture hook": "Rapid, often bidirectional, synchronizing transmission"
                },
                "Serotonin transporter": {
                    "Where it sits": "Presynaptic terminal membrane facing the cleft",
                    "What it does": "Carries released transmitter back into the terminal",
                    "Lecture hook": "Inhibited by SSRIs used for depression"
                },
                "G protein": {
                    "Where it sits": "Inside the postsynaptic cell at a metabotropic receptor",
                    "What it does": "Starts an intracellular signaling pathway",
                    "Lecture hook": "Slow, amplified, long-lasting responses"
                }
            }
        },
        {
            "slug": "presynaptic_changes_release",
            "title": "Presynaptic Changes and Transmitter Release",
            "subtitle": "Match each presynaptic change to its predicted effect and the reason",
            "categories": ["Predicted effect on release", "Why"],
            "data": {
                "Increased action potential frequency": {
                    "Predicted effect on release": "Generally more total release over time",
                    "Why": "More release opportunities; residual Ca2+ may add to them"
                },
                "Decreased action potential frequency": {
                    "Predicted effect on release": "Generally less total release over time",
                    "Why": "Fewer terminal depolarizations, so fewer release opportunities"
                },
                "Increased Ca2+ entry": {
                    "Predicted effect on release": "Increased probability of vesicle fusion",
                    "Why": "More trigger ion reaches the vesicle sensor per impulse"
                },
                "Decreased Ca2+ entry": {
                    "Predicted effect on release": "Decreased probability of vesicle fusion",
                    "Why": "Depolarization occurs but the fusion trigger is weak"
                },
                "Fewer release-ready vesicles": {
                    "Predicted effect on release": "Reduced release despite preserved Ca2+ entry",
                    "Why": "Continued activity has depleted the available pool"
                },
                "Impaired fusion machinery": {
                    "Predicted effect on release": "Reduced release despite depolarization and Ca2+ entry",
                    "Why": "SNARE proteins cannot bring the membranes together"
                }
            }
        },
        {
            "slug": "localize_synaptic_dysfunction",
            "title": "Localize the Synaptic Dysfunction",
            "subtitle": "Match each site of dysfunction to its observed pattern and what is still intact",
            "categories": ["Observed pattern", "Still intact"],
            "data": {
                "Voltage-gated Ca2+ channel": {
                    "Observed pattern": "Action potential arrives but presynaptic Ca2+ entry is reduced",
                    "Still intact": "Terminal depolarization only"
                },
                "Vesicle availability or fusion machinery": {
                    "Observed pattern": "Transmitter release is reduced with nothing upstream abnormal",
                    "Still intact": "Terminal depolarization and Ca2+ entry"
                },
                "Postsynaptic receptor or downstream signaling": {
                    "Observed pattern": "Postsynaptic response reduced or absent",
                    "Still intact": "Everything through transmitter release"
                },
                "Ionotropic receptor or its channel": {
                    "Observed pattern": "Rapid signaling is selectively impaired",
                    "Still intact": "Release and the slower, prolonged response"
                },
                "Metabotropic receptor or its pathway": {
                    "Observed pattern": "Slower, prolonged signaling is selectively impaired",
                    "Still intact": "Release and the rapid conductance change"
                },
                "Neurotransmitter clearance": {
                    "Observed pattern": "Signaling persists after presynaptic activity ends",
                    "Still intact": "Release and receptor activation"
                }
            }
        },
        {
            "slug": "fast_vs_slow_signaling",
            "title": "Electrical, Chemical, Ionotropic, Metabotropic",
            "subtitle": "Match each mode of signaling to its mechanism, timing, and special feature",
            "categories": ["Mechanism", "Timing", "Special feature"],
            "data": {
                "Electrical synapse": {
                    "Mechanism": "Ionic current passes directly through gap-junction channels",
                    "Timing": "Fastest; essentially no synaptic delay",
                    "Special feature": "Often bidirectional and synchronizes connected cells"
                },
                "Chemical synapse": {
                    "Mechanism": "Neurotransmitter crosses the synaptic cleft to receptors",
                    "Timing": "Brief delay between the two cells",
                    "Special feature": "More opportunities to regulate release, response and termination"
                },
                "Ionotropic receptor": {
                    "Mechanism": "Transmitter binding opens or closes the receptor's own ion channel",
                    "Timing": "Generally rapid onset and brief duration",
                    "Special feature": "Limited amplification; direct change in membrane conductance"
                },
                "Metabotropic receptor": {
                    "Mechanism": "Transmitter binding activates a G protein and intracellular pathway",
                    "Timing": "Generally slower onset and often longer lasting",
                    "Special feature": "Amplifies; can alter enzymes or channels indirectly"
                }
            }
        }
    ]
}

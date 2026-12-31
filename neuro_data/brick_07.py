BRICK = {
    "brick_num": 7,
    "brick_title": "Myelin and Axonal Conduction",
    "games": [
        {
            "slug": "axon_properties_velocity",
            "title": "Axon Properties and Conduction Velocity",
            "subtitle": "Match each axonal property to its electrical effect and its effect on velocity",
            "categories": ["Electrical effect", "Why current spread changes", "Conduction velocity"],
            "data": {
                "Larger axon diameter": {
                    "Electrical effect": "Decreases internal resistance to longitudinal current",
                    "Why current spread changes": "Larger cross-sectional area of axoplasm for current flow",
                    "Conduction velocity": "Increases compared with a thinner axon"
                },
                "Smaller axon diameter": {
                    "Electrical effect": "Increases internal resistance to longitudinal current",
                    "Why current spread changes": "Smaller cross-sectional area of axoplasm for current flow",
                    "Conduction velocity": "Decreases compared with a wider axon"
                },
                "Myelinated axon": {
                    "Electrical effect": "Higher membrane resistance, lower effective capacitance",
                    "Why current spread changes": "Less current lost and less charge needed across internodes",
                    "Conduction velocity": "Increases compared with a bare axon of equal size"
                },
                "Unmyelinated axon": {
                    "Electrical effect": "Lower membrane resistance, greater effective capacitance",
                    "Why current spread changes": "More current lost and more charge needed along the membrane",
                    "Conduction velocity": "Decreases compared with a myelinated axon of equal size"
                }
            }
        },
        {
            "slug": "saltatory_parts",
            "title": "Saltatory Conduction: Who Does What",
            "subtitle": "Match each site along the axon to what happens there during propagation",
            "categories": ["What happens there", "Key current or channel", "Contribution to propagation"],
            "data": {
                "Myelinated internode": {
                    "What happens there": "Passive spread of local current; no regeneration",
                    "Key current or channel": "Axoplasmic current with little loss across membrane",
                    "Contribution to propagation": "Carries the voltage change far and fast to the next node"
                },
                "Node of Ranvier": {
                    "What happens there": "Action potential is regenerated at threshold",
                    "Key current or channel": "Concentrated voltage-gated Na+ channels open",
                    "Contribution to propagation": "Restores the full signal at separated sites"
                },
                "Unmyelinated axon membrane": {
                    "What happens there": "Regeneration at every successive adjacent region",
                    "Key current or channel": "Na+ entry all along, with more current lost outward",
                    "Contribution to propagation": "Continuous, slower propagation along the axon"
                },
                "Membrane behind the active region": {
                    "What happens there": "Previously activated membrane repolarizes",
                    "Key current or channel": "K+ exits the axon",
                    "Contribution to propagation": "Returns membrane to rest after the impulse passes"
                },
                "Segment exposed to local anesthetic": {
                    "What happens there": "Regeneration fails and the impulse stops",
                    "Key current or channel": "Reduced availability of voltage-gated Na+ channels",
                    "Contribution to propagation": "Blocks sensory information from reaching the CNS"
                }
            }
        },
        {
            "slug": "demyelination_spectrum",
            "title": "Demyelination: From Slowing to Block",
            "subtitle": "Match each state of the axon to the current reaching the next node and the result",
            "categories": ["Current reaching the next node", "Conduction result", "Signaling pattern observed"],
            "data": {
                "Normal myelinated axon": {
                    "Current reaching the next node": "Well above the minimum needed (full safety factor)",
                    "Conduction result": "Fast, reliable saltatory conduction",
                    "Signaling pattern observed": "Prompt transmission on every trial"
                },
                "Mild or partial demyelination": {
                    "Current reaching the next node": "Still enough, but arrives slowly through leak",
                    "Conduction result": "Slowed conduction; nodal action potentials still regenerative",
                    "Signaling pattern observed": "Transmission continues with increased delay"
                },
                "Greater demyelination, low safety factor": {
                    "Current reaching the next node": "Barely above the minimum needed",
                    "Conduction result": "Unreliable; fails when conditions worsen further",
                    "Signaling pattern observed": "Intermittent propagation failure"
                },
                "Severe demyelination": {
                    "Current reaching the next node": "Too little for the node to reach threshold",
                    "Conduction result": "Conduction block; distal axon still excitable",
                    "Signaling pattern observed": "Complete loss of transmission across the segment"
                }
            }
        },
        {
            "slug": "conduction_disorders",
            "title": "Disorders of Axonal Conduction",
            "subtitle": "Match each condition to where it acts, its mechanism and its functional result",
            "categories": ["Where it acts", "Mechanism", "Functional result"],
            "data": {
                "Multiple sclerosis": {
                    "Where it acts": "Several central nervous system pathways over time",
                    "Mechanism": "Inflammatory demyelination of oligodendrocyte myelin",
                    "Functional result": "Different deficits depending on each lesion's location"
                },
                "Optic neuritis": {
                    "Where it acts": "The optic nerve of one eye",
                    "Mechanism": "Inflammatory demyelination slows or blocks visual signals",
                    "Functional result": "Painful loss of acuity and color vision"
                },
                "Guillain-Barre syndrome": {
                    "Where it acts": "Peripheral nerves, including motor axons",
                    "Mechanism": "Acute immune-mediated loss of Schwann-cell myelin",
                    "Functional result": "Progressive weakness that may reach breathing muscles"
                },
                "Local anesthetic": {
                    "Where it acts": "Axons near the site of injection",
                    "Mechanism": "Reduced availability of voltage-gated Na+ channels",
                    "Functional result": "Loss of sensation despite intact transduction"
                }
            }
        }
    ]
}

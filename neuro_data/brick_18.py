BRICK = {
    "brick_num": 18,
    "brick_title": "Somatosensory Encoding and Perception",
    "games": [
        {
            "slug": "cutaneous_mechanoreceptors",
            "title": "Cutaneous Mechanoreceptors",
            "subtitle": "Match each low-threshold mechanoreceptor to its eponym, adaptation and preferred signal",
            "categories": ["Eponym", "Adaptation", "Preferentially signals"],
            "data": {
                "Epithelial tactile complex": {
                    "Eponym": "Merkel disc",
                    "Adaptation": "Slowly adapting; keeps firing on a resting fingertip",
                    "Preferentially signals": "Sustained indentation and fine features such as edges"
                },
                "Tactile corpuscle": {
                    "Eponym": "Meissner corpuscle",
                    "Adaptation": "Rapidly adapting; brief firing as an object slips",
                    "Preferentially signals": "Light contact changes, motion on skin, low-frequency vibration"
                },
                "Bulbous corpuscle": {
                    "Eponym": "Ruffini ending",
                    "Adaptation": "Slowly adapting; sustained response to stable features",
                    "Preferentially signals": "Stretch of the skin"
                },
                "Lamellar corpuscle": {
                    "Eponym": "Pacinian corpuscle",
                    "Adaptation": "Rapidly adapting; repeated bursts with each cycle",
                    "Preferentially signals": "High-frequency vibration"
                }
            }
        },
        {
            "slug": "other_somatic_receptors",
            "title": "Other Somatic Receptor Populations",
            "subtitle": "Match each receptor population to what it is and what it signals",
            "categories": ["What it is", "Signals"],
            "data": {
                "Free nerve endings": {
                    "What it is": "Unencapsulated endings with properties that vary by population",
                    "Signals": "Temperature change, damaging stimuli, or mechanical deformation"
                },
                "Thermoreceptors": {
                    "What it is": "Cutaneous endings with separate cool and warm populations",
                    "Signals": "Non-noxious cooling or non-noxious warming"
                },
                "Nociceptors": {
                    "What it is": "Somatic receptors specialized for threat detection",
                    "Signals": "Potentially damaging stimuli, including extreme heat or cold"
                },
                "Muscle spindle": {
                    "What it is": "Proprioceptor reporting on the state of a muscle's fibers",
                    "Signals": "Muscle length and changes in length"
                },
                "Golgi tendon organ": {
                    "What it is": "Proprioceptor reporting on force during contraction",
                    "Signals": "Muscle tension"
                },
                "Hair-follicle receptor": {
                    "What it is": "Usually rapidly adapting endings around follicles",
                    "Signals": "Hair movement and light contact with hairy skin"
                }
            }
        },
        {
            "slug": "stimulus_to_firing",
            "title": "From Stimulus to Afferent Firing",
            "subtitle": "Match each step or concept in sensory encoding to its definition and key property",
            "categories": ["What it is", "Key property"],
            "data": {
                "Adequate stimulus": {
                    "What it is": "Form of energy to which a receptor is most sensitive",
                    "Key property": "Determines which receptor populations are activated"
                },
                "Receptor potential": {
                    "What it is": "Local depolarization from stimulus-sensitive cation channels",
                    "Key property": "Graded: grows larger with a stronger stimulus"
                },
                "Action potential": {
                    "What it is": "Regenerative spike begun when trigger region hits threshold",
                    "Key property": "Fixed amplitude; rate rises with intensity"
                },
                "Recruitment": {
                    "What it is": "Activation of additional receptors and primary afferents",
                    "Key property": "Encodes intensity across the afferent population"
                },
                "Receptor adaptation": {
                    "What it is": "Decline in firing rate while the stimulus stays constant",
                    "Key property": "Slow or rapid; unrelated to conduction speed"
                },
                "PIEZO2": {
                    "What it is": "Mechanically activated cation channel for touch and proprioception",
                    "Key property": "Loss causes contractures, sensory ataxia, poor position sense"
                }
            }
        },
        {
            "slug": "what_where_how_sharp",
            "title": "Coding What, Where and How Sharply",
            "subtitle": "Match each organizing principle to its mechanism and its effect on perception",
            "categories": ["Mechanism", "Effect on perception"],
            "data": {
                "Labeled-line coding": {
                    "Mechanism": "Identity of the active sensory pathway carries the message",
                    "Effect on perception": "Tells pressure from cooling at the same site"
                },
                "Somatotopy": {
                    "Mechanism": "Orderly representation of body regions in the nervous system",
                    "Effect on perception": "Tells where on the body a stimulus is felt"
                },
                "Small receptive fields": {
                    "Mechanism": "Each afferent samples a small area; dense on fingertips",
                    "Effect on perception": "Lower two-point threshold than the forearm"
                },
                "Convergence": {
                    "Mechanism": "Several primary afferents synapse on one second-order neuron",
                    "Effect on perception": "Better detection of weak touch, less spatial precision"
                },
                "Lateral inhibition": {
                    "Mechanism": "Active pathway drives interneurons that suppress neighbors",
                    "Effect on perception": "Sharper contrast between two nearby response peaks"
                }
            }
        }
    ]
}

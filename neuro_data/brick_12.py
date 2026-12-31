BRICK = {
    "brick_num": 12,
    "brick_title": "Ascending Somatosensory Pathways",
    "games": [
        {
            "slug": "neuron_chain",
            "title": "The Three-Neuron Chains",
            "subtitle": "Match each neuron to its cell body, the course of its axon and where it ends",
            "categories": ["Cell body", "Axon course", "Ends in"],
            "data": {
                "Dorsal column first-order neuron": {
                    "Cell body": "Dorsal root ganglion, with a large myelinated axon",
                    "Axon course": "Ascends ipsilaterally in fasciculus gracilis or cuneatus",
                    "Ends in": "Nucleus gracilis or cuneatus of the medulla"
                },
                "Dorsal column second-order neuron": {
                    "Cell body": "Nucleus gracilis or cuneatus in the caudal medulla",
                    "Axon course": "Crosses in the medulla, ascends in the medial lemniscus",
                    "Ends in": "VPL nucleus, having carried fine touch and vibration"
                },
                "Anterolateral first-order neuron": {
                    "Cell body": "Dorsal root ganglion, with a small A-delta or C fiber",
                    "Axon course": "Enters the cord and stays on the side of entry",
                    "Ends in": "Dorsal horn of the spinal cord"
                },
                "Anterolateral second-order neuron": {
                    "Cell body": "Dorsal horn of the spinal cord",
                    "Axon course": "Crosses in anterior white commissure, ascends in spinothalamic tracts",
                    "Ends in": "VPL nucleus, having carried pain, temperature and itch"
                },
                "Third-order neuron": {
                    "Cell body": "Ventral posterior lateral nucleus of the thalamus",
                    "Axon course": "Passes through the posterior limb of the internal capsule",
                    "Ends in": "Primary somatosensory cortex (postcentral gyrus)"
                }
            }
        },
        {
            "slug": "lesion_patterns",
            "title": "Where Is the Lesion?",
            "subtitle": "Match each lesion to its cause, the structure damaged and the deficit",
            "categories": ["Cause or vessel detail", "Structure damaged", "Resulting deficit"],
            "data": {
                "Tabes dorsalis": {
                    "Cause or vessel detail": "Complication of late-stage syphilis",
                    "Structure damaged": "Gradual degeneration of both dorsal columns",
                    "Resulting deficit": "Ataxic gait, positive Romberg, joint degeneration"
                },
                "Syringomyelia": {
                    "Cause or vessel detail": "Fluid-filled cyst, most often at the cervical enlargement",
                    "Structure damaged": "Anterior white commissure crossing fibers",
                    "Resulting deficit": "Cape-like bilateral loss of pain and temperature"
                },
                "Wallenberg syndrome": {
                    "Cause or vessel detail": "Lesion of the lateral medulla",
                    "Structure damaged": "Anterolateral pathway, sparing the medial lemniscus",
                    "Resulting deficit": "Pain and temperature loss with vibration intact"
                },
                "Anterior spinal artery occlusion": {
                    "Cause or vessel detail": "Single vessel formed from vertebral artery branches",
                    "Structure damaged": "Majority of the cord, sparing the dorsal columns",
                    "Resulting deficit": "Pain and temperature loss with hyperreflexia"
                },
                "Posterior spinal artery occlusion": {
                    "Cause or vessel detail": "Paired vessel arising from PICA",
                    "Structure damaged": "Dorsal columns and dorsal root entry point",
                    "Resulting deficit": "Touch, vibration, proprioception loss with areflexia"
                },
                "Stroke at mid-pons or higher": {
                    "Cause or vessel detail": "Lesion where both pathways ascend together",
                    "Structure damaged": "Medial lemniscus and anterolateral pathway together",
                    "Resulting deficit": "Contralateral loss of all sensory modalities"
                }
            }
        },
        {
            "slug": "white_matter_routes",
            "title": "White Matter Routes to the Cortex",
            "subtitle": "Match each tract or crossing to what it carries, where it lies and the side of the body it serves",
            "categories": ["Carries", "Location", "Side of body served"],
            "data": {
                "Fasciculus gracilis": {
                    "Carries": "Lower limb (below T6) fine touch, vibration, proprioception",
                    "Location": "Medial part of the dorsal column",
                    "Side of body served": "Same side, legs: first-order fibers are uncrossed"
                },
                "Fasciculus cuneatus": {
                    "Carries": "Upper limb (T6 and above) fine touch, vibration, proprioception",
                    "Location": "Lateral part of the dorsal column",
                    "Side of body served": "Same side, arms: first-order fibers are uncrossed"
                },
                "Medial lemniscus": {
                    "Carries": "Second-order dorsal column axons heading to the thalamus",
                    "Location": "Brainstem, medial in the medulla",
                    "Side of body served": "Opposite side, after crossing in the medulla"
                },
                "Spinothalamic tracts": {
                    "Carries": "Second-order pain, temperature and itch axons",
                    "Location": "Anterolateral cord, lateral in the lower brainstem",
                    "Side of body served": "Opposite side, after crossing within the cord"
                },
                "Anterior white commissure": {
                    "Carries": "Decussating second-order pain and temperature axons",
                    "Location": "Center of the cord, where a syrinx compresses it",
                    "Side of body served": "Both sides at once, at the damaged segments"
                },
                "Posterior limb of internal capsule": {
                    "Carries": "Third-order axons of both pathways from the VPL nucleus",
                    "Location": "Cerebral hemisphere, between thalamus and cortex",
                    "Side of body served": "Opposite side, for every sensory modality"
                }
            }
        },
        {
            "slug": "sensory_qualities",
            "title": "Qualities of Sensation",
            "subtitle": "Match each quality or cortical role to its pathway and the lecture's key detail",
            "categories": ["Pathway or target", "Key detail"],
            "data": {
                "Two-point tactile discrimination": {
                    "Pathway or target": "Dorsal columns, tested with two close tactile stimuli",
                    "Key detail": "Perceiving two nearby points of touch at the same time"
                },
                "Conscious proprioception": {
                    "Pathway or target": "Dorsal columns, tested with the Romberg test",
                    "Key detail": "Joint position sense; loss makes patients sway with eyes closed"
                },
                "Pain": {
                    "Pathway or target": "Anterolateral pathway via A-delta and C fibers",
                    "Key detail": "Triggered by protons, capsaicin, strong acids or bases"
                },
                "Itch": {
                    "Pathway or target": "Anterolateral pathway, also called pruritus",
                    "Key detail": "Begins with inflammatory mediators such as histamine"
                },
                "Discriminative aspects of pain": {
                    "Pathway or target": "Primary somatosensory cortex",
                    "Key detail": "Nature, location, duration and intensity of the pain"
                },
                "Emotional response to pain": {
                    "Pathway or target": "Cingulate and insular cortices",
                    "Key detail": "Makes pain feel upsetting or unpleasant"
                }
            }
        }
    ]
}

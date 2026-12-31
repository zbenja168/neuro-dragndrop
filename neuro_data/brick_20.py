BRICK = {
    "brick_num": 20,
    "brick_title": "Pain Modulation and Altered Pain Processing",
    "games": [
        {
            "slug": "segmental_gate_changes",
            "title": "Changes at the Segmental Gate",
            "subtitle": "Match each change in the dorsal horn to where it acts, what it does and the ascending result",
            "categories": ["Site acted on", "Immediate neural effect", "Ascending nociceptive transmission"],
            "data": {
                "Increased presynaptic inhibition": {
                    "Site acted on": "Central terminal of the nociceptive afferent, more inhibited",
                    "Immediate neural effect": "Less excitatory neurotransmitter released from the afferent terminal",
                    "Ascending nociceptive transmission": "Decreased, although the nociceptor keeps firing"
                },
                "Increased postsynaptic inhibition": {
                    "Site acted on": "Projection neuron membrane, more inhibited",
                    "Immediate neural effect": "Projection neuron reaches threshold less readily; may be shunting",
                    "Ascending nociceptive transmission": "Decreased by lower projection-neuron excitability"
                },
                "Reduced presynaptic inhibition": {
                    "Site acted on": "Central terminal of the nociceptive afferent, released from inhibition",
                    "Immediate neural effect": "More excitatory neurotransmitter released from the afferent terminal",
                    "Ascending nociceptive transmission": "Increased without more nociceptor activity"
                },
                "Reduced postsynaptic inhibition": {
                    "Site acted on": "Projection neuron membrane, released from inhibition",
                    "Immediate neural effect": "Projection neuron reaches threshold more readily",
                    "Ascending nociceptive transmission": "Increased; higher firing frequency possible"
                },
                "Increased A-beta mechanoreceptive activity": {
                    "Site acted on": "Local inhibitory circuitry recruited by touch or pressure",
                    "Immediate neural effect": "Greater local inhibition reduces projection-neuron excitation",
                    "Ascending nociceptive transmission": "Decreased; why rubbing an injury eases pain"
                }
            }
        },
        {
            "slug": "descending_control_centers",
            "title": "Descending Pain Control: Who Does What",
            "subtitle": "Match each level of the descending system to its role, its effect on the dorsal horn and a key detail",
            "categories": ["Main role", "Effect on dorsal-horn processing", "Key detail"],
            "data": {
                "Higher brain regions": {
                    "Main role": "Evaluate behavioral priorities and emotional context",
                    "Effect on dorsal-horn processing": "Bias the descending system toward inhibition or facilitation",
                    "Key detail": "Pain can fade during urgent tasks and return afterward"
                },
                "Periaqueductal gray": {
                    "Main role": "Integrates ascending nociceptive information with context",
                    "Effect on dorsal-horn processing": "Indirect: recruits brainstem pathways that regulate it",
                    "Key detail": "Links cognitive and emotional state to descending control"
                },
                "Rostral ventromedial medulla": {
                    "Main role": "Bidirectional brainstem output to the dorsal horn",
                    "Effect on dorsal-horn processing": "Can suppress or facilitate nociceptive processing",
                    "Key detail": "Includes nucleus raphe magnus; serotonergic signaling"
                },
                "Locus coeruleus": {
                    "Main role": "Parallel descending pathway to the dorsal horn",
                    "Effect on dorsal-horn processing": "Predominantly inhibitory; commonly suppresses transmission",
                    "Key detail": "Noradrenergic; acts on afferent terminal and projection neuron"
                }
            }
        },
        {
            "slug": "altered_pain_terms",
            "title": "Naming Altered Pain",
            "subtitle": "Match each pain term to its definition, its basis and an example",
            "categories": ["Definition", "Basis taught in the lecture", "Example"],
            "data": {
                "Hyperalgesia": {
                    "Definition": "Increased pain from a stimulus that normally provokes pain",
                    "Basis taught in the lecture": "Peripheral sensitization, central sensitization or both",
                    "Example": "A pinprick hurts far more than usual"
                },
                "Allodynia": {
                    "Definition": "Pain from a stimulus that does not normally provoke pain",
                    "Basis taught in the lecture": "Mechanoreceptive input drives nociceptive projection neurons",
                    "Example": "Light contact from clothing is painful"
                },
                "Referred pain": {
                    "Definition": "Pain perceived at a site different from the tissue source",
                    "Basis taught in the lecture": "Visceral and somatic afferents converge on one projection neuron",
                    "Example": "Myocardial ischemia felt in the chest wall and upper limb"
                },
                "Neuropathic pain": {
                    "Definition": "Pain caused by a lesion or disease of the somatosensory system",
                    "Basis taught in the lecture": "Abnormal peripheral activity, sensitization, lost inhibitory control",
                    "Example": "Spontaneous pain or pain evoked by weak input after nerve injury"
                },
                "Phantom pain": {
                    "Definition": "Pain perceived in a body part that is no longer present",
                    "Basis taught in the lecture": "Multifactorial peripheral, spinal and supraspinal plasticity",
                    "Example": "Burning felt in an amputated foot"
                },
                "Phantom sensation": {
                    "Definition": "Nonpainful sensation perceived in an absent body part",
                    "Basis taught in the lecture": "Altered pathways still engage the absent part's representation",
                    "Example": "Painless tingling felt in amputated toes"
                }
            }
        },
        {
            "slug": "sensitization_patterns",
            "title": "Predicting Pain From Altered Processing",
            "subtitle": "Match each neural change to where it sits, its input-output consequence and the predicted response",
            "categories": ["Where the change sits", "Input-output consequence", "Predicted response"],
            "data": {
                "Peripheral sensitization": {
                    "Where the change sits": "Nociceptors innervating injured or inflamed tissue",
                    "Input-output consequence": "A noxious stimulus produces greater primary-afferent output",
                    "Predicted response": "Greater pain from the affected tissue itself"
                },
                "Central sensitization": {
                    "Where the change sits": "Central neurons with higher excitability and synaptic efficacy",
                    "Input-output consequence": "Afferent input produces greater projection-neuron output",
                    "Predicted response": "Hyperalgesia; sensitivity may extend beyond the initial site"
                },
                "Reduced central inhibitory control": {
                    "Where the change sits": "Inhibitory circuits acting on central nociceptive neurons",
                    "Input-output consequence": "Weak or subthreshold input influences projection neurons strongly",
                    "Predicted response": "Hyperalgesia or allodynia"
                },
                "Persistent central sensitization": {
                    "Where the change sits": "Central circuit, after the initiating input has decreased",
                    "Input-output consequence": "Central output stays amplified relative to current input",
                    "Predicted response": "Hypersensitivity persists after the tissue response diminishes"
                },
                "Increased descending facilitation": {
                    "Where the change sits": "Brainstem output acting on the dorsal horn",
                    "Input-output consequence": "Projection neurons reach threshold more readily, moment to moment",
                    "Predicted response": "More pain without more peripheral tissue damage"
                }
            }
        }
    ]
}

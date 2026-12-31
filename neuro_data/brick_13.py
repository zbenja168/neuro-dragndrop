BRICK = {
    "brick_num": 13,
    "brick_title": "Descending Motor Pathways",
    "games": [
        {
            "slug": "descending_tracts",
            "title": "Descending Motor Tracts",
            "subtitle": "Match each tract to its origin, its course and what it controls",
            "categories": ["Origin", "Course and crossing", "Target and function"],
            "data": {
                "Lateral corticospinal tract": {
                    "Origin": "Motor cortices; the 90% of fibers that cross",
                    "Course and crossing": "Crosses at caudal medulla, then descends in lateral cord",
                    "Target and function": "Lateral ventral horn; fine movement of distal limbs"
                },
                "Anterior corticospinal tract": {
                    "Origin": "Motor cortices; the 10% of fibers left uncrossed",
                    "Course and crossing": "Descends ipsilaterally, then branches bilaterally at its target",
                    "Target and function": "Medial ventral horn; axial and proximal muscles"
                },
                "Corticobulbar tract": {
                    "Origin": "Cortex; fibers bound for the brainstem",
                    "Course and crossing": "Genu of internal capsule; mostly bilateral projections",
                    "Target and function": "Cranial nerve motor nuclei; face, jaw, neck, pharynx"
                },
                "Lateral vestibulospinal tract": {
                    "Origin": "Lateral vestibular nucleus of the brainstem",
                    "Course and crossing": "Lateral funiculus of the cord, acting on the same side",
                    "Target and function": "Limb and trunk extensors; posture and balance"
                },
                "Medial vestibulospinal tract": {
                    "Origin": "Medial vestibular nucleus of the brainstem",
                    "Course and crossing": "Anterior funiculus to cervical cord; crossed and uncrossed sets",
                    "Target and function": "Stabilizes the head in relation to the body"
                }
            }
        },
        {
            "slug": "lesion_patterns",
            "title": "Motor Lesions: UMN vs LMN Patterns",
            "subtitle": "Sort each feature into the lesion it belongs to",
            "categories": ["Structure damaged", "Key findings", "Side affected"],
            "data": {
                "UMN lesion above the medulla": {
                    "Structure damaged": "Corticospinal neurons rostral to the pyramidal decussation",
                    "Key findings": "Spasticity, hyperreflexia, clonus and a Babinski sign",
                    "Side affected": "Body opposite the lesion"
                },
                "UMN lesion in the spinal cord": {
                    "Structure damaged": "Lateral corticospinal tract caudal to the decussation",
                    "Key findings": "Spastic weakness with brisk reflexes below the lesion level",
                    "Side affected": "Body below the lesion, same side"
                },
                "LMN lesion": {
                    "Structure damaged": "Anterior horn cells or their axons",
                    "Key findings": "Flaccid paralysis, hyporeflexia, fasciculations, later atrophy",
                    "Side affected": "Same side, in the muscles those neurons supply"
                },
                "Amyotrophic lateral sclerosis": {
                    "Structure damaged": "Lateral corticospinal tract plus anterior horn cells",
                    "Key findings": "Progressive mix of spasticity and fasciculations",
                    "Side affected": "Combined upper and lower patterns together"
                },
                "Bell's palsy": {
                    "Structure damaged": "Facial nerve, a cranial lower motor neuron",
                    "Key findings": "Cannot raise the eyebrow or move the lower face",
                    "Side affected": "Whole half of the face, same side"
                },
                "Cortical stroke (face)": {
                    "Structure damaged": "Corticobulbar neurons supplying the facial nucleus",
                    "Key findings": "Mouth droops but the eyebrows still raise",
                    "Side affected": "Lower face only, opposite the lesion"
                }
            }
        },
        {
            "slug": "voluntary_pathway_stations",
            "title": "Voluntary Motor Pathway: Cortex to Muscle",
            "subtitle": "Place each step, location and event with its station on the corticospinal route",
            "categories": ["Step", "Where it is", "What happens there"],
            "data": {
                "Primary motor cortex": {
                    "Step": "1st: where the pathway begins",
                    "Where it is": "Precentral gyrus of the cerebral hemisphere",
                    "What happens there": "Upper motor neuron cell bodies issue the command"
                },
                "Internal capsule": {
                    "Step": "2nd: just after the corona radiata",
                    "Where it is": "Posterior limb, deep in the hemisphere",
                    "What happens there": "Descending axons funnel together toward the midbrain"
                },
                "Basis pons": {
                    "Step": "3rd: after the midbrain",
                    "Where it is": "Anterior part of the pons",
                    "What happens there": "Fibers continue downward anteromedially, still uncrossed"
                },
                "Pyramidal decussation": {
                    "Step": "4th: after the medullary pyramids",
                    "Where it is": "Most caudal end of the medulla",
                    "What happens there": "About 90% of fibers cross to the opposite side"
                },
                "Ventral horn": {
                    "Step": "5th: end of the upper motor neuron",
                    "Where it is": "Anterior gray matter of the spinal cord",
                    "What happens there": "Upper motor neuron synapses on the lower motor neuron"
                },
                "Spinal nerve": {
                    "Step": "6th: final leg to the target",
                    "Where it is": "Outside the cord, in the periphery",
                    "What happens there": "Lower motor neuron axon reaches skeletal muscle fibers"
                }
            }
        },
        {
            "slug": "motor_neuron_types",
            "title": "Motor Neuron Types",
            "subtitle": "Match each neuron to its cell body location, its target and its job",
            "categories": ["Cell body location", "Synapses on", "Job"],
            "data": {
                "Corticospinal neuron": {
                    "Cell body location": "Cerebral cortex; axon reaches the spinal cord",
                    "Synapses on": "Spinal lower motor neurons or interneurons",
                    "Job": "Voluntary commands; modulates sensory input and reflexes"
                },
                "Corticobulbar neuron": {
                    "Cell body location": "Cerebral cortex; axon stops in the brainstem",
                    "Synapses on": "Motor nuclei of the cranial nerves",
                    "Job": "Conscious control of face, jaw and pharynx"
                },
                "Alpha motor neuron": {
                    "Cell body location": "Ventral horn; the force-producing lower motor neuron",
                    "Synapses on": "Extrafusal muscle fibers",
                    "Job": "Generates force and movement on contraction"
                },
                "Gamma motor neuron": {
                    "Cell body location": "Ventral horn; fires together with its partner type",
                    "Synapses on": "Intrafusal fibers in muscle spindles",
                    "Job": "Regulates stretch sensitivity and muscle tone"
                },
                "Medial ventral horn LMN": {
                    "Cell body location": "Medial part of the ventral horn",
                    "Synapses on": "Axial and proximal limb muscles",
                    "Job": "Posture; driven bilaterally by the anterior tract"
                },
                "Lateral ventral horn LMN": {
                    "Cell body location": "Lateral part of the ventral horn",
                    "Synapses on": "Distal limb muscles",
                    "Job": "Fine limb movement; driven by the lateral tract"
                }
            }
        }
    ]
}

BRICK = {
    "brick_num": 17,
    "brick_title": "Functional Organization of the Autonomic Nervous System",
    "games": [
        {
            "slug": "sympathetic_routes_by_target",
            "title": "Sympathetic Routes by Target Region",
            "subtitle": "Match each target region to where its fibers synapse, how they leave the chain, and what they reach",
            "categories": ["Preganglionic synapse", "Route after the chain", "Destination"],
            "data": {
                "Body wall and limbs": {
                    "Preganglionic synapse": "Paravertebral ganglion of the sympathetic chain",
                    "Route after the chain": "Gray communicating rami back into spinal nerves",
                    "Destination": "Sweat glands, arrector pili, cutaneous blood vessels"
                },
                "Thoracic viscera": {
                    "Preganglionic synapse": "Paravertebral ganglia, then fibers skip the gray ramus",
                    "Route after the chain": "Direct visceral branches leaving the chain",
                    "Destination": "Cardiac, pulmonary or esophageal plexus"
                },
                "Head and neck": {
                    "Preganglionic synapse": "Superior cervical ganglion after ascending the chain",
                    "Route after the chain": "Carotid periarterial plexuses",
                    "Destination": "Pupillary dilator, superior tarsal muscle, facial sweat glands"
                },
                "Abdominopelvic viscera": {
                    "Preganglionic synapse": "Prevertebral ganglia (celiac, superior and inferior mesenteric)",
                    "Route after the chain": "Splanchnic nerves that crossed the chain without synapsing",
                    "Destination": "Abdominal and pelvic organs via periarterial plexuses"
                }
            }
        },
        {
            "slug": "pathway_types_compared",
            "title": "Somatic, Sympathetic, Parasympathetic and Visceral Afferent",
            "subtitle": "Sort each feature under the pathway type it describes",
            "categories": ["CNS origin or destination", "Neuron arrangement", "Ganglion location", "Tissue served"],
            "data": {
                "Somatic motor pathway": {
                    "CNS origin or destination": "Motor neuron in the CNS at any cord level",
                    "Neuron arrangement": "One neuron from the CNS to the effector",
                    "Ganglion location": "No ganglion on the pathway",
                    "Tissue served": "Skeletal muscle"
                },
                "Sympathetic efferent pathway": {
                    "CNS origin or destination": "Lateral horn of T1-L2(3), thoracolumbar",
                    "Neuron arrangement": "Two neurons; relay close to the cord",
                    "Ganglion location": "Paravertebral chain or prevertebral ganglia",
                    "Tissue served": "Includes sweat glands and most systemic vessels"
                },
                "Parasympathetic efferent pathway": {
                    "CNS origin or destination": "Brainstem nuclei and S2-S4, craniosacral",
                    "Neuron arrangement": "Two neurons; relay close to the target",
                    "Ganglion location": "Head ganglia or within the organ wall",
                    "Tissue served": "Thoracic, abdominal and pelvic viscera plus head targets"
                },
                "Visceral afferent neuron": {
                    "CNS origin or destination": "Carries signals into the CNS for integration",
                    "Neuron arrangement": "Sensory limb of a reflex, not an efferent chain",
                    "Ganglion location": "Not classed in either autonomic division",
                    "Tissue served": "Organ distension, arterial stretch, blood chemistry"
                }
            }
        },
        {
            "slug": "autonomic_ganglia_in_out",
            "title": "Autonomic Ganglia: What Comes In, What Goes Out",
            "subtitle": "Match each ganglion group to its preganglionic input and its postganglionic output",
            "categories": ["Preganglionic input", "Postganglionic output"],
            "data": {
                "Paravertebral (chain) ganglia": {
                    "Preganglionic input": "White communicating rami from T1-L2 spinal nerves",
                    "Postganglionic output": "Gray rami to body wall; direct branches to thoracic organs"
                },
                "Superior cervical ganglion": {
                    "Preganglionic input": "Fibers that ascend within the sympathetic chain",
                    "Postganglionic output": "Carotid periarterial plexuses to head and neck"
                },
                "Prevertebral (collateral) ganglia": {
                    "Preganglionic input": "Thoracic, lumbar or sacral splanchnic nerves",
                    "Postganglionic output": "Periarterial and autonomic plexuses to abdominopelvic organs"
                },
                "Ciliary, pterygopalatine, submandibular and otic ganglia": {
                    "Preganglionic input": "Cranial nerves III, VII and IX from brainstem nuclei",
                    "Postganglionic output": "Parasympathetic fibers to targets in the head"
                },
                "Terminal or intramural ganglia": {
                    "Preganglionic input": "Vagus nerve or pelvic splanchnic nerves",
                    "Postganglionic output": "Short fibers near or within the wall of the organ"
                }
            }
        },
        {
            "slug": "lesion_site_patterns",
            "title": "Site of Disruption and Pattern of Dysfunction",
            "subtitle": "Match each lesion site to what it interrupts and how widespread the deficit is",
            "categories": ["What is interrupted", "Extent of the deficit"],
            "data": {
                "Central or descending lesion": {
                    "What is interrupted": "Descending control of brainstem and spinal autonomic circuits",
                    "Extent of the deficit": "Multiple downstream pathways; outflow altered, circuits intact"
                },
                "Preganglionic lesion": {
                    "What is interrupted": "Signaling to the postganglionic neurons those fibers supply",
                    "Extent of the deficit": "Every target of the ganglion cells that lost their input"
                },
                "Ganglionic lesion": {
                    "What is interrupted": "Signaling through the affected autonomic ganglion",
                    "Extent of the deficit": "Pathways that relay in that one ganglion"
                },
                "Postganglionic lesion": {
                    "What is interrupted": "Autonomic input to the targets of the affected fibers",
                    "Extent of the deficit": "Only that branch's targets; proximal circuitry intact"
                }
            }
        }
    ]
}

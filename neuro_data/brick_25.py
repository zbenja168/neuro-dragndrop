BRICK = {
    "brick_num": 25,
    "brick_title": "Spinal Cord Lesions",
    "games": [
        {
            "slug": "classic_cord_syndromes",
            "title": "Classic Spinal Cord Syndromes",
            "subtitle": "Match each syndrome to what is damaged, its motor and sensory picture, and its usual cause",
            "categories": ["Part of cord damaged", "Motor picture", "Sensory picture", "Usual cause"],
            "data": {
                "Complete spinal cord injury": {
                    "Part of cord damaged": "All ascending and descending pathways at one level",
                    "Motor picture": "Bilateral paralysis; flaccid in spinal shock, spastic later",
                    "Sensory picture": "Bilateral loss of all sensation below the level",
                    "Usual cause": "Trauma in more than 85% of cases"
                },
                "Brown-Sequard syndrome": {
                    "Part of cord damaged": "One half of the cord (hemisection)",
                    "Motor picture": "Ipsilateral UMN signs below the lesion",
                    "Sensory picture": "Ipsilateral vibration loss, contralateral pain and temperature loss",
                    "Usual cause": "Penetrating injury such as a stab wound"
                },
                "Central cord syndrome": {
                    "Part of cord damaged": "Cervical cord; anterior horns and commissure with a syrinx",
                    "Motor picture": "Arms much weaker than legs",
                    "Sensory picture": "Dorsal column modalities relatively preserved; findings vary",
                    "Usual cause": "Cervical hyperextension in older adults, or syringomyelia"
                },
                "Anterior cord syndrome": {
                    "Part of cord damaged": "Anterior two-thirds of the cord",
                    "Motor picture": "Bilateral weakness with UMN signs below the lesion",
                    "Sensory picture": "Bilateral pain, temperature and crude touch loss; vibration spared",
                    "Usual cause": "Anterior spinal artery ischemia, as with thoracic aortic disease"
                },
                "Posterior cord syndrome": {
                    "Part of cord damaged": "Dorsal columns only",
                    "Motor picture": "Motor function preserved",
                    "Sensory picture": "Loss of fine discrimination, vibration and proprioception only",
                    "Usual cause": "Posterior spinal artery occlusion or local compression (rare)"
                },
                "Subacute combined degeneration": {
                    "Part of cord damaged": "Dorsal columns plus lateral corticospinal tracts",
                    "Motor picture": "Spasticity, hyperreflexia and a positive Babinski sign",
                    "Sensory picture": "Vibration and proprioception loss with a positive Romberg sign",
                    "Usual cause": "Vitamin B12 deficiency or nitrous oxide exposure"
                }
            }
        },
        {
            "slug": "compression_by_site",
            "title": "Stenosis, Conus and Cauda Equina",
            "subtitle": "Sort the features of each compressive picture by where the compression sits",
            "categories": ["Structure compressed", "Motor signs", "Telltale clue", "Classic cause"],
            "data": {
                "Cervical spinal stenosis": {
                    "Structure compressed": "The spinal cord itself in the neck",
                    "Motor signs": "UMN signs below the level, in arms and legs",
                    "Telltale clue": "Hand clumsiness with a deteriorating gait",
                    "Classic cause": "Degenerative osteophytes narrowing the cervical canal"
                },
                "Lumbar spinal stenosis": {
                    "Structure compressed": "Cauda equina roots, sometimes the conus as well",
                    "Motor signs": "Usually LMN; weakness may be minimal or absent",
                    "Telltale clue": "Worse standing or walking, better sitting or bending forward",
                    "Classic cause": "Age-related disc, facet and ligament degeneration"
                },
                "Conus medullaris syndrome": {
                    "Structure compressed": "Sacral segments at the tapered end of the cord",
                    "Motor signs": "UMN findings more likely",
                    "Telltale clue": "Early bladder, bowel and sexual dysfunction; symmetric saddle anesthesia",
                    "Classic cause": "Thoracolumbar vertebral fracture or herniated disc"
                },
                "Cauda equina syndrome": {
                    "Structure compressed": "Lumbar and sacral nerve roots below the cord",
                    "Motor signs": "Exclusively LMN: flaccid weakness, low tone, reduced reflexes",
                    "Telltale clue": "Prominent radicular pain with leg weakness and sensory loss",
                    "Classic cause": "Large central disc herniation at L4-L5 or L5-S1"
                }
            }
        },
        {
            "slug": "breathing_by_injury_level",
            "title": "Complete Cord Injury: Breathing by Level",
            "subtitle": "Match each level of complete injury to its effect on the diaphragm, the cough and ventilation",
            "categories": ["Diaphragm", "Cough and forced expiration", "Breathing outcome"],
            "data": {
                "Above C3": {
                    "Diaphragm": "No activation; drive to phrenic motor neurons is cut",
                    "Cough and forced expiration": "Absent along with all spontaneous breathing",
                    "Breathing outcome": "Permanent mechanical ventilation"
                },
                "C4-C5": {
                    "Diaphragm": "Partly innervated; depends on what remains intact",
                    "Cough and forced expiration": "Lost, and forced inspiration severely impaired",
                    "Breathing outcome": "Spontaneous, but may need support during acute illness"
                },
                "T1-T6": {
                    "Diaphragm": "Phrenic nerve fully preserved",
                    "Cough and forced expiration": "Weakened by abdominal and intercostal paralysis",
                    "Breathing outcome": "Independent, with risk of atelectasis and pneumonia"
                },
                "Lumbar": {
                    "Diaphragm": "Normal",
                    "Cough and forced expiration": "Intact, since T6-T12 abdominal supply is spared",
                    "Breathing outcome": "Preserved respiratory function"
                }
            }
        },
        {
            "slug": "myelopathy_causes",
            "title": "Causes of Myelopathy: Tempo and Clues",
            "subtitle": "Match each cause to how fast it evolves, what it does to the cord, and its key association",
            "categories": ["Tempo", "What happens", "Key association"],
            "data": {
                "Degenerative spinal stenosis": {
                    "Tempo": "Gradual, over months to years",
                    "What happens": "Discs, facets, osteophytes and thick ligaments narrow the canal",
                    "Key association": "Most common cause; neurogenic claudication when lumbar"
                },
                "Spinal neoplasm": {
                    "Tempo": "Progressive compression",
                    "What happens": "Primary or metastatic tumor extends into the epidural space",
                    "Key association": "Treat the underlying malignancy"
                },
                "Epidural abscess": {
                    "Tempo": "Rapid, often over days",
                    "What happens": "Infected collection compresses the cord",
                    "Key association": "Antimicrobial therapy plus decompression"
                },
                "Epidural hematoma": {
                    "Tempo": "Acute",
                    "What happens": "Bleeding into the epidural space compresses the cord",
                    "Key association": "Trauma, anticoagulation or spinal procedures"
                },
                "Transverse myelitis": {
                    "Tempo": "Hours to days",
                    "What happens": "Inflammation of one or more cord segments, not compression",
                    "Key association": "Multiple sclerosis; CSF white cells and protein raised"
                },
                "Syringomyelia": {
                    "Tempo": "Slow enlargement of a cavity",
                    "What happens": "Central fluid-filled cavity damages surrounding neural tissue",
                    "Key association": "Chiari type I malformation or prior cord trauma"
                }
            }
        }
    ]
}

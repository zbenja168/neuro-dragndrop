BRICK = {
    "brick_num": 11,
    "brick_title": "Introduction to Neuroimaging",
    "games": [
        {
            "slug": "ct_and_vascular_studies",
            "title": "CT, Angiography and Ultrasound Studies",
            "subtitle": "Match each study to its contrast use, main use and key point",
            "categories": ["Contrast", "Main use", "Key point"],
            "data": {
                "Noncontrast CT": {
                    "Contrast": "None, so no contrast kidney or allergy risk",
                    "Main use": "First-line for trauma, acute hemorrhage and initial stroke evaluation",
                    "Key point": "Takes seconds; acute blood appears hyperdense"
                },
                "Contrast-enhanced CT": {
                    "Contrast": "IV iodinated agent with routine timing",
                    "Main use": "Enhancing tumors, metastases, abscesses and inflammatory lesions",
                    "Key point": "Adds little over a noncontrast scan in the acute setting"
                },
                "CT angiography": {
                    "Contrast": "IV iodinated bolus timed to opacify arteries",
                    "Main use": "Large-vessel occlusion, aneurysm, dissection, vascular malformation",
                    "Key point": "Follows a hemorrhage-free CT in suspected stroke"
                },
                "Catheter angiography": {
                    "Contrast": "Given by catheter; subtraction displays vessels dark",
                    "Main use": "Gold standard for cerebral vascular anatomy",
                    "Key point": "Platform for embolectomy and aneurysm coiling"
                },
                "Carotid duplex": {
                    "Contrast": "None; ultrasound of the neck vessels",
                    "Main use": "Extracranial carotid stenosis",
                    "Key point": "Bedside-capable study with no radiation"
                },
                "Transcranial Doppler": {
                    "Contrast": "None; ultrasound of intracranial vessels",
                    "Main use": "Intracranial blood flow and vasospasm",
                    "Key point": "Repeatable flow monitoring through the skull"
                }
            }
        },
        {
            "slug": "mri_sequences",
            "title": "MRI Sequences",
            "subtitle": "Match each MRI sequence to its signal pattern, strength and classic use",
            "categories": ["Signal pattern", "Best for", "Classic use"],
            "data": {
                "T1-weighted": {
                    "Signal pattern": "CSF dark, fat bright, white matter lighter than gray",
                    "Best for": "Anatomic detail",
                    "Classic use": "Baseline image before gadolinium is given"
                },
                "T2-weighted": {
                    "Signal pattern": "CSF and edema bright; gray matter brighter than white",
                    "Best for": "General survey of disease",
                    "Classic use": "Edema, demyelination and tumor appear bright"
                },
                "FLAIR": {
                    "Signal pattern": "T2 contrast with the CSF signal suppressed to dark",
                    "Best for": "Periventricular and cortical lesions",
                    "Classic use": "MS plaques and small-vessel ischemia"
                },
                "DWI": {
                    "Signal pattern": "Restricted diffusion of water appears bright",
                    "Best for": "Earliest, most sensitive sign of acute infarct",
                    "Classic use": "Acute stroke, positive within minutes"
                },
                "GRE/SWI": {
                    "Signal pattern": "Blood products and calcium bloom as dark signal",
                    "Best for": "Microhemorrhages and other blood products",
                    "Classic use": "Hemorrhagic transformation and cavernous malformations"
                },
                "Post-gadolinium T1": {
                    "Signal pattern": "Enhancement where the blood-brain barrier is disrupted",
                    "Best for": "Definitive evaluation of a brain tumor",
                    "Classic use": "Tumors, abnormal vascular lesions, ring-enhancing abscess"
                }
            }
        },
        {
            "slug": "intracranial_bleeds_and_injury",
            "title": "Intracranial Hemorrhage and Traumatic Injury",
            "subtitle": "Match each lesion to its location, usual source and imaging appearance",
            "categories": ["Location", "Usual source", "Imaging appearance"],
            "data": {
                "Epidural hematoma": {
                    "Location": "Between the skull and dura mater",
                    "Usual source": "Traumatic middle meningeal artery injury",
                    "Imaging appearance": "Biconvex, lens-shaped hyperdense collection on CT"
                },
                "Subdural hematoma": {
                    "Location": "Between the dura mater and arachnoid mater",
                    "Usual source": "Traumatic injury to bridging veins",
                    "Imaging appearance": "Crescent on CT that follows the brain surface"
                },
                "Subarachnoid hemorrhage": {
                    "Location": "Between the arachnoid mater and pia mater",
                    "Usual source": "Rupture of a cerebral aneurysm",
                    "Imaging appearance": "Bright blood filling cisterns, sulci and fissures on CT"
                },
                "Intracerebral hemorrhage": {
                    "Location": "Within the brain parenchyma",
                    "Usual source": "Small vessels damaged by chronic hypertension",
                    "Imaging appearance": "Hyperdense collection inside the brain on CT"
                },
                "Diffuse axonal injury": {
                    "Location": "Gray-white junction",
                    "Usual source": "Shearing from mechanical force in head trauma",
                    "Imaging appearance": "Small lesions CT often misses; MRI more sensitive"
                }
            }
        },
        {
            "slug": "first_and_definitive_study",
            "title": "Which Study for Which Disorder",
            "subtitle": "Match each disorder to its first study, its definitive test and the classic finding",
            "categories": ["First study", "Definitive or most sensitive test", "Classic finding"],
            "data": {
                "Acute ischemic stroke": {
                    "First study": "Noncontrast CT, to exclude hemorrhage",
                    "Definitive or most sensitive test": "MRI with diffusion-weighted imaging",
                    "Classic finding": "Bright focal area on DWI within minutes"
                },
                "Brain tumor": {
                    "First study": "Noncontrast CT, for the broad differential",
                    "Definitive or most sensitive test": "MRI with gadolinium contrast",
                    "Classic finding": "Enhancement from blood-brain barrier disruption"
                },
                "Multiple sclerosis": {
                    "First study": "MRI of brain and cord; CT has no role",
                    "Definitive or most sensitive test": "That same MRI, using T2 and FLAIR",
                    "Classic finding": "Bright plaques in the white matter"
                },
                "Hydrocephalus": {
                    "First study": "Noncontrast CT, to show ventricular size",
                    "Definitive or most sensitive test": "MRI to localize the cause, such as aqueductal stenosis",
                    "Classic finding": "Ventricles enlarged out of proportion to atrophy"
                },
                "Suspected meningitis": {
                    "First study": "Noncontrast CT only if raised-ICP red flags",
                    "Definitive or most sensitive test": "Lumbar puncture with CSF analysis",
                    "Classic finding": "Red flags: focal deficit, papilledema, altered consciousness"
                },
                "Spinal cord compression": {
                    "First study": "Emergent MRI of the whole spine",
                    "Definitive or most sensitive test": "Whole-spine MRI is also definitive",
                    "Classic finding": "MRI shows the cord, the lesion and the level"
                }
            }
        }
    ]
}

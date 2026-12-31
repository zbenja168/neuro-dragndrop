BRICK = {
    "brick_num": "wk01",
    "brick_title": "Week 1 Review",
    "week_review": 1,
    "games": [
        {
            "slug": "wk1_embryo_structure_to_defect",
            "title": "From Embryonic Structure to Clinical Defect",
            "subtitle": "Match each embryonic structure to its normal fate, what goes wrong and the clinical clue",
            "categories": ["Normal fate", "What goes wrong", "Clinical clue"],
            "sources": [2, 3, 4],
            "data": {
                "Cranial neuropore": {
                    "Normal fate": "Closes at about day 25, sealing the rostral tube",
                    "What goes wrong": "Anencephaly: forebrain and skull vault never form",
                    "Clinical clue": "Fetal ultrasound shows nothing above the orbits",
                },
                "Caudal neuropore": {
                    "Normal fate": "Closes at about day 27, sealing the lower tube",
                    "What goes wrong": "Open spinal defect such as meningomyelocele",
                    "Clinical clue": "Lumbosacral sac, paralyzed legs, dribbling urine",
                },
                "Telencephalon": {
                    "Normal fate": "Cerebral hemispheres and lateral ventricles",
                    "What goes wrong": "Holoprosencephaly: no split into two halves",
                    "Clinical clue": "Close-set eyes, midline cleft lip, single ventricle",
                },
                "Mesencephalon": {
                    "Normal fate": "Midbrain, pierced by the cerebral aqueduct",
                    "What goes wrong": "Aqueductal stenosis: CSF outflow is blocked",
                    "Clinical clue": "Large lateral and third ventricles, normal fourth",
                },
                "Metencephalon": {
                    "Normal fate": "Pons and cerebellum, around the fourth ventricle",
                    "What goes wrong": "Dandy-Walker syndrome: the vermis is absent",
                    "Clinical clue": "Big posterior fossa cyst joined to fourth ventricle",
                },
                "Neural crest": {
                    "Normal fate": "Dorsal root, autonomic and enteric ganglia",
                    "What goes wrong": "Hirschsprung disease: cells never reach the gut wall",
                    "Clinical clue": "Newborn passes no meconium; aganglionic rectal biopsy",
                },
                "Germinal matrix": {
                    "Normal fate": "Makes neurons that migrate out to form cortex",
                    "What goes wrong": "Intraventricular bleed: fragile vessels rupture",
                    "Clinical clue": "Infant born before 28 weeks; seen on head ultrasound",
                },
            },
        },
        {
            "slug": "wk1_where_signaling_fails",
            "title": "Where Signaling Fails: Toxins, Drugs and Myelin Loss",
            "subtitle": "Match each agent or disorder to its site of action, mechanism and result",
            "categories": ["Site of action", "Mechanism", "Result"],
            "sources": [4, 6, 7, 8, 9],
            "data": {
                "Local anesthetic": {
                    "Site of action": "Axon membrane at the injected segment",
                    "Mechanism": "Fewer available voltage-gated Na+ channels",
                    "Result": "Impulses die at that segment; endings still respond",
                },
                "Multiple sclerosis": {
                    "Site of action": "CNS myelin made by oligodendrocytes",
                    "Mechanism": "Chronic immune demyelination that leaves axons intact",
                    "Result": "Deficits separated in time and in location",
                },
                "Guillain-Barre syndrome": {
                    "Site of action": "Peripheral nerve myelin made by Schwann cells",
                    "Mechanism": "Acute immune demyelination lowers the safety factor",
                    "Result": "Rapidly progressive weakness with conduction block",
                },
                "Wallerian degeneration": {
                    "Site of action": "Peripheral axon distal to a transection",
                    "Mechanism": "Cut-off axon fragments; myelin breaks into ovoids",
                    "Result": "Sensory and motor loss beyond the injury",
                },
                "Tetanus toxin": {
                    "Site of action": "Inhibitory interneuron terminals on motor neurons",
                    "Mechanism": "Reduces release of inhibitory transmitter",
                    "Result": "Jaw stiffness and stimulus-triggered spasms",
                },
                "Botulinum toxin": {
                    "Site of action": "Peripheral cholinergic nerve terminals",
                    "Mechanism": "Disrupts SNARE proteins, so vesicles cannot fuse",
                    "Result": "Descending weakness; used to relax focal spasticity",
                },
                "Baclofen": {
                    "Site of action": "GABA receptors in the spinal cord",
                    "Mechanism": "Receptor agonist that lowers muscle tone",
                    "Result": "Eases generalized spasticity in cerebral palsy",
                },
                "Sertraline": {
                    "Site of action": "Serotonin transporter on presynaptic terminals",
                    "Mechanism": "Inhibits reuptake, slowing clearance from the cleft",
                    "Result": "Longer receptor activation; treats depression",
                },
            },
        },
        {
            "slug": "wk1_localize_the_lesion",
            "title": "Localize the Lesion: Motor and Sensory Patterns",
            "subtitle": "Match each lesion to the structure damaged, its deficit pattern and the classic setting",
            "categories": ["Structure damaged", "Deficit pattern", "Classic setting"],
            "sources": [1, 3, 4, 10],
            "data": {
                "Lower motor neuron lesion": {
                    "Structure damaged": "Anterior horn cell or its peripheral axon",
                    "Deficit pattern": "Flaccid weakness, atrophy and decreased tone",
                    "Classic setting": "Limp, wasted hand with progressive weakness",
                },
                "Upper motor neuron lesion": {
                    "Structure damaged": "Descending corticospinal pathway in the CNS",
                    "Deficit pattern": "Weakness with spasticity and hyperreflexia",
                    "Classic setting": "Stiff limb with brisk reflexes after CNS injury",
                },
                "Syringomyelia": {
                    "Structure damaged": "Anterior white commissure of the cervical cord",
                    "Deficit pattern": "Bilateral cape-like loss of pain and temperature",
                    "Classic setting": "Young adult burns the hands without noticing",
                },
                "Middle cerebral artery stroke": {
                    "Structure damaged": "Lateral hemisphere face and arm cortex",
                    "Deficit pattern": "Contralateral face and arm weakness, with aphasia",
                    "Classic setting": "Older adult suddenly unable to speak",
                },
                "Subfalcine herniation": {
                    "Structure damaged": "Anterior cerebral artery, pressed by cingulate gyrus",
                    "Deficit pattern": "Contralateral leg weakness, arm and face spared",
                    "Classic setting": "Large frontal tumor shifting tissue across midline",
                },
                "Transtentorial (uncal) herniation": {
                    "Structure damaged": "Midbrain and the oculomotor nerve",
                    "Deficit pattern": "Dilated unreactive pupil with a drooping eyelid",
                    "Classic setting": "Temporal lobe hematoma with rising drowsiness",
                },
                "Periventricular leukomalacia (PVL)": {
                    "Structure damaged": "Deep white matter rich in premyelinating oligodendrocytes",
                    "Deficit pattern": "Spastic diplegia: legs stiffer than arms",
                    "Classic setting": "Toddler born preterm who has lost no skills",
                },
                "Kernicterus": {
                    "Structure damaged": "Basal ganglia deep in the hemispheres",
                    "Deficit pattern": "Writhing movements with fluctuating tone",
                    "Classic setting": "Severe unconjugated hyperbilirubinemia at birth",
                },
            },
        },
        {
            "slug": "wk1_image_the_lesion",
            "title": "Image the Lesion: Presentation, Imaging Sign and Pathology",
            "subtitle": "Match each diagnosis to its classic presentation, imaging sign and underlying lesion",
            "categories": ["Classic presentation", "Imaging sign", "Underlying lesion"],
            "sources": [3, 6, 10, 11],
            "data": {
                "Acute ischemic stroke": {
                    "Classic presentation": "Sudden arm weakness, facial droop, slurred speech",
                    "Imaging sign": "Early CT can be normal; bright on DWI within minutes",
                    "Underlying lesion": "Arterial occlusion; red neurons mark dead cells",
                },
                "Multiple sclerosis": {
                    "Classic presentation": "Young adult, episodes separated in time and space",
                    "Imaging sign": "Bright periventricular lesions on FLAIR",
                    "Underlying lesion": "Oligodendrocyte myelin lost, axons preserved",
                },
                "Epidural hematoma": {
                    "Classic presentation": "Blow to the temple, then confusion and vomiting",
                    "Imaging sign": "Hyperdense biconvex, lens-shaped collection on CT",
                    "Underlying lesion": "Torn middle meningeal artery under a fracture",
                },
                "Subdural hematoma": {
                    "Classic presentation": "Older or alcoholic patient confused after a fall",
                    "Imaging sign": "Hyperdense crescent following the brain surface",
                    "Underlying lesion": "Torn bridging veins over an atrophic brain",
                },
                "Subarachnoid hemorrhage": {
                    "Classic presentation": "Thunderclap worst-ever headache, stiff neck",
                    "Imaging sign": "Bright blood in basal cisterns and sulci on CT",
                    "Underlying lesion": "Ruptured aneurysm at a circle of Willis branch point",
                },
                "Noncommunicating hydrocephalus": {
                    "Classic presentation": "Infant with fast-growing head, bulging fontanelle",
                    "Imaging sign": "Large lateral and third ventricles, normal fourth",
                    "Underlying lesion": "Stenosis of the cerebral aqueduct",
                },
                "Chiari type II": {
                    "Classic presentation": "Newborn with lumbosacral meningomyelocele, big head",
                    "Imaging sign": "Small posterior fossa with tectal beaking",
                    "Underlying lesion": "Tonsils and vermis pushed below foramen magnum",
                },
                "Brain abscess": {
                    "Classic presentation": "Days of fever, headache and a first seizure",
                    "Imaging sign": "Ring enhancement with central restricted diffusion",
                    "Underlying lesion": "Walled-off infection within the parenchyma",
                },
            },
        },
    ],
}

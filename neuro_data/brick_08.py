BRICK = {
    "brick_num": 8,
    "brick_title": "Neuronal Integration",
    "games": [
        {
            "slug": "channel_opening_outcomes",
            "title": "What Happens When the Channel Opens?",
            "subtitle": "Match each conductance to its ion movement, voltage change and effect on firing",
            "categories": ["Net ion movement", "Membrane potential change", "Effect on firing"],
            "data": {
                "AMPA receptor at rest (-70 mV)": {
                    "Net ion movement": "Na+ influx exceeds K+ efflux",
                    "Membrane potential change": "Depolarizes toward about 0 mV",
                    "Effect on firing": "Raises firing probability (EPSP)"
                },
                "AMPA receptor at its reversal potential": {
                    "Net ion movement": "Na+ influx and K+ efflux balance",
                    "Membrane potential change": "No net current through the channel",
                    "Effect on firing": "No further push toward threshold"
                },
                "K+ channel": {
                    "Net ion movement": "Positive charge leaves the cell",
                    "Membrane potential change": "Hyperpolarizes toward EK",
                    "Effect on firing": "Moves membrane farther from threshold"
                },
                "Cl- channel, ECl more negative than Vm": {
                    "Net ion movement": "Net Cl- current drives Vm negative",
                    "Membrane potential change": "Can hyperpolarize toward ECl",
                    "Effect on firing": "Lowers firing probability (IPSP)"
                },
                "Cl- channel, Vm already near ECl": {
                    "Net ion movement": "Little net Cl- current",
                    "Membrane potential change": "Little change in membrane potential",
                    "Effect on firing": "Shunts excitatory current"
                }
            }
        },
        {
            "slug": "conductance_driving_force",
            "title": "Conductance x Driving Force",
            "subtitle": "Sort each condition by its conductance, driving force and resulting current",
            "categories": ["Conductance", "Driving force", "Resulting current"],
            "data": {
                "Few channels open, Vm close to Erev": {
                    "Conductance": "Lower, with a small voltage gap",
                    "Driving force": "Smaller, with few open pathways",
                    "Resulting current": "Smallest current"
                },
                "Many channels open, Vm close to Erev": {
                    "Conductance": "Higher, with a small voltage gap",
                    "Driving force": "Smaller, with many open pathways",
                    "Resulting current": "More current, limited by driving force"
                },
                "Few channels open, Vm far from Erev": {
                    "Conductance": "Lower, with a large voltage gap",
                    "Driving force": "Greater, with few open pathways",
                    "Resulting current": "More current, limited by conductance"
                },
                "Many channels open, Vm far from Erev": {
                    "Conductance": "Higher, with a large voltage gap",
                    "Driving force": "Greater, with many open pathways",
                    "Resulting current": "Largest current"
                },
                "Any number open, Vm equal to Erev": {
                    "Conductance": "Present, but with no voltage gap",
                    "Driving force": "None for the channel as a whole",
                    "Resulting current": "No net current"
                }
            }
        },
        {
            "slug": "summation_and_inhibition_types",
            "title": "Summation and Inhibition",
            "subtitle": "Match each process to the inputs involved, what happens and its key determinant",
            "categories": ["Inputs involved", "What happens", "Key determinant"],
            "data": {
                "Spatial summation": {
                    "Inputs involved": "Different synapses on one neuron",
                    "What happens": "Concurrent potentials overlap and combine",
                    "Key determinant": "Amplitude and location of each input"
                },
                "Temporal summation": {
                    "Inputs involved": "One synapse activated repeatedly",
                    "What happens": "New potential starts before the last decays",
                    "Key determinant": "Interval between presynaptic inputs"
                },
                "Passive decay": {
                    "Inputs involved": "Any single spreading potential",
                    "What happens": "Amplitude falls as the potential spreads",
                    "Key determinant": "Distance from the trigger region"
                },
                "Hyperpolarizing inhibition": {
                    "Inputs involved": "Inhibitory input with Erev below Vm",
                    "What happens": "Membrane moves away from threshold",
                    "Key determinant": "Gap between Vm and the reversal potential"
                },
                "Shunting inhibition": {
                    "Inputs involved": "Inhibitory input with Erev near Vm",
                    "What happens": "Excitatory input yields a smaller response",
                    "Key determinant": "Increase in total membrane conductance"
                }
            }
        },
        {
            "slug": "integrated_input_to_output",
            "title": "From Integrated Input to Firing",
            "subtitle": "Match each input pattern to its effect at the trigger region and the output",
            "categories": ["At the trigger region", "Action potential output"],
            "data": {
                "Several weak excitatory inputs": {
                    "At the trigger region": "Net response may stay subthreshold",
                    "Action potential output": "No action potential"
                },
                "Brief suprathreshold response": {
                    "At the trigger region": "Threshold crossed once",
                    "Action potential output": "A single action potential"
                },
                "Sustained net excitation": {
                    "At the trigger region": "Threshold regained after refractory recovery",
                    "Action potential output": "Repeated firing at higher frequency"
                },
                "Increased net inhibition": {
                    "At the trigger region": "Moved away from threshold or shunted",
                    "Action potential output": "Firing delayed, reduced or prevented"
                },
                "Reduced inhibitory release (tetanus toxin)": {
                    "At the trigger region": "Greater integrated depolarization",
                    "Action potential output": "More motor firing: rigidity and spasms"
                }
            }
        }
    ]
}
